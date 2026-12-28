"""Terrafile 17 renderer. Times are voice seconds (voice_raw.mp3). c = check, s = stills, m = one still per shot, r a b out = render frames"""
import sys,json,subprocess,os,re,glob
from scenes17 import *
import scenes17 as SC
cv2.setNumThreads(1)
FT='/dev/shm/f/c/';HL=os.path.dirname(os.path.abspath(__file__))+'/hl/'
VM=json.load(open(os.path.dirname(os.path.abspath(__file__))+'/voice_map.json'))
def o(r):
    for a,b,s in VM['seg'][::-1]:
        if r>=a-1e-6:return s+(r-a)
    return r
END=VM['end']+1.2
TXT=open(os.path.dirname(os.path.abspath(__file__))+'/timeline.txt').read()
CP=json.load(open(os.path.dirname(os.path.abspath(__file__))+'/captions.json'))
def cap_of(k):return CP.get(k) or CP[re.match(r'[a-z]+',k)[0]] if (k in CP or re.match(r'[a-z]+',k)[0] in CP) else CP[k[:2]]
NF={};PDUR={'xm1':2.15,'xm2':3.03,'xm3':1.,'xm4':2.3,'xm5':1.85,'xs1':3.5,'xs2':2.85,'xl1':5.3,'xg1':2.55,'xg2':4.65,'xv1':3.2,'xv2':2.2};PD=lambda k:PDUR[k]
def dur(k):
    if k not in NF:NF[k]=int(cv2.VideoCapture(FT+k+'.mp4').get(7))/30
    return NF[k]
SH=[];err=[];used={}
for x in [x.strip() for x in TXT.replace('\n','|').split('|') if x.strip() and not x.strip().startswith('#')]:
    p=x.split();kind,r,nm=(p[0],float(p[1]),p[2]) if len(p)==3 else ('C',float(p[0]),p[1])
    if kind=='X':
        c=VM['clips'][nm];SH.append([c[0]-.25,'X',nm,0.]);continue
    k,_,i=nm.partition('@');SH.append([o(r),kind,k,float(i or 0)])
    if kind=='C':used.setdefault(k,[]).append((round(o(r),1),float(i or 0)))
for i,s in enumerate(SH):
    s.insert(1,SH[i+1][0] if i+1<len(SH) else END)
    if s[1]-s[0]<=.3:err.append(('order',s))
    s.append(1.)
    if s[2]=='C':
        av=dur(s[3])-.04-s[4];d=s[1]-s[0];v=min(1,av/d);s[5]=1. if v>.97 else v
        if v<.72:err.append(('short',round(s[0],1),s[3],'need',round(d,2),'have',round(av,2)))
        if d>5.2:err.append(('long',round(s[0],1),s[3],round(d,2)))
for k,l in used.items():
    if len(l)>2:err.append(('uses',k,l))
    for a,b in zip(l,l[1:]):
        if b[0]-a[0]<25:err.append(('close',k,a,b))
SEC=[(48.8,'1 · A JOB CLOSE TO HOME'),(134.3,'2 · THE PRICE LIST'),(230.7,'3 · THE BOY WHO RECORDED IT'),(359.5,'4 · THE MARKET'),(446.2,'5 · WHO HAS THE MONEY'),(530.5,'6 · THE EXECUTIONER'),(615.9,'7 · THE MAN WHO SAID NO'),(710.5,'8 · NOTHING LEFT TO SELL'),(757.6,'9 · GET LOST'),(822.5,'10 · WILL IT COLLAPSE?')]
def secT(g,s_,t,d=4.6):
    q=min(cl(t/.25),1-cl((t-d+.6)/.5));p=eo(t/.45)
    if q<=0:return
    c=g.c;c.new_path()
    for k,w in((.10,14),(.18,10),(1,6)):c.rectangle(74-(w-6)/2,90-(w-6)/2,w,46+(w-6));c.set_source_rgba(1,.706,.122,k*q);c.fill()
    c.save();c.new_path();c.rectangle(86,60,1600*p,120);c.clip();T0(c,s_,96,127,40,'OswaldHL700',(1,1,1),q,'l',3);c.restore()
