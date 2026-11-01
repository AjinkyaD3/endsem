import re, sys, glob, subprocess, math, pymupdf
import os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from tailorder import ROOT, apply, fill
SUB = {"DL":"Deep Learning","ISR":"Information & Storage Retrieval","MC":"Mobile Computing - Ele III","SPM":"Software Project Management","WC":"Wireless Communication - Ele IV"}
ORDER = {"DL5":"SWKR","DL6":"SRKW","ISR3":"KSRW","ISR4":"SWRK","SPM4":"SKWR","SPM5":"SKWR","SPM6":"SRKW","WC6":"SRKW"}
TARGET = 0.64
def build(folder, u): subprocess.run(["python","build_pdf.py","unit",folder,u], cwd=ROOT, capture_output=True)
def set_size(folder, u, size):
    p = ROOT/folder/"src"/f"unit{u}.html"; h = p.read_text(encoding="utf-8")
    h = re.sub(r'<section class="revision" id="revision"[^>]*>', '<section class="revision" id="revision"' + (f' style="font-size:{size:.2f}pt"' if size else '') + '>', h, count=1)
    p.write_text(h, encoding="utf-8")
def measure(folder, u):
    d = pymupdf.open(glob.glob(f"{ROOT}/{folder}/*Unit{u}_Exam_Notes.pdf")[0])
    rv = next(i for i,p in enumerate(d) if i>0 and p.search_for("Revision sheet: Unit"))
    h = (ROOT/folder/"src"/f"unit{u}.html").read_text(encoding="utf-8")
    sec = re.search(r'<section class="revision" id="revision".*?</section>', h, re.S).group(0)
    last = re.sub(r"<[^>]+>","",re.findall(r"<h4>(.*?)</h4>", sec)[-1]).strip()[:20]
    spill = not d[rv].search_for(last)   # last card must be on the sheet's own page
    return rv+1, round(fill(d[rv]),2), spill
only = sys.argv[1:]
for tag, folder in SUB.items():
    for u in "3456":
        key = tag+u
        if only and key not in only: continue
        apply(folder, u, ORDER.get(key, "SKRW"))
        size = 0
        for it in range(4):
            set_size(folder, u, size); build(folder, u)
            pg, f, spill = measure(folder, u)
            base = size or 9.0
            if not spill and 0.60 <= f <= 0.92: break
            if spill: size = base*0.95
            else: size = max(9.0, base*math.sqrt(TARGET/max(f,0.2)))
        print(key, "order", ORDER.get(key,"SKRW"), "font", size or "9 (default)", "| page", pg, "fill", f, "spill", spill, flush=True)
