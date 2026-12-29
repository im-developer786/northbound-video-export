"""cut the AI-made objects out of their light grey background -> png/c_*.png"""
import cv2,numpy as np
S='/dev/shm/t/png/';O='png/';r=[]
def bgof(a):
    h,w=a.shape[:2];L=a[:,:20].astype(np.float32).mean(1);R=a[:,-20:].astype(np.float32).mean(1);x=np.linspace(0,1,w)[None,:,None];return cv2.GaussianBlur((L[:,None]*(1-x)+R[:,None]*x).astype(np.float32),(0,0),25)
for f,n,th,mode in(('p1_geran','geran',40,0),('p2_f16','f16',16,1),('p3_eurofighter','euro',26,1),('p4_radar','radar',9,1),('p5_tanker','tanker',62,0),('p6_rescue','rescue',48,0),('p7_ballistic','ball',45,0),('p8_block','block',9,1),('p10_satellite','sat',22,1),('p11_phone','phone',60,0),('p13_seadrone','seadrone',45,0),('p14_tree','tree',45,2),('p15_gepard','gepard',45,0)):
    a=cv2.imread(S+f+'.png');h,w=a.shape[:2];B=bgof(a);d=np.abs(a.astype(np.float32)-B).max(2);sat=a.max(2).astype(int)-a.min(2).astype(int)
    if mode==1:
        # light objects: flood the smooth background from the frame edge, stop at edges
        ed=cv2.dilate(cv2.Canny(cv2.GaussianBlur(a,(0,0),1.0),12,30),np.ones((3,3),np.uint8));ok=((d<th)&(ed==0)).astype(np.uint8)
        nl,lb=cv2.connectedComponents(ok,connectivity=4);e0=set(np.unique(np.r_[lb[0],lb[-1],lb[:,0],lb[:,-1]]))-{0};s=(~np.isin(lb,list(e0))).astype(np.uint8)*255
        s=cv2.morphologyEx(s,cv2.MORPH_OPEN,np.ones((5,5),np.uint8))
        if n=='radar':  # holes between the legs
            hole=((d<14)&(sat<14)).astype(np.uint8)*255;hole[:int(h*.60)]=0;hole=cv2.morphologyEx(hole,cv2.MORPH_OPEN,np.ones((9,9),np.uint8));s[hole>0]=0
    else:s=((d>th)|((sat>40) if mode==2 or n in('tanker','rescue') else False)).astype(np.uint8)*255
    if mode==2:s=((B.max(2)-a.min(2)>60)).astype(np.uint8)*255
    if n=='radar':
        ys=np.where(s[:,int(w*.40):int(w*.60)].max(1)>0)[0][0];cy=int(h*.327);R_=cy-ys;cx=max(np.where(s[y]>0)[0].max() for y in range(cy-40,cy+40))-R_;print('dome',cx,cy,R_,ys);z=np.zeros_like(s);cv2.circle(z,(int(cx),int(cy)),int(R_),255,-1);z[int(h*.492):]=0;s|=z
    if n=='block':s=cv2.morphologyEx(cv2.copyMakeBorder(s,80,80,80,80,cv2.BORDER_CONSTANT),cv2.MORPH_CLOSE,np.ones((31,31),np.uint8))[80:-80,80:-80]
    if mode==0:s=cv2.morphologyEx(s,cv2.MORPH_CLOSE,np.ones((9,9),np.uint8))
    cs,hi=cv2.findContours(s,cv2.RETR_CCOMP if(mode==2 or n=='radar') else cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE);A=max(cv2.contourArea(c) for c in cs);m=np.zeros((h,w),np.uint8)
    for i,c in enumerate(cs):
        if hi[0][i][3]<0 and cv2.contourArea(c)>.02*A:cv2.drawContours(m,[c],-1,255,-1)
    if mode==2 or n=='radar':
        for i,c in enumerate(cs):
            if hi[0][i][3]>=0 and cv2.contourArea(c)>30:cv2.drawContours(m,[c],-1,0,-1)
    m=cv2.erode(m,np.ones((3,3),np.uint8));x,y,ww,hh=cv2.boundingRect(m);g=cv2.GaussianBlur(m,(0,0),1.1);q=min((1500 if n in('block','radar','tree') else 1000)/max(ww,hh),1)
    b=np.dstack([a,g])[max(y-12,0):y+hh+12,max(x-12,0):x+ww+12];b=cv2.resize(b,None,fx=q,fy=q,interpolation=cv2.INTER_AREA);cv2.imwrite(O+'c_'+n+'.png',b);r.append((n,b));print(n,b.shape)
for f,n in(('raw/thumbnailA','doorbg'),('raw/thumbnailB','radarbg'),('png/p12_list','paper')):cv2.imwrite(O+n+'.jpg',cv2.resize(cv2.imread('/dev/shm/t/'+f+'.png'),(1920,1080),interpolation=cv2.INTER_AREA),[1,93])
o=[]
for n,b in r:
    al=b[...,3:]/255.;c=(b[...,:3]*al+np.array([60,130,40])*(1-al)).astype(np.uint8);s=390/max(c.shape[:2]);c=cv2.resize(c,None,fx=s,fy=s,interpolation=cv2.INTER_AREA);o.append(cv2.copyMakeBorder(c,0,400-c.shape[0],0,400-c.shape[1],cv2.BORDER_CONSTANT))
while len(o)%5:o.append(o[0]*0)
cv2.imwrite('/dev/shm/t/sh/cut.jpg',np.vstack([np.hstack(o[i:i+5]) for i in range(0,len(o),5)]))
