# extra clip for episode 36: the aircraft near Porvoo (goes in at 7:55.7)
import sys,json,subprocess,cv2,numpy as np
import nb36 as N
from scenes36 import *
D=30.27
for e in json.load(open('cuts/D.json')):N.CP[e['name']]=e['cap']
TR=smooth([(27.6,59.87),(26.6,59.90),(25.9,59.955),(25.2,59.955),(24.6,59.86),(23.4,59.70)],300,16)
def con(g,c,f,t,lab=None,dy=84):
    p,_=at(c.pts(TR),f);x,y=p;g.c.new_path();g.c.arc(x,y,12,0,7);g.c.set_source_rgba(*RUC,1);g.c.fill();ring(g,x,y,9 if t>.5 else t+.3,RUC,40)
    if lab:pillL(g,lab,x+20,y+dy,RUC,fa(t-.4))
def x_id(t,d):
    c=Cam(*lerp((25.9,60.02,8.75),(25.75,60.03,8.95),t/d));im=ground(c);f=.30+.05*t;im=glow(im,c.pts(TR),(60,60,255),f,5,.9);g=fin(im);con(g,c,f,t,'SUSPECTED: RUSSIAN AN-124');x,y=c.pt(25.66,60.39);pinL(g,x,y,'PORVOO',9,YL,-54);return g.out()
def x_two(t,d):
    c=Cam(*lerp((25.6,60.04,9.15),(25.55,60.05,9.3),t/d));im=ground(c);f=.42+.17*t/d;q=c.pts(TR);im=glow(im,q,(60,60,255),f,5,.9);im=glow(im,q[int(.42*len(q)):max(int(f*len(q)),int(.42*len(q))+2)],YB,1,10);g=fin(im);con(g,c,f,t);x,y=c.pt(25.66,60.39);pinL(g,x,y,'PORVOO',9,YL,-54);bot(g,'SUSPECTED INCURSION: ABOUT 2 MINUTES',t-.8);return g.out()
def x_bord(t,d):
    c=Cam(*lerp((28.0,62.3,6.7),(27.8,62.0,6.45),t/d));im=ground(c);im=country(im,c,'FI',1,.4);im=glow(im,c.pts(seg(-190,KX)),Rr,eio(t/1.3),8);im=bord(im,c,eo((t-2.3)/.3),(255,200,90),eio((t-2.3)/1.6),7);g=fin(im);pin(g,*c.pt(*XD),t-1.2,RUC);return g.out()
N.SCN.update(id=x_id,two=x_two,bord=x_bord)
L=[(0,'gf2'),(2.72,'M id'),(5.72,'an1'),(7.95,'an2'),(10.65,'M two'),(15.1,'an3'),(18.15,'bg2'),(22.75,'gf3'),(24.9,'M bord')]
N.SH=[]
import os
for i,(a,k) in enumerate(L):
    b=L[i+1][0] if i+1<len(L) else D
    if k[0]=='M':N.SH.append([a,b,'M',k[2:]])
    else:
        cp=cv2.VideoCapture(N.FT+k+'.mp4');n=cp.get(7)/30-.05;v=min(1,n/(b-a));N.SH.append([a,b,'C',k,0,1.0 if v>.965 else v]);print(k,round(v,2))
N.END=9999
N.OV=[(5.9,10.5,lambda g,t,d:bot(g,'SAME TYPE OF PLANE, ARCHIVE',t,t-d+.25 if t>d-.25 else None))]
if sys.argv[1]=='s':
    r=[cv2.resize(N.frame(float(v)),(640,360),interpolation=cv2.INTER_AREA) for v in sys.argv[2:]]
    while len(r)%4:r.append(r[0]*0)
    cv2.imwrite('/dev/shm/n/sh/x.jpg',np.vstack([np.hstack(r[i:i+4]) for i in range(0,len(r),4)]))
else:
    a,b=int(sys.argv[2]),int(sys.argv[3]);p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','1920x1080','-r','30','-i','-','-c:v','libx264','-crf','18','-maxrate','9000k','-bufsize','18M','-g','60','-preset','fast','-threads','1','-pix_fmt','yuv420p','-color_range','tv','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709',sys.argv[4]],stdin=subprocess.PIPE)
    for i in range(a,b):p.stdin.write(cv2.cvtColor(np.ascontiguousarray(N.frame(i/30)),cv2.COLOR_BGR2RGB).tobytes())
    p.stdin.close();p.wait()
