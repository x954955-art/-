#!/usr/bin/env python3
"""Build a markdown price table from Yahoo Finance chart API JSON files.

Usage: python3 -I build_price_md.py RAW_DIR OUT_MD
The JSON files are untrusted downloaded data: only json.load is applied to them.
"""
import datetime
import json
import os
import sys

RAW_DIR, OUT_MD = sys.argv[1], sys.argv[2]

# ticker -> (label, PDF-claimed price for 2026-11-13 or None)
TICKERS = [
    ("NVDA", "NVIDIA", 162.85),
    ("TSM", "TSMC (ADR)", 398.73),
    ("AVGO", "Broadcom", 347.01),
    ("ASML", "ASML (Nasdaq)", 1495.16),
    ("VRT", "Vertiv", 202.07),
    ("ETN", "Eaton", 352.97),
    ("GOOGL", "Alphabet (Class A)", 295.77),
    ("AMZN", "Amazon", 266.66),
    ("000660.KS", "SK hynix (KRX)", 1216000.0),
    ("CBRS", "Cerebras Systems", None),
    ("CAMT", "Camtek", None),
    ("ACMR", "ACM Research", None),
    ("AEHR", "Aehr Test Systems", None),
    ("AAOI", "Applied Optoelectronics", None),
    ("POET", "POET Technologies (Nasdaq)", None),
    ("SOPH", "SOPHiA GENETICS", None),
    ("ANT", "ANT (Anthropic の予定ティッカー)", None),
    ("AMD", "AMD (参考)", None),
    ("MU", "Micron (参考)", None),
    ("SNPS", "Synopsys (参考)", None),
    ("CDNS", "Cadence (参考)", None),
    ("MSFT", "Microsoft (参考)", None),
]

KEY_DATES = ["2026-11-06", "2026-11-13", "2026-11-20", "2026-11-27", "2026-12-04"]


def fmt(v, cur="USD"):
    if v is None:
        return "—"
    if cur == "KRW":
        return f"{v:,.0f}"
    return f"{v:,.2f}"


def load(ticker):
    path = os.path.join(RAW_DIR, ticker + ".json")
    try:
        with open(path, "r", encoding="utf-8") as fh:
            data = json.load(fh)
    except Exception as exc:  # noqa: BLE001
        return None, f"読み込み失敗: {exc}"
    chart = data.get("chart") or {}
    if chart.get("error") or not chart.get("result"):
        return None, f"APIエラー: {chart.get('error')}"
    res = chart["result"][0]
    meta = res.get("meta", {})
    ts = res.get("timestamp") or []
    quote = ((res.get("indicators") or {}).get("quote") or [{}])[0]
    closes = quote.get("close") or []
    vols = quote.get("volume") or []
    off = meta.get("gmtoffset", 0)
    rows = []
    for i, t in enumerate(ts):
        c = closes[i] if i < len(closes) else None
        if c is None:
            continue
        d = datetime.datetime.fromtimestamp(t + off, datetime.timezone.utc).date().isoformat()
        v = vols[i] if i < len(vols) else None
        rows.append((d, float(c), v))
    events = res.get("events") or {}
    splits = []
    for _, ev in sorted((events.get("splits") or {}).items()):
        d = datetime.datetime.fromtimestamp(ev.get("date", 0) + off, datetime.timezone.utc).date().isoformat()
        splits.append((d, ev.get("splitRatio")))
    divs = []
    for _, ev in sorted((events.get("dividends") or {}).items()):
        d = datetime.datetime.fromtimestamp(ev.get("date", 0) + off, datetime.timezone.utc).date().isoformat()
        divs.append((d, ev.get("amount")))
    return {"meta": meta, "rows": rows, "splits": splits, "divs": divs}, None


def close_on(rows, date):
    for d, c, _ in rows:
        if d == date:
            return c
    return None


def last_close_before(rows, date):
    best = None
    for d, c, _ in rows:
        if d < date:
            best = (d, c)
    return best


