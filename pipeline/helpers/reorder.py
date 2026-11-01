"""Reorder topic blocks of each unit by the build's ranking and renumber figures in order of appearance.
usage: python -I reorder.py "<subject dir>" [--dry]
New-topic blocks: put them in src/new_<tid>.html (full block incl. comment, TOPIC marker, hr topic-end).
"""
import json, re, sys, shutil
from pathlib import Path

root = Path(sys.argv[1]); dry = "--dry" in sys.argv
J = json.loads((root / "questions.json").read_text(encoding="utf-8"))
qs = J["questions"]

def ranking(u):
    rows = []
    for idx, tid in enumerate(J["units"][u]["topics"]):
        prim = [q for q in qs if q["topic"] == tid]
        sec = [q for q in qs if tid in q.get("also", [])]
        rows.append((tid, len(prim) + len(sec), len({q["paper"] for q in prim + sec}), idx))
    rows.sort(key=lambda r: (-r[1], -r[2], r[3]))
    return [r[0] for r in rows]

HR = '<hr class="topic-end">\n'
BLK = re.compile(r'<!-- =+ ([0-9.]+) -->\n<!--TOPIC \1-->.*?(?:<hr class="topic-end">\n|(?=\n<!--FAQ-->))', re.S)
FIG = re.compile(r'<figcaption><b>Fig (\d+)\.(\d+)</b>')
state = {}
for u in "3456":
    main = (root / "src" / f"unit{u}.html").read_text(encoding="utf-8")
    ms = list(BLK.finditer(main))
    prefix = main[:ms[0].start()]
    suffix = main[ms[-1].end():]
    blocks = {m.group(1): (m.group(0) if m.group(0).endswith(HR) else m.group(0).rstrip("\n") + "\n" + HR) for m in ms}
    for tid in J["units"][u]["topics"]:
        if tid not in blocks:
            f = root / "src" / f"new_{tid}.html"
            if f.exists():
                blocks[tid] = f.read_text(encoding="utf-8").rstrip("\n") + "\n"
            else:
                print("  MISSING BLOCK", tid)
    order = [t for t in ranking(u) if t in blocks]
    parts = [blocks[t] for t in order]
    if parts[-1].endswith(HR):
        parts[-1] = parts[-1][:-len(HR)]
    new_main = prefix + "\n".join(parts) + suffix
    sp = root / "src" / f"supp{u}.html"
    supp = sp.read_text(encoding="utf-8") if sp.exists() else ""
    state[u] = [new_main, supp, order]

# figure mapping per unit (document order = main topics then supplement)
maps = {}
for u in "3456":
    new_main, supp, order = state[u]
    olds = [(int(a), int(b)) for a, b in FIG.findall(new_main + supp) if a == u]
    seen = []
    for o in olds:
        if o not in seen:
            seen.append(o)
    maps[u] = {o: i + 1 for i, o in enumerate(seen)}
    if len(seen) != len(olds):
        print("  WARN duplicate captions in unit", u)

REF = re.compile(r'\bFig (\d+)\.(\d+)\b')
def fix(text):
    def cb(m):
        p, n = m.group(1), int(m.group(2))
        if p in maps and (int(p), n) in maps[p]:
            return f"Fig {p}.{maps[p][(int(p), n)]}"
        return m.group(0)
    text = REF.sub(cb, text)
    # "Figures to practise" bare numbers
    def figlist(m):
        items = [i.strip() for i in m.group(2).split("·")]
        out = []
        for it in items:
            mm = re.match(r'(\d+)\.(\d+)\b(.*)', it)
            if mm and mm.group(1) in maps and (int(mm.group(1)), int(mm.group(2))) in maps[mm.group(1)]:
                out.append((maps[mm.group(1)][(int(mm.group(1)), int(mm.group(2)))], mm.group(1), mm.group(3)))
            else:
                out.append((999, "", it))
        out.sort()
        return m.group(1) + " · ".join((f"{p}.{n}{rest}" if p else rest) for n, p, rest in out) + m.group(3)
    text = re.sub(r'(<h4>Figures to practise</h4><ul><li>)(.*?)(</li>)', figlist, text, flags=re.S)
    return text

for u in "3456":
    new_main, supp, order = state[u]
    new_main, supp = fix(new_main), fix(supp)
    changed = sum(1 for k, v in maps[u].items() if k[1] != v)
    print(f"unit {u}: order {order}; figures {len(maps[u])}, renumbered {changed}")
    if not dry:
        for name, txt in ((f"unit{u}.html", new_main), (f"supp{u}.html", supp)):
            p = root / "src" / name
            if name.startswith("supp") and not p.exists():
                continue
            bak = root / "src" / (name + ".before_m26")
            if not bak.exists() and p.exists():
                shutil.copy(p, bak)
            p.write_text(txt, encoding="utf-8")
