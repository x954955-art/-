#!/usr/bin/env python3
"""Report assembly tool (deterministic; no judgment, only formatting and checks).

Usage:
  build_report.py tally    NOTES_DIR
  build_report.py assemble SECTIONS_JSON NOTES_DIR OUT_MD
  build_report.py patch    REPORT_MD PATCHES_JSON LOG_JSON NOTES_DIR
  build_report.py check    REPORT_MD NOTES_DIR

SECTIONS_JSON is the output of the writing workflow: either {"result": {"sections": {...}}}
or {"sections": {...}} or the sections object itself.
PATCHES_JSON is a list of {"findingIds"?, "old", "new"} objects.
"""
import json
import os
import re
import sys
from collections import Counter, OrderedDict

TITLE = "AI半導体 投資対話 独立検証"

FACT_FILES = [
    ("facts_nvidia.md", "NVIDIA"),
    ("facts_anthropic_openai.md", "Anthropic・OpenAI"),
    ("facts_market_timeline.md", "市場全体の動きと時系列"),
    ("facts_tsmc_asml_broadcom_skhynix.md", "TSMC・ASML・Broadcom・SK hynix"),
    ("facts_vertiv_eaton_alphabet_amazon.md", "Vertiv・Eaton・Alphabet・Amazon"),
    ("facts_cerebras_aaoi_poet.md", "Cerebras・Applied Optoelectronics・POET Technologies"),
    ("facts_camt_acmr_aehr_soph.md", "Camtek・ACM Research・Aehr Test Systems・SOPHiA GENETICS"),
    ("facts_ai_chip_design.md", "AIによる半導体設計とカスタムAIチップ"),
]
LABELS = ["概ね正確", "一部誤り", "確認不能", "分析材料", "正確", "誤り"]  # longest-first matching
LABEL_ORDER = ["正確", "概ね正確", "一部誤り", "誤り", "確認不能", "分析材料"]

SECTION_ORDER = [
    ("conclusion", "## 1."),
    ("method", "## 2."),
    ("facts", "## 3."),
    ("methods", "### 3.4"),
    ("timeline", "## 4."),
    ("structure", "## 5."),
    ("moats", "## 7."),
    ("smallcaps", "## 8."),
    ("scenarios", "## 9."),
    ("sixAnswers", "## 10."),
    ("watchlist", "## 11."),
]
PLACEHOLDERS = OrderedDict([
    ("{{TABLE_START}}", ("table-start", "## 2.")),
    ("{{TABLE_ASSUMPTIONS}}", ("table-assumptions", "## 3.")),
    ("{{TABLE_RESULTS}}", ("table-results", "## 4.")),
    ("{{TABLE_COMPARISON}}", ("table-comparison", "## 5.")),
    ("{{TABLE_REQUIRED}}", ("table-required", "## 6.")),
    ("{{TABLE_SENSITIVITY}}", ("table-sensitivity", "## 9.")),
])
INTERNAL_NAMES = re.compile(
    r"(facts_[a-z_]+\.md|verification_[a-z_]+\.md|analysis_[a-z_]+\.md|scenario_model\.md|price_data\.md|consistency_audit\.md|research_notes)"
)
URL_RE = re.compile(r"https?://(?:[^\s<>|\]\[()()「」、。]|\([^\s()]*\))+")
LINK_RE = re.compile(r"\[([^\]\n]+)\]\((https?://[^)\s]+)\)")
GEN_START = "<!-- generated:start {name} -->"
GEN_END = "<!-- generated:end {name} -->"
GEN_BLOCK_RE = re.compile(r"<!-- generated:start ([a-z0-9-]+) -->.*?<!-- generated:end \1 -->", re.S)


def read(path):
    with open(path, encoding="utf-8") as fh:
        return fh.read()


def clean_url(u):
    return u.rstrip(".,;:’”\"'*")


def norm_url(u):
    return clean_url(u).rstrip("/").lower()


def split_row(line):
    cells = re.split(r"(?<!\\)\|", line.strip())
    if cells and cells[0].strip() == "":
        cells = cells[1:]
    if cells and cells[-1].strip() == "":
        cells = cells[:-1]
    return [c.strip() for c in cells]


def md_sections(text, level="## "):
    """Split markdown into [(heading_line, body)] by headings of the given level."""
    out, cur_head, cur = [], None, []
    for line in text.splitlines():
        if line.startswith(level):
            if cur_head is not None:
                out.append((cur_head, "\n".join(cur).strip("\n")))
            cur_head, cur = line, []
        elif cur_head is not None:
            cur.append(line)
    if cur_head is not None:
        out.append((cur_head, "\n".join(cur).strip("\n")))
    return out


# ---------- fact sheets ----------
def norm_verdict(cell):
    c = re.sub(r"[*`_\s]", "", cell)
    for lab in LABELS:
        if c.startswith(lab):
            return lab
    return None


def parse_fact_sheet(path):
    """Return {'rows': [dict], 'keytable': str|None, 'problems': [str]}."""
    text = read(path)
    problems, rows, keytable = [], [], None
    first_h2 = re.search(r"^## ", text, flags=re.M)
    preamble = text[:first_h2.start()] if first_h2 else ""
    if re.search(r"^- \[[A-Za-z0-9\-]+\] https?://", preamble, flags=re.M):
        keytable = preamble[preamble.find("\n- ["):].strip("\n") if "\n- [" in preamble else None
    for head, body in md_sections(text):
        if re.match(r"## *1[\.．]", head) and "判定" in head:
            # only the first table of the section is the verdict table
            lines, started = [], False
            for l in body.splitlines():
                if l.lstrip().startswith("|"):
                    lines.append(l)
                    started = True
                elif started:
                    break
            header = None
            for l in lines:
                cells = split_row(l)
                if header is None:
                    header = cells
                    continue
                if all(re.fullmatch(r":?-{3,}:?", c) for c in cells):
                    continue
                if len(cells) != len(header):
                    problems.append(f"{os.path.basename(path)}: 行のセル数が {len(cells)}(見出しは {len(header)}): {cells[0] if cells else ''}")
                    if len(cells) < 6:
                        continue
                row = {
                    "id": re.sub(r"[*`]", "", cells[0]).strip(),
                    "claim": cells[1] if len(cells) > 1 else "",
                    "verdictRaw": cells[2] if len(cells) > 2 else "",
                    "fact": cells[3] if len(cells) > 3 else "",
                    "later": cells[4] if len(cells) > 4 else "",
                    "sources": cells[5] if len(cells) > 5 else "",
                    "kind": cells[6] if len(cells) > 6 else "",
                    "confidence": cells[7] if len(cells) > 7 else "",
                }
                row["verdict"] = norm_verdict(row["verdictRaw"])
                if row["verdict"] is None:
                    problems.append(f"{os.path.basename(path)}: {row['id']} の判定ラベルが語彙外: {row['verdictRaw'][:40]}")
                rows.append(row)
        elif head.startswith("## 出典"):
            keytable = body
    if not rows:
        problems.append(f"{os.path.basename(path)}: 最終判定表が読めない")
    return {"rows": rows, "keytable": keytable, "problems": problems}


