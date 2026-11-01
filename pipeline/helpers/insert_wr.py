import importlib.util, re, sys
from pathlib import Path
ROOT = Path("C:/Users/AJINKYA/OneDrive/Desktop/end sem")
S = Path(sys.argv[1])
MAP = {"Deep Learning": "dl", "Information & Storage Retrieval": "isr", "Mobile Computing - Ele III": "mc",
       "Software Project Management": "spm", "Wireless Communication - Ele IV": "wc"}
def load(name):
    spec = importlib.util.spec_from_file_location(name, S / "content" / f"{name}.py")
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m.DATA
for folder, key in MAP.items():
    data = load(key)
    for u in "3456":
        d = data[u]
        p = ROOT / folder / "src" / f"unit{u}.html"
        t = p.read_text(encoding="utf-8")
        t = re.sub(r"<!--WR-START-->.*?<!--WR-END-->\s*", "", t, flags=re.S)
        aids = "".join(f"<li>{x}</li>" for x in d["aids"])
        sk = "".join(f"<li>{x}</li>" for x in d["sketch"])
        ans = ""
        for title, marks, body in d["answers"]:
            ans += f'<div class="answer"><div class="ah">Q: {title} <span class="mk">{marks}</span></div><div class="ab">{body}</div></div>\n'
        block = f'''<!--WR-START-->
<section class="section-break" id="writeready">
<h2 class="topic"><span class="tno">&#9998;</span>Memory aids, 30-second sketches and write-ready answers</h2>
<p class="muted">Short tricks to remember the points, quick drawing recipes, and finished answers for the two most-asked questions of this unit. Use the answers as a model: keep the same order of headings, figure, formulas and example.</p>
<div class="cols2">
<div class="pc use"><h4>Memory aids and tricks</h4><ul>{aids}</ul></div>
<div class="pc good"><h4>30-second sketches</h4><ul>{sk}</ul></div>
</div>
<h3>Write-ready answers</h3>
{ans}</section>
<!--WR-END-->
'''
        t = t.rstrip("\n") + "\n\n" + block
        p.write_text(t, encoding="utf-8")
        print(folder[:10], "unit", u, "ok", len(d["answers"]), "answers")
