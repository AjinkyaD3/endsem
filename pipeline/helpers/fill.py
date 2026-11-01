import sys,glob,pymupdf
for i,f in enumerate(sorted(glob.glob(sys.argv[1]+'/*.png')),1):
    p=pymupdf.Pixmap(f); s=p.samples; w,h,n=p.width,p.height,p.n
    last=0
    for y in range(int(h*0.93)):
        row=s[y*w*n:(y+1)*w*n]
        if row.count(255)<len(row)-30*n: last=y
    print(i,round(last/h,2),end=' | ')
