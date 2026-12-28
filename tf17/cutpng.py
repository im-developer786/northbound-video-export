import cv2,numpy as np
S='/dev/shm/t/png/';O='png/';r=[]
def bgof(a):
    h,w=a.shape[:2];L=a[:,:24].astype(np.float32).mean(1);R=a[:,-24:].astype(np.float32).mean(1);x=np.linspace(0,1,w)[None,:,None];return cv2.GaussianBlur((L[:,None]*(1-x)+R[:,None]*x).astype(np.float32),(0,0),25)
for f,n,th in(('p1_mavic','mavic',30),('p2_fpv','fpv',62),('p3_container','container',12),('p4_generator','gen',52),('p5_car','car',30),('p6_sedan','sedan',52),('p7_pickup','pickup',20),('p8_gloves','gloves',85),('p9_phone','phone',60),('p10_roubles','rub',14)):
    a=cv2.imread(S+f+'.png');h,w=a.shape[:2];d=np.abs(a.astype(np.float32)-bgof(a)).max(2)
    sat=a.max(2).astype(int)-a.min(2).astype(int);s=(d>th).astype(np.uint8)*255
    if n=='rub':s=((sat>16)|((a.astype(np.float32)-bgof(a)).max(2)>9)).astype(np.uint8)*255
    if n in('gen','fpv'):s[sat>60]=255
    if n=='fpv':s=((d>95)|(sat>70)).astype(np.uint8)*255
    if n in('mavic','car','sedan','container','gen'):
        gray=cv2.cvtColor(a,cv2.COLOR_BGR2GRAY);ed=cv2.dilate(cv2.Canny(cv2.GaussianBlur(a,(0,0),1.0),*((12,30) if n=='mavic' else (20,45))),np.ones((3,3),np.uint8))
        T={'mavic':168,'car':95,'sedan':95,'container':150,'gen':85}[n];ok=((gray>T)&(ed==0)&(sat<22)).astype(np.uint8)
        if n!='mavic':ok[:int(h*.55)]=(d[:int(h*.55)]<th).astype(np.uint8)
        nl,lb=cv2.connectedComponents(ok,connectivity=4);ed0=set(np.unique(np.r_[lb[0],lb[-1],lb[:,0],lb[:,-1]]))-{0};bgm=np.isin(lb,list(ed0));s=(~bgm).astype(np.uint8)*255;s=cv2.morphologyEx(s,cv2.MORPH_OPEN,np.ones((7,7),np.uint8))
    KS={'mavic':5,'fpv':5}.get(n,9);s=cv2.morphologyEx(s,cv2.MORPH_CLOSE,np.ones((KS,KS),np.uint8));s=cv2.morphologyEx(s,cv2.MORPH_OPEN,np.ones((5,5),np.uint8))
    cs,_=cv2.findContours(s,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE);k=max(cs,key=cv2.contourArea);A=cv2.contourArea(k);f0=np.zeros((h,w),np.uint8);[cv2.drawContours(f0,[c],-1,255,-1) for c in cs if cv2.contourArea(c)>(.3*A if n=='gloves' else .999*A)]
    ek=9 if n in('mavic','fpv') else 25;core=cv2.erode(f0,np.ones((ek,ek),np.uint8));m=np.full((h,w),cv2.GC_BGD,np.uint8);m[cv2.dilate(f0,np.ones((9,9),np.uint8))>0]=cv2.GC_PR_BGD;m[f0>0]=cv2.GC_PR_FGD;m[core>0]=cv2.GC_FGD
    if n in('mavic','fpv','rub','car','sedan','gen','gloves','phone','container'):m[(f0==0)]=cv2.GC_BGD
    if n in('mavic','fpv','rub','car','sedan','container','gen'):m[f0>0]=cv2.GC_FGD
    m2=cv2.resize(m,None,fx=.5,fy=.5,interpolation=cv2.INTER_NEAREST);cv2.grabCut(cv2.resize(a,None,fx=.5,fy=.5,interpolation=cv2.INTER_AREA),m2,None,np.zeros((1,65)),np.zeros((1,65)),3,cv2.GC_INIT_WITH_MASK)
    g=((m2==1)|(m2==3)).astype(np.uint8)*255;g=cv2.resize(cv2.GaussianBlur(g,(0,0),1.1),(w,h),interpolation=cv2.INTER_CUBIC);g=np.where(g>127,255,0).astype(np.uint8)
    cs,_=cv2.findContours(g,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE);A=max(cv2.contourArea(c) for c in cs);f1=np.zeros((h,w),np.uint8);[cv2.drawContours(f1,[c],-1,255,-1) for c in cs if cv2.contourArea(c)>.02*A]
    f1=cv2.erode(f1,np.ones((5,5),np.uint8));x,y,ww,hh=cv2.boundingRect(f1);g=cv2.GaussianBlur(f1,(0,0),1.2);q=min(1100/max(ww,hh),1);b=np.dstack([a,g])[max(y-12,0):y+hh+12,max(x-12,0):x+ww+12];b=cv2.resize(b,None,fx=q,fy=q,interpolation=cv2.INTER_AREA);cv2.imwrite(O+'c_'+n+'.png',b);r.append((n,b))
t=cv2.imread(S+'p11_table.png');cv2.imwrite(O+'table.jpg',cv2.resize(t,(1920,1080),interpolation=cv2.INTER_AREA),[1,92])
o=[]
for n,b in r:
    al=b[...,3:]/255.;c=(b[...,:3]*al+np.array([60,110,60])*(1-al)).astype(np.uint8);s=390/max(c.shape[:2]);c=cv2.resize(c,None,fx=s,fy=s,interpolation=cv2.INTER_AREA);o.append(cv2.copyMakeBorder(c,0,400-c.shape[0],0,400-c.shape[1],cv2.BORDER_CONSTANT))
cv2.imwrite('/dev/shm/t/sh/cut.jpg',np.vstack([np.hstack(o[:5]),np.hstack(o[5:])]))