def load_facts(notes_dir):
    sheets, problems = [], []
    for fname, title in FACT_FILES:
        p = os.path.join(notes_dir, fname)
        if not os.path.exists(p):
            problems.append(f"{fname}: ファイルがない")
            continue
        s = parse_fact_sheet(p)
        s["file"], s["title"] = fname, title
        sheets.append(s)
        problems.extend(s["problems"])
    ids = Counter(r["id"] for s in sheets for r in s["rows"])
    for k, n in ids.items():
        if n > 1:
            problems.append(f"主張ID {k} が {n} 回出現(重複)")
    return sheets, problems


def tally(notes_dir):
    sheets, problems = load_facts(notes_dir)
    total = Counter()
    per = []
    ids_by = {lab: [] for lab in LABEL_ORDER}
    for s in sheets:
        c = Counter()
        for r in s["rows"]:
            lab = r["verdict"] or "語彙外"
            c[lab] += 1
            total[lab] += 1
            ids_by.setdefault(lab, []).append(r["id"])
        per.append((s["title"], c, len(s["rows"])))
    n_all = sum(total.values())
    n_fact = n_all - total.get("分析材料", 0)
    parts = [f"{lab} {total.get(lab, 0)}件" for lab in LABEL_ORDER if lab != "分析材料"]
    if total.get("語彙外"):
        parts.append(f"語彙外 {total['語彙外']}件")
    text = (
        f"判定表の全{n_all}項目のうち、事実に関する主張は{n_fact}件で、内訳は " + "、".join(parts)
        + f"。このほかに判定の対象としない分析材料が{total.get('分析材料', 0)}件。"
    )
    if n_fact:
        ok = total.get("正確", 0) + total.get("概ね正確", 0)
        text += f" 「正確」と「概ね正確」の合計は{ok}件(事実主張の{ok / n_fact * 100:.0f}%)、「一部誤り」と「誤り」の合計は{total.get('一部誤り', 0) + total.get('誤り', 0)}件({(total.get('一部誤り', 0) + total.get('誤り', 0)) / n_fact * 100:.0f}%)、「確認不能」は{total.get('確認不能', 0)}件({total.get('確認不能', 0) / n_fact * 100:.0f}%)。"
    area = "; ".join(
        f"{t}: " + "・".join(f"{lab}{c[lab]}" for lab in LABEL_ORDER + ["語彙外"] if c.get(lab)) for t, c, _ in per
    )
    text += " 分野別(分析材料を含む): " + area + "。"
    idtext = " / ".join(f"{lab}: {', '.join(ids_by[lab])}" for lab in LABEL_ORDER if ids_by.get(lab) and lab != "分析材料")
    text += " 判定別の主張ID — " + idtext + "。"
    return {"text": text, "total": dict(total), "nAll": n_all, "nFact": n_fact, "problems": problems,
            "perArea": [{"area": t, "counts": dict(c), "rows": n} for t, c, n in per]}


# Publisher names for link text when a fact sheet gives a raw URL without a document name.
DOMAIN_NAMES = {
    "sec.gov": "SEC提出書類",
    "stockanalysis.com": "stockanalysis.com",
    "finance.yahoo.com": "Yahoo Finance",
    "arxiv.org": "arXiv",
    "trendforce.com": "TrendForce",
    "anthropic.com": "Anthropic",
    "openai.com": "OpenAI",
    "spectrum.ieee.org": "IEEE Spectrum",
    "thestandard.com.hk": "The Standard(香港)",
    "deepmind.google": "Google DeepMind",
    "unite.ai": "Unite.AI",
    "thenextweb.com": "The Next Web",
    "tomshardware.com": "Tom's Hardware",
    "techcrunch.com": "TechCrunch",
    "search.sbisec.co.jp": "SBI証券",
    "rakuten-sec.co.jp": "楽天証券",
    "sec-api.io": "sec-api.io",
    "thestar.com.my": "The Star",
    "dealroom.co": "Dealroom",
    "news.bgov.com": "Bloomberg Government",
    "aws.amazon.com": "AWS",
    "nvidianews.nvidia.com": "NVIDIA Newsroom",
    "cnbc.com": "CNBC",
    "fortune.com": "Fortune",
    "federalreserve.gov": "FRB",
    "news.skhynix.com": "SK hynix Newsroom",
    "counterpointresearch.com": "Counterpoint Research",
    "rocm.docs.amd.com": "AMD ROCm 公式文書",
    "investors.broadcom.com": "Broadcom IR",
    "investor.tsmc.com": "TSMC IR",
    "pr.tsmc.com": "TSMC",
    "ir.aboutamazon.com": "Amazon IR",
    "aboutamazon.com": "About Amazon",
    "fool.com": "Motley Fool",
    "webull.com": "Webull",
    "reuters.com": "Reuters",
    "bloomberg.com": "Bloomberg",
    "wsj.com": "WSJ",
    "ft.com": "Financial Times",
    "coindesk.com": "CoinDesk",
    "taipeitimes.com": "Taipei Times",
    "koreaherald.com": "Korea Herald",
    "investing.com": "Investing.com",
    "gurufocus.com": "GuruFocus",
    "tipranks.com": "TipRanks",
    "cerebras.ai": "Cerebras",
    "nasdaq.com": "Nasdaq",
    "money.usnews.com": "US News(Reuters の転電)",
    "theprint.in": "The Print(Reuters の転載)",
    "aol.com": "AOL(転載)",
    "fourweekmba.com": "FourWeekMBA",
    "finance.biggo.com": "BigGo Finance",
    "247wallst.com": "24/7 Wall St.",
    "microsoft.com": "Microsoft",
    "investor.atmeta.com": "Meta IR",
    "blog.google": "Google",
    "cloud.google.com": "Google Cloud",
    "abc.xyz": "Alphabet IR",
    "vertiv.com": "Vertiv",
    "eaton.com": "Eaton",
    "asml.com": "ASML",
    "amd.com": "AMD",
    "nvidia.com": "NVIDIA",
    "synopsys.com": "Synopsys",
    "cadence.com": "Cadence",
    "marvell.com": "Marvell",
    "businessinsider.com": "Business Insider",
    "theinformation.com": "The Information",
    "github.com": "GitHub",
    "bnnbloomberg.ca": "BNN Bloomberg",
    "chipdispatch.com": "Chip Dispatch",
    "stocktwits.com": "Stocktwits",
    "aiweekly.co": "AI Weekly",
    "knowflowhub.com": "KnowFlowHub",
    "cbsnews.com": "CBS News",
    "federalregister.gov": "米国官報(Federal Register)",
    "news.lavx.hu": "LavX News",
    "xenospectrum.com": "XenoSpectrum",
    "nltimes.nl": "NL Times",
    "tradingkey.com": "TradingKey",
    "unusualwhales.com": "Unusual Whales",
    "autobound.ai": "Autobound",
    "stocktitan.net": "StockTitan",
    "tikr.com": "TIKR",
    "trefis.com": "Trefis",
    "semafor.com": "Semafor",
    "admiralmarkets.com": "Admiral Markets",
    "koreatimes.co.kr": "Korea Times",
    "eetimes.itmedia.co.jp": "EE Times Japan",
    "gtlaw.com": "Greenberg Traurig",
    "cov.com": "Covington",
    "valuethemarkets.com": "Value The Markets",
    "goldesel.de": "goldesel.de",
    "press.aboutamazon.com": "Amazon プレスリリース",
    "investors.vertiv.com": "Vertiv IR",
    "investor.nvidia.com": "NVIDIA IR",
    "developer.nvidia.com": "NVIDIA Developer Blog",
    "pytorch.org": "PyTorch",
    "rocm.blogs.amd.com": "AMD ROCm ブログ",
    "en.wikipedia.org": "Wikipedia",
    "api.nasdaq.com": "Nasdaq",
}

