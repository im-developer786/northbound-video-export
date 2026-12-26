import cv2,numpy as np
S='/dev/shm/n/png/';O='/home/claude/northbound-video-export/v54/png/'
for n in('p1_kh101','p2_hornet','p3_amraam','p4_tu95','p5_gripen','p1_kh101_side','p2_hornet_side'):
    a=cv2.imread(S+n+'.png');h,w=a.shape[:2];m=np.full((h,w),cv2.GC_PR_BGD,np.uint8)
    bg=cv2.GaussianBlur(np.dstack([np.linspace(0,1,w)[None,:]*(a[:,-8:].mean(1)[:,None,c]-a[:,:8].mean(1)[:,None,c])+a[:,:8].mean(1)[:,None,c] for c in range(3)]).astype(np.float32),(0,0),25)
    d=np.abs(a.astype(np.float32)-bg).max(2);e=cv2.dilate(cv2.Canny(cv2.GaussianBlur(a,(0,0),1.4),14,36),np.ones((5,5),np.uint8))
    s=((d>9)|(e>0)).astype(np.uint8)*255;s=cv2.morphologyEx(s,cv2.MORPH_CLOSE,np.ones((13,13),np.uint8))
    cs,_=cv2.findContours(s,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE);k=max(cs,key=cv2.contourArea);f=np.zeros((h,w),np.uint8);cv2.drawContours(f,[k],-1,255,-1)
    x,y,ww,hh=cv2.boundingRect(k);r=900/max(ww,hh);p=14
    core=cv2.erode(f,np.ones((15,15),np.uint8));m[:]=cv2.GC_BGD;m[f>0]=cv2.GC_PR_FGD;m[core>0]=cv2.GC_FGD
    q=.5;m2=cv2.resize(m,None,fx=q,fy=q,interpolation=cv2.INTER_NEAREST);cv2.grabCut(cv2.resize(a,None,fx=q,fy=q),m2,None,np.zeros((1,65)),np.zeros((1,65)),4,cv2.GC_INIT_WITH_MASK)
    g=((m2==1)|(m2==3)).astype(np.uint8)*255;g=cv2.resize(cv2.GaussianBlur(g,(0,0),1.2),(w,h),interpolation=cv2.INTER_CUBIC);g=np.where(g>127,255,0).astype(np.uint8);g=cv2.erode(cv2.bitwise_and(g,f),np.ones((3,3),np.uint8));g=cv2.GaussianBlur(g,(0,0),1.3)
    b=np.dstack([a,g])[max(y-p,0):y+hh+p,max(x-p,0):x+ww+p];b=cv2.resize(b,None,fx=r,fy=r,interpolation=cv2.INTER_AREA);cv2.imwrite(O+'c_'+n+'.png',b);print(n,b.shape)
r=[]
for n in('p1_kh101','p2_hornet','p3_amraam','p4_tu95','p5_gripen','p1_kh101_side','p2_hornet_side'):
    b=cv2.imread(O+'c_'+n+'.png',-1);al=b[...,3:]/255.;c=(b[...,:3]*al+np.array([40,90,50])*(1-al)).astype(np.uint8);s=460/max(c.shape[:2]);c=cv2.resize(c,None,fx=s,fy=s);r.append(cv2.copyMakeBorder(c,0,470-c.shape[0],0,470-c.shape[1],cv2.BORDER_CONSTANT))
cv2.imwrite('/dev/shm/n/sh/cut.jpg',np.vstack([np.hstack(r[:4]),np.hstack(r[4:]+[r[0]*0])]))
