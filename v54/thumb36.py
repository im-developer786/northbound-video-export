import cv2,numpy as np
from PIL import Image,ImageDraw,ImageFont,ImageOps
A=cv2.cvtColor(np.array(ImageOps.exif_transpose(Image.open('/mnt/user-data/uploads/d5bcf7c4-image.jpg')).convert('RGB')),cv2.COLOR_RGB2BGR);h,w=A.shape[:2];print(w,h);k=w/2576
# inner edge of the red frame
g=A.astype(int);red=(g[...,2]>200)&(g[...,1]<60)&(g[...,0]<60)
row=red[int(500*k)];xs=np.where(row)[0];x0=xs[xs<w/2].max()+3;x1=xs[xs>w/2].min()-3;col=red[:,int(1288*k)];ys=np.where(col)[0];y0=ys[ys<h*.4].max()+3;y1=ys[(ys>h*.5)&(ys<h*.75)].min()-3;print(x0,y0,x1,y1)
P=A[y0:y1,x0:x1];ph,pw=P.shape[:2]
# shoulders in front of the picture: dark suit joined to the lower corners
gr=cv2.cvtColor(P,cv2.COLOR_BGR2GRAY);d=(cv2.GaussianBlur(gr,(0,0),1.2)<105).astype(np.uint8);d[:int(ph*.70)]=0;d=cv2.morphologyEx(d,cv2.MORPH_OPEN,np.ones((5,5),np.uint8));n,L=cv2.connectedComponents(d);m=np.zeros((ph,pw),np.uint8)
for x,y in((4,ph-6),(pw-5,ph-6)):
    if L[y,x]:m[L==L[y,x]]=255
m=cv2.morphologyEx(m,cv2.MORPH_CLOSE,np.ones((15,15),np.uint8));m=cv2.GaussianBlur(cv2.dilate(m,np.ones((3,3),np.uint8)),(0,0),1.3);a=m[...,None]/255.
R=cv2.imread('/dev/shm/th/r1.jpg');rh,rw=R.shape[:2];cw=int(rw*.45);ch=int(cw*ph/pw);cx,cy=int(rw*.545),int(rh*.475);X=min(max(cx-cw//2,0),rw-cw);Y=min(max(cy-ch//2,0),rh-ch)
N=cv2.resize(R[Y:Y+ch,X:X+cw],(pw,ph),interpolation=cv2.INTER_AREA if cw>pw else cv2.INTER_CUBIC);N=cv2.addWeighted(N,1.25,cv2.GaussianBlur(N,(0,0),3*k),-.25,0);N=cv2.convertScaleAbs(N,alpha=1.12,beta=4)
N[:5]=N[-5:]=(4,4,250);N[:,:5]=N[:,-5:]=(4,4,250);A[y0:y1,x0:x1]=(P*a+N*(1-a)).astype(np.uint8)
# red tag: the news is three days old, so no BREAKING
T=(int(30*k),int(1088*k),int(612*k),int(1184*k));A[T[1]:T[3],T[0]:T[2]]=np.median(A[int(1130*k):int(1140*k),int(8*k):int(60*k)].reshape(-1,3),0)
I=Image.fromarray(cv2.cvtColor(A,cv2.COLOR_BGR2RGB));D=ImageDraw.Draw(I);s=int(100*k)
import glob,sys
F=sys.argv[1];t='INSIDE NATO'
while True:
    f=ImageFont.truetype(F,s);b=D.textbbox((0,0),t,font=f)
    if b[2]-b[0]<560*k:break
    s-=2
D.text(((T[0]+T[2])/2-(b[0]+b[2])/2,1135*k-(b[1]+b[3])/2),t,font=f,fill=(255,255,255))
I=I.resize((1920,1080),Image.LANCZOS) if abs(w/h-16/9)<.02 else I;I.save('/dev/shm/th/Northbound_36_Thumbnail.jpg',quality=93);print(I.size);I.resize((336,189),Image.LANCZOS).save('/dev/shm/th/small.png')