URL_LABELS = {}         # norm_url -> document name, for the fact sheet being rendered
GLOBAL_URL_LABELS = {}  # the same, over all fact sheets (first definition wins)


def publisher(url):
    dom = re.sub(r"^https?://(www\.)?", "", url).split("/")[0].lower()
    best = ""
    for d in DOMAIN_NAMES:
        if (dom == d or dom.endswith("." + d)) and len(d) > len(best):
            best = d
    return DOMAIN_NAMES[best] if best else dom


SITE_TICKERS = {
    "nvda": "NVIDIA", "tsm": "TSMC", "asml": "ASML", "avgo": "Broadcom", "000660": "SK hynix",
    "googl": "Alphabet", "amzn": "Amazon", "vrt": "Vertiv", "etn": "Eaton", "camt": "Camtek",
    "acmr": "ACM Research", "aehr": "Aehr", "aaoi": "Applied Optoelectronics", "poet": "POET",
    "cbrs": "Cerebras", "soph": "SOPHiA", "ant": "Anthropic", "mu": "Micron",
}
SITE_PAGES = {"forecast": "予想", "statistics": "統計", "financials": "財務", "history": "株価履歴",
              "transcripts": "説明会書き起こし", "": "概要"}


def site_page_label(url):
    """A readable name for a page of a data site whose URL carries the ticker and the page name."""
    m = re.search(r"stockanalysis\.com/(?:stocks|quote/[a-z]+)/([A-Za-z0-9.\-]+)/?([a-z\-]*)", url)
    if not m:
        return ""
    name = SITE_TICKERS.get(m.group(1).lower(), m.group(1).upper())
    page = SITE_PAGES.get(m.group(2), m.group(2))
    return f"stockanalysis.com {name} {page}ページ"


def url_label(url):
    k = norm_url(url)
    return URL_LABELS.get(k) or GLOBAL_URL_LABELS.get(k) or site_page_label(url) or publisher(url)


ONE_LINK = r"\[[^\]\n]+\]\(https?://[^)\s]+\)"


def merge_dates(text):
    """'[label](url) (2026-11-12)' -> '[label、2026-11-12](url)'; drop the parenthesis if the label already has the date."""
    def rep(m):
        label, url, inner = m.group(1), m.group(2), m.group(3).strip()
        dm = DATE_RE.search(inner)
        if dm and dm.group(0) in label:
            rest = (inner[:dm.start()] + inner[dm.end():]).strip(" 、,・")
            if not rest or rest in ("取得", "閲覧", "付", "提出", "更新"):
                return f"[{label}]({url})"
            return m.group(0)
        return f"[{label}、{inner}]({url})"
    return re.sub(r"\[([^\]\n]+)\]\((https?://[^)\s]+)\)\s*[((]([^()()\[\]]{0,24}\d{4}-\d{2}(?:-\d{2})?[^()()\[\]]{0,12})[))]", rep, text)


def linkify(cell):
    """Turn bare URLs into [document or publisher name](url) links; leave the rest untouched."""
    def rep(m):
        raw = m.group(0)
        u = clean_url(raw)
        tail = raw[len(u):] if raw.startswith(u) else ""
        return f"[{url_label(u)}]({u}){tail}"
    # do not touch URLs that are already inside a markdown link
    parts = re.split(r"(\[[^\]\n]+\]\(https?://[^)\s]+\))", cell)
    return merge_dates("".join(p if i % 2 else URL_RE.sub(rep, p) for i, p in enumerate(parts)))


def parse_keytable(body):
    """Source-key list of a fact sheet (a table or '- [KEY] url' bullets) -> {key: [urls]}."""
    keys = {}
    for line in (body or "").splitlines():
        t = line.strip()
        if t.startswith("|"):
            cells = split_row(t)
            if len(cells) < 2 or re.fullmatch(r":?-{3,}:?", cells[0]) or cells[0] in ("略号", "キー", "記号", "出典キー"):
                continue
            keycell, rest = cells[0], " ".join(cells[1:])
        else:
            m = re.match(r"^[-*]\s*\[([^\]]+)\]\s*(.*)$", t)
            if not m:
                continue
            keycell, rest = m.group(1), m.group(2)
        urls = [clean_url(m.group(0)) for m in URL_RE.finditer(rest)]
        names = [k.strip().strip("[]★*` ") for k in re.split(r"\s*/\s*|\s*、\s*|\s*,\s*", keycell) if k.strip()]
        names = [k for k in names if re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9\-]{0,14}", k)]
        if not urls or not names:
            continue
        if len(names) == len(urls) and len(names) > 1:
            for k, u in zip(names, urls):
                keys[k] = [u]
        else:
            for k in names:
                keys[k] = urls
    return keys


