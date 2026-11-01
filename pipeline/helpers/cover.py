import re, json, sys, glob, os, collections
S = sys.argv[1]; ROOT = sys.argv[2]
SUBJ = {"DL":"Deep Learning","ISR":"Information & Storage Retrieval","MC":"Mobile Computing - Ele III","SPM":"Software Project Management","WC":"Wireless Communication - Ele IV"}
MON = {"Nov_Dec":"N","May_Jun":"M"}
def code(fn):
    m = re.match(r"(Nov_Dec|May_Jun)_(\d{4})", fn); return MON[m.group(1)]+m.group(2)[2:]
NOISE = re.compile(r"^(CEGP|\d+\.\d+\.\d+\.\d+|P\.T\.O|\[\d{4}\]-\d+|PA-|SEAT|\*\s*\*|Total No)")
def parse_paper(path):
    txt = open(path, encoding="utf-8", errors="replace").read()
    lines = [l.strip() for l in txt.splitlines() if l.strip() and not NOISE.match(l.strip()) and not re.fullmatch(r"\d", l.strip())]
    # start at Q1
    i0 = next(i for i,l in enumerate(lines) if re.match(r"Q\s*1\s*\)", l))
    lines = lines[i0:]
    items=[]; curq=None
    for l in lines:
        m = re.match(r"Q\s*(\d)\s*\)\s*(?:([a-d])\)\s*)?(.*)", l)
        if m:
            curq=m.group(1); part=m.group(2) or ""; items.append([curq,part,m.group(3)]); continue
        m = re.match(r"([a-d])\)\s*(.*)", l)
        if m and curq and items and items[-1][1] and ord(m.group(1))>ord(items[-1][1]) or (m and curq and items and items[-1][1]=="" and False):
            items.append([curq,m.group(1),m.group(2)]); continue
        if items: items[-1][2]+=" "+l
    out={}
    for q,p,t in items:
        marks=[int(x) for x in re.findall(r"\[(\d{1,2})\]",t)]
        out[f"Q{q} {p}".strip()] = (sum(marks), len(marks), t)
    return out
rep=[]
for tag,folder in SUBJ.items():
    if len(sys.argv)>3 and tag not in sys.argv[3:]: continue
    d=os.path.join(ROOT,folder)
    J=json.load(open(os.path.join(d,"questions.json"),encoding="utf-8"))
    jq={}
    for q in J["questions"]: jq.setdefault((q["paper"],q["q"]),[]).append(q)
    print(f"\n===== {tag} ({folder}): json questions={len(J['questions'])}, papers={list(J['papers'])}")
    pp={}
    for f in sorted(glob.glob(f"{S}/{tag}/papers/*.raw.txt")):
        c=code(os.path.basename(f)); pp[c]=parse_paper(f)
    tot=0
    for c,items in pp.items():
        n=len(items); tot+=n
        print(f"  paper {c}: parsed {n} sub-questions, marks sum={sum(v[0] for v in items.values())}, missing-marks={[k for k,v in items.items() if v[1]==0]}")
    print("  total parsed:",tot)
    # compare
    pset={(c,k) for c,items in pp.items() for k in items}
    jset=set(jq)
    print("  in papers not in json:",sorted(pset-jset))
    print("  in json not in papers:",sorted(jset-pset))
    mm=[]
    for (c,k) in sorted(pset&jset):
        pm=pp[c][k][0]; jm=sum(x["marks"] for x in jq[(c,k)])
        if pm!=jm: mm.append((c,k,pm,jm))
    print("  mark mismatches paper vs json:",mm)
    dup=[k for k,v in jq.items() if len(v)>1]; print("  json duplicate keys:",dup)
    # notes FAQ parse
    uq=collections.defaultdict(dict)
    for u in "3456":
        nf=glob.glob(f"{S}/{tag}/notes/*Unit{u}_*.txt")[0]
        t=open(nf,encoding="utf-8").read()
        a=t.find("FAQ Every PYQ"); 
        if a<0: a=t.find("FAQ"); 
        b=t.find("Chapter summary",a)
        faq=t[a:b]
        refs=re.findall(r"(Nov/Dec|May/Jun) (\d{4})\s+Q\s?(\d)\s*([a-d])?\s*\[(\d+)M\]",faq)
        for mo,yr,q,p,mk in refs:
            c=("N" if mo=="Nov/Dec" else "M")+yr[2:]
            uq[u][(c,f"Q{q} {p}".strip())]=int(mk)
    allfaq={}
    for u,dct in uq.items():
        for k,v in dct.items(): allfaq.setdefault(k,[]).append((u,v))
    cnt={u:len(d) for u,d in uq.items()}
    print("  FAQ refs per unit (notes):",cnt," total unique:",len(allfaq))
    jcnt=collections.Counter()
    for q in J["questions"]:
        jcnt[q["q"][1]] += 0
    # unit from json topic
    ju=collections.defaultdict(set)
    for q in J["questions"]: ju[q["topic"].split(".")[0]].add((q["paper"],q["q"]))
    print("  json per unit:",{u:len(s) for u,s in sorted(ju.items())})
    for u in "3456":
        s=set(uq[u]); print(f"   unit {u}: FAQ-not-json {sorted(s-ju[u])}  json-not-FAQ {sorted(ju[u]-s)}")
    # marks vs paper
    bad=[(k,v,pp[k[0]][k[1]][0]) for k,vs in allfaq.items() for u,v in vs if k[0] in pp and k[1] in pp[k[0]] and pp[k[0]][k[1]][0]!=v]
    print("  FAQ mark mismatches vs paper:",bad)
    miss=sorted(pset-set(allfaq)); print("  in papers but not in any notes FAQ:",miss)
    extra=sorted(set(allfaq)-pset); print("  in notes FAQ but not in papers:",extra)
    multi=[(k,[u for u,_ in v]) for k,v in allfaq.items() if len(v)>1]; print("  listed in >1 unit:",multi)
    # unit by Q number
    byq=collections.Counter()
    for c,items in pp.items():
        for k in items:
            qn=int(k[1]); byq[{1:"3",2:"3",3:"4",4:"4",5:"5",6:"5",7:"6",8:"6"}[qn]]+=1
    print("  paper-derived per unit (Q-number mapping):",dict(sorted(byq.items())))
    # unit header numbers printed in notes
    for u in "3456":
        nf=glob.glob(f"{S}/{tag}/notes/*Unit{u}_*.txt")[0]
        head=open(nf,encoding="utf-8").read()[:1500]
        m=re.search(r"All (\d+) questions of this unit",open(nf,encoding="utf-8").read())
        print(f"   unit {u} header: {m.group(0) if m else None}")
