import re, sys, glob, subprocess, pymupdf
from pathlib import Path
ROOT = Path("C:/Users/AJINKYA/OneDrive/Desktop/end sem")
def blocks(h):
    ks = h.index('<section class="section-break" id="keywords">')
    rs = re.search(r'<section class="revision" id="revision"[^>]*>', h).start()
    ws = h.index('<!--WR-START-->')
    ss = h.index('<h2 class="topic" id="summary">')
    pos = sorted([("S", ss), ("K", ks), ("R", rs), ("W", ws)], key=lambda x: x[1])
    pre = h[:pos[0][1]]
    out = {}
    for i, (name, st) in enumerate(pos):
        en = pos[i+1][1] if i+1 < len(pos) else len(h)
        out[name] = h[st:en].rstrip("\n") + "\n\n"
    return pre, out
def apply(folder, unit, order):
    p = ROOT / folder / "src" / f"unit{unit}.html"
    h = p.read_text(encoding="utf-8")
    pre, b = blocks(h)
    p.write_text(pre + "".join(b[c] for c in order).rstrip("\n") + "\n", encoding="utf-8")
def fill(page):
    pm = page.get_pixmap(dpi=30, colorspace=pymupdf.csGRAY); s = pm.samples; w, h = pm.width, pm.height
    last = 0
    for y in range(int(h*0.93)):
        if min(s[y*w:(y+1)*w]) < 200: last = y
    return last/h
def low_pages(folder, unit):
    d = pymupdf.open(glob.glob(f"{ROOT}/{folder}/*Unit{unit}_Exam_Notes.pdf")[0]); n = len(d)
    faq = next((i for i,p in enumerate(d) if i>0 and p.search_for("FAQ Every PYQ")), None)
    rv = next((i for i,p in enumerate(d) if i>0 and p.search_for("Revision sheet: Unit")), None)
    out = []
    for i, p in enumerate(d):
        if i == 0 or i == n-1 or i == rv or (faq is not None and i == faq-1): continue
        f = fill(p)
        if f < 0.55: out.append((i+1, round(f,2)))
    return out, round(fill(d[rv]),2), rv+1
if __name__ == "__main__":
    folder, unit, orders = sys.argv[1], sys.argv[2], sys.argv[3:]
    for o in orders:
        apply(folder, unit, o)
        subprocess.run(["python", "build_pdf.py", "unit", folder, unit], cwd=ROOT, capture_output=True)
        lows, rf, rp = low_pages(folder, unit)
        print(folder[:8], unit, o, "low pages:", lows, "| revision page", rp, "fill", rf, flush=True)