KEY_LABELS = {}
KIND_WORDS = ("一次", "二次", "三次")
DATE_RE = re.compile(r"\d{4}-\d{2}(?:-\d{2})?")


NAME_HEADERS = ("資料", "資料名", "名称", "資料(名称)", "資料(日付)", "資料(日付)")
KEY_HEADERS = ("略号", "キー", "記号", "出典キー")


def parse_keylabels(body):
    """Readable link text for each source key (document name and date instead of the key itself).

    Returns (labels by key, labels by normalized URL)."""
    labels, by_url = {}, {}
    name_col = None
    for line in (body or "").splitlines():
        t = line.strip()
        named = ""
        if t.startswith("|"):
            cells = split_row(t)
            if len(cells) >= 2 and cells[0] in KEY_HEADERS:
                name_col = next((i for i, c in enumerate(cells) if c.strip() in NAME_HEADERS), None)
                continue
            if len(cells) < 2 or re.fullmatch(r":?-{3,}:?", cells[0]):
                continue
            keycell, others = cells[0], cells[1:]
            if name_col is not None and name_col < len(cells):
                named = URL_RE.sub("", cells[name_col]).replace("★", "").strip(" ;;・")
        else:
            m = re.match(r"^[-*]\s*\[([^\]]+)\]\s*(.*)$", t)
            if not m:
                continue
            keycell, others = m.group(1), [m.group(2)]
        names = [k.strip().strip("[]★*` ") for k in re.split(r"\s*/\s*|\s*、\s*|\s*,\s*", keycell) if k.strip()]
        names = [k for k in names if re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9\-]{0,14}", k)]
        urls = [clean_url(m.group(0)) for c in others for m in URL_RE.finditer(c)]
        if not urls:
            continue
        texts = []
        for c in others:
            txt = URL_RE.sub("", c).replace("★", "").strip(" ;;")
            txt = re.sub(r"^[((]\s*|\s*[))]$", "", txt).strip() if not t.startswith("|") else txt
            if txt:
                texts.append(txt)
        desc, date = named, ""
        for txt in texts:
            parts = [x.strip() for x in re.split(r"[、,]", txt) if x.strip()] if not t.startswith("|") else [txt]
            for part in parts:
                bare = re.sub(r"(付|提出|取得|閲覧|期)$", "", DATE_RE.sub("", part)).strip(" ・()()")
                is_kind = any(part.startswith(k) for k in KIND_WORDS) or bare in KIND_WORDS or bare.startswith("一次") or bare.startswith("二次")
                dm = DATE_RE.search(part)
                if dm and not date:
                    date = dm.group(0)
                dateish = re.fullmatch(r"[\d\-/・\s付提出取得閲覧期年月日更新時点]*", bare) is not None
                if not desc and bare and not is_kind and not dateish and len(bare) >= 2 and not bare.startswith("出所"):
                    desc = part

        def make(u):
            d = desc or publisher(u)
            d = re.split(r"[。]", d)[0].strip()
            if len(d) > 70:
                d = d[:68] + "…"
            if date and date not in d:
                d = f"{d}({date})"
            return d.replace("[", "(").replace("]", ")").replace("|", "/")

        for i, k in enumerate(names):
            u = urls[i] if len(names) == len(urls) and len(names) > 1 else urls[0]
            labels[k] = make(u)
        for u in urls:
            page = site_page_label(u) if len(urls) > 1 else ""
            if page and date:
                page = f"{page}({date})"
            by_url.setdefault(norm_url(u), page or make(u))
    return labels, by_url


def key_link(key, urls):
    label = KEY_LABELS.get(key) or key
    if len(urls) == 1:
        return f"[{label}]({urls[0]})"
    return label + "(" + "・".join(f"[{n}]({u})" for n, u in enumerate(urls, 1)) + ")"


def resolve_keys(cell, keys, bare=False):
    """Replace source keys by links. Bracketed keys ([KEY], 〔KEY〕) always; bare tokens only if bare=True."""
    if not cell:
        return cell
    cell = re.sub(r"[\[〔][A-Za-z0-9][A-Za-z0-9\-]{0,14}★?[\]〕]\s*(?=https?://)", "", cell)
    if not keys:
        return cell
    parts = re.split(r"(\[[^\]\n]+\]\(https?://[^)\s]+\)|https?://(?:[^\s<>|\]\[()()「」、。]|\([^\s()]*\))+)", cell)
    out = []
    for i, p in enumerate(parts):
        if i % 2:
            out.append(p)
            continue
        def br(m):
            inner = [k.strip().strip("★") for k in re.split(r"[、,・/ ]+", m.group(1)) if k.strip()]
            if inner and all(k in keys for k in inner):
                return "(" + "、".join(key_link(k, keys[k]) for k in inner) + ")"
            return m.group(0)
        p = re.sub(r"\[([A-Za-z0-9][A-Za-z0-9\-★、,・/ ]{0,40})\](?!\(https?://)", br, p)
        p = re.sub(r"〔([A-Za-z0-9][A-Za-z0-9\-★、,・/ ]{0,40})〕", br, p)
        def paren(m):
            toks = [k.strip().strip("★") for k in re.split(r"[、,・/ ]+", m.group(2)) if k.strip()]
            if toks and any(k in keys for k in toks) and all(k in keys or k in KIND_WORDS for k in toks):
                return m.group(1) + "、".join(key_link(k, keys[k]) if k in keys else k for k in toks) + m.group(3)
            return m.group(0)
        segs = re.split(r"(\[[^\]\n]+\]\(https?://[^)\s]+\))", p)
        for j2 in range(0, len(segs), 2):
            q = re.sub(r"([((])([A-Za-z0-9][A-Za-z0-9\-★、,・/ 一二三次]{0,60})([))])", paren, segs[j2])
            if bare:
                sub = re.split(r"(\[[^\]\n]+\]\(https?://[^)\s]+\))", q)
                for j3 in range(0, len(sub), 2):
                    # one pass over all keys so that text inserted for one key is not scanned again
                    alt = "|".join(re.escape(k) for k in sorted(keys, key=len, reverse=True))
                    if alt:
                        sub[j3] = re.sub(r"(?<![A-Za-z0-9\-/\[\(\]])(" + alt + r")★?(?![A-Za-z0-9\-\]]|\]\()", lambda m: key_link(m.group(1), keys[m.group(1)]), sub[j3])
                q = "".join(sub)
            segs[j2] = q
        p = "".join(segs)
        out.append(p)
    return "".join(out)


