#!/usr/bin/env python3
"""Scenario model: deterministic arithmetic for bull/base/bear scenarios.

Usage: python3 -I scenario_model.py INPUT_JSON PRICE_MD OUT_MD

All assumptions (starting values, growth rates, terminal multiples, dilution,
probabilities) come from INPUT_JSON. This script only does arithmetic and
formatting, and cross-checks the starting prices against the shared price table.

Formulas
  EPS method (profitable companies)
    E_t   = E0 * (1+g1)^min(t,5) * (1+g2)^max(t-5,0)
    P_T   = E_T * PE_T                      (T = 5, 10)
    Div_T = sum_{t=1..T} dps0 * E_t / E0    (dividend grows with EPS, not reinvested)
    TV_T  = P_T + Div_T
  Revenue method (loss-making or early-stage companies)
    R_t     = R0 * (1+g1)^min(t,5) * (1+g2)^max(t-5,0)
    Mcap_T  = R_T * PS_T   (or an explicit terminal market cap if given)
    Sh_T    = Sh0 * (1+d1)^min(T,5) * (1+d2)^max(T-5,0)
    P_T     = Mcap_T / Sh_T ;  TV_T = P_T
  Returns
    CAGR_T(scenario) = (TV_T / P0)^(1/T) - 1
    Expected value   = sum_i prob_i * TV_T,i ; expected CAGR = (EV_T / P0)^(1/T) - 1
"""
import json
import math
import sys

IN_JSON, PRICE_MD, OUT_MD = sys.argv[1], sys.argv[2], sys.argv[3]

ORDER = {"bull": 0, "base": 1, "bear": 2}
JP = {"bull": "強気", "base": "基本", "bear": "弱気"}
FIELD_JP = {
    "mult5": "5年後の倍率", "mult10": "10年後の倍率", "g1": "成長率(1〜5年)", "g2": "成長率(6〜10年)",
    "prob": "確率", "dil1": "希薄化(1〜5年)", "dil2": "希薄化(6〜10年)",
    "termMcap5M": "5年後の時価総額(百万)", "termMcap10M": "10年後の時価総額(百万)", "narrative": "筋書きの説明",
}


def load_prices(path):
    """Parse section 2 of price_data.md -> {ticker: (currency, close_1113, close_1204)}."""
    out = {}
    in_sec = False
    with open(path, encoding="utf-8") as fh:
        for line in fh:
            if line.startswith("## 2."):
                in_sec = True
                continue
            if in_sec and line.startswith("## "):
                break
            if not in_sec or not line.startswith("|"):
                continue
            parts = [p.strip() for p in line.strip().strip("|").split("|")]
            if len(parts) < 9 or parts[0] in ("Ticker", "---"):
                continue
            try:
                c1204 = float(parts[8].replace(",", ""))
            except ValueError:
                continue
            try:
                c1113 = float(parts[5].replace(",", ""))
            except ValueError:
                c1113 = None  # not yet listed on 11/13 (e.g. ANT)
            out[parts[0]] = (parts[2], c1113, c1204)
    return out


def grow(v0, g1, g2, t):
    return v0 * (1 + g1) ** min(t, 5) * (1 + g2) ** max(t - 5, 0)


def cagr(tv, p0, years):
    if tv <= 0 or p0 <= 0:
        return -1.0
    return (tv / p0) ** (1.0 / years) - 1.0


def fpct(x, digits=1):
    if x is None or (isinstance(x, float) and math.isnan(x)):
        return "—"
    if abs(x * 100) < 0.5 * 10 ** (-digits):
        x = 0.0
    return f"{x * 100:+.{digits}f}%"


def fnum(x, cur="USD", digits=None):
    if x is None:
        return "—"
    if digits is None:
        digits = 0 if cur == "KRW" else 2
    return f"{x:,.{digits}f}"


def fmult(x):
    return "—" if x is None else f"{x:g}倍"


