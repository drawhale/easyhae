#!/usr/bin/env python3
"""easyhae evaluation helper.

  lint  <page.html>   mechanical checks that feed the rubric (facts, not judgments)
  score <scores.json> weighted score, purpose threshold, gates, fix list

Standard library only.
"""
import json
import re
import sys
from html.parser import HTMLParser

ITEMS = "ABCDEFGHIJKL"
NAMES = {
    "A": "Takeaway & purpose", "B": "Order", "C": "Load", "D": "Text clarity",
    "E": "Concreteness", "F": "Form fit", "G": "Table quality", "H": "Chart quality",
    "I": "Diagram quality", "J": "Interactivity", "K": "Accuracy", "L": "Rendering & a11y",
}
# Sentence-length limits per audience: (Korean chars, English words). See references/audience.md.
AGE_LIMITS = {"child": (40, 15), "teen": (60, 20), "adult": (80, 30), "senior": (60, 20)}
ROLE_LIMITS = {"ceo": (60, 20)}
AGES = set(AGE_LIMITS)
PURPOSES = {
    "decision":  ({"A": 3, "B": 2, "F": 2}, 85),
    "status":    ({"A": 2, "G": 2, "H": 2}, 80),
    "teach":     ({"E": 3, "B": 2, "D": 2, "I": 2}, 85),
    "howto":     ({"B": 3, "D": 2, "C": 2}, 85),
    "persuade":  ({"A": 2, "E": 2, "B": 2}, 80),
    "incident":  ({"A": 2, "B": 2, "K": 3}, 85),
    "compare":   ({"G": 3, "F": 2, "A": 2}, 85),
    "reference": ({"G": 2, "C": 2, "F": 2}, 75),
}
GATES = [("K", 2, "Accuracy (K = 2)"), ("A", 1, "Point (A >= 1)"), ("L", 1, "Renders (L >= 1)")]

ALLOWED_EXTERNAL = (
    "https://cdn.jsdelivr.net/npm/chart.js@4.6.3/",
    "https://cdn.jsdelivr.net/npm/simple-datatables@10.4.0/",
    "https://cdn.jsdelivr.net/npm/mermaid@13.0.0/",
    "https://cdn.jsdelivr.net/gh/orioncactus/pretendard@v1.3.9/",
)

LABEL_HEADINGS = {
    "overview", "introduction", "background", "summary", "details", "conclusion", "appendix",
    "개요", "소개", "배경", "요약", "상세", "결론", "부록", "기타", "참고",
}


BLOCKS = {"p", "li", "h1", "h2", "h3", "h4", "td", "th", "caption", "summary", "div", "figcaption", "dt", "dd"}


# A cell that is just a quantity: "1,240", "-3.5%", "₩12,000", "40 ms", "4개". Dates and times ("12/17", "10:00") are not.
NUMERIC_CELL = re.compile(r"^[−+\-±~약]?\s*[$₩€£]?\s*\d[\d,]*(\.\d+)?\s*(%|×|[A-Za-z가-힣]{1,3})?$")


