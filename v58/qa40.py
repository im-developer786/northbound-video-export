import cv2,sys,numpy as np
f,out=sys.argv[1:3];c=cv2.VideoCapture(f);n=int(c.get(7));r=[];k=0;prev=None;st=0;fr=[];bl=[]
for i in range(n):
    ok,im=c.read()
    if not ok:break
    s=cv2.resize(im,(96,54),interpolation=cv2.INTER_AREA).astype(np.int16)
    if s.mean()<8:bl.append(i/30)
    if prev is not None:
        d=np.abs(s-prev).mean();st=st+1 if d<.05 else 0
        if st==20:fr.append(round(i/30,1))
    prev=s
    if i%30==15:
        t=cv2.resize(im,(384,216),interpolation=cv2.INTER_AREA);cv2.putText(t,f'{i//1800}:{i//30%60:02d}',(5,18),0,.55,(0,0,0),4);cv2.putText(t,f'{i//1800}:{i//30%60:02d}',(5,18),0,.55,(0,255,255),1);r.append(t)
print(n,'frames, black',bl[:5],len(bl),'frozen',fr)
for q in range(0,len(r),60):
    g=r[q:q+60]
    while len(g)%6:g.append(g[0]*0)
    cv2.imwrite(f'{out}_{q//60}.jpg',np.vstack([np.hstack(g[i:i+6]) for i in range(0,len(g),6)]),[1,82])
