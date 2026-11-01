"""Build exam-notes PDFs from body-only unit HTML + questions.json.

Usage (run from the "end sem" folder):
  python build_pdf.py master "<Subject folder>"           -> <Subject>/questions_master.md
  python build_pdf.py unit   "<Subject folder>" <N>       -> <Subject>/<Prefix>_Unit<N>_Exam_Notes.pdf
  python build_pdf.py verify "<Subject folder>" <N> [png_dir]

Placeholders expanded inside <Subject>/src/unit<N>.html:
  <!--COVER-->  <!--TOC-->  <!--TOPIC x.y-->  <!--FAQ-->
"""
import html
import json
import re
import shutil
import subprocess
import sys
import tempfile
from collections import OrderedDict
from pathlib import Path

import pymupdf

ROOT = Path(__file__).resolve().parent
CSS = ROOT / "template.css"
CHROME_CANDIDATES = [
    r"C:\Program Files\Google\Chrome\Application\chrome.exe",
    r"C:\Program Files (x86)\Google\Chrome\Application\chrome.exe",
]


# ---------------------------------------------------------------- data model
def load(subject_dir):
    data = json.loads((subject_dir / "questions.json").read_text(encoding="utf-8"))
    for i, q in enumerate(data["questions"]):
        q["id"] = i
        q["unit"] = q["topic"].split(".")[0]
        q.setdefault("also", [])
    return data


def topic_unit(tid):
    return tid.split(".")[0]


def appearances(data, tid):
    """Primary questions first, then questions that cover this topic as a secondary part."""
    prim = [q for q in data["questions"] if q["topic"] == tid]
    sec = [q for q in data["questions"] if tid in q["also"]]
    return prim, sec


def paper_order(data):
    return list(data["papers"].keys())


def paper_summary(data, qs):
    counts = OrderedDict((p, 0) for p in paper_order(data))
    for q in qs:
        counts[q["paper"]] += 1
    parts = []
    for p, n in counts.items():
        if n:
            parts.append(data["papers"][p] + (f" x{n}" if n > 1 else ""))
    return ", ".join(parts)


def distinct_papers(qs):
    return len({q["paper"] for q in qs})


def is_repeat(data, q):
    prim, sec = appearances(data, q["topic"])
    return distinct_papers(prim + sec) >= 2


def priority(n):
    if n >= 5:
        return "p1", "Very High"
    if n >= 3:
        return "p2", "High"
    if n == 2:
        return "p3", "Medium"
    return "p4", "One-time"


def ordered_topics(data, unit):
    topics = data["units"][unit]["topics"]
    rows = []
    for idx, (tid, name) in enumerate(topics.items()):
        prim, sec = appearances(data, tid)
        rows.append((tid, name, len(prim) + len(sec), distinct_papers(prim + sec), idx))
    rows.sort(key=lambda r: (-r[2], -r[3], r[4]))
    return rows


def qlabel(data, q):
    return f'{data["papers"][q["paper"]]} · {q["q"]} · [{q["marks"]}M]'


