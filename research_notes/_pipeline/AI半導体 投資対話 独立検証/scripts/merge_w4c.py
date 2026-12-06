#!/usr/bin/env python3
"""Merge the final checkers' returns into one patch list and a review sheet.

Usage: python3 -I merge_w4c.py WORKFLOW_OUTPUT_JSON REPORT_MD OUT_PATCHES_JSON OUT_REVIEW_MD

Validates each patch (old occurs exactly once, outside generated blocks), marks overlaps
between patches, and writes a review sheet for the coordinator. Applies nothing.
"""
import json
import re
import sys

OUT, REPORT, PATCHES, REVIEW = sys.argv[1:5]
d = json.load(open(OUT, encoding="utf-8"))
r = d.get("result", d)
checks = r.get("checks", {})
text = open(REPORT, encoding="utf-8").read()
blocks = []
for m in re.finditer(r"<!-- generated:start (\S+) -->", text):
    e = text.find("<!-- generated:end %s -->" % m.group(1), m.end())
    blocks.append((m.start(), e))


def in_block(pos):
    return any(a <= pos <= b for a, b in blocks)


lines = []
merged = []
spans = []
for key in ("verifyA", "verifyB", "numbers", "reader"):
    c = checks.get(key)
    if not c:
        lines.append("## %s: (no result)\n" % key)
        continue
    lines.append("## %s — clean=%s\n" % (key, c.get("clean")))
    lines.append("**summary** " + c.get("summary", "") + "\n")
    lines.append("**coverage** " + c.get("coverage", "") + "\n")
    lines.append("### problems (%d)\n" % len(c["problems"]))
    for p in c["problems"]:
        lines.append("- [%s] %s @ %s\n  - %s\n  - evidence: %s" % (p["severity"], p["id"], p["location"], p["problem"], p["evidence"]))
    lines.append("\n### forCoordinator (%d)\n" % len(c["forCoordinator"]))
    for x in c["forCoordinator"]:
        lines.append("- " + x)
    lines.append("\n### patches (%d)\n" % len(c["patches"]))
    for i, p in enumerate(c["patches"], 1):
        n = text.count(p["old"])
        pos = text.find(p["old"]) if n else -1
        status = "ok"
        if n == 0:
            status = "OLD NOT FOUND"
        elif n > 1:
            status = "OLD OCCURS %d TIMES" % n
        elif in_block(pos):
            status = "INSIDE GENERATED BLOCK"
        if status == "ok":
            span = (pos, pos + len(p["old"]))
            for (a, b, who) in spans:
                if span[0] < b and a < span[1]:
                    status = "OVERLAPS " + who
                    break
        pid = "%s-%d" % (key, i)
        if status == "ok":
            spans.append((pos, pos + len(p["old"]), pid))
        merged.append({"pid": pid, "findingIds": p["findingIds"], "old": p["old"], "new": p["new"], "status": status})
        lines.append("#### %s [%s] (%s)\n- OLD: %s\n- NEW: %s\n" % (pid, p["findingIds"], status, p["old"], p["new"]))
json.dump(merged, open(PATCHES, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
open(REVIEW, "w", encoding="utf-8").write("\n".join(lines))
from collections import Counter

print(json.dumps({
    "failed": r.get("failed"),
    "checkers": {k: {"problems": len(v["problems"]), "patches": len(v["patches"]), "forCoordinator": len(v["forCoordinator"]), "clean": v.get("clean"),
                     "sev": dict(Counter(p["severity"] for p in v["problems"]))} for k, v in checks.items()},
    "patchStatus": dict(Counter(m["status"].split(" ")[0] for m in merged)),
    "reviewChars": sum(len(x) for x in lines),
}, ensure_ascii=False, indent=1))
