import sys,pymupdf,re
pdf,out=sys.argv[1],sys.argv[2]
d=pymupdf.open(pdf); crops=[]; seen=set()
for pn,pg in enumerate(d):
    for b in pg.get_text("blocks"):
        t=b[4].strip()
        m=re.match(r'Fig (\d+\.\d+)\s',t)
        if m and m.group(1) not in seen and len(t)<260 and b[0]<200:
            seen.add(m.group(1))
            r=pymupdf.Rect(20,max(0,b[1]-215),pg.rect.width-20,b[3]+4)
            crops.append((m.group(1),pg.get_pixmap(clip=r,dpi=110)))
print([c[0] for c in crops])
W=max(c[1].width for c in crops)
doc=pymupdf.open()
for i in range(0,len(crops),3):
    grp=crops[i:i+3]; H=sum(c[1].height for c in grp)
    pg=doc.new_page(width=W,height=H); y=0
    for t,px in grp:
        pg.insert_image(pymupdf.Rect(0,y,px.width,y+px.height),pixmap=px); y+=px.height
for i,pg in enumerate(doc): pg.get_pixmap(dpi=72).save(f"{out}_{i}.png")
print(len(doc))
