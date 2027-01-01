import sys,json,subprocess,os
import cv2,numpy as np
from scenes42 import *
import scenes42 as SC
cv2.setNumThreads(1)
VM=json.load(open(os.path.dirname(os.path.abspath(__file__))+'/voice_map.json'))
def o(r):  # raw voice second -> output second
    for a,b,s in VM['seg'][::-1]:
        if r>=a-1e-6:return s+(r-a)
    return r
END=o(612.0)+1.6
FT='/dev/shm/n/c/'
U={k:tuple(v) for k,v in json.load(open(os.path.dirname(os.path.abspath(__file__))+'/dur.json')).items()}
PH='Taken by a pilot, Finland · Finnish Air Force · 23 Dec 2026';CP={}
JS={}
for f_ in 'AB':
    p_=os.path.dirname(os.path.abspath(__file__))+'/cuts/'+f_+'.json'
    if os.path.exists(p_):
        for e_ in json.load(open(p_)):CP[e_['name']]=e_['cap'];JS[e_['name']]=e_
import re
def grp(k):
    return k
ARCH=lambda k:'archive' in CP[grp(k)]
from tl42 import TXT;TXT=TXT.replace(" C "," ")
SCN={k[2:]:getattr(SC,k) for k in dir(SC) if k[:2] in('m_','i_')};SCS={k[2:]:getattr(SC,k) for k in dir(SC) if k[:2]=='s_'};
SH=[]
its=[x.strip() for x in TXT.replace('\n','|').split('|') if x.strip()];used={};err=[]
for n,x in enumerate(its):
    p=x.split();r=float(p[0])
    if 0:pass
    elif len(p)==3 and p[1]=='X':SH.append([VM['clips'][p[2]][0]-.18,'X',p[2]])
    else:
        # a voice second that is also the seam of a clip: the shot after the clip starts after it
        t=o(r)
        if len(p)==2:
            k,_,i=p[1].partition('@');SH.append([t,'C',k,float(i) if i else None]);used[k]=used.get(k,0)+1
        else:SH.append([t,p[1],p[2]])
for i,s in enumerate(SH):
    s.insert(1,SH[i+1][0] if i+1<len(SH) else END)
    if s[1]-s[0]<=.3:err.append(('order',s))
    if s[2]=='C':
        k=s[3];a,b=U[k];a=a if s[4] is None else max(a,s[4]);d=s[1]-s[0];v=min(1,(b-a)/d);v=1.0 if v>.965 and (b-a)>=d*.965 else v;s[4]=a;s.append(v)
        if v<.72:err.append(('slow',round(s[0],1),k,round(d,2),round(b-a,2),round(v,2)))
        if 'ERR' and k not in U:err.append(('nokey',k))
for k,n in used.items():
    if n>2:err.append(('uses',k,n))
# ------------ on-screen text (raw voice seconds): the locked Northbound set only -------------
# section tag top left (no box), one small label bottom centre where the voice needs it, plain credit line. No headings.
def secT(a,s_):
    def f(g,t,d):
        q=min(cl(t/.25),1-cl((t-4.2)/.5));p=eo(t/.45)
        if q<=0:return
        c=g.c;c.new_path()
        for k,w in((.10,14),(.18,10),(1,6)):c.rectangle(74-(w-6)/2,90-(w-6)/2,w,46+(w-6));c.set_source_rgba(1,.706,.122,k*q);c.fill()
        c.save();c.new_path();c.rectangle(86,60,1600*p,120);c.clip();SC.T0(c,s_,96,127,40,'OswaldHL700',(1,1,1),q,'l',3);c.restore()
    e=min([x[0] for x in SH if x[0]>o(a) and x[2] in 'MIX']+[9e9]);e=min(e,o(a)+4.8);L=e-o(a)   # never over a map
    return (o(a),e,lambda g,t,d:f(g,t+max(0,4.8-L)*cl((t-(L-.9))/.4),d))