POINTER_SUBS = [
    (re.compile(r"`?price_data\.md`?"), "株価データ(Yahoo Finance の終値、2026-12-06 取得)"),
    (re.compile(r"[((]\s*第\s*[0-9０-９]\s*節[^))]{0,12}[))]"), ""),
    (re.compile(r"^第\s*[0-9０-９]\s*節(の表)?[。.]\s*"), ""),
    (re.compile(r"[((]\s*上記\s*[))]"), ""),
    (re.compile(r"\[PX\]"), "(株価データ)"),
    (re.compile(r"[((]PX[))]"), "(株価データ)"),
    (re.compile(r"(?<![A-Za-z0-9\-])PX(?![A-Za-z0-9\-])"), "株価データ(Yahoo Finance の終値、2026-12-06 取得)"),
    (re.compile(r"(?<![A-Za-z0-9\-])px を使う計算"), "株価データを使う計算"),
    (re.compile(r"〔px〕"), "(株価データ)"),
    (re.compile(r"〔px、"), "〔株価データ、"),
    (re.compile(r"、px〕"), "、株価データ〕"),
    (re.compile(r"(?<![A-Za-z0-9\-/._=〔])px(?![A-Za-z0-9\-/._=〕])"), "株価データ(Yahoo Finance の終値、2026-12-06 取得)"),
    (re.compile(r"[((]〔検〕中心[))]"), "(検索結果の要約が中心)"),
    (re.compile(r"[((]どちらも〔検〕[))]"), "(どちらも検索結果の要約のみで本文未確認)"),
    (re.compile(r"`?facts_nvidia\.md`?"), "NVIDIA の項"),
    (re.compile(r"`?facts_anthropic_openai\.md`?"), "Anthropic・OpenAI の項"),
    (re.compile(r"`?facts_market_timeline\.md`?"), "市場全体の項"),
    (re.compile(r"`?facts_tsmc_asml_broadcom_skhynix\.md`?"), "TSMC・ASML・Broadcom・SK hynix の項"),
    (re.compile(r"`?facts_vertiv_eaton_alphabet_amazon\.md`?"), "Vertiv・Eaton・Alphabet・Amazon の項"),
    (re.compile(r"`?facts_cerebras_aaoi_poet\.md`?"), "Cerebras・AAOI・POET の項"),
    (re.compile(r"`?facts_camt_acmr_aehr_soph\.md`?"), "Camtek・ACMR・Aehr・SOPHiA の項"),
    (re.compile(r"`?facts_ai_chip_design\.md`?"), "AI による半導体設計の項"),
    (re.compile(r"〔検〕"), "(検索結果の要約のみで本文未確認)"),
    (re.compile(r"【検索のみ】"), "(検索結果の要約のみで本文未確認)"),
    (re.compile(r"★"), ""),
    (re.compile(r"\[([A-Z]{1,3}[0-9]{1,2})\s*[(\uff08]検索結果の要約のみで本文未確認[)\uff09]\]"), "[\\1]\uff08検索結果の要約のみで本文未確認\uff09"),
]


def tidy(cell):
    for pat, sub in POINTER_SUBS:
        cell = pat.sub(sub, cell)
    return cell.strip()


def appendix_a(notes_dir):
    sheets, problems = load_facts(notes_dir)
    out = []
    out.append("対話に含まれる主張を1件ずつ、判定・正しい事実・その後の変化・出典の順に示す。判定は対話の基準日(2026-11-13 ごろ)時点の事実に照らしたもので、「分析材料」は正誤の判定対象ではなく、分析の裏付けとして集めた事実を指す。出典の後ろの括弧は資料の日付。「一次」は当事者の開示(SEC提出書類、会社発表、官公庁の公表物)、「二次」は報道やデータサービスを指す。英字と数字の短い記号(例: N1、AN2、X4)は主張の整理番号で、3章の一覧と対応する。")
    out.append("")
    GLOBAL_URL_LABELS.clear()
    for s in sheets:
        for k, v in parse_keylabels(s["keytable"])[1].items():
            GLOBAL_URL_LABELS.setdefault(k, v)
    for s in sheets:
        keys = parse_keytable(s["keytable"])
        klabels, ulabels = parse_keylabels(s["keytable"])
        KEY_LABELS.clear()
        KEY_LABELS.update(klabels)
        URL_LABELS.clear()
        URL_LABELS.update(ulabels)
        start_len = len(out)
        out.append(f"### {s['title']}")
        out.append("")
        need_table = False
        for r in s["rows"]:
            verdict = re.sub(r"\*\*", "", r["verdictRaw"]).strip()
            material = r["verdict"] == "分析材料"
            claim = re.sub(r"^[((]\s*(分析材料|その後)\s*[))]\s*", "", tidy(r["claim"]))
            out.append(f"**{r['id']} — {verdict}**")
            out.append("")
            out.append(f"- {'項目' if material else '対話の主張'}: {resolve_keys(claim, keys)}")
            out.append(f"- {'確認した事実' if material else '正しい事実'}: {linkify(resolve_keys(tidy(r['fact']), keys))}")
            later = tidy(r["later"])
            if later and later not in ("—", "-", "なし", "同左", "変化なし"):
                out.append(f"- その後の変化(〜2026-12-06): {linkify(resolve_keys(later, keys))}")
            src = tidy(r["sources"])
            if src and src not in ("—", "-"):
                resolved = linkify(resolve_keys(src, keys, bare=True))
                one = r"\[[^\]\n]+\]\(https?://[^)\s]+\)"
                resolved = re.sub(r"[((](" + one + r"(?:、" + one + r")*)[))]", r"\1", resolved)
                several = r"[^()\[\]\n]{2,80}(?:\([^()\n]{0,24}\))?\(\[1\]\(https?://[^)\s]+\)(?:・\[\d+\]\(https?://[^)\s]+\))+\)"
                resolved = re.sub(r"\((" + several + r")\)", r"\1", resolved)
                resolved = re.sub(r"(\[[^\]\n]*(\d{4}-\d{2}-\d{2})[^\]\n]*\]\(https?://[^)\s]+\))\s*[((]\2[))]", r"\1", resolved)
                out.append(f"- 出典: {resolved}")
                if "](" not in resolved:
                    need_table = True
            kind = linkify(resolve_keys(tidy(r["kind"]), keys)) if r["kind"] else ""
            conf = linkify(resolve_keys(tidy(r["confidence"]), keys)) if r["confidence"] else ""
            meta = " / ".join(x for x in (f"資料の種別: {kind}" if kind else "", f"確度: {conf}" if conf else "") if x)
            if meta:
                out.append(f"- {meta}")
            out.append("")
        block = re.sub(r"\[[^\]\n]+\]\(https?://[^)\s]+\)", "", "\n".join(out[start_len:]))
        left = sorted({k for k in keys if re.search(r"(?<![A-Za-z0-9\-$/])" + re.escape(k) + r"(?![A-Za-z0-9\-])", block) and not any(r["id"] == k for sh in sheets for r in sh["rows"])})
        if left:
            problems.append(f"付録A {s['title']}: リンクにならなかった略号が残る: {', '.join(left[:12])}")
    text = "\n".join(out).rstrip() + "\n"
    text = re.sub(r"(\[[^\]\n]*検索結果[^\]\n]*\]\(https?://[^)\s]+\)\)?)\s*（検索結果の要約のみで本文未確認）", r"\1", text)
    text = text.replace("（検索結果の要約のみで本文未確認）", "(検索結果の要約のみで本文未確認)")
    return text, problems