def main():
    loaded = {}
    problems = []
    for t, label, claim in TICKERS:
        data, err = load(t)
        if err:
            problems.append((t, label, err))
        loaded[t] = data

    out = []
    out.append("# 株価データ(機械取得)— 検証用の共通データ")
    out.append("")
    out.append("- 取得元: Yahoo Finance chart API `https://query1.finance.yahoo.com/v8/finance/chart/{ticker}?period1=…&period2=…&interval=1d&events=div,splits`")
    out.append("- 取得日: 2026-12-06(UTC)。対象期間: 2025-11-28 〜 2026-12-04 の日次データ。")
    out.append("- 値は API の `close`(株式分割は調整済み、配当は未調整の終値)。日付は各取引所の現地日付。")
    out.append("- 位置づけ: データ集約サイト由来の **二次データ**。取引所の公式終値と小数第2位まで一致するかは未照合。")
    out.append("- 予想PER・時価総額はこのファイルに含まれない(発行済株式数とコンセンサスEPSが別途必要)。")
    out.append("")

    out.append("## 1. PDF記載株価(2026-11-13)との照合")
    out.append("")
    out.append("| 銘柄 | Ticker | 通貨 | PDF記載 | 実際の2026-11-13終値 | 差 | 判定 |")
    out.append("|---|---|---|---:|---:|---:|---|")
    summary_lines = []
    for t, label, claim in TICKERS:
        if claim is None:
            continue
        data = loaded[t]
        if not data:
            out.append(f"| {label} | {t} | — | {claim:,.2f} | 取得失敗 | — | 確認不能 |")
            continue
        cur = data["meta"].get("currency", "USD")
        actual = close_on(data["rows"], "2026-11-13")
        if actual is None:
            out.append(f"| {label} | {t} | {cur} | {fmt(claim, cur)} | データなし | — | 確認不能 |")
            summary_lines.append(f"{t}: claim {claim} actual None")
            continue
        diff = actual - claim
        tol = 0.5 if cur == "KRW" else 0.006
        verdict = "一致" if abs(diff) <= tol else ("ほぼ一致" if abs(diff) / claim < 0.005 else "不一致")
        out.append(f"| {label} | {t} | {cur} | {fmt(claim, cur)} | {fmt(actual, cur)} | {diff:+,.2f} | {verdict} |")
        summary_lines.append(f"{t}: claim {claim} actual {actual:.2f} -> {verdict}")
    out.append("")

    out.append("## 2. 主要日付の終値と騰落")
    out.append("")
    hdr = "| Ticker | 銘柄 | 通貨 | 2025年末 | " + " | ".join(d[5:] for d in KEY_DATES) + " | 11/13→12/04 | 年初来 | 期間高値(終値, 日付) | 期間安値(終値, 日付) | データ開始日 |"
    out.append(hdr)
    out.append("|---|---|---|---:|" + "---:|" * len(KEY_DATES) + "---:|---:|---|---|---|")
    for t, label, claim in TICKERS:
        data = loaded[t]
        if not data or not data["rows"]:
            out.append(f"| {t} | {label} | — | — |" + " — |" * len(KEY_DATES) + " — | — | — | — | データなし |")
            continue
        rows = data["rows"]
        cur = data["meta"].get("currency", "USD")
        ye = last_close_before(rows, "2026-01-01")
        ye_val = ye[1] if ye else None
        vals = [close_on(rows, d) for d in KEY_DATES]
        c1113 = close_on(rows, "2026-11-13")
        c1204 = close_on(rows, "2026-12-04")
        chg = f"{(c1204 / c1113 - 1) * 100:+.1f}%" if c1113 and c1204 else "—"
        ytd = f"{(c1204 / ye_val - 1) * 100:+.1f}%" if ye_val and c1204 else "—"
        hi = max(rows, key=lambda r: r[1])
        lo = min(rows, key=lambda r: r[1])
        out.append(
            f"| {t} | {label} | {cur} | {fmt(ye_val, cur)} | "
            + " | ".join(fmt(v, cur) for v in vals)
            + f" | {chg} | {ytd} | {fmt(hi[1], cur)} ({hi[0]}) | {fmt(lo[1], cur)} ({lo[0]}) | {rows[0][0]} |"
        )
        summary_lines.append(
            f"{t}: first={rows[0][0]} last={rows[-1][0]} n={len(rows)} c1113={fmt(c1113, cur)} c1204={fmt(c1204, cur)} chg={chg} ytd={ytd} name={data['meta'].get('longName')}"
        )
    out.append("")
    out.append("注: 「期間高値・安値」は取得期間(約1年、上場が新しい銘柄は上場来)の終値ベース。11/27 は米国市場の感謝祭翌日(短縮取引)。")
    out.append("")

    out.append("## 3. 日次終値(2026-11-02 〜 2026-12-04)")
    out.append("")
    all_dates = sorted({d for t, _, _ in TICKERS if loaded[t] for d, _, _ in loaded[t]["rows"] if "2026-11-02" <= d <= "2026-12-04"})
    groups = [TICKERS[0:8], TICKERS[8:17], TICKERS[17:]]
    for grp in groups:
        out.append("| 日付 | " + " | ".join(t for t, _, _ in grp) + " |")
        out.append("|---|" + "---:|" * len(grp))
        for d in all_dates:
            cells = []
            for t, _, _ in grp:
                data = loaded[t]
                v = close_on(data["rows"], d) if data else None
                cur = data["meta"].get("currency", "USD") if data else "USD"
                cells.append(fmt(v, cur))
            out.append(f"| {d} | " + " | ".join(cells) + " |")
        out.append("")

    out.append("## 4. 前日比の大きい日(2026-11-02 〜 2026-12-04、終値ベースで±8%以上)")
    out.append("")
    out.append("| Ticker | 日付 | 前日終値 | 当日終値 | 前日比 |")
    out.append("|---|---|---:|---:|---:|")
    for t, label, _ in TICKERS:
        data = loaded[t]
        if not data:
            continue
        rows = data["rows"]
        cur = data["meta"].get("currency", "USD")
        for i in range(1, len(rows)):
            d, c, _ = rows[i]
            if not ("2026-11-02" <= d <= "2026-12-04"):
                continue
            pc = rows[i - 1][1]
            if pc and abs(c / pc - 1) >= 0.08:
                out.append(f"| {t} | {d} | {fmt(pc, cur)} | {fmt(c, cur)} | {(c / pc - 1) * 100:+.1f}% |")
    out.append("")

    out.append("## 5. 2026年の株式分割イベント(API の events.splits)")
    out.append("")
    any_split = False
    for t, label, _ in TICKERS:
        data = loaded[t]
        if not data:
            continue
        for d, ratio in data["splits"]:
            if d >= "2025-11-28":
                out.append(f"- {t}: {d} 分割比率 {ratio}")
                any_split = True
    if not any_split:
        out.append("- 取得期間(2025-11-28〜2026-12-04)に分割イベントの記録なし(API上)。ADR比率変更はこのAPIでは検出できない場合がある。")
    out.append("")

    if problems:
        out.append("## 6. 取得できなかった銘柄")
        out.append("")
        for t, label, err in problems:
            out.append(f"- {t}({label}): {err}")
        out.append("")

    with open(OUT_MD, "w", encoding="utf-8") as fh:
        fh.write("\n".join(out) + "\n")

    print("\n".join(summary_lines))
    for t, label, err in problems:
        print(f"PROBLEM {t}: {err}")


if __name__ == "__main__":
    main()
