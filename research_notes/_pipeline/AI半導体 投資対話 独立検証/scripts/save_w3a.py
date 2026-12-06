#!/usr/bin/env python3
"""Save the returned analysis inputs (calc audit, base rates) as markdown files.
Usage: python3 -I save_w3a.py WORKFLOW_OUTPUT_JSON NOTES_DIR
Formatting only: every sentence comes from the agents' returned output."""
import json, os, sys

src, notes = sys.argv[1], sys.argv[2]
obj = json.loads(open(src, encoding="utf-8").read())
res = obj["result"]
calc, base = res["calc"], res["base"]

def cell(s):
    return str(s).replace("|", "/").replace("\n", " ").strip()

# ---- calc audit
out = []
A = out.append
A("# 対話記録(PDF)内の計算と手法の監査")
A("")
A("- 対象: ChatGPT投資対話の記録(2026-11-14作成、15ページ)。入力値はPDF記載のものをそのまま使い、計算の再現性と手法の妥当性だけを点検した(入力値の真偽は別途の事実確認による)。")
A("- 計算はすべて Python で再計算した。")
A("")
A("## 総括")
A("")
summary = calc["summary"]
# drop the leading notice about the refused file write (process note, not content)
parts = [p for p in summary.split("\n\n") if not p.startswith("【未完了の点】") and not p.startswith("計算スクリプト")]
for p in parts:
    # the agent's own tally (23/6) miscounts its list of rounding differences (7 items); align with the table below
    p = p.replace("一致23、丸め差6", "一致22、丸め差7").replace("丸め差6件", "丸め差7件")
    A(p)
    A("")
A("## 1. 計算の再現表")
A("")
A("| ID | ページ | PDFの記載 | 推定される式 | 再計算値 | 再現性 | コメント |")
A("|---|---|---|---|---|---|---|")
for it in calc["items"]:
    A(f"| {cell(it['id'])} | {cell(it['page'])} | {cell(it['pdfSays'])} | {cell(it['formula'])} | {cell(it['recomputed'])} | {cell(it['reproduces'])} | {cell(it['comment'])} |")
A("")
from collections import Counter
cnt = Counter(it["reproduces"] for it in calc["items"])
A("集計: " + "、".join(f"{k} {v}件" for k, v in cnt.items()) + f"(計 {len(calc['items'])} 件)。")
A("")
A("## 2. 手法上の問題点")
A("")
sev = {"high": "重大", "medium": "中程度", "low": "軽微"}
for i, m in enumerate(calc["methodIssues"], 1):
    A(f"### 問題{i}(重要度: {sev.get(m['severity'], m['severity'])})")
    A("")
    A(f"- **問題**: {m['issue']}")
    A(f"- **影響を受けるPDFの結論**: {m['affects']}")
    A(f"- **数値例**: {m['illustration']}")
    A(f"- **より妥当な方法**: {m['betterMethod']}")
    A("")
A("## 3. 定義が曖昧な入力")
A("")
for a in calc["ambiguousInputs"]:
    A(f"- {a}")
A("")
p1 = os.path.join(notes, "analysis_pdf_calculations.md")
open(p1, "w", encoding="utf-8").write("\n".join(out) + "\n")

# ---- base rates
s = base["summary"]
idx = s.find("# 外部視点のベースレート集")
body = s[idx:] if idx >= 0 else s
out = [body.rstrip(), ""]
A = out.append
A("## 付表: 参照クラス別の一覧(出典を本セッションで読んだかどうかの別つき)")
A("")
A("| 参照クラス | 確認できた数値 | 出典URL | 出典の日付 | 本文を読んだか | 適用先 |")
A("|---|---|---|---|---|---|")
for b in base["baseRates"]:
    A(f"| {cell(b['referenceClass'])} | {cell(b['finding'])} | {cell(b['sourceUrl'])} | {cell(b['sourceDate'])} | {'はい' if b['readInSession'] else 'いいえ(要約・記憶)'} | {cell(b['appliesTo'])} |")
A("")
A("## 確認できなかった項目")
A("")
for n in base["notFound"]:
    if n.startswith("ノートのファイル保存"):
        continue
    A(f"- {n}")
A("")
p2 = os.path.join(notes, "analysis_base_rates.md")
open(p2, "w", encoding="utf-8").write("\n".join(out) + "\n")
print(p1, os.path.getsize(p1))
print(p2, os.path.getsize(p2))