def subT(g,s_,t):
    a=cl(t/.3);c=g.c;c.select_font_face('Inter',C.FONT_SLANT_NORMAL,C.FONT_WEIGHT_BOLD);c.set_font_size(40);w=c.text_extents(s_)[4]+90;c.new_path();x,y,h,r_=W/2-w/2,H-205,96,12
    c.arc(x+w-r_,y+r_,r_,-1.5708,0);c.arc(x+w-r_,y+h-r_,r_,0,1.5708);c.arc(x+r_,y+h-r_,r_,1.5708,3.1416);c.arc(x+r_,y+r_,r_,3.1416,4.7124);c.close_path();c.set_source_rgba(0,0,0,.78*a);c.fill()
    T0(c,s_,W/2,H-143,40,'Inter',(1,1,1),a,'c',0,True,.4)
K_='The Independent · 26 Dec 2026'
SP={'mi':(['xm1','xm2','xm3','xm4','xm5'],'“MIKA”',[(0,'“I served there, and I paid them money.'),(3.6,'It was big business.'),(5.25,'When the money ran out and I couldn’t pay,'),(8.7,'they wanted to kill me.”')],K_),
    'sa':(['xs1','xs2'],'SAID MURTAZALIEV',[(0,'“After that, they sent me on the assault myself …'),(3.5,'… then came the order to zero me.”')],'7 Mar 2025 · TV Rain (Dozhd)'),
    'ly':(['xl1'],'LEYLA, SAID’S MOTHER',[(0,'“My son was taken to the war,'),(3.05,'and now he is missing.”')],'TV Rain (Dozhd) · Jul 2025'),
    'gl':(['xg1','xg2'],'GRIGORY SVERDLIN, GET LOST',[(0,'“And we don’t know what happened to him.'),(2.6,'I think he was sent to an assault unit and was killed.”')],'The Independent · Dec 2026'),
    'sc':(['xv1','xv2'],'GRIGORY SVERDLIN, GET LOST',[(0,'“I don’t think that the Russian army will collapse.”')],'The Independent · Dec 2026')}