def P_(a,b,s_):return (o(a),o(b),lambda g,t,d:bot(g,s_,t,t-d+.25 if t>d-.25 else None))
def subT(g,s_,t):
    a=cl(t/.3);c=g.c;c.new_path();x,y,w,h,r_=W/2-760,H-205,1520,96,12
    c.arc(x+w-r_,y+r_,r_,-1.5708,0);c.arc(x+w-r_,y+h-r_,r_,0,1.5708);c.arc(x+r_,y+h-r_,r_,1.5708,3.1416);c.arc(x+r_,y+r_,r_,3.1416,4.7124);c.close_path();c.set_source_rgba(0,0,0,.78*a);c.fill()
    SC.T0(c,s_,W/2,H-143,40,'Inter',(1,1,1),a,'c',0,True,.4)
def who(k,name,line,a=.2):
    c=VM['clips'][k];return (c[0]-.18,c[1]+.18,lambda g,t,d:(bot(g,name,t-a,None,H-242),subT(g,line,t-a)))
from tl42 import SEC,LAB
def whoN(k,name,L):   # L: [(from,line)]
    c=VM['clips'][k]
    def f(g,t,d):
        i=max(j for j,(q,_) in enumerate(L) if q<=max(t-.18,0));bot(g,name,t-.2,None,H-242);subT(g,L[i][1],t-.2 if i==0 else 1)
    return (c[0]-.18,c[1]+.18,f)
def subC(g,t,d):
    """small Subscribe in the corner, the picture keeps moving"""
    a=min(cl(t/.25),cl((d-t)/.3));p=eo(t/.4);c=g.c;x,y,w,h,r_=W-330+60*(1-p),H-150,250,62,31;c.new_path();c.arc(x+w-r_,y+r_,r_,-1.5708,1.5708);c.arc(x+r_,y+r_,r_,1.5708,4.7124);c.close_path();c.set_source_rgba(.80,.05,.05,.95*a);c.fill();SC.T0(c,'Subscribe',x+w/2,y+42,31,'Inter ExtraBold',(1,1,1),a,'c',0)