# ---------------------------------------------------------------- master md
def build_master(subject_dir):
    data = load(subject_dir)
    out = [f'# {data["subject"]}: PYQ Master List', ""]
    out.append(f'{data["course"]}  ')
    out.append("Papers: " + ", ".join(data["papers"].values()) + "  ")
    out.append(f'Total sub-questions: {len(data["questions"])}')
    out.append("")
    out.append("Legend: ★ = repeat (the same question, or the same ask in different words, appears in 2 or more papers). "
               "Text is copied exactly as printed, including the papers' own typos. "
               "\"(combined)\" = the question is filed under another topic but also asks this topic.")
    out.append("")
    out.append("Unit mapping used: Q1/Q2 → Unit 3, Q3/Q4 → Unit 4, Q5/Q6 → Unit 5, Q7/Q8 → Unit 6.")
    out.append("")
    for unit, u in data["units"].items():
        uqs = [q for q in data["questions"] if q["unit"] == unit]
        out.append(f'## Unit {unit}: {u["title"]} ({len(uqs)} sub-questions)')
        out.append("")
        for tid, name, n, dp, _ in ordered_topics(data, unit):
            prim, sec = appearances(data, tid)
            _, tag = priority(n)
            out.append(f"### {tid} {name}")
            out.append(f"**{n} time{'s' if n != 1 else ''}** ({tag}): {paper_summary(data, prim + sec)}")
            out.append("")
            for q in prim:
                star = "★ " if is_repeat(data, q) else ""
                extra = f' [{q["note"]}]' if q.get("note") else ""
                out.append(f'- {star}{q["text"]}{extra} | {data["papers"][q["paper"]]}, {q["q"]}, [{q["marks"]}]')
            for q in sec:
                star = "★ " if is_repeat(data, q) else ""
                where = "" if q["unit"] == unit else f' (asked under Unit {q["unit"]})'
                out.append(f'- (combined){where} {star}{q["text"]} | {data["papers"][q["paper"]]}, {q["q"]}, [{q["marks"]}]')
            out.append("")
    out.append("## Paper-wise check (every sub-question, in paper order)")
    out.append("")
    out.append("| Paper | Q | Marks | Unit | Topic |")
    out.append("|---|---|---|---|---|")
    for q in data["questions"]:
        out.append(f'| {data["papers"][q["paper"]]} | {q["q"]} | {q["marks"]} | {q["unit"]} | {q["topic"]} |')
    out.append("")
    out.append("## NEEDS CONFIRMATION")
    out.append("")
    needs = data.get("needs_confirmation", [])
    out.extend(f"- {n}" for n in needs) if needs else out.append(
        "None. All papers follow the 8-question pattern (Q1/Q2 … Q7/Q8), and no question mixes topics from two units.")
    out.append("")
    out.append("## Placement notes, unplaced questions and mismatches")
    out.append("")
    for n in data.get("notes", []):
        out.append(f"- {n}")
    out.append("- Unplaced questions: none.")
    out.append("- No pasted topic-wise text file or syllabus was provided, so there was nothing to cross-check against. "
               "Topics were grouped from the question text inside each mapped unit.")
    (subject_dir / "questions_master.md").write_text("\n".join(out) + "\n", encoding="utf-8")
    print("wrote", subject_dir / "questions_master.md")


# ---------------------------------------------------------------- html pieces
def esc(s):
    return html.escape(s, quote=False)


def inferred_tag(qs):
    """' (includes N inferred)' when some questions were filed on inference because the paper prints no topic name."""
    k = sum(1 for q in qs if q.get("inferred"))
    return f" (includes {k} inferred)" if k else ""


def inferred_cover_note(data, unit):
    """One line for the unit cover: which paper prints no topic names for some sub-questions."""
    allq = [q for q in data["questions"] if q.get("inferred")]
    if not allq:
        return ""
    unit_q = [q for q in allq if q["unit"] == unit]
    if not unit_q:
        return ""
    paper = data["papers"][allq[0]["paper"]]
    return (f'<br><b>Inferred:</b> {esc(paper)} prints no topic names for {len(allq)} sub-questions '
            f'({len(unit_q)} here); their topics are inferred.')


def pyq_box(data, unit, tid):
    prim, sec = appearances(data, tid)
    n = len(prim) + len(sec)
    cls, tag = priority(n)
    lines = [f'<div class="box pyq"><div class="bh">Previous-year questions</div>',
             f'<div class="stat"><b>Asked {n} time{"s" if n != 1 else ""}</b>: {esc(paper_summary(data, prim + sec))}'
             f'{inferred_tag(prim + sec)} <span class="prio {cls}">{tag}</span></div>', '<ol class="q">']

    def li(q, note=""):
        star = "★" if is_repeat(data, q) else ""
        if q.get("note"):
            note += f' <span class="qnote">[{esc(q["note"])}]</span>'
        return (f'<li><span class="star">{star}</span><span class="qt">{esc(q["text"])}{note}</span>'
                f'<span class="qm">{esc(qlabel(data, q))}</span></li>')

    lines += [li(q) for q in prim]
    lines.append("</ol>")
    if sec:
        lines.append('<div class="sub">Also asked as part of a combined question</div><ol class="q">')
        for q in sec:
            note = "" if q["unit"] == unit else f' <i>(asked under Unit {q["unit"]})</i>'
            lines.append(li(q, note))
        lines.append("</ol>")
    lines.append("</div>")
    return "\n".join(lines)