def scenario_calc(co, sc):
    p0 = co["price0"]
    g1, g2 = sc["g1"] / 100.0, sc["g2"] / 100.0
    res = {}
    if co["method"] == "eps":
        e0 = co["startValue"]
        dps0 = co.get("dps0") or 0.0
        for T, mult in ((5, sc["mult5"]), (10, sc["mult10"])):
            eT = grow(e0, g1, g2, T)
            price = eT * mult
            div = sum(dps0 * grow(e0, g1, g2, t) / e0 for t in range(1, T + 1)) if e0 > 0 else 0.0
            res[T] = {"metric": eT, "price": price, "div": div, "tv": price + div, "mcapM": price * co.get("sharesM", 0)}
    else:
        r0 = co["startValue"]
        d1, d2 = (sc.get("dil1") or 0.0) / 100.0, (sc.get("dil2") or 0.0) / 100.0
        sh0 = co["sharesM"]
        for T, mult, key in ((5, sc["mult5"], "termMcap5M"), (10, sc["mult10"], "termMcap10M")):
            rT = grow(r0, g1, g2, T)
            mcap = sc.get(key) if sc.get(key) is not None else rT * mult
            shT = grow(sh0, d1, d2, T)
            price = mcap / shT if shT > 0 else 0.0
            res[T] = {"metric": rT, "price": price, "div": 0.0, "tv": price, "mcapM": mcap, "sharesM": shT}
    for T in (5, 10):
        res[T]["cagr"] = cagr(res[T]["tv"], p0, T)
    return res


LARGE9 = ["NVDA", "AVGO", "TSM", "ASML", "000660.KS", "GOOGL", "AMZN", "VRT", "ETN"]


def expected_cagr(co, mult_scale=1.0, shift=0.0, retain=None):
    """Expected-value annual return for T=5 and T=10 with one assumption changed.

    mult_scale: factor applied to every terminal multiple (and directly specified market cap).
    shift: percentage points of probability moved from bear to bull (positive) or bull to bear (negative).
    retain: share of earnings not paid as dividends that is added to the terminal value
            (EPS method only; returns None for the revenue method).
    """
    if retain is not None and co["method"] != "eps":
        return None
    by = {s["name"]: dict(s) for s in co["scenarios"]}
    if mult_scale != 1.0:
        for sc in by.values():
            for k in ("mult5", "mult10", "termMcap5M", "termMcap10M"):
                if sc.get(k) is not None:
                    sc[k] = sc[k] * mult_scale
    if shift > 0:
        d = min(shift, by["bear"]["prob"])
        by["bear"]["prob"] -= d
        by["bull"]["prob"] += d
    elif shift < 0:
        d = min(-shift, by["bull"]["prob"])
        by["bull"]["prob"] -= d
        by["bear"]["prob"] += d
    out = {}
    for T in (5, 10):
        tv = 0.0
        for sc in by.values():
            r = scenario_calc(co, sc)[T]
            v = r["tv"]
            if retain:
                g1, g2 = sc["g1"] / 100.0, sc["g2"] / 100.0
                cum = sum(grow(co["startValue"], g1, g2, t) for t in range(1, T + 1))
                v += retain * max(cum - r["div"], 0.0)
            tv += sc["prob"] / 100.0 * v
        out[T] = cagr(tv, co["price0"], T)
    return out


