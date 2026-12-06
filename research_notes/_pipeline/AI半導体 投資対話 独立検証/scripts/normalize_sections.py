#!/usr/bin/env python3
"""Unify notation across sections written by different writers (mechanical, no content change).

Usage: python3 -I normalize_sections.py WORKFLOW_OUTPUT_JSON OUT_JSON

- short dates written as MM-DD become MM/DD (kept as written next to a full YYYY-MM-DD date, in headings and in URLs)
- 12/4 style dates get a two-digit day
- chapter references: 第N章 / N 章 -> N章
- 粗利益率 -> 粗利率
"""
import json
import re
import sys

SRC, OUT = sys.argv[1], sys.argv[2]
data = json.load(open(SRC, encoding="utf-8"))
res = data.get("result", data)
sections = res["sections"]

URL = re.compile(r"(\]\(https?://[^)\s]+\)|https?://[^\s)]+)")
DASH = re.compile(r"(?<![\d\-/A-Za-z.])(0[1-9]|1[0-2])-(0[1-9]|[12]\d|3[01])(?![\d\-/A-Za-z%年月割倍.])")
ISO = re.compile(r"\d{4}-\d{2}-\d{2}")
SLASH1 = re.compile(r"(?<![\d/])(1[12])/([1-9])(?![\d/])")
counts = {"dash": 0, "dashKept": 0, "slashPad": 0, "chapter": 0, "term": 0}


def fix_text(seg):
    last_kept = [-100]

    def dash(m):
        before = seg[max(0, m.start() - 30):m.start()]
        if ISO.search(before) or m.start() - last_kept[0] <= 30:
            counts["dashKept"] += 1
            last_kept[0] = m.end()
            return m.group(0)
        counts["dash"] += 1
        return f"{m.group(1)}/{m.group(2)}"
    seg2 = DASH.sub(dash, seg)
    # "11-11/12" (two consecutive days) -> "11/11・11/12"
    seg2 = re.sub(r"(?<![\d\-/])(1[0-2])-(\d{2})/(\d{2})(?![\d/])", r"\1/\2・\1/\3", seg2)

    def pad(m):
        counts["slashPad"] += 1
        return f"{m.group(1)}/0{m.group(2)}"
    seg2 = SLASH1.sub(pad, seg2)
    seg2, n1 = re.subn(r"第\s?(\d+)\s?章", r"\1章", seg2)
    seg2, n2 = re.subn(r"(?<![\d.])(\d+) 章", r"\1章", seg2)
    counts["chapter"] += n1 + n2
    seg2, n3 = re.subn("粗利益率", "粗利率", seg2)
    counts["term"] += n3
    return seg2


out = {}
for key, text in sections.items():
    lines = []
    for line in text.split("\n"):
        if line.startswith("#"):
            lines.append(line)
            continue
        parts = URL.split(line)
        lines.append("".join(p if URL.fullmatch(p) else fix_text(p) for p in parts))
    out[key] = "\n".join(lines)

json.dump({"sections": out}, open(OUT, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(json.dumps(counts, ensure_ascii=False))