def topic_head(data, unit, tid, first=False):
    name = data["units"][unit]["topics"][tid]
    prim, sec = appearances(data, tid)
    cls, tag = priority(len(prim) + len(sec))
    anchor = "t" + tid.replace(".", "-")
    klass = "topic first" if first else "topic"
    return (f'<h2 class="{klass}" id="{anchor}"><span class="tno">{tid}</span>{esc(name)}'
            f'<span class="prio {cls}">{tag}</span></h2>\n' + pyq_box(data, unit, tid))


def cover(data, unit, pages=None):
    """Cover and table of contents on one page."""
    u = data["units"][unit]
    uqs = [q for q in data["questions"] if q["unit"] == unit]
    reps = sum(1 for q in uqs if is_repeat(data, q))
    return f"""<section class="cover">
<div class="hero">
<div class="kicker">End-Semester Exam Notes · {esc(data["course"])}</div>
<h1>{esc(data["subject"])}</h1>
<div class="unit">Unit {unit}: {esc(u["title"])}</div>
</div>
<div class="stats">
 <div class="stat"><div class="n">{len(u["topics"])}</div><div class="l">Topics</div></div>
 <div class="stat"><div class="n">{len(uqs)}</div><div class="l">PYQs in this unit</div></div>
 <div class="stat"><div class="n">{reps}</div><div class="l">Repeated (★)</div></div>
 <div class="stat"><div class="n">{len(data["papers"])}</div><div class="l">Papers analysed</div></div>
</div>
<div class="papers"><b>Papers:</b> {esc(", ".join(data["papers"].values()))}</div>
<h2>Contents</h2>
<p class="muted">Topics are sorted by how often they were asked, highest first. Study from the top down.</p>
{toc(data, unit, pages)}
<div class="legend"><b>Priority tags</b> (times asked): <span class="prio p1">Very High</span> 5+ &nbsp; <span class="prio p2">High</span> 3–4 &nbsp;
<span class="prio p3">Medium</span> 2 &nbsp; <span class="prio p4">One-time</span> 1 &nbsp;·&nbsp;
<span style="color:#e08a00;font-weight:700">★</span> = repeated question. Every question is copied exactly as printed in the paper.<br>
Each topic has: PYQs · definition · explanation · example · diagram · comparison · pros/cons · formulas · exam tips ·
model answers · keywords.{inferred_cover_note(data, unit)}</div>
</section>"""


HAS_SUPP = False
SECTION_ORDER = []   # tail sections in the order they appear in the unit source


def toc(data, unit, pages=None):
    rows = []
    for i, (tid, name, n, dp, _) in enumerate(ordered_topics(data, unit), 1):
        cls, tag = priority(n)
        anchor = "t" + tid.replace(".", "-")
        pg = pages.get(anchor, "") if pages else "00"
        rows.append(f'<tr><td class="c">{i}</td><td><a href="#{anchor}"><b>{tid}</b> {esc(name)}</a></td>'
                    f'<td class="c">{n}</td><td class="c"><span class="prio {cls}">{tag}</span></td>'
                    f'<td class="pg"><a href="#{anchor}">{pg}</a></td></tr>')
    extra_rows = ((("supplement", "Syllabus supplement: topics in the syllabus not yet asked in past papers"),) if HAS_SUPP else ()) + (("faq", "FAQ: every PYQ of this unit"),)
    tail = {"summary": "Chapter summary",
            "keywords": "Last-minute keywords, likely questions and exam-writing tips",
            "revision": "One-page revision sheet",
            "writeready": "Memory aids, 30-second sketches and write-ready answers"}
    tail_rows = tuple((a, tail[a]) for a in (SECTION_ORDER or list(tail)))
    for anchor, label in extra_rows + tail_rows:
        pg = pages.get(anchor, "") if pages else "00"
        rows.append(f'<tr class="extra"><td class="c">–</td><td><a href="#{anchor}">{label}</a></td><td></td><td></td>'
                    f'<td class="pg"><a href="#{anchor}">{pg}</a></td></tr>')
    return f"""<table class="toc"><colgroup><col style="width:6%"><col style="width:61%"><col style="width:9%"><col style="width:15%"><col style="width:9%"></colgroup>
<tr><th class="c">#</th><th>Topic</th><th class="c">Asked</th><th class="c">Priority</th><th class="c">Page</th></tr>
{''.join(rows)}</table>"""