def verdict_table(notes_dir):
    """Section 3.3: all claims with their verdicts, grouped by area (mechanical)."""
    sheets, _problems = load_facts(notes_dir)
    out = []
    for s in sheets:
        out.append(f"**{s['title']}**")
        out.append("")
        out.append("| ID | 対話の主張(分析材料の行は項目名) | 判定 |")
        out.append("|---|---|---|")
        for r in s["rows"]:
            claim = re.sub(r"^[((]\s*(分析材料|その後|背景)\s*[))]\s*", "", tidy(r["claim"]))
            claim = resolve_keys(claim, {})
            verdict = re.sub(r"\*\*", "", tidy(r["verdictRaw"]))
            out.append(f"| {r['id']} | {claim} | {verdict} |")
        out.append("")
    return wrap("table-verdicts", "\n".join(out).rstrip())


# ---------- scenario model ----------
def scenario_blocks(notes_dir):
    p = os.path.join(notes_dir, "scenario_model.md")
    text = read(p)
    secs = md_sections(text)
    blocks = {}
    for ph, (name, prefix) in PLACEHOLDERS.items():
        body = next((b for h, b in secs if h.startswith(prefix)), None)
        if body is None:
            blocks[ph] = None
            continue
        body = re.sub(r"^### ", "#### ", body, flags=re.M)
        blocks[ph] = wrap(name, body)
    narr = next((b for h, b in secs if h.startswith("## 7.")), "")
    chg = next((b for h, b in secs if h.startswith("## 8.")), "")
    probs = next((b for h, b in secs if h.startswith("## 0.")), "")
    return blocks, narr, chg, probs


def appendix_b(narr, chg):
    out = ["9章のシナリオについて、銘柄ごとの筋書き(確率は主観確率)、現在の株価に織り込まれている内容、投資の前提が崩れる条件を示す。数値の仮定と計算結果は9章の表を参照。「投資の前提が崩れる条件」の中には、基本シナリオが数年かけて起きると見込む変化(例: NVIDIAやBroadcomの粗利率の低下、メモリ価格の下落)と重なるものがある。そうした条件は、起きること自体ではなく、想定より早く、または深く起きた場合に、弱気シナリオへの移行を示す目印として読む。", ""]
    out.append(linkify(narr.strip("\n")))
    out.append("")
    if chg.strip():
        out.append("### 検討過程での仮定の修正記録")
        out.append("")
        out.append("当初の仮定を、過去の基準率と銘柄間の整合性に照らして審査した際の修正の記録。")
        out.append("")
        out.append(chg.strip("\n"))
        out.append("")
    return "\n".join(out).rstrip() + "\n"


# ---------- sources ----------
def body_part(report):
    i = report.find("\n## 付録A")
    return report if i < 0 else report[:i]


def load_global_url_labels(notes_dir):
    if GLOBAL_URL_LABELS or not notes_dir:
        return
    sheets, _problems = load_facts(notes_dir)
    for s in sheets:
        for k, v in parse_keylabels(s["keytable"])[1].items():
            GLOBAL_URL_LABELS.setdefault(k, v)


def _weak_label(label):
    """A link text that only makes sense inside its sentence: '同 …', no year, or a bare name."""
    return label.startswith("同") or not re.search(r"(19|20)\d\d", label)


def source_label(labels, url):
    """Best text for the source list: a self-contained label from the body, else the notes' document name."""
    good = [x for x in labels if not _weak_label(x)]
    if good:
        return good[0]
    noted = GLOBAL_URL_LABELS.get(norm_url(url)) or ""
    noted_ok = bool(noted) and not _weak_label(noted)
    first = re.sub(r"^同[\s,、]*", "", labels[0]).strip()
    if labels[0].startswith("同") and noted_ok:
        return noted
    pub = publisher(url)
    dm = DATE_RE.search(noted)
    short_name = len(first) <= 12 and not DATE_RE.search(first)
    if noted_ok and not short_name and first in noted:
        return noted
    if not first:
        return noted if noted_ok else pub
    base = first if pub in first else f"{pub} {first}"
    if dm and dm.group(0) not in base:
        base += f"({dm.group(0)})"
    return base


def sources_list(body, notes_dir=None):
    load_global_url_labels(notes_dir)
    seen, groups, labels = {}, OrderedDict(), {}
    for m in LINK_RE.finditer(body):
        text, url = m.group(1).strip(), m.group(2)
        key = norm_url(url)
        labels.setdefault(key, []).append(text)
        if key in seen:
            continue
        seen[key] = True
        dom = re.sub(r"^https?://(www\.)?", "", url).split("/")[0].lower()
        groups.setdefault(dom, []).append(url)
    order = sorted(groups.items(), key=lambda kv: (-len(kv[1]), kv[0]))
    out = [f"本文(第1〜11章)で引用した資料 {len(seen)} 件を、発行元のドメイン別に示す。リンクの文言は本文での表記で、文脈に依存する表記(「同」など)は資料名に置き換えた。主張ごとの出典は付録Aを参照。", ""]
    for dom, items in order:
        out.append(f"**{dom}**({len(items)}件)")
        out.append("")
        for url in items:
            out.append(f"- [{source_label(labels[norm_url(url)], url)}]({url})")
        out.append("")
    return "\n".join(out).rstrip() + "\n", len(seen)