def P_(a,b,s_):return (o(a),o(b),s_)
PL=[P_(209.4,212.1,'WOULD YOU PAY?'),P_(212.3,216.3,'SUBSCRIBE TO TERRAFILE'),P_(319.4,322.2,'MISSING SINCE 8 MARCH 2025'),P_(942.8,945.1,'WOULD YOU PAY?')]
# running total: from, to, value before, value after, moment of the jump
TOT=[(109.6,116.9,0,1000,110.6),(394.8,399.7,1000,9600,395.7),(402.9,406.6,9600,17900,404.9),(411.5,418.0,17900,21900,416.0),(820.1,822.35,60000,66000,820.7)]
# ------------ Terrafile clip look: soft film grade and a light vignette, nothing else -------------
_x=np.arange(256)/255.
LUTG=np.stack([np.clip(((_x-.5)*1.06+.5-.006)+c_*(_x*(1-_x)*4),0,1)*255 for c_ in(.014,0,.008)],1).astype(np.uint8).reshape(1,256,3)
_yy,_xx=np.mgrid[0:H//4,0:W//4].astype(np.float32);_v=cv2.resize(np.clip(1.03-.34*np.clip(np.hypot((_xx-W/8)/(W/8),(_yy-H/8)/(H/8))-.55,0,2)**1.6,0,1),(W,H));VS=cv2.merge([(_v*255).astype(np.uint8)]*3)
def look(im):return cv2.multiply(cv2.LUT(im,LUTG),VS,scale=1/255)
def flash(im,a):return im if a<=0 else cv2.convertScaleAbs(im,alpha=1+a*.55,beta=26*a)
CAPS={};FPS={}
def rd(path,x):
    """frame number x (float, 30 fps clip), blended when slowed"""
    c=CAPS.get(path)
    if c is None:
        ol=list(CAPS)
        if len(ol)>4:CAPS.pop(ol[0])[0].release()
        c=CAPS[path]=[cv2.VideoCapture(path),-1,{}];c.append(int(c[0].get(7)))
    x=max(x,0)+1e-6;i=int(x);f=x-i;out=[]
    for j in((i,i+1) if f>.08 else (i,)):
        j=max(min(j,c[3]-1),0)
        if j not in c[2]:
            if j!=c[1]+1:c[0].set(1,j)
            ok,im=c[0].read();c[1]=j
            if not ok:im=list(c[2].values())[-1] if c[2] else np.zeros((H,W,3),np.uint8)
            c[2][j]=im
            for q in[q for q in c[2] if q<j-2 or q>j+2]:del c[2][q]
        out.append(c[2][j])
    return out[0] if len(out)==1 or f<.08 else cv2.addWeighted(out[0],1-f,out[1],f,0)
GR_=()
FZ={}
HI={}
def hi(k,t,d):
    if k not in FZ:
        q=HI[k];FZ[k]=Freeze(cv2.imread(HL+k+'.jpg'),cv2.imread(HL+k+'.png',0),*q[3],q[5])
    F_=FZ[k];a,b,xy,c0,cp,z0=HI[k];T0_,T1=.75,d-.35
    if t<T0_ or t>T1+.35:
        z=1+.02*t;im=cv2.warpAffine(F_.f,np.float64([[z,0,c0[0]*(1-z)],[0,z,c0[1]*(1-z)]]),(W,H),flags=cv2.INTER_LINEAR);g=G(look(im));capP(g,cp);return g.out()
    F_.d=.015+.035*cl((t-T0_)/d);q=eo((t-T0_)/.4)*(1-eio((t-T1)/.3));im=F_.draw(max(q,1e-3));im=flash(im,.5*(1-cl((t-T0_)/.16)));g=G(im);o_=1-eo((t-T1)/.2)
    border(g,F_.tr(F_.pts,q),eio((t-T0_-.1)/1.0),AM,7,o_);tag(g,*xy,a,b,t-T0_-.55,AM,None,38,20,'l',out=t-T1 if t>T1 else None);capP(g,cp);return g.out()
def shot(n,T):
    s=SH[n];t=T-s[0];d=s[1]-s[0];kind,k=s[2],s[3]
    if kind=='C':
        im=rd(FT+k+'.mp4',(s[4]+t*s[5])*30);z=1.0+.05*t/max(d,3);cx,cy=W/2,H/2
        im=cv2.warpAffine(im,np.float64([[z,0,cx*(1-z)],[0,z,cy*(1-z)]]),(W,H),flags=cv2.INTER_LINEAR);g=G(look(im));capP(g,cap_of(k));return g.out()
    if kind=='M':
        im=SC.SCN[k](t+s[4],SC.DUR[k] if s[4] or d<SC.DUR[k]*.8 else d)
        if k in GR_:z=1+.05*t/d;im=cv2.warpAffine(im,np.float64([[z,0,W/2*(1-z)],[0,z,H/2*(1-z)]]),(W,H),flags=cv2.INTER_LINEAR)
        return im
    if kind=='H':return hi(k,t,d)
    fs,who,subs,cp=SP[k];u=max(t-.25,0);i=0
    while i<len(fs)-1 and u>=PD(fs[i]):u-=PD(fs[i]);i+=1
    im=rd(FT+fs[i]+'.mp4',min(u,PD(fs[i])-.04)*30);z=1.02+.03*t/d;im=cv2.warpAffine(im,np.float64([[z,0,W/2*(1-z)],[0,z,H/2*(1-z)]]),(W,H),flags=cv2.INTER_LINEAR);g=G(look(im));capP(g,cp)
    if who:bot(g,who,t-.25,None,H-242)
    q=[v for v in subs if t-.25>=v[0]-.05] or [subs[0]];subT(g,q[-1][1],t-.25-q[-1][0]);return g.out()
def frame(T):
    n=max(i for i,s in enumerate(SH) if s[0]<=T+1e-4);im=shot(n,T);g=None
    for a,x in SEC:
        if o(a)<=T<o(a)+4.6:g=g or G(im);secT(g,x,T-o(a))
    for a,b,x in PL:
        if a<=T<b:g=g or G(im);bot(g,x,T-a,T-b+.25 if (T>b-.25 and b<END) else None)
    for a,b,v0,v1,j in TOT:
        if o(a)<=T<o(b):g=g or G(im);SC.total(g,v0+(v1-v0)*eo((T-o(j))/.7),min(cl((T-o(a))/.3),cl((o(b)-T)/.25)))
    if g:im=g.out()
    if T>END-1:im=cv2.convertScaleAbs(im,alpha=max(0,END-T))
    ft=T-SH[n][0]
    if 0<=ft<.12 and n:im=flash(im,.22*(1-ft/.12))
    return im
def stats():
    r=dict(real=0,arch=0,map=0,hl=0,spk=0);run=mx=0;w=None;f4=dict(r)
    for s in SH:
        d=s[1]-s[0];k={'M':'map','H':'hl','X':'spk'}.get(s[2]) or ('arch' if 'archive' in cap_of(s[3]) else 'real');r[k]+=d
        if s[0]<240:f4[k]+=d
        run=run+d if k=='arch' else 0
        if run>mx:mx=run;w=s[0]
    print('END',round(END,2),'frames',int(END*30),'shots',len(SH),{k:f'{v:.0f}s {100*v/END:.0f}%' for k,v in r.items()},'first 4 min',{k:round(v) for k,v in f4.items()},'longest archive run',round(mx,1),'at',w);print(len(err),'ERR',*err,sep='\n')
if __name__=='__main__':
    m=sys.argv[1]
    if m=='c':stats()
    elif m=='s':
        r=[cv2.resize(frame(float(v)),(800,450),interpolation=cv2.INTER_AREA) for v in sys.argv[3:]]
        while len(r)%2:r.append(r[-1]*0)
        cv2.imwrite(sys.argv[2],np.vstack([np.hstack(r[i:i+2]) for i in range(0,len(r),2)]),[1,86])
    elif m=='m':
        a,b=int(sys.argv[2]),int(sys.argv[3]);r=[]
        for i in range(a,min(b,len(SH))):
            s=SH[i];T=s[0]+(s[1]-s[0])*.6;f=cv2.resize(frame(T),(384,216),interpolation=cv2.INTER_AREA)
            for w_,c_ in((4,(0,0,0)),(1,(0,255,255))):cv2.putText(f,f'{i} {int(s[0]//60)}:{s[0]%60:04.1f} {s[3]}',(5,17),0,.5,c_,w_)
            r.append(f)
        while len(r)%6:r.append(r[0]*0)
        cv2.imwrite(sys.argv[4],np.vstack([np.hstack(r[i:i+6]) for i in range(0,len(r),6)]),[1,84])
    else:
        a,b=int(sys.argv[2]),int(sys.argv[3]);p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r','30','-i','-','-c:v','libx264','-crf','20','-maxrate','6000k','-bufsize','12M','-g','60','-preset','veryfast','-threads','1','-pix_fmt','yuv420p','-color_range','tv','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709',sys.argv[4]],stdin=subprocess.PIPE)
        import time;t0=time.time()
        for i in range(a,b):
            p.stdin.write(cv2.cvtColor(np.ascontiguousarray(frame(i/30)),cv2.COLOR_BGR2RGB).tobytes())
            if i%600==0:print(i,round(time.time()-t0),flush=True)
        p.stdin.close();p.wait();print('done',a,b,flush=True)