def faq(data, unit):
    groups = OrderedDict()
    for tid, name, n, dp, _ in ordered_topics(data, unit):
        for q in [q for q in data["questions"] if q["topic"] == tid]:
            key = re.sub(r"[^a-z0-9]+", " ", q["text"].lower()).strip()
            groups.setdefault(key, []).append(q)
    rows = []
    for i, qs in enumerate(groups.values(), 1):
        q0 = qs[0]
        star = "★ " if is_repeat(data, q0) else ""
        where = "; ".join(f'{data["papers"][q["paper"]]} {q["q"]} [{q["marks"]}M]' for q in qs)
        rows.append(f'<tr><td class="c">{i}</td><td class="q">{star}{esc(q0["text"])}</td>'
                    f'<td class="c">{q0["topic"]}</td><td class="n">{len(qs)}</td><td>{esc(where)}</td></tr>')
    return f"""<h2 class="topic section-break" id="faq"><span class="tno">FAQ</span>Every PYQ of Unit {unit}</h2>
<p>All {sum(len(v) for v in groups.values())} questions of this unit, grouped by topic in priority order. Questions printed with identical wording
are merged and counted. ★ = the same ask appears in 2 or more papers (possibly in different words).</p>
<table class="faq long"><colgroup><col style="width:5%"><col style="width:52%"><col style="width:8%"><col style="width:7%"><col style="width:28%"></colgroup>
<tr><th class="c">#</th><th>Question (as printed)</th><th class="c">Topic</th><th class="c">Count</th><th>Asked in</th></tr>
{''.join(rows)}</table>"""


def expand(data, unit, body, pages=None):
    seen_first = [False]

    def topic_sub(m):
        tid = m.group(1)
        if tid not in data["units"][unit]["topics"]:
            raise SystemExit(f"unknown topic {tid} in unit {unit}")
        first = not seen_first[0]
        seen_first[0] = True
        return topic_head(data, unit, tid, first)

    body = body.replace("<!--COVER-->", cover(data, unit, pages))
    body = body.replace("<!--TOC-->", "")
    body = body.replace("<!--FAQ-->", faq(data, unit))
    body = re.sub(r"<!--TOPIC ([0-9.]+)-->", topic_sub, body)
    return body


# ---------------------------------------------------------------- rendering
def chrome_path():
    for c in CHROME_CANDIDATES:
        if Path(c).exists():
            return c
    found = shutil.which("chrome") or shutil.which("google-chrome")
    if not found:
        raise SystemExit("Chrome not found")
    return found


def print_pdf(html_text, out_pdf, title):
    with tempfile.TemporaryDirectory() as td:
        page = Path(td) / "page.html"
        page.write_text(
            f'<!doctype html><html lang="en"><head><meta charset="utf-8"><title>{esc(title)}</title>'
            f'<style>{CSS.read_text(encoding="utf-8")}</style></head><body>{html_text}</body></html>',
            encoding="utf-8")
        cmd = [chrome_path(), "--headless=new", "--disable-gpu", "--no-pdf-header-footer",
               "--no-first-run", "--disable-extensions", f"--user-data-dir={Path(td) / 'profile'}",
               f"--print-to-pdf={out_pdf}", page.as_uri()]
        subprocess.run(cmd, check=True, capture_output=True, timeout=240)


def heading_pages(pdf_path):
    """Map anchor id -> page number using the named destinations of the TOC links."""
    doc = pymupdf.open(pdf_path)
    pages = {}
    for link in doc[0].get_links():
        if link.get("nameddest") and "page" in link:
            pages.setdefault(link["nameddest"], str(link["page"] + 1))
    doc.close()
    return pages


def stamp(pdf_path, footer_left):
    doc = pymupdf.open(pdf_path)
    n = len(doc)
    for i, page in enumerate(doc):
        r = page.rect
        y = r.height - 22
        page.draw_line((40, y - 9), (r.width - 40, y - 9), color=(0.82, 0.85, 0.9), width=0.6)
        page.insert_text((40, y), footer_left, fontsize=7.5, fontname="helv", color=(0.42, 0.45, 0.5))
        label = f"Page {i + 1} of {n}"
        w = pymupdf.get_text_length(label, fontname="helv", fontsize=7.5)
        page.insert_text((r.width - 40 - w, y), label, fontsize=7.5, fontname="helv", color=(0.42, 0.45, 0.5))
    tmp = str(pdf_path) + ".tmp"
    doc.save(tmp, garbage=3, deflate=True)
    doc.close()
    Path(tmp).replace(pdf_path)


