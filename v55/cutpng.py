import cv2,numpy as np
S='/dev/shm/n/png/';O='/home/claude/northbound-video-export/v55/png/'
def bgof(a):
    # smooth background from the empty edge strips
    h,w=a.shape[:2];L=a[:,:60].astype(np.float32).mean(1);R=a[:,-60:].astype(np.float32).mean(1);x=np.linspace(0,1,w)[None,:,None];return cv2.GaussianBlur((L[:,None]*(1-x)+R[:,None]*x).astype(np.float32),(0,0),25)
for n in('p1_truck','p2_plane','p3_train','p4_drone','p5_soldier','p6_tower'):
    a=cv2.imread(S+n+'.png');h,w=a.shape[:2];d=np.abs(a.astype(np.float32)-bgof(a)).max(2)
    if n=='p6_tower':
        g=np.clip((d-14)/34,0,1);g[:int(h*.0)]=0;g=(g*255).astype(np.uint8);z=cv2.dilate(g,np.ones((25,25),np.uint8));c,_=cv2.findContours((z>90).astype(np.uint8),cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE);k=max(c,key=cv2.contourArea);m=np.zeros((h,w),np.uint8);cv2.drawContours(m,[k],-1,255,-1);g=cv2.bitwise_and(g,m)
        x,y,ww,hh=cv2.boundingRect((g>60).astype(np.uint8))
    else:
        e=cv2.dilate(cv2.Canny(cv2.GaussianBlur(a,(0,0),1.4),18,44),np.ones((5,5),np.uint8));lum=a.max(2).astype(np.float32);B=bgof(a).max(2)
        if n=='p1_truck':s=(lum<118).astype(np.uint8)*255
        elif n=='p5_soldier':s=(lum<112).astype(np.uint8)*255
        elif n=='p2_plane':s=((lum>B+13)|(lum<B-75)).astype(np.uint8)*255
        elif n=='p3_train':s=((d>14)|(e>0)).astype(np.uint8)*255
        else:s=((d>16)|(e>0)).astype(np.uint8)*255
        s=cv2.morphologyEx(s,cv2.MORPH_CLOSE,np.ones((7,7) if n!='p5_soldier' else (11,11),np.uint8))
        cs,_=cv2.findContours(s,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE);k=max(cs,key=cv2.contourArea);f=np.zeros((h,w),np.uint8);cv2.drawContours(f,[k],-1,255,-1)
        core=cv2.erode(f,np.ones((17,17),np.uint8));m=np.full((h,w),cv2.GC_BGD,np.uint8);m[f>0]=cv2.GC_PR_FGD;m[core>0]=cv2.GC_FGD
        g=cv2.erode(f,np.ones((3,3),np.uint8))
        if n not in('p3_train','p4_drone'):pass
        m2=cv2.resize(m,None,fx=.5,fy=.5,interpolation=cv2.INTER_NEAREST);n in('p3_train','p4_drone') and cv2.grabCut(cv2.resize(a,None,fx=.5,fy=.5),m2,None,np.zeros((1,65)),np.zeros((1,65)),4,cv2.GC_INIT_WITH_MASK)
        if n in('p3_train','p4_drone'):
            g=((m2==1)|(m2==3)).astype(np.uint8)*255;g=cv2.resize(cv2.GaussianBlur(g,(0,0),1.2),(w,h),interpolation=cv2.INTER_CUBIC);g=np.where(g>127,255,0).astype(np.uint8);g=cv2.erode(cv2.bitwise_and(g,f),np.ones((3,3),np.uint8))
        c,_=cv2.findContours(g,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE);k=max(c,key=cv2.contourArea);t=np.zeros_like(g);cv2.drawContours(t,[k],-1,255,-1);g=cv2.GaussianBlur(cv2.bitwise_and(g,t),(0,0),1.3);x,y,ww,hh=cv2.boundingRect(k)
    r=900/max(ww,hh);p=14;b=np.dstack([a,g])[max(y-p,0):y+hh+p,max(x-p,0):x+ww+p];b=cv2.resize(b,None,fx=r,fy=r,interpolation=cv2.INTER_AREA);cv2.imwrite(O+'c_'+n+'.png',b);print(n,b.shape)
r=[]
for n in('p1_truck','p2_plane','p3_train','p4_drone','p5_soldier','p6_tower','p1_kh101'):
    b=cv2.imread(O+'c_'+n+'.png',-1);al=b[...,3:]/255.;c=(b[...,:3]*al+np.array([40,90,50])*(1-al)).astype(np.uint8);s=620/max(c.shape[:2]);c=cv2.resize(c,None,fx=s,fy=s,interpolation=cv2.INTER_AREA);r.append(cv2.copyMakeBorder(c,0,630-c.shape[0],0,460-c.shape[1] if c.shape[1]<460 else 0,cv2.BORDER_CONSTANT))
cv2.imwrite('/dev/shm/n/sh/cut.jpg',np.hstack(r))