def validate(data, prices):
    problems = []
    for co in data["companies"]:
        t = co["ticker"]
        probs = sum(s["prob"] for s in co["scenarios"])
        if abs(probs - 100) > 0.51:
            problems.append(f"{t}: 確率の合計が {probs:g}%(100% でない)")
        names = sorted(s["name"] for s in co["scenarios"])
        if names != ["base", "bear", "bull"]:
            problems.append(f"{t}: シナリオ名が bull/base/bear の3つでない: {names}")
        if t in prices:
            ref = prices[t][2]
            if abs(co["price0"] - ref) / ref > 0.001:
                problems.append(f"{t}: 起点株価 {co['price0']} が price_data.md の 12/04 終値 {ref} と不一致")
        else:
            problems.append(f"{t}: price_data.md に終値なし(照合不能)")
        if co["method"] not in ("eps", "revenue"):
            problems.append(f"{t}: method が不正: {co['method']}")
        if co["method"] == "eps" and co["startValue"] <= 0:
            problems.append(f"{t}: EPS 方式だが起点 EPS が 0 以下")
        if co["method"] == "revenue" and not co.get("sharesM"):
            problems.append(f"{t}: 売上方式だが株式数がない")
        for s in co["scenarios"]:
            for k in ("g1", "g2"):
                if not (-70 <= s[k] <= 200):
                    problems.append(f"{t}/{s['name']}: {k}={s[k]} が想定範囲外")
            for k in ("mult5", "mult10"):
                if s[k] < 0 or s[k] > 150:
                    problems.append(f"{t}/{s['name']}: {k}={s[k]} が想定範囲外")
        by = {s["name"]: s for s in co["scenarios"]}
        if set(by) == {"bull", "base", "bear"}:
            r = {n: scenario_calc(co, by[n]) for n in by}
            for T in (5, 10):
                if not (r["bull"][T]["tv"] >= r["base"][T]["tv"] >= r["bear"][T]["tv"]):
                    problems.append(f"{t}: {T}年後の価値が 強気≥基本≥弱気 の順になっていない")
    return problems


