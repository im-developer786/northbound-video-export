import cv2,numpy as np
S='/dev/shm/n/png/';O='/home/claude/northbound-video-export/v56/png/'
def bgof(a):
    h,w=a.shape[:2];L=a[:,:30].astype(np.float32).mean(1);R=a[:,-30:].astype(np.float32).mean(1);x=np.linspace(0,1,w)[None,:,None];return cv2.GaussianBlur((L[:,None]*(1-x)+R[:,None]*x).astype(np.float32),(0,0),25)
r=[]
for n,th in(('p1_f35',14),('p2_il76',9),('p3_abrams',30),('p4_train',45),('p5_drone',22),('p7_soldiers',30)):
    a=cv2.imread(S+n+'.png')
    if a is None:print('bad',n);continue
    h,w=a.shape[:2];d=np.abs(a.astype(np.float32)-bgof(a)).max(2)
    e=cv2.dilate(cv2.Canny(cv2.GaussianBlur(a,(0,0),1.6),22,50),np.ones((5,5),np.uint8)) if n in('p1_f35','p2_il76','p5_drone') else np.zeros((h,w),np.uint8)
    s=((d>th)|(e>0)).astype(np.uint8)*255;s=cv2.morphologyEx(s,cv2.MORPH_CLOSE,np.ones((9,9),np.uint8));s=cv2.morphologyEx(s,cv2.MORPH_OPEN,np.ones((5,5),np.uint8))
    cs,_=cv2.findContours(s,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE);f=np.zeros((h,w),np.uint8);k=max(cs,key=cv2.contourArea);cv2.drawContours(f,[k],-1,255,-1)
    if n in('p1_f35','p2_il76','p5_drone','p3_abrams'):
        core=cv2.erode(f,np.ones((21,21),np.uint8));m=np.full((h,w),cv2.GC_BGD,np.uint8);m[f>0]=cv2.GC_PR_FGD;m[core>0]=cv2.GC_FGD;m2=cv2.resize(m,None,fx=.5,fy=.5,interpolation=cv2.INTER_NEAREST);cv2.grabCut(cv2.resize(a,None,fx=.5,fy=.5),m2,None,np.zeros((1,65)),np.zeros((1,65)),3,cv2.GC_INIT_WITH_MASK)
        g=((m2==1)|(m2==3)).astype(np.uint8)*255;g=cv2.resize(cv2.GaussianBlur(g,(0,0),1.2),(w,h),interpolation=cv2.INTER_CUBIC);g=np.where(g>127,255,0).astype(np.uint8);f=cv2.bitwise_and(g,f)
        c,_=cv2.findContours(f,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE);k=max(c,key=cv2.contourArea);f=np.zeros((h,w),np.uint8);cv2.drawContours(f,[k],-1,255,-1)
    f=cv2.erode(f,np.ones((5,5),np.uint8));x,y,ww,hh=cv2.boundingRect((f>0).astype(np.uint8));g=cv2.GaussianBlur(f,(0,0),1.3)
    q=900/max(ww,hh);p=14;b=np.dstack([a,g])[max(y-p,0):y+hh+p,max(x-p,0):x+ww+p];b=cv2.resize(b,None,fx=q,fy=q,interpolation=cv2.INTER_AREA);cv2.imwrite(O+'c_'+n+'.png',b);print(n,b.shape);r.append(b)
o=[]
for b in r+[cv2.imread('../v55/png/c_p4_drone.png',-1),cv2.imread('../v55/png/c_p5_soldier.png',-1)]:
    al=b[...,3:]/255.;c=(b[...,:3]*al+np.array([40,90,50])*(1-al)).astype(np.uint8);s=520/max(c.shape[:2]);c=cv2.resize(c,None,fx=s,fy=s,interpolation=cv2.INTER_AREA);o.append(cv2.copyMakeBorder(c,0,530-c.shape[0],0,10,cv2.BORDER_CONSTANT))
cv2.imwrite('/dev/shm/n/sh/cut.jpg',np.hstack(o))