def wrap(name, content):
    return GEN_START.format(name=name) + "\n\n" + content.strip("\n") + "\n\n" + GEN_END.format(name=name)


def replace_block(report, name, content):
    pat = re.compile(r"<!-- generated:start " + re.escape(name) + r" -->.*?<!-- generated:end " + re.escape(name) + r" -->", re.S)
    if not pat.search(report):
        return report, False
    return pat.sub(lambda m: wrap(name, content), report, count=1), True


# ---------- checks ----------
def notes_urls(notes_dir):
    urls = set()
    for root, _dirs, files in os.walk(notes_dir):
        for f in files:
            if f.endswith((".md", ".json")):
                for m in URL_RE.finditer(read(os.path.join(root, f))):
                    urls.add(norm_url(m.group(0)))
    return urls


def check_tables(text):
    problems = []
    lines = text.splitlines()
    i = 0
    while i < len(lines):
        if lines[i].lstrip().startswith("|") and i + 1 < len(lines) and re.match(r"^\s*\|?\s*:?-{3,}", lines[i + 1]):
            ncol = len(split_row(lines[i]))
            j = i + 2
            while j < len(lines) and lines[j].lstrip().startswith("|"):
                n = len(split_row(lines[j]))
                if n != ncol:
                    problems.append(f"表の列数不一致(行 {j + 1}: {n} 列、見出し {ncol} 列): {lines[j][:60]}")
                j += 1
            i = j
        else:
            i += 1
    return problems


def check(report, notes_dir):
    res = {"problems": [], "urlNotInNotes": [], "stats": {}}
    P = res["problems"].append
    body = body_part(report)
    # headings
    heads = [l for l in report.splitlines() if l.startswith("## ")]
    want = ["## 1.", "## 2.", "## 3.", "## 4.", "## 5.", "## 6.", "## 7.", "## 8.", "## 9.", "## 10.", "## 11.", "## 付録A", "## 付録B", "## 出典一覧"]
    pos = 0
    for w in want:
        idx = next((k for k in range(pos, len(heads)) if heads[k].startswith(w)), None)
        if idx is None:
            P(f"見出しがない、または順序が違う: {w}")
        else:
            pos = idx + 1
    extra = [h for h in heads if not any(h.startswith(w) for w in want) and h != "## 目次"]
    for h in extra:
        P(f"想定外の第2階層見出し: {h}")
    if len([l for l in report.splitlines() if l.startswith("# ")]) != 1:
        P("第1階層の見出しが1つでない")
    if "{{" in report or "}}" in report:
        P("置換されていない差し込み記号が残っている: " + ", ".join(sorted(set(re.findall(r"\{\{[^}]*\}\}", report)))))
    for m in INTERNAL_NAMES.finditer(GEN_BLOCK_RE.sub("", report)):
        P(f"本文に内部ファイル名: {m.group(0)}")
    for m in INTERNAL_NAMES.finditer("".join(b.group(0) for b in GEN_BLOCK_RE.finditer(report))):
        P(f"自動生成部分に内部ファイル名: {m.group(0)}")
    res["problems"].extend(check_tables(report))
    # URLs
    known = notes_urls(notes_dir)
    seen = set()
    for m in LINK_RE.finditer(body):
        u = norm_url(m.group(2))
        if u in seen:
            continue
        seen.add(u)
        if u not in known:
            res["urlNotInNotes"].append(m.group(2))
    bare = [clean_url(m.group(0)) for m in URL_RE.finditer(LINK_RE.sub("", body))]
    res["stats"] = {
        "bytes": len(report.encode("utf-8")),
        "chars": len(report),
        "bodyLinks": len(LINK_RE.findall(body)),
        "bodyUniqueUrls": len(seen),
        "bodyBareUrls": len(bare),
        "disclosureConflict": ("Anthropic" in body and "利益相反" in body),
        "disclosureAdvice": ("投資助言" in body),
    }
    if not res["stats"]["disclosureConflict"]:
        P("利益相反の開示が見当たらない")
    if not res["stats"]["disclosureAdvice"]:
        P("投資助言ではない旨の開示が見当たらない")
    try:
        if verdict_table(notes_dir) not in report:
            P("第3章の判定一覧表がファクトシートと一致しない(または未挿入)")
    except Exception as e:  # noqa: BLE001
        P(f"判定一覧表の照合に失敗: {e}")
    # scenario tables identical to the model
    try:
        blocks, _n, _c, probs = scenario_blocks(notes_dir)
        for ph, blk in blocks.items():
            if blk is None:
                P(f"scenario_model.md に {ph} に対応する節がない")
            elif blk not in report:
                P(f"第9章の表 {PLACEHOLDERS[ph][0]} が scenario_model.md と一致しない(または未挿入)")
        if probs.strip():
            P("scenario_model.md に入力チェックの問題が記録されている")
    except FileNotFoundError:
        P("scenario_model.md がない")
    return res


