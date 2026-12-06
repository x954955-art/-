#!/usr/bin/env python3
"""Save the documents returned by the analysis workflow and run the scenario model.

Usage: python3 -I postprocess_w3b.py WORKFLOW_OUTPUT_JSON NOTES_DIR SCENARIO_MODEL_PY

Writes NOTES_DIR/<file> for each returned document, NOTES_DIR/model/scenario_inputs.json
(the final assumptions after the review), NOTES_DIR/model/scenario_proposals.json (before
the review), copies the model script to NOTES_DIR/model/, and runs it to produce
NOTES_DIR/scenario_model.md.
"""
import json
import os
import shutil
import subprocess
import sys

SRC, NOTES, MODEL_PY = sys.argv[1], sys.argv[2], sys.argv[3]

with open(SRC, encoding="utf-8") as fh:
    data = json.load(fh)
res = data.get("result", data)
print("failed:", res.get("failed"))
print("skipped patches:", res.get("skipped"))

ALLOWED = {
    "analysis_semis_largecap.md", "analysis_platforms_labs_power.md", "analysis_smallcaps.md",
    "analysis_profit_structure.md", "analysis_value_accrual.md", "analysis_scenario_review.md",
}
for d in res.get("documents") or []:
    name = d.get("file", "")
    if name not in ALLOWED:
        print("SKIP unexpected file name:", name)
        continue
    md = (d.get("markdown") or "").strip()
    if not md:
        print("EMPTY document:", name)
        continue
    if not md.startswith("# "):
        md = f"# {d.get('title', name)}\n\n" + md
    with open(os.path.join(NOTES, name), "w", encoding="utf-8") as fh:
        fh.write(md + "\n")
    print(f"saved {name}: {len(md.encode('utf-8')):,} bytes")

model = res.get("model")
if not model:
    print("NO MODEL in result (workflow incomplete)")
    sys.exit(0)

mdir = os.path.join(NOTES, "model")
os.makedirs(mdir, exist_ok=True)
with open(os.path.join(mdir, "scenario_inputs.json"), "w", encoding="utf-8") as fh:
    json.dump(model, fh, ensure_ascii=False, indent=1)
if res.get("proposals"):
    with open(os.path.join(mdir, "scenario_proposals.json"), "w", encoding="utf-8") as fh:
        json.dump({"baseDate": model.get("baseDate"), "riskFreePct": model.get("riskFreePct"), "companies": res["proposals"]}, fh, ensure_ascii=False, indent=1)
shutil.copyfile(MODEL_PY, os.path.join(mdir, "scenario_model.py"))
with open(os.path.join(mdir, "README.md"), "w", encoding="utf-8") as fh:
    fh.write(
        "# シナリオ計算の再現手順\n\n"
        "- `scenario_inputs.json`: 審査後の最終仮定(起点値、成長率、倍率、希薄化、確率、筋書き、破綻条件、修正記録)\n"
        "- `scenario_proposals.json`: 審査前に分析担当が提案した仮定\n"
        "- `scenario_model.py`: 仮定から結果を計算するスクリプト(計算と整形のみ)\n\n"
        "再計算: `python3 -I scenario_model.py scenario_inputs.json ../price_data.md ../scenario_model.md`\n"
    )

out_md = os.path.join(NOTES, "scenario_model.md")
r = subprocess.run([sys.executable, "-I", MODEL_PY, os.path.join(mdir, "scenario_inputs.json"), os.path.join(NOTES, "price_data.md"), out_md], capture_output=True, text=True)
print(r.stdout)
if r.returncode != 0:
    print("MODEL ERROR:", r.stderr[-3000:])
    sys.exit(1)
print("tickers:", ", ".join(c["ticker"] for c in model["companies"]))
print("changeLog entries:", len(model.get("changeLog") or []))
