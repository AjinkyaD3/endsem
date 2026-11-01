"""Update hand-written counts / Fits lines / revision cards / likely-question table for the M26 paper.
usage: python -I patch_counts.py "<subject dir>"   (uses questions.before_m26.json as 'old', questions.json as 'new')
"""
import json, re, sys
from pathlib import Path

root = Path(sys.argv[1])
OLD = json.loads((root / "questions.before_m26.json").read_text(encoding="utf-8"))
NEW = json.loads((root / "questions.json").read_text(encoding="utf-8"))
PAP = NEW["papers"]

def counts(J):
    out = {}
    for u, v in J["units"].items():
        for tid, name in v["topics"].items():
            prim = [q for q in J["questions"] if q["topic"] == tid]
            sec = [q for q in J["questions"] if tid in q.get("also", [])]
            out[tid] = len(prim) + len(sec)
    return out
co, cn = counts(OLD), counts(NEW)

BLK = re.compile(r'(<!-- =+ ([0-9.]+) -->\n<!--TOPIC \2-->)(.*?)(?=<!-- =+ [0-9.]+ -->\n<!--TOPIC|\n<!--FAQ-->)', re.S)
WORD = {1: "once", 2: "twice"}
report = []

def m26_refs(tid):
    prim = [q for q in NEW["questions"] if q["paper"] == "M26" and q["topic"] == tid]
    sec = [q for q in NEW["questions"] if q["paper"] == "M26" and tid in q.get("also", [])]
    return prim, sec

def patch_block(m):
    head, tid, body = m.group(1), m.group(2), m.group(3)
    if tid not in cn:
        return m.group(0)
    prim0, sec0 = m26_refs(tid)
    # A. asked count: old stated number + number of M26 questions that have this topic as MAIN topic
    def asked(mm):
        b1, b2 = mm.group(1) or "", mm.group(3) or ""
        w = mm.group(2)
        n_old = {"once": 1, "twice": 2}.get(w) or int(w.split()[0])
        n = n_old + len(prim0)
        return f"Asked {b1}{('once' if n == 1 else 'twice' if n == 2 else str(n) + ' times')}{b2}"
    new_body, k = re.subn(r"Asked (<b>)?(\d+ times|once|twice)(</b>)?", asked, body, count=1)
    # B. Fits line
    prim, sec = m26_refs(tid)
    if prim or sec:
        add = [f"{PAP['M26']} {q['q']} ({q['marks']}M)" for q in prim]
        add += [f"part of {PAP['M26']} {q['q']}" for q in sec]
        def fits(mm):
            txt = mm.group(2).rstrip()
            end = ""
            if txt.endswith("."):
                txt, end = txt[:-1], "."
            return mm.group(1) + txt + "; " + "; ".join(add) + (end or ".") + mm.group(3)
        new_body, kf = re.subn(r'(<p class="lead">Fits:)([^<]*)(</p>)', fits, new_body, count=1)
        if kf == 0:
            report.append(f"{tid}: no Fits line to extend")
    return head + new_body

for u in "3456":
    p = root / "src" / f"unit{u}.html"
    h = p.read_text(encoding="utf-8")
    h = BLK.sub(patch_block, h)
    # revision cards: <div class="rv"><h4>NAME (N×)</h4>
    tnames = NEW["units"][u]["topics"]
    def toks(s):
        return {w for w in re.findall(r"[a-z0-9]{3,}", s.lower())}
    def card(mm):
        name, nold = mm.group(1), int(mm.group(2))
        best = None; bs = 0
        for tid, tn in tnames.items():
            sc = len(toks(name) & toks(tn))
            if sc > bs or (sc == bs and sc > 0 and best and co.get(tid) == nold and co.get(best) != nold):
                best, bs = tid, sc
        if best and co.get(best) == nold:
            return f'<div class="rv"><h4>{name} ({cn[best]}×)</h4>'
        report.append(f"unit{u} rv card '{name} ({nold}x)' not matched (best {best}, old {co.get(best)})")
        return mm.group(0)
    h = re.sub(r'<div class="rv"><h4>([^<(]*?) \((\d+)×\)</h4>', card, h)
    # likely-questions rows: <td class="c">N×</td><td>3.5 (+3.2)</td>
    def row(mm):
        nold, tid = int(mm.group(1)), mm.group(2)
        if tid in cn and co.get(tid) == nold:
            return f'<td class="c">{cn[tid]}×</td><td>{tid}{mm.group(3)}</td>'
        report.append(f"unit{u} table row {tid}: old {nold} vs topic old {co.get(tid)}")
        return mm.group(0)
    h = re.sub(r'<td class="c">(\d+)×</td><td>(\d\.\d+)([^<]*)</td>', row, h)
    h = h.replace("Most likely questions (from 7 papers)", "Most likely questions (from 8 papers)")
    p.write_text(h, encoding="utf-8")
print("\n".join(report) if report else "all matched")
