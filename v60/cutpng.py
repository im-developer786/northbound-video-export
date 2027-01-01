import cv2,numpy as np
S='/dev/shm/n/png/';O='/home/claude/northbound-video-export/v60/png/';r=[]
for n in('p1_su34','p2_su34burnt','p3_glidebomb','p4_neptune','p5_cruiser','p6_drone','p7_pantsir','p8_shelter'):
    a=cv2.imread(S+n+'.png');h,w=a.shape[:2];b=a.astype(np.float32);yy,xx=np.mgrid[0:h,0:w]/np.float32(h);e=np.zeros((h,w),bool);m_=40;e[:m_]=e[-m_:]=1;e[:,:m_]=e[:,-m_:]=1
    A=lambda x,y:np.stack([np.ones_like(x),x,y,x*x,y*y,x*y],-1);C=np.linalg.lstsq(A(xx[e],yy[e]),b[e],rcond=None)[0];bg=A(xx,yy)@C
    d=np.abs(b-bg).max(-1);sat=np.abs((b-bg)-(b-bg).mean(-1,keepdims=True)).max(-1);ed=cv2.dilate(cv2.Canny(cv2.GaussianBlur(a,(0,0),1.8),18,45),np.ones((5,5),np.uint8));th=16 if n in('p1_drone','p8_missile','p5_ferry') else 34
    s=((d>th)|(ed>0)).astype(np.uint8)*255;s=cv2.morphologyEx(s,cv2.MORPH_CLOSE,np.ones((11,11),np.uint8));s=cv2.morphologyEx(s,cv2.MORPH_OPEN,np.ones((5,5),np.uint8));cs,_=cv2.findContours(s,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE);k=max(cs,key=cv2.contourArea);f=np.zeros((h,w),np.uint8);cv2.drawContours(f,[k],-1,255,-1)
    core=cv2.erode(f,np.ones((25,25),np.uint8));m=np.full((h,w),cv2.GC_BGD,np.uint8);m[f>0]=cv2.GC_PR_FGD;m[core>0]=cv2.GC_FGD;m2=cv2.resize(m,None,fx=.5,fy=.5,interpolation=cv2.INTER_NEAREST);cv2.grabCut(cv2.resize(a,None,fx=.5,fy=.5),m2,None,np.zeros((1,65)),np.zeros((1,65)),3,cv2.GC_INIT_WITH_MASK)
    g=((m2==1)|(m2==3)).astype(np.uint8)*255;g=cv2.resize(cv2.GaussianBlur(g,(0,0),1.2),(w,h),interpolation=cv2.INTER_CUBIC);g=np.where(g>127,255,0).astype(np.uint8);c,_=cv2.findContours(g,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE);k=max(c,key=cv2.contourArea);f=np.zeros((h,w),np.uint8);cv2.drawContours(f,[k],-1,255,-1)
    f=cv2.erode(f,np.ones((5,5),np.uint8));x,y,ww,hh=cv2.boundingRect(f);g=cv2.GaussianBlur(f,(0,0),1.3);q=900/max(ww,hh);p=14;o=cv2.resize(np.dstack([a,g])[max(y-p,0):y+hh+p,max(x-p,0):x+ww+p],None,fx=q,fy=q,interpolation=cv2.INTER_AREA);cv2.imwrite(O+'c_n_'+n[n.index('_')+1:]+'.png',o);r.append(o)
t=[]
for b in r:
    al=b[...,3:]/255.;c=(b[...,:3]*al+np.array([60,110,50])*(1-al)).astype(np.uint8);t.append(cv2.copyMakeBorder(c,0,960-c.shape[0],0,14,cv2.BORDER_CONSTANT))
cv2.imwrite('/dev/shm/n/sh/cut.jpg',cv2.resize(np.hstack(t),None,fx=.5,fy=.5,interpolation=cv2.INTER_AREA))
