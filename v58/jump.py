# clip lengths and cuts hidden inside a clip -> dur.json {name:[start,end]}
import cv2,glob,json,os,numpy as np
R={}
for f in sorted(glob.glob('/dev/shm/n/c/*.mp4')):
    c=cv2.VideoCapture(f);p=None;d=[];fr=0
    while 1:
        ok,im=c.read()
        if not ok:break
        g=cv2.resize(im,(96,54),interpolation=cv2.INTER_AREA).astype(np.int16)
        if p is not None:d.append(np.abs(g-p).mean())
        p=g;fr+=1
    d=np.array(d);m=np.median(d) if len(d) else 0;j=[i+1 for i,v in enumerate(d) if v>14 and v>4*max(m,1)]
    a,b=0,fr
    # longest run without a jump
    e=[0]+j+[fr];k=max(range(len(e)-1),key=lambda i:e[i+1]-e[i]);a,b=e[k],e[k+1]
    n=os.path.basename(f)[:-4];R[n]=[round((a+(1 if a else 0))/30,2),round((b-(1 if b<fr else 0))/30-.03,2)]
    if j:print(n,'frames',fr,'jumps',j,'->',R[n])
R.update({k:v for k,v in dict(st1=[0,3.1],st2=[0,6.9],st3=[0,3.9],st4=[0,3.25],br3=[.05,2.7],rd1=[.4,3.57],rd8=[0,3.1],tm8=[.1,1.87],he12=[2.0,5.9],tm5=[0,3.4],sh1=[1.0,7.9]).items() if k in R});json.dump(R,open('dur.json','w'));print(len(R))