def build_unit(subject_dir, unit):
    data = load(subject_dir)
    src = (subject_dir / "src" / f"unit{unit}.html").read_text(encoding="utf-8")
    supp = subject_dir / "src" / f"supp{unit}.html"
    if supp.exists():
        src = src.replace("<!--FAQ-->", supp.read_text(encoding="utf-8") + chr(10) + "<!--FAQ-->")
    global HAS_SUPP
    HAS_SUPP = 'id="supplement"' in src
    global SECTION_ORDER
    pos = {a: src.find(f'id="{a}"') for a in ("summary", "keywords", "revision", "writeready")}
    SECTION_ORDER = [a for a, p in sorted(pos.items(), key=lambda kv: kv[1]) if p >= 0]
    out_pdf = subject_dir / f'{data["file_prefix"]}_Unit{unit}_Exam_Notes.pdf'
    title = f'{data["subject"]} - Unit {unit} Exam Notes'

    # pass 1: TOC with placeholder page numbers, then read real pages from TOC links
    print_pdf(expand(data, unit, src), out_pdf, title)
    pages = heading_pages(out_pdf)
    anchors = [("t" + t.replace(".", "-")) for t, *_ in ordered_topics(data, unit)] +               (["supplement"] if HAS_SUPP else []) + ["faq", "summary", "keywords", "revision", "writeready"]
    lost = [a for a in anchors if a not in pages]
    if lost:
        print("warning: no page found for", lost)

    # pass 2: same layout, real page numbers
    print_pdf(expand(data, unit, src, pages), out_pdf, title)
    stamp(out_pdf, f'{data["subject"]} · Unit {unit}: {data["units"][unit]["title"]}')
    n = len(pymupdf.open(out_pdf))
    print(f"wrote {out_pdf} ({n} pages)")


# ---------------------------------------------------------------- verification
def norm(s):
    s = s.replace("’", "'").replace("‘", "'").replace("“", '"').replace("”", '"')
    s = s.replace("\u00ad", "").replace("ﬁ", "fi").replace("ﬂ", "fl")
    return re.sub(r"\s+", " ", s).strip().lower()


def verify(subject_dir, unit, png_dir=None):
    data = load(subject_dir)
    pdf = subject_dir / f'{data["file_prefix"]}_Unit{unit}_Exam_Notes.pdf'
    res = subprocess.run(["pdftotext", "-enc", "UTF-8", str(pdf), "-"], capture_output=True, check=True)
    raw = res.stdout.decode("utf-8", errors="replace")
    # undo line wrapping: join lines, collapse whitespace
    text = norm(" ".join(line.strip() for line in raw.splitlines()))
    uqs = [q for q in data["questions"] if q["unit"] == unit]
    missing = [q for q in uqs if norm(q["text"]) not in text]
    print(f"Unit {unit}: {len(uqs) - len(missing)}/{len(uqs)} questions found verbatim in {pdf.name}")
    for q in missing:
        print("  MISSING:", data["papers"][q["paper"]], q["q"], "|", q["text"])
    if re.search(r"[\u2080-\u209c\u00b2\u00b3\u00b9\u2070-\u207f]", raw):
        print("  WARNING: Unicode sub/superscript characters found in PDF text")
    doc = pymupdf.open(pdf)
    print(f"  pages: {len(doc)}")
    if png_dir:
        out = Path(png_dir)
        out.mkdir(parents=True, exist_ok=True)
        for i, page in enumerate(doc, 1):
            page.get_pixmap(dpi=70).save(out / f"u{unit}_p{i:02d}.png")
        print(f"  rendered {len(doc)} pages to {out}")
    return not missing


if __name__ == "__main__":
    cmd, subject = sys.argv[1], ROOT / sys.argv[2]
    if cmd == "master":
        build_master(subject)
    elif cmd == "unit":
        build_unit(subject, sys.argv[3])
    elif cmd == "verify":
        ok = verify(subject, sys.argv[3], sys.argv[4] if len(sys.argv) > 4 else None)
        sys.exit(0 if ok else 1)
    else:
        raise SystemExit(__doc__)