# ---------- commands ----------
def cmd_assemble(sections_json, notes_dir, out_md):
    data = json.loads(read(sections_json))
    if "result" in data and isinstance(data["result"], dict):
        data = data["result"]
    sections = data.get("sections", data)
    problems = []
    blocks, narr, chg, _probs = scenario_blocks(notes_dir)

    parts = []
    for key, prefix in SECTION_ORDER:
        text = (sections.get(key) or "").strip()
        if not text:
            problems.append(f"章がない: {key}")
            continue
        text = re.sub(r"^# (?!#)", "## ", text, flags=re.M)  # no level-1 headings inside sections
        first = text.splitlines()[0]
        if not first.startswith(prefix):
            problems.append(f"{key}: 先頭の見出しが {prefix} で始まらない: {first[:50]}")
        if key == "structure" and "\n## 6." not in text:
            problems.append("structure: 第6章の見出しがない")
        if key == "facts":
            vt = verdict_table(notes_dir)
            if text.count("{{TABLE_VERDICTS}}") == 0:
                problems.append("facts: {{TABLE_VERDICTS}} がないため章末に追加した")
                text += "\n\n" + vt
            else:
                text = text.replace("{{TABLE_VERDICTS}}", "\n" + vt + "\n", 1).replace("{{TABLE_VERDICTS}}", "")
            text = re.sub(r"\n{3,}", "\n\n", text)
        if key == "scenarios":
            for ph, blk in blocks.items():
                n = text.count(ph)
                if blk is None:
                    problems.append(f"scenario_model.md に {ph} の節がない")
                    continue
                if n == 0:
                    problems.append(f"scenarios: {ph} がないため章末に追加した")
                    text += "\n\n" + blk
                else:
                    if n > 1:
                        problems.append(f"scenarios: {ph} が {n} 回ある(最初の1つだけ表に置換し、残りは削除)")
                    text = text.replace(ph, "\n" + blk + "\n", 1).replace(ph, "")
            text = re.sub(r"\n{3,}", "\n\n", text)
        parts.append(text)

    app_a, fact_problems = appendix_a(notes_dir)
    problems.extend(fact_problems)
    app_b = appendix_b(narr, chg)
    body = "\n\n".join(parts)
    src, n_src = sources_list(body, notes_dir)

    toc = [l[3:].strip() for l in body.splitlines() if l.startswith("## ")] + ["付録A 主張別の判定と出典", "付録B シナリオの根拠と破綻条件", "出典一覧"]
    head = [
        f"# {TITLE}",
        "",
        "- 検証の対象: 「NVIDIA・AI半導体・次世代投資先 — ChatGPTとの投資分析対話」(2026-11-14 作成、全15ページ)",
        "- 検証日: 2026-12-06(対話が前提とした株価は 2026-11-13 終値、本書の評価計算は 2026-12-04 終値)",
        "- 注記: 本書は分析であり、投資助言ではない。作成には Anthropic 製の AI「Claude」を使用しており、Anthropic は検証対象企業の一つである(利益相反。2章を参照)",
        "",
        "## 目次",
        "",
    ] + [f"- {t}" for t in toc] + [""]
    report = "\n".join(head) + "\n" + body + "\n\n" \
        + "## 付録A 主張別の判定と出典\n\n" + wrap("appendix-a", app_a) + "\n\n" \
        + "## 付録B シナリオの根拠と破綻条件\n\n" + wrap("appendix-b", app_b) + "\n\n" \
        + "## 出典一覧\n\n" + wrap("sources", src) + "\n"
    os.makedirs(os.path.dirname(out_md), exist_ok=True)
    with open(out_md, "w", encoding="utf-8") as fh:
        fh.write(report)
    res = check(report, notes_dir)
    res["assemblyProblems"] = problems
    res["stats"]["sources"] = n_src
    print(json.dumps(res, ensure_ascii=False, indent=1))


def cmd_patch(report_md, patches_json, log_json, notes_dir):
    report = read(report_md)
    patches = json.loads(read(patches_json))
    log = []
    for i, p in enumerate(patches, 1):
        old, new = p.get("old", ""), p.get("new", "")
        entry = {"n": i, "findingIds": p.get("findingIds", ""), "old": old[:80], "applied": False}
        cnt = report.count(old) if old else 0
        if not old:
            entry["why"] = "old が空"
        elif cnt != 1:
            entry["why"] = f"old が {cnt} 回出現(1回でない)"
        elif old == new:
            entry["why"] = "old と new が同じ"
        else:
            idx = report.find(old)
            inside = any(m.start() < idx + len(old) and idx < m.end() for m in GEN_BLOCK_RE.finditer(report))
            if inside:
                entry["why"] = "自動生成部分にかかる(適用しない)"
            elif "<!-- generated:" in new:
                entry["why"] = "new に生成マーカーを含む(適用しない)"
            else:
                report = report[:idx] + new + report[idx + len(old):]
                entry["applied"] = True
        log.append(entry)
    # refresh the source list from the patched body
    src, n_src = sources_list(body_part(report), notes_dir)
    report, ok = replace_block(report, "sources", src)
    with open(report_md, "w", encoding="utf-8") as fh:
        fh.write(report)
    with open(log_json, "w", encoding="utf-8") as fh:
        json.dump(log, fh, ensure_ascii=False, indent=1)
    res = check(report, notes_dir)
    res["applied"] = sum(1 for e in log if e["applied"])
    res["notApplied"] = [e for e in log if not e["applied"]]
    res["sourcesRefreshed"] = ok
    res["stats"]["sources"] = n_src
    print(json.dumps(res, ensure_ascii=False, indent=1))


def cmd_regen(report_md, notes_dir):
    """Refresh every mechanically generated block of an existing report from the notes."""
    report = read(report_md)
    done = {}
    blocks, narr, chg, _probs = scenario_blocks(notes_dir)
    for ph, blk in blocks.items():
        name = PLACEHOLDERS[ph][0]
        if blk is None:
            done[name] = False
            continue
        inner = blk[len(GEN_START.format(name=name)):len(blk) - len(GEN_END.format(name=name))]
        report, done[name] = replace_block(report, name, inner)
    vt = verdict_table(notes_dir)
    inner = vt[len(GEN_START.format(name="table-verdicts")):len(vt) - len(GEN_END.format(name="table-verdicts"))]
    report, done["table-verdicts"] = replace_block(report, "table-verdicts", inner)
    app_a, fact_problems = appendix_a(notes_dir)
    report, done["appendix-a"] = replace_block(report, "appendix-a", app_a)
    report, done["appendix-b"] = replace_block(report, "appendix-b", appendix_b(narr, chg))
    src, n_src = sources_list(body_part(report), notes_dir)
    report, done["sources"] = replace_block(report, "sources", src)
    with open(report_md, "w", encoding="utf-8") as fh:
        fh.write(report)
    res = check(report, notes_dir)
    res["regenerated"] = done
    res["factSheetProblems"] = fact_problems
    res["stats"]["sources"] = n_src
    print(json.dumps(res, ensure_ascii=False, indent=1))


def main():
    cmd = sys.argv[1]
    if cmd == "tally":
        print(json.dumps(tally(sys.argv[2]), ensure_ascii=False, indent=1))
    elif cmd == "assemble":
        cmd_assemble(sys.argv[2], sys.argv[3], sys.argv[4])
    elif cmd == "patch":
        cmd_patch(sys.argv[2], sys.argv[3], sys.argv[4], sys.argv[5])
    elif cmd == "regen":
        cmd_regen(sys.argv[2], sys.argv[3])
    elif cmd == "check":
        print(json.dumps(check(read(sys.argv[2]), sys.argv[3]), ensure_ascii=False, indent=1))
    else:
        raise SystemExit(__doc__)


if __name__ == "__main__":
    main()