def main():
    with open(IN_JSON, encoding="utf-8") as fh:
        data = json.load(fh)
    prices = load_prices(PRICE_MD)
    rf = float(data.get("riskFreePct", 5.0)) / 100.0
    problems = validate(data, prices)

    out = []
    A = out.append
    A("# シナリオ計算(5年後・10年後の強気・基本・弱気)")
    A("")
    A(f"- 基準日: {data.get('baseDate', '2026-12-04')} の終値(price_data.md)。5年後 = 2031年末ごろ、10年後 = 2036年末ごろ。")
    A("- このファイルの数値は、下の「仮定一覧」の入力から機械的に計算したもの。仮定は分析担当の判断であり、確率は主観確率。将来を予測するものではなく、仮定と結論の対応を見える化するための計算である。")
    A(f"- 比較の物差し: 米10年国債利回り 約{rf * 100:.1f}%(基準日時点)。期待年率がこれを下回る銘柄は、リスクを取る見返りが計算上ないことを意味する。")
    A("")
    A("## 1. 計算式")
    A("")
    A("- **EPS方式(黒字企業)**: t年後のEPS = 起点EPS ×(1+g1)^min(t,5) ×(1+g2)^max(t−5,0)。T年後株価 = T年後EPS × T年後のPER。配当は起点の1株配当がEPSと同率で増えると仮定し、再投資せず単純合計で加算。自社株買いは1株利益の成長率に含める。")
    A("- **売上方式(赤字・黎明期の企業)**: T年後の時価総額 = T年後売上 × T年後のPSR(= 想定純利益率 × 想定PER)。T年後株価 = 時価総額 ÷ T年後の株式数(起点株式数 × (1+年間希薄化率)^T)。")
    A("- **年率リターン** = (T年後の価値 ÷ 基準日株価)^(1/T) − 1。**期待値ベースの年率** = (確率加重したT年後の価値 ÷ 基準日株価)^(1/T) − 1。")
    A("- g1 = 1〜5年目の年成長率、g2 = 6〜10年目の年成長率。税・為替・取引コストは考慮しない。")
    A("")
    if problems:
        A("## 0. 入力チェックで見つかった問題")
        A("")
        for p in problems:
            A(f"- {p}")
        A("")

    # 2. starting data
    A("## 2. 起点データ")
    A("")
    A("| 銘柄 | Ticker | 通貨 | 12/04終値 | 方式 | 起点の指標 | 起点値 | 株式数(百万) | 時価総額 | 起点倍率 | 1株配当 |")
    A("|---|---|---|---:|---|---|---:|---:|---:|---:|---:|")
    for co in data["companies"]:
        cur = co.get("currency", "USD")
        p0 = co["price0"]
        sh = co.get("sharesM")
        mcap = p0 * sh if sh else None
        if co["method"] == "eps":
            mult0 = f"PER {p0 / co['startValue']:.1f}倍"
            sv = fnum(co["startValue"], cur, 2 if cur != "KRW" else 0)
        else:
            mult0 = f"PSR {mcap / co['startValue']:.1f}倍" if mcap else "—"
            sv = f"{co['startValue']:,.1f} 百万"
        unit = "兆ウォン" if cur == "KRW" else "十億ドル"
        div = 1e6 if cur == "KRW" else 1e3
        mc = f"{mcap / div:,.1f} {unit}" if mcap else "—"
        A(f"| {co['name']} | {co['ticker']} | {cur} | {fnum(p0, cur)} | {'EPS' if co['method'] == 'eps' else '売上'} | {co.get('startLabel', '')} | {sv} | {fnum(sh, cur, 1) if sh else '—'}{'(' + co['sharesBasis'] + ')' if co.get('sharesBasis') else ''} | {mc} | {mult0} | {fnum(co.get('dps0') or 0, cur, 2 if cur != 'KRW' else 0)} |")
    A("")

    # 3. assumptions
    A("## 3. 仮定一覧")
    A("")
    A("| 銘柄 | シナリオ | 確率 | g1(1〜5年) | g2(6〜10年) | 5年後の倍率 | 10年後の倍率 | 希薄化(年) | 成長の対象 |")
    A("|---|---|---:|---:|---:|---:|---:|---:|---|")
    for co in data["companies"]:
        for sc in sorted(co["scenarios"], key=lambda s: ORDER.get(s["name"], 9)):
            kind = "EPS・PER" if co["method"] == "eps" else "売上・PSR"
            dil = "—" if co["method"] == "eps" else f"{sc.get('dil1') or 0:g}% / {sc.get('dil2') or 0:g}%"
            m5 = fmult(sc["mult5"]) if sc.get("termMcap5M") is None else f"時価総額 {sc['termMcap5M']:,.0f}百万を直接指定"
            m10 = fmult(sc["mult10"]) if sc.get("termMcap10M") is None else f"時価総額 {sc['termMcap10M']:,.0f}百万を直接指定"
            A(f"| {co['name']} | {JP[sc['name']]} | {sc['prob']:g}% | {sc['g1']:+g}% | {sc['g2']:+g}% | {m5} | {m10} | {dil} | {kind} |")
    A("")

    # 4. results
    A("## 4. シナリオ別の結果")
    A("")
    A("| 銘柄 | シナリオ | 確率 | 5年後株価 | 5年の年率 | 10年後株価 | 10年の年率 |")
    A("|---|---|---:|---:|---:|---:|---:|")
    summary = []
    for co in data["companies"]:
        cur = co.get("currency", "USD")
        p0 = co["price0"]
        rows = {}
        for sc in sorted(co["scenarios"], key=lambda s: ORDER.get(s["name"], 9)):
            r = scenario_calc(co, sc)
            rows[sc["name"]] = (sc, r)
            A(f"| {co['name']} | {JP[sc['name']]} | {sc['prob']:g}% | {fnum(r[5]['price'], cur)} | {fpct(r[5]['cagr'])} | {fnum(r[10]['price'], cur)} | {fpct(r[10]['cagr'])} |")
        ev = {}
        for T in (5, 10):
            tv = sum(sc["prob"] / 100.0 * r[T]["tv"] for sc, r in rows.values())
            wavg = sum(sc["prob"] / 100.0 * r[T]["cagr"] for sc, r in rows.values())
            ploss = sum(sc["prob"] for sc, r in rows.values() if r[T]["tv"] < p0)
            prf = sum(sc["prob"] for sc, r in rows.values() if r[T]["cagr"] < rf)
            ev[T] = {"tv": tv, "cagr": cagr(tv, p0, T), "wavg": wavg, "ploss": ploss, "prf": prf}
        A(f"| {co['name']} | **期待値** | 100% | {fnum(ev[5]['tv'], cur)} | **{fpct(ev[5]['cagr'])}** | {fnum(ev[10]['tv'], cur)} | **{fpct(ev[10]['cagr'])}** |")
        summary.append((co, rows, ev))
    A("")
    A("注: 強気・基本・弱気の行の株価は配当を含まない。年率は、株価に配当の単純合計を加えた価値から計算している。「期待値」行の株価は確率加重したT年後の価値(配当の単純合計を含む)。年率はその価値から逆算したもので、各シナリオの年率の加重平均より高く出る(下表に両方を示す)。")
    A("")

    # 5. comparison
    A("## 5. 期待リターンの比較(5年の期待値ベース年率が高い順)")
    A("")
    A("| 順位 | 銘柄 | 期待年率(5年) | 期待年率(10年) | 年率の加重平均(5年) | 強気(5年) | 基本(5年) | 弱気(5年) | 弱気時の5年後の価値(株価+配当累計)÷現在 | 5年後に元本割れとなる確率 | 5年で国債に負ける確率 |")
    A("|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|")
    ranked = sorted(summary, key=lambda x: x[2][5]["cagr"], reverse=True)
    for i, (co, rows, ev) in enumerate(ranked, 1):
        bear = rows["bear"][1][5]
        A(f"| {i} | {co['name']} | {fpct(ev[5]['cagr'])} | {fpct(ev[10]['cagr'])} | {fpct(ev[5]['wavg'])} | {fpct(rows['bull'][1][5]['cagr'])} | {fpct(rows['base'][1][5]['cagr'])} | {fpct(bear['cagr'])} | {bear['tv'] / co['price0']:.2f}倍 | {ev[5]['ploss']:g}% | {ev[5]['prf']:g}% |")
    A("")
    A(f"注: 「元本割れとなる確率」「国債に負ける確率」は、3つのシナリオのうち該当するものの主観確率の合計(国債 = 年率{rf * 100:.1f}%)。3点だけの粗い分布であり、精密な確率ではない。")
    A("")

    # 6. priced-in
    A("## 6. 現在の株価が要求する成長率(逆算)")
    A("")
    A("基準日株価を出発点に、5年間で所定の年率リターンを得るには、5年後の倍率ごとにどれだけの成長が必要かを逆算した(配当は無視。配当のある銘柄では必要成長率は表より少し低くなる)。")
    A("")
    A("### EPS方式の銘柄: 必要なEPS年成長率(5年)")
    A("")
    eps_cos = [co for co in data["companies"] if co["method"] == "eps"]
    grids = (
        ("起点PERが8倍以上の銘柄", [12, 15, 20, 25, 30], [co for co in eps_cos if co["price0"] / co["startValue"] >= 8]),
        ("起点PERが8倍未満の銘柄(利益が循環の山にあると市場がみている銘柄)", [3, 5, 7, 9, 12], [co for co in eps_cos if co["price0"] / co["startValue"] < 8]),
    )
    for title, pes, cos in grids:
        if not cos:
            continue
        A(f"**{title}**")
        A("")
        A("| 銘柄 | 起点EPS | 起点PER | 要求リターン | " + " | ".join(f"5年後PER {p}倍" for p in pes) + " | 翌期コンセンサスの成長率 |")
        A("|---|---:|---:|---:|" + "---:|" * len(pes) + "---:|")
        for co in cos:
            cur = co.get("currency", "USD")
            p0, e0 = co["price0"], co["startValue"]
            nxt = co.get("nextYearValue")
            cons = fpct(nxt / e0 - 1) if nxt else "—"
            for r in (0.08, 0.10, 0.12):
                cells = [fpct(((p0 * (1 + r) ** 5) / (e0 * pe)) ** 0.2 - 1) for pe in pes]
                A(f"| {co['name']} | {fnum(e0, cur, 2 if cur != 'KRW' else 0)} | {p0 / e0:.1f}倍 | {r * 100:.0f}% | " + " | ".join(cells) + f" | {cons} |")
        A("")
    A("読み方: 例えば「要求リターン10%・5年後PER 20倍」の欄は、5年後にPER 20倍で評価されると仮定したとき、年10%のリターンを得るために必要な今後5年間のEPSの年成長率。マイナスの値は、EPSがその率で減っても要求リターンに届くことを意味する。")
    A("")
    A("### 売上方式の銘柄: 必要な売上年成長率(5年、要求リターン年10%、希薄化は基本シナリオの値)")
    A("")
    pss = [2, 4, 6, 8, 12]
    A("| 銘柄 | 起点売上(百万) | 起点PSR | 希薄化(年) | " + " | ".join(f"5年後PSR {p}倍" for p in pss) + " |")
    A("|---|---:|---:|---:|" + "---:|" * len(pss))
    for co in data["companies"]:
        if co["method"] != "revenue":
            continue
        p0, r0, sh0 = co["price0"], co["startValue"], co["sharesM"]
        base = next(s for s in co["scenarios"] if s["name"] == "base")
        d1 = (base.get("dil1") or 0.0) / 100.0
        sh5 = sh0 * (1 + d1) ** 5
        need_mcap = p0 * 1.10 ** 5 * sh5
        cells = [fpct((need_mcap / ps / r0) ** 0.2 - 1) for ps in pss]
        A(f"| {co['name']} | {r0:,.1f} | {p0 * sh0 / r0:.1f}倍 | {d1 * 100:g}% | " + " | ".join(cells) + " |")
    A("")

    # 7. narratives
    A("## 7. 各シナリオの根拠と破綻条件")
    A("")
    for co in data["companies"]:
        A(f"### {co['name']}({co['ticker']})")
        A("")
        if co.get("startSourceUrl"):
            A(f"- 起点値の出典: {co.get('startLabel', '')} — {co['startSourceUrl']}")
        for sc in sorted(co["scenarios"], key=lambda s: ORDER.get(s["name"], 9)):
            A(f"- **{JP[sc['name']]}({sc['prob']:g}%)**: {sc.get('narrative', '')}")
        if co.get("pricedIn"):
            A(f"- **株価に織り込まれている内容**: {co['pricedIn']}")
        if co.get("thesisBreakers"):
            A("- **投資の前提が崩れる条件**:")
            for b in co["thesisBreakers"]:
                A(f"  - {b}")
        A("")

    if data.get("changeLog"):
        A("## 8. 検討過程での仮定の修正記録")
        A("")
        A("| 銘柄 | シナリオ | 項目 | 修正前 | 修正後 | 理由 |")
        A("|---|---|---|---:|---:|---|")
        for c in data["changeLog"]:
            names = {co["ticker"]: co["name"] for co in data["companies"]}
            cells = [names.get(c.get("ticker", ""), c.get("ticker", "")), JP.get(c.get("scenario", ""), c.get("scenario", "")), FIELD_JP.get(c.get("field", ""), c.get("field", "")), c.get("from", ""), c.get("to", ""), c.get("reason", "")]
            A("| " + " | ".join(str(x).replace("|", "/").replace("\n", " ") for x in cells) + " |")
        A("")

    # 9. sensitivity
    A("## 9. 感度分析(仮定を1つずつ変えたときの期待年率)")
    A("")
    A("期待年率は、終期の倍率、シナリオの確率、利益の使い道の置き方で変わる。下の表は、仮定を1つだけ機械的に動かして計算し直した期待値ベースの年率である。動かす幅は目安であり、どれが正しいかを示すものではない。")
    A("")
    A("- **倍率**: 全シナリオの5年後・10年後の倍率(PER・PSR。時価総額を直接指定したシナリオはその額)を一律に20%下げる、10%下げる、10%上げる、20%上げる。")
    A("- **確率**: 「悲観寄り」は強気の確率を10ポイント減らして弱気に足す。「楽観寄り」は弱気の確率を10ポイント減らして強気に足す。")
    A("- **留保利益**: EPS方式は、配当に回らない利益を株価(EPS×PER)の外では数えていない。その50%または100%が現金として残り、期末の株主価値に上乗せされると仮定する。自社株買いは成長率に含めてあるので、100%は二重計上を含む上限である。売上方式の銘柄は対象外(—)。")
    A("")
    cols = (
        ("現行", {}),
        ("倍率−20%", {"mult_scale": 0.8}),
        ("倍率−10%", {"mult_scale": 0.9}),
        ("倍率+10%", {"mult_scale": 1.1}),
        ("倍率+20%", {"mult_scale": 1.2}),
        ("確率を悲観寄り", {"shift": -10.0}),
        ("確率を楽観寄り", {"shift": 10.0}),
        ("留保利益50%", {"retain": 0.5}),
        ("留保利益100%", {"retain": 1.0}),
    )
    sens = {co["ticker"]: [expected_cagr(co, **kw) for _, kw in cols] for co, _, _ in ranked}
    large = [t for t in LARGE9 if t in sens]
    large_names = "、".join(co["name"] for co in data["companies"] if co["ticker"] in large)
    for T in (5, 10):
        A(f"### {T}年の期待年率")
        A("")
        A("| 銘柄 | " + " | ".join(c for c, _ in cols) + " |")
        A("|---|" + "---:|" * len(cols))
        for co, _, _ in ranked:
            vals = sens[co["ticker"]]
            A(f"| {co['name']} | " + " | ".join(fpct(v[T]) if v else "—" for v in vals) + " |")
        if large:
            means = []
            for j in range(len(cols)):
                xs = [sens[t][j][T] for t in large if sens[t][j]]
                means.append(fpct(sum(xs) / len(xs)) if xs else "—")
            A(f"| **大型{len(large)}銘柄の単純平均** | " + " | ".join(f"**{m}**" for m in means) + " |")
        counts = []
        for j in range(len(cols)):
            n = 0
            for t, vals in sens.items():
                v = vals[j] if vals[j] else vals[0]
                if v[T] > rf:
                    n += 1
            counts.append(f"{n}/{len(sens)}")
        A(f"| **年率{rf * 100:.1f}%を上回る銘柄数** | " + " | ".join(counts) + " |")
        A("")
    if large:
        A(f"注: 銘柄の並びは「期待リターンの比較」の表(5年の期待年率が高い順)と同じ。大型{len(large)}銘柄 = {large_names}。「上回る銘柄数」の留保利益の列では、対象外の銘柄は現行の値で数えた。")
        A("")

    with open(OUT_MD, "w", encoding="utf-8") as fh:
        fh.write("\n".join(out) + "\n")

    print(f"companies={len(data['companies'])} problems={len(problems)}")
    for p in problems:
        print("PROBLEM:", p)
    for co, rows, ev in ranked:
        print(f"{co['ticker']:10s} exp5={fpct(ev[5]['cagr'])} exp10={fpct(ev[10]['cagr'])} bull5={fpct(rows['bull'][1][5]['cagr'])} base5={fpct(rows['base'][1][5]['cagr'])} bear5={fpct(rows['bear'][1][5]['cagr'])}")


if __name__ == "__main__":
    main()