def note(a,b,L):return (a,b,lambda g,t,d:subT(g,L,t))
OV=[secT(a,s_) for a,s_ in SEC]+[P_(a,b,s_) for a,b,s_ in LAB]+[(o(160.0),o(164.3),lambda g,t,d:SC.bigL(g,'UKRAINE, OR RUSSIA?',W/2,H*.80,t,120,t-d+.25 if t>d-.25 else None)),(o(160.3),o(165.6),subC),(o(601.8),o(606.0),lambda g,t,d:SC.bigL(g,'UKRAINE, OR RUSSIA?',W/2,H*.80,t,120,t-d+.25 if t>d-.25 else None)),(o(469.9),o(474.8),lambda g,t,d:SC.bigL(g,'46,000 WITHOUT POWER',W/2,H*.80,t,120,t-d+.25 if t>d-.25 else None)),(o(375.1),o(379.8),lambda g,t,d:subT(g,'“They’ll use the truce to patch it up. Just like last time.”',t)),whoN('zel','VOLODYMYR ZELENSKY, PRESIDENT OF UKRAINE',[(0,'“The enemy wants to make two Zaporizhzhias.'),(3.55,'That is his goal, without a doubt: to destroy all the bridges.”')]),whoN('ger','VALERY GERASIMOV, RUSSIA’S TOP GENERAL',[(0,'“…including seven across the Dnipro.'),(3.3,'In Kyiv, in Zaporizhzhia, in Cherkasy and in Kaniv…”')]),whoN('zl2','VOLODYMYR ZELENSKY, PRESIDENT OF UKRAINE',[(0,'“Yesterday there were strikes on the Preobrazhensky Bridge.'),(2.2,'People went there, and they hit it again.'),(4.95,'People were wounded, and taken to hospital.”')]),whoN('fed','IVAN FEDOROV, ZAPORIZHZHIA REGION',[(0,'“It’s very hard to do any repair work'),(3.85,'when, every twenty minutes, an enemy jet Shahed flies over the bridges.”')]),whoN('sem','MYKHAILO SEMIKIN, ACTING HEAD OF THE REGION',[(0,'“For a while, we will be living as two cities.'),(5.1,'Left-bank Zaporizhzhia, and right-bank Zaporizhzhia.”')]),(o(606.4),END,lambda g,t,d:bot(g,'SUBSCRIBE TO NORTHBOUND',t))]
# ------------ locked clip look (same as v51 pre/post parts) -------------
_yy,_xx=np.mgrid[0:H,0:W].astype(np.float32);_r=np.hypot(_xx-W/2,_yy-H/2)
_v=1-.72*np.clip((_r-H*.38)/(H*1.05-H*.38),0,1);_sc=np.ones((H,1),np.float32);_sc[::4]=.94
VS=cv2.merge([(_v*_sc*255).astype(np.uint8)]*3)
NIGHT2=np.clip(1.22*(np.arange(256)/255.)**.62*255-10,0,255).astype(np.uint8);VSN=cv2.convertScaleAbs(VS,alpha=.45,beta=140)
_x=np.arange(256)/255.
LUTG=np.stack([np.clip(((_x-.5)*1.07+.5-.01)+c_,0,1)*255 for c_ in(.022,0,0)],1).astype(np.uint8).reshape(1,256,3)
_l=np.array([.114,.587,.299],np.float32);SATM=(np.eye(3,dtype=np.float32)*.92+.08*_l[None,:]).astype(np.float32)
_rn=np.random.default_rng(4);NZ=[cv2.resize(_rn.integers(0,9,(H//4,W//4,1),dtype=np.uint8),(W,H),interpolation=cv2.INTER_LINEAR) for _ in range(3)];NZ=[cv2.merge([n_]*3) for n_ in NZ]
rnd=lambda x:(math.sin(x*127.1+311.7)*43758.5453)%1
def look(im,t,fq,ts,nt=False):
    if nt:im=cv2.LUT(im,NIGHT2)
    im=cv2.transform(cv2.LUT(im,LUTG),SATM)
    gx,gy=W*(.15+.7*((fq*.08+ts*.37)%1))/8,H*.2/8;y,x=np.mgrid[0:H//8,0:W//8].astype(np.float32)
    # two-circle gradient of the template, approximated around the moving light
    q=np.clip(np.hypot(x-(gx*.6+W/16*.4),y-(gy*.6+H*.4/8*.4))/(W*.8/8),0,1);a=np.where(q<.4,.16+(.05-.16)*q/.4,.05*(1-(q-.4)/.6));k=np.where(q<.4,q/.4,1)
    lk=np.stack([(90+(60-90)*k)*a,(170+(120-170)*k)*a,255*a],2).astype(np.uint8);im=cv2.add(im,cv2.resize(lk,(W,H),interpolation=cv2.INTER_LINEAR))
    if fq<.24:
        a=(1-fq/.24)*.85;n_=int(t*14);b=im.copy()
        for i in range(10):
            y0=int(rnd(n_+i*7)*H);h_=int(4+rnd(i+n_)*26);sh=int((rnd(i*3+n_)-.5)*90*a);y1=min(y0+h_,H)
            if y1>y0:b[y0:y1]=np.roll(im[y0:y1],sh,1)
        im=b
    return cv2.subtract(cv2.multiply(cv2.add(im,NZ[int(t*24)%3]),VSN if nt else VS,scale=1/255),(4,4,4,0))
def hud(g,t,live):
    c=g.c;c.new_path();m,L=40,46;c.set_line_width(2);c.set_source_rgba(1,1,1,.55)
    for x,y,sx,sy in((m,m,1,1),(W-m,m,-1,1),(W-m,H-m,-1,-1),(m,H-m,1,-1)):c.move_to(x,y+sy*L);c.line_to(x,y);c.line_to(x+sx*L,y);c.stroke()
    if live:
        c.new_path();c.arc(W-150,72,7,0,7);c.set_source_rgba(1,.235,.196,.95 if int(t*2)%2 else .35);c.fill();SC.T0(c,'LIVE FEED',W-136,80,18,'Inter ExtraBold',(.91,.93,.96),1,'l',3)
# ------------ frames -------------
CAPS={}
def fr(path,t,snap=False):
    """frame at time t (30 fps), blended between two frames when slowed"""
    c=CAPS.get(path)
    if c is None:
        ol=[q for q in CAPS if q.startswith('/')]
        if len(ol)>3:CAPS.pop(ol[0])[0].release()
        c=CAPS[path]=[cv2.VideoCapture(path),-1,{}]
        c.append(int(c[0].get(7)))
    x=max(t*30,0)+1e-6;x=round(x) if snap else x;i=int(x);f=x-i;out=[]
    for j in((i,i+1) if f>.08 else (i,)):
        j=min(j,c[3]-2)
        if j not in c[2]:
            if j!=c[1]+1:
                c[0].set(1,j)
            ok,im=c[0].read();c[1]=j
            if not ok:im=list(c[2].values())[-1]
            c[2][j]=im
            for q in[q for q in c[2] if q<j-2 or q>j+2]:del c[2][q]
        out.append(c[2][j])
    return out[0] if len(out)==1 or f<.08 else cv2.addWeighted(out[0],1-f,out[1],f,0)
FRS=lambda k,t,snap=False:fr(FT+k+'.mp4',t,snap)
NIGHT=np.clip((np.arange(256)/255.)**.70*255,0,255).astype(np.uint8)
ARC='Crimean Bridge, 20 Dec 2026 · via Telegram'
STL={'k5':('z_k5_01',(0,.05,1.),ARC),'k5b':('z_k5_01',(.18,.15,.66),ARC),'sk':('s1_01',(0,.05,1.),'Vitalii Skakun'),'sk2':('s1_02',(.222,.12,.55),'Vitalii Skakun'),'br':('s4_04',(0,.05,1.),'Plaque to Vitalii Skakun, Berezhany'),'br2':('s4_03',(0,.05,1.),'Skakun Bridge, Prague')};IMG={}
XC={'zel':('zel.mp4',30.,(0,0,1.),'Volodymyr Zelensky, 22 Dec 2026 · President of Ukraine',0),'zl2':('zel.mp4',30.,(0,0,1.),'Volodymyr Zelensky, 22 Dec 2026 · President of Ukraine',0),'ger':('ger.mp4',30.,(0,0,1.),'Report to Putin, 9 Dec 2026 · Kremlin',0),'fed':('fed.mp4',30.,(0,0,1.),'Ivan Fedorov, 20 Dec 2026 · Zaporizhzhia region',0),'sem':('sem.mp4',30.,(0,0,1.),'Zaporizhzhia, 22 Dec 2026 · Suspilne Zaporizhzhia',0)}
def shot(n,T):
    s=SH[n];t=T-s[0];d=s[1]-s[0];k=s[2]
    if k=='C':
        key=s[3];im=FRS(key,s[4]+t*s[5],s[5]==1)
        z=1.0+.07*t/d;im=cv2.warpAffine(im,np.float64([[z,0,W/2*(1-z)],[0,z,H/2*(1-z)]]),(W,H),flags=cv2.INTER_LINEAR);g=G(look(im,T,t,s[0],False));hud(g,T,False);capP(g,CP[grp(key)]);return g
    if k=='S':
        g=SCS[s[3]](t,d);g=G(g) if isinstance(g,np.ndarray) else g;hud(g,T,False);return g
    if k in 'MI':return G(SCN[s[3]](t,d))
    if k=='P':
        f,(x,y,w_),cap_=STL[s[3]]
        if f not in IMG:IMG.clear();import glob as _g;IMG[f]=cv2.imread(_g.glob('/dev/shm/n/keep/'+f+'*')[0]);_k=1920*1.12/(IMG[f].shape[1]*w_);IMG[f]=cv2.resize(IMG[f],None,fx=_k,fy=_k,interpolation=cv2.INTER_AREA) if _k<1 else IMG[f]
        I=IMG[f];h,w=I.shape[:2];cw=w*w_;z=W/cw*(1+.06*t/d);cx,cy=w*x+cw/2,h*y+cw*9/32;im=cv2.warpAffine(I,np.float64([[z,0,W/2-cx*z],[0,z,H/2-cy*z]]),(W,H),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REFLECT);g=G(look(im,T,t,s[0]));hud(g,T,False);capP(g,cap_);return g
    if k=='X':
        f,fp,cr,cap_,mn=XC[s[3]];c=CAPS.get(f) or CAPS.setdefault(f,cv2.VideoCapture('/dev/shm/n/src/'+f));a=VM['clips'][s[3]][3];c.set(1,int(max(a+t-.18,mn)*fp+.01));ok,im=c.read();h,w=im.shape[:2]
        if cr=='v':
            y=int(h*.315);im=im[y:y+int(w*9/16)];im=cv2.resize(im,(W,H),interpolation=cv2.INTER_CUBIC)
        else:
            x,y,cw=int(w*cr[0]),int(h*cr[1]),int(w*cr[2]);im=cv2.resize(im[y:y+int(cw*9/16),x:x+cw],(W,H),interpolation=cv2.INTER_CUBIC)
        g=G(look(im,T,t,s[0]));hud(g,T,False);capP(g,cap_);return g
def frame(T):
    n=max(i for i,s in enumerate(SH) if s[0]<=T+1e-4);g=shot(n,T)
    for a,b,f in OV:
        if a<=T<b:f(g,T-a,b-a)
    im=g.out()
    if T>END-1:im=cv2.convertScaleAbs(im,alpha=max(0,END-T))
    ft=T-SH[n][0]
    if 0<=ft<.14 and n:im=flash(im,.2*(1-ft/.14))
    return im
def stats():
    r=dict(real=0,arch=0,map=0,ill=0,sat=0,hl=0);run=0;mx=0;w=None
    f4=dict(r)
    for s in SH:
        d=s[1]-s[0];k={'M':'map','I':'ill','S':'sat','H':'hl'}.get(s[2]) or ('arch' if (s[2]=='C' and ARCH(s[3])) else 'real');r[k]+=d
        if s[0]<240:f4[k]+=d
        run=run+d if k=='arch' else 0
        if run>mx and s[0]<240:mx=run;w=s[0]
    print('END',END,'shots',len(SH),{k:round(v,1) for k,v in r.items()},'first 4 min',{k:round(v,1) for k,v in f4.items()},'longest archive run',round(mx,1),w);print('ERR',*err,sep='\n')
if __name__=='__main__':
    m=sys.argv[1]
    if m=='c':stats()
    elif m=='s':
        r=[cv2.resize(frame(float(v)),(800,450),interpolation=cv2.INTER_AREA) for v in sys.argv[2:]]
        while len(r)%2:r.append(r[-1]*0)
        cv2.imwrite('/dev/shm/n/st.jpg',np.vstack([np.hstack(r[i:i+2]) for i in range(0,len(r),2)]),[1,86])
    elif m=='m':   # one still from the middle of every shot, numbered
        a,b=int(sys.argv[2]),int(sys.argv[3]);r=[]
        for i in range(a,min(b,len(SH))):
            s=SH[i];T=s[0]+(s[1]-s[0])*.62;f=cv2.resize(frame(T),(480,270),interpolation=cv2.INTER_AREA);cv2.putText(f,f'{i} {int(s[0]//60)}:{s[0]%60:04.1f} {s[3]}',(6,20),0,.55,(0,0,0),4);cv2.putText(f,f'{i} {int(s[0]//60)}:{s[0]%60:04.1f} {s[3]}',(6,20),0,.55,(0,255,255),1);r.append(f)
        while len(r)%4:r.append(r[0]*0)
        cv2.imwrite(sys.argv[4],np.vstack([np.hstack(r[i:i+4]) for i in range(0,len(r),4)]),[1,84])
    else:
        a,b=int(sys.argv[2]),int(sys.argv[3]);p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r','30','-i','-','-c:v','libx264','-crf','17','-maxrate','9000k','-bufsize','18M','-g','60','-preset','veryfast','-threads','1','-pix_fmt','yuv420p','-color_range','tv','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709',sys.argv[4]],stdin=subprocess.PIPE)
        import time;t0=time.time()
        for i in range(a,b):
            p.stdin.write(cv2.cvtColor(np.ascontiguousarray(frame(i/30)),cv2.COLOR_BGR2RGB).tobytes())
            if i%600==0:print(i,round(time.time()-t0),flush=True)
        p.stdin.close();p.wait();print('done',a,b,flush=True)