class Page(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.stack = []
        self.h1, self.h2 = [], []
        self.h2_toc = []  # data-toc label per <h2>, or None
        self.cur = None  # (tag, buffer)
        self.has_tldr = False
        self.external = []
        self.svgs = 0
        self.svg_titles = 0
        self.in_svg = 0
        self.svg_has_title = False
        self.tables = 0
        self.captions = 0
        self.num_cells = 0
        self.unaligned_nums = []  # text of numeric-looking <td> without class="num"
        self.eval_tables = []     # per <table>: rows of data-eval values (None when unmarked)
        self._td = None           # (buffer, has num class) while inside a <td>
        self.text_chunks = []
        self.lang = ""
        self.audience = []
        self.subtitle = None
        self._sub = None
        self.sections = []   # 'sources' or 'other', in document order
        self.src_refs = []   # href targets like src-1
        self.skip = 0  # inside script/style
        self.dup_ids = []
        self._ids = set()
        self.has_script = False
        self.in_head = False
        self.chart_specs = []   # raw JSON text per chart-spec script
        self.canvases = 0
        self.chart_tables = 0
        self.mermaids = []      # source text per pre.mermaid
        self._cap = None        # "spec" | "mermaid" while capturing
        self._buf = []

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == "head":
            self.in_head = True
        if tag == "html":
            self.lang = (a.get("lang") or "").lower()
            self.audience = (a.get("data-audience") or "").lower().split()
        if a.get("id"):
            if a["id"] in self._ids:
                self.dup_ids.append(a["id"])
            self._ids.add(a["id"])
        cls = (a.get("class") or "").split()
        if "tldr" in cls:
            self.has_tldr = True
        for key in ("src", "href"):
            v = a.get(key) or ""
            if re.match(r"^(https?:)?//", v) and tag in ("script", "link", "img", "iframe", "source", "video", "audio"):
                self.external.append(f"<{tag} {key}={v}>")
        if tag == "script" and "chart-spec" in cls:
            self._cap, self._buf = "spec", []
        if tag == "pre" and "mermaid" in cls:
            self._cap, self._buf = "mermaid", []
        if tag == "canvas" and "data-chart" in a:
            self.canvases += 1
        if tag == "details" and "chart-data" in cls:
            self.chart_tables += 1
        if tag in ("script", "style"):
            self.skip += 1
            if tag == "script":
                self.has_script = True
        if tag == "svg":
            self.in_svg += 1
            if self.in_svg == 1:
                self.svgs += 1
                self.svg_has_title = False
        if tag == "title" and self.in_svg and not self.svg_has_title:
            self.svg_has_title = True
            self.svg_titles += 1
        if tag == "table":
            self.tables += 1
        if tag == "caption":
            self.captions += 1
        if tag == "td" and "num" in cls:
            self.num_cells += 1
        if tag == "td":
            self._td = ([], "num" in cls)
        if tag == "table":
            self.eval_tables.append([])
        if tag == "tr" and self.eval_tables:
            self.eval_tables[-1].append([])
        if tag in ("td", "th") and self.eval_tables and self.eval_tables[-1]:
            self.eval_tables[-1][-1].append(a.get("data-eval"))
        if tag in ("h1", "h2"):
            self.cur = (tag, [])
        if tag == "h2":
            self.h2_toc.append(a.get("data-toc"))
        if tag == "p" and "subtitle" in cls and self.subtitle is None:
            self._sub = []
        if tag == "section":
            self.sections.append("sources" if "sources" in cls else "other")
        if tag == "a" and (a.get("href") or "").startswith("#src-"):
            self.src_refs.append(a["href"][1:])

    def handle_endtag(self, tag):
        if tag == "head":
            self.in_head = False
        if self._cap == "spec" and tag == "script":
            self.chart_specs.append("".join(self._buf)); self._cap = None
        if self._cap == "mermaid" and tag == "pre":
            self.mermaids.append("".join(self._buf)); self._cap = None
        if tag in BLOCKS:
            self.text_chunks.append("\n")
        if tag == "td" and self._td is not None:
            text = " ".join("".join(self._td[0]).split())
            if not self._td[1] and NUMERIC_CELL.match(text):
                self.unaligned_nums.append(text)
            self._td = None
        if tag in ("script", "style") and self.skip:
            self.skip -= 1
        if tag == "svg" and self.in_svg:
            self.in_svg -= 1
        if tag == "p" and self._sub is not None:
            self.subtitle = " ".join("".join(self._sub).split()); self._sub = None
        if self.cur and tag == self.cur[0]:
            text = " ".join("".join(self.cur[1]).split())
            (self.h1 if tag == "h1" else self.h2).append(text)
            self.cur = None

    def handle_data(self, data):
        if self._cap:
            self._buf.append(data)
            return
        if self.skip or self.in_head:
            return
        if self.cur:
            self.cur[1].append(data)
        if self._td is not None:
            self._td[0].append(data)
        if self._sub is not None:
            self._sub.append(data)
        if not self.in_svg:
            self.text_chunks.append(data)


def split_sentences(text):
    parts = re.split(r"\n+|(?<=[.!?。])\s+|(?<=다\.)|(?<=요\.)", text)
    return [p.strip() for p in parts if len(p.strip()) > 1]


def lint(path):
    raw = open(path, encoding="utf-8").read()
    p = Page()
    p.feed(raw)
    errors, warnings, info = [], [], {}

    if len(p.h1) != 1:
        errors.append(f"expected exactly one <h1>, found {len(p.h1)}")
    else:
        h1 = p.h1[0]
        info["h1"] = h1
        if h1.strip().lower() in LABEL_HEADINGS or len(h1) < 8:
            warnings.append(f"<h1> looks like a label, not a takeaway sentence: '{h1}'")
    if not p.has_tldr:
        errors.append("no TL;DR block (.tldr)")
    info["h2"] = p.h2
    labels = [h for h in p.h2 if h.strip().lower() in LABEL_HEADINGS]
    if labels:
        warnings.append(f"label-style <h2> headings (prefer statements): {labels}")
    # The sidebar TOC lists every <h2>; long sentences there are slow to scan, so long headings need a short data-toc label.
    def toc_limit(t): return 24 if re.search(r"[가-힣]", t) else 40
    no_label = [h for h, t in zip(p.h2, p.h2_toc) if t is None and len(h) > toc_limit(h)]
    if no_label:
        warnings.append(f"{len(no_label)} long <h2> without data-toc (the TOC shows the whole sentence); add a 1-3 word topic label, e.g. '{no_label[0][:40]}…'")
    long_label = [t for t in p.h2_toc if t and len(t) > toc_limit(t) // 2]
    if long_label:
        warnings.append(f"data-toc labels should be 1-3 words naming the topic: {long_label[:3]}")
    extra = [e for e in p.external if not any(u in e for u in ALLOWED_EXTERNAL)]
    if extra:
        warnings.append(f"external resources beyond the template's pinned libraries: {extra}")
    for i, raw_spec in enumerate(p.chart_specs, 1):
        try:
            spec = json.loads(raw_spec)
            if spec.get("type") not in ("bar", "line", "doughnut", "scatter"):
                errors.append(f"chart {i}: type must be bar, line, doughnut, or scatter")
            labels = spec.get("labels") or []
            for sr in spec.get("series") or []:
                if spec.get("type") == "scatter":
                    bad = [d for d in sr.get("data") or [] if not ((isinstance(d, list) and len(d) in (2, 3)) or (isinstance(d, dict) and "x" in d and "y" in d))]
                    if bad:
                        errors.append(f"chart {i}: series '{sr.get('name')}' has points that are not [x, y], [x, y, label] or {{x, y}}: {bad[:2]}")
                elif len(sr.get("data") or []) != len(labels):
                    errors.append(f"chart {i}: series '{sr.get('name')}' has {len(sr.get('data') or [])} values for {len(labels)} labels")
            if not spec.get("series"):
                errors.append(f"chart {i}: no series")
        except json.JSONDecodeError as e:
            errors.append(f"chart {i}: chart-spec is not valid JSON ({e.msg})")
    if p.canvases != len(p.chart_specs):
        errors.append(f"{p.canvases} canvas[data-chart] but {len(p.chart_specs)} chart-spec scripts")
    if p.canvases and p.chart_tables < p.canvases:
        warnings.append(f"{p.canvases - p.chart_tables} chart(s) without a <details class=\"chart-data\"> data table")
    for i, src in enumerate(p.mermaids, 1):
        lines = [l for l in src.strip().splitlines() if l.strip() and not l.strip().startswith("%%")]
        first = lines[0].strip() if lines else ""
        kind = first.split()[0] if first else ""
        if kind == "gitGraph":
            # Each commit or merge is one dot on the graph.
            commits = sum(1 for l in lines[1:] if re.match(r"\s*(commit|merge|cherry-pick)\b", l))
            if commits > 12:
                warnings.append(f"diagram {i}: gitGraph with {commits} commits; consider splitting (diagram.md §2.4)")
            continue
        if kind not in ("flowchart", "graph"):
            continue  # the node count below only understands flowchart syntax
        body = "\n".join(l for l in lines[1:] if not re.match(r"\s*(classDef|class|style|linkStyle|click)", l))
        body = re.sub(r"\|[^|\n]*\|", " ", body)                # drop edge labels
        body = re.sub(r"(\[[^\]]*\]|\([^)]*\)|\{[^}]*\})", " ", body)  # drop node labels
        nodes = {t for t in re.findall(r"[A-Za-z_][\w]*", body)
                 if t not in ("classDef", "class", "style", "linkStyle", "subgraph", "end", "click", "direction", "TD", "TB", "LR", "RL", "BT", "accent")}
        if re.match(r"\s*(flowchart|graph)\s+(LR|RL)", first) and len(nodes) > 4:
            warnings.append(f"diagram {i}: left-to-right flowchart with {len(nodes)} nodes; use TD so text stays readable on narrow screens")
        if len(nodes) > 12:
            warnings.append(f"diagram {i}: {len(nodes)} nodes; consider splitting (diagram.md §2.4)")
    info["charts"] = p.canvases
    info["diagrams"] = len(p.mermaids)
    if p.svgs and p.svg_titles < p.svgs:
        warnings.append(f"{p.svgs - p.svg_titles} of {p.svgs} <svg> without <title>")
    need_caption = p.tables - p.chart_tables  # chart data tables sit under their figure title
    if need_caption > 0 and p.captions < need_caption:
        warnings.append(f"{need_caption - p.captions} of {need_caption} <table> without <caption>")
    # A comparison where the last (chosen) column wins every marked row and the others never do is one-sided.
    for i, rows in enumerate(p.eval_tables, 1):
        marked = [r for r in rows if any(r)]
        if len(marked) >= 2 and all(r[-1] in ("pro", None) and all(v in ("con", None) for v in r[:-1]) for r in marked):
            warnings.append(f"table {i}: the chosen (last) column wins every row marked with data-eval; add the criteria where other options win and what the choice costs (text.md §4.4)")
    if p.unaligned_nums:
        warnings.append(f"{len(p.unaligned_nums)} numeric <td> without class=\"num\" (numbers should right-align): {p.unaligned_nums[:4]}")
    if p.dup_ids:
        errors.append(f"duplicate ids: {sorted(set(p.dup_ids))}")
    if "{{" in raw or "REPLACE" in raw or "lorem ipsum" in raw.lower():
        errors.append("template placeholders left in the page")
    if re.search(r"Caching makes repeat page loads", raw):
        errors.append("template demo content still present")

    body_text = "\n".join(" ".join(line.split()) for line in "".join(p.text_chunks).split("\n") if line.strip())
    ko = p.lang.startswith("ko") or len(re.findall(r"[가-힣]", body_text)) > len(body_text) * 0.2
    sentences = split_sentences(body_text)
    ages = [t for t in p.audience if t in AGES]
    age = ages[0] if ages else "adult"
    roles = [t for t in p.audience if t not in AGES]
    info["audience"] = " ".join([age] + (roles or ["general"]))
    ko_max, en_max = AGE_LIMITS[age]
    for r in roles:
        if r in ROLE_LIMITS:
            ko_max, en_max = min(ko_max, ROLE_LIMITS[r][0]), min(en_max, ROLE_LIMITS[r][1])
    if ko:
        long = [s for s in sentences if len(s) > ko_max]
        limit = f"{ko_max} chars for {info['audience']}"
    else:
        long = [s for s in sentences if len(s.split()) > en_max]
        limit = f"{en_max} words for {info['audience']}"
    info["sentences"] = len(sentences)
    info["long_sentences"] = len(long)
    if sentences and len(long) / len(sentences) > 0.15:
        warnings.append(f"{len(long)}/{len(sentences)} sentences longer than {limit}; e.g. '{long[0][:90]}…'")
    if ko:
        hits = re.findall(r"에 있어서|를 통해서?|을 통해서?|되어[지질져]|하게 되었|에 대한 [^ ]+에 대한|(?:[가-힣]+의 ){3,}", body_text)
        if hits:
            warnings.append(f"Korean translationese / nominalization patterns: {sorted(set(hits))[:6]}")
    if ko and age in ("child", "senior"):
        acr = sorted(set(re.findall(r"\b[A-Z]{2,}\b", body_text)))
        if acr:
            warnings.append(f"English acronyms on a {age} page: {acr[:8]}; use Korean words or explain each next to it")
    if p.subtitle:
        parts = [x.strip() for x in p.subtitle.split("·") if x.strip()]
        cues = re.findall(r"대상|독자|용$|사람용|\bfor\b|audience|출처|source|data:|자료:|근거", p.subtitle, re.I)
        if len(parts) > 2 or cues:
            warnings.append(f"subtitle should be 'topic · date' only (no reader, no source): '{p.subtitle}'")
    if "sources" in p.sections and p.sections[-1] != "sources":
        warnings.append("section.sources is not the last section; sources and evidence go at the very end")
    missing_src = sorted(set(r for r in p.src_refs if r not in p._ids))
    m = re.search(r'<section[^>]*class="[^"]*\bsources\b[^"]*"[^>]*>(.*?)</section>', raw, re.S)
    if m:
        local = re.findall(r'(?:file://\S+|/Users/\S+|/home/\S+|~/\S+|[A-Za-z]:\\\S+|(?<![\w/])\.{1,2}/\S+)', re.sub(r"<[^>]+>", " ", m.group(1)))
        if local:
            warnings.append(f"sources list local paths {local[:3]}; list only external material (web, papers, public docs)")
    if missing_src:
        errors.append(f"source markers point to missing items: {missing_src}")
    if not p.lang:
        warnings.append("<html lang> not set (controls fall back to English)")
    sims = re.findall(r'<figure\b([^>]*\bclass="[^"]*\bsim\b[^"]*"[^>]*)>(.*?)</figure>', raw, re.S)
    info["simulators"] = len(sims)
    for i, (attrs, body) in enumerate(sims, 1):
        sid = (re.search(r'\bid="([^"]+)"', attrs) or [None, None])[1]
        name = f"simulator {sid or i}"
        if re.search(r'\bclass="[^"]*\bsim-steps\b', attrs):
            m = re.search(r'<ol\b[^>]*\bclass="[^"]*\bsim-steplist\b[^"]*"[^>]*>(.*?)</ol>', body, re.S)
            n = len(re.findall(r"<li\b", m.group(1))) if m else 0
            if n < 2:
                errors.append(f"{name}: step simulator needs an <ol class=\"sim-steplist\"> with 2+ <li> steps")
            elif n > 7:
                warnings.append(f"{name}: {n} steps; split into stages of 7 or fewer")
            if "sim-stage" not in body:
                errors.append(f"{name}: step simulator needs a .sim-stage preview area")
            specs = re.findall(r'\bdata-sim-(?:at|hot|done)="([^"]*)"', body)
            if not specs and not re.search(r'\bdata-sim-out="', body):
                errors.append(f"{name}: the stage never changes; mark elements with data-sim-at / data-sim-hot")
            for spec in specs:
                if not re.fullmatch(r"\s*(\d*\s*-\s*\d*|\d+)(\s*,\s*(\d*\s*-\s*\d*|\d+))*\s*", spec):
                    errors.append(f"{name}: bad step spec '{spec}' (use 2, 2-3, 2-, -2, 1,3)")
                elif n and any(int(x) > n for x in re.findall(r"\d+", spec)):
                    errors.append(f"{name}: step spec '{spec}' refers to a step beyond {n}")
            # Emphasis should single out what matters; if most boxes are hot on most steps, nothing stands out.
            nodes = re.findall(r'<div\b[^>]*\bclass="[^"]*\bsim-node\b[^"]*"[^>]*>', body)
            if n and len(nodes) >= 2:
                def in_steps(spec, k):
                    for part in spec.split(","):
                        m2 = re.fullmatch(r"\s*(\d*)\s*-\s*(\d*)\s*", part)
                        if m2 and (not m2[1] or k >= int(m2[1])) and (not m2[2] or k <= int(m2[2])):
                            return True
                        if part.strip().isdigit() and int(part) == k:
                            return True
                    return False
                hots = [h for t in nodes for h in re.findall(r'\bdata-sim-hot="([^"]*)"', t)]
                share = sum(sum(in_steps(h, k) for h in hots) for k in range(1, n + 1)) / (n * len(nodes))
                if share > 0.5:
                    warnings.append(f"{name}: {share:.0%} of boxes are emphasized per step on average; mark only the box that matters at each step (changes are already marked)")
            continue
        if not sid:
            errors.append(f"{name}: figure.sim needs an id that matches its registered function")
        elif not re.search(r'push\(\s*\[\s*["\']' + re.escape(sid) + r'["\']', raw):
            errors.append(f"{name}: no compute function registered (easyhaeSims.push([\"{sid}\", fn]))")
        inputs = sorted(set(re.findall(r'\bdata-sim="([^"]+)"', body)))
        if not inputs:
            errors.append(f"{name}: no [data-sim] input")
        elif len(inputs) > 3:
            warnings.append(f"{name}: {len(inputs)} inputs {inputs}; keep it to 3 or fewer so cause and effect stay visible")
        if not re.search(r'\bdata-sim-(?:out|bar)="', body):
            errors.append(f"{name}: no [data-sim-out] or [data-sim-bar] output")
        rows = re.findall(r'<tr\b[^>]*\bdata-sim-preset=\'([^\']*)\'[^>]*>(.*?)</tr>', body, re.S)
        for pr, _ in rows:
            try:
                json.loads(pr)
            except ValueError:
                errors.append(f"{name}: data-sim-preset is not valid JSON: {pr}")
        if len(rows) < 2 or not all("data-sim-expect" in r for _, r in rows):
            warnings.append(f"{name}: add a scenario table with 2+ tr[data-sim-preset] rows, each with a [data-sim-expect] cell, so the page works static and self-checks")

    words = len(body_text.split())
    info["words"] = words
    return {"file": path, "errors": errors, "warnings": warnings, "info": info}


def score(path):
    data = json.load(open(path, encoding="utf-8"))
    purpose = data.get("purpose")
    if purpose not in PURPOSES:
        sys.exit(f"unknown purpose '{purpose}'; use one of {sorted(PURPOSES)}")
    weights, threshold = PURPOSES[purpose]
    scores = data.get("scores", {})
    missing = [k for k in ITEMS if k not in scores]
    if missing:
        sys.exit(f"missing items {missing}; give a score or null (N/A) for every item A-L")

    got = total = 0
    lost = []
    problems = []
    for k in ITEMS:
        entry = scores[k]
        if entry is None:
            continue
        s = entry.get("score")
        ev = (entry.get("evidence") or "").strip()
        if s not in (0, 1, 2):
            sys.exit(f"{k}: score must be 0, 1, or 2")
        if not ev:
            problems.append(f"{k}: no evidence, counted as 0")
            s = 0
        w = weights.get(k, 1)
        got += s * w
        total += 2 * w
        if s < 2:
            lost.append(((2 - s) * w, k, s, w, ev))
    pct = round(100 * got / total, 1) if total else 0.0

    gate_results = []
    for k, need, label in GATES:
        entry = scores.get(k)
        s = 0 if entry is None or not (entry.get("evidence") or "").strip() else entry.get("score", 0)
        gate_results.append((label, s >= need))
    passed = pct >= threshold and all(ok for _, ok in gate_results)

    lost.sort(key=lambda t: (-t[0], t[1]))
    return {
        "purpose": purpose,
        "audience": data.get("audience") or "adult general (default)",
        "version": data.get("version"),
        "score": pct,
        "threshold": threshold,
        "gates": {label: ok for label, ok in gate_results},
        "pass": passed,
        "fix_next": [
            {"item": k, "name": NAMES[k], "score": s, "weight": w, "lost_points": lp, "evidence": ev}
            for lp, k, s, w, ev in lost
        ][:5],
        "notes": problems,
    }


def main():
    if len(sys.argv) != 3 or sys.argv[1] not in ("lint", "score"):
        sys.exit(__doc__)
    cmd, path = sys.argv[1], sys.argv[2]
    result = lint(path) if cmd == "lint" else score(path)
    print(json.dumps(result, ensure_ascii=False, indent=2))
    if cmd == "lint" and result["errors"]:
        sys.exit(1)
    if cmd == "score" and not result["pass"]:
        sys.exit(2)


if __name__ == "__main__":
    main()
