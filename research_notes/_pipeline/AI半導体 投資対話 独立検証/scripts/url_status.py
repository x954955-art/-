#!/usr/bin/env python3
"""Check that the URLs cited in the body of the report still answer.

Usage: python3 -I url_status.py REPORT_MD OUT_JSON

One GET per URL with a generic client name, no retries beyond one, no attempt to get
around refusals. sec.gov is skipped (it refuses command-line clients; those links are
checked by the reviewers through the fetch tool instead).
"""
import json
import re
import subprocess
import sys
from collections import defaultdict
from concurrent.futures import ThreadPoolExecutor
from urllib.parse import urlparse

REPORT, OUT = sys.argv[1], sys.argv[2]
text = open(REPORT, encoding="utf-8").read()
i = text.find("\n## 付録A")
body = text if i < 0 else text[:i]
urls = sorted(set(re.findall(r"\]\((https?://[^)\s]+)\)", body)))
by_domain = defaultdict(list)
for u in urls:
    by_domain[urlparse(u).netloc.lower()].append(u)


def fetch(u):
    try:
        r = subprocess.run(
            ["curl", "-sS", "-o", "/dev/null", "-w", "%{http_code}", "-L", "--max-time", "25", "-A", "research-client/1.0", u],
            capture_output=True, text=True, timeout=40,
        )
        return r.stdout.strip() or ("ERR " + r.stderr.strip()[:80])
    except Exception as e:  # noqa: BLE001
        return "ERR " + str(e)[:80]


def domain_job(item):
    dom, us = item
    out = {}
    if dom.endswith("sec.gov"):
        return {u: "skipped" for u in us}
    for u in us:
        out[u] = fetch(u)
    return out


res = {}
with ThreadPoolExecutor(max_workers=8) as ex:
    for part in ex.map(domain_job, by_domain.items()):
        res.update(part)

summary = defaultdict(int)
for u, c in res.items():
    summary[c if not c.startswith("ERR") else "ERR"] += 1
bad = {u: c for u, c in res.items() if c not in ("200", "skipped")}
json.dump({"total": len(urls), "summary": dict(summary), "notOk": bad}, open(OUT, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(json.dumps({"total": len(urls), "summary": dict(summary), "notOkCount": len(bad)}, ensure_ascii=False))
