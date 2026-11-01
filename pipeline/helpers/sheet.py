import sys,glob,os,pymupdf
d=sys.argv[1]; out=sys.argv[2]; cols=int(sys.argv[3])
fs=sorted(glob.glob(os.path.join(d,'*.png')))
pix=[pymupdf.Pixmap(f) for f in fs]
w=pix[0].width; h=pix[0].height
sc=0.42
tw=int(w*sc); th=int(h*sc)
rows=(len(pix)+cols-1)//cols
doc=pymupdf.open(); page=doc.new_page(width=cols*tw,height=rows*th)
for i,f in enumerate(fs):
    r=pymupdf.Rect((i%cols)*tw,(i//cols)*th,(i%cols+1)*tw,(i//cols+1)*th)
    page.insert_image(r,filename=f)
page.get_pixmap(dpi=72).save(out)
print(len(fs),cols*tw,rows*th)
