"""Terrafile TikTok 07, vertical 1080x1920. No source text on screen (owner, 29 Dec). Map names = locked printed style. No paper scenes (owner, 30 Dec)."""
import sys,os,json,math,subprocess
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from scenes19 import *
import scenes19 as S
from cut import SH,END
FPS=30;N=int(END*FPS);D='/home/claude/tk7/c/';EX='OswaldEX700'
fin=lambda im,c=False:G(vig(im))
def rr(c,x,y,w,h,r):c.new_path();c.arc(x+w-r,y+r,r,-1.5708,0);c.arc(x+w-r,y+h-r,r,0,1.5708);c.arc(x+r,y+h-r,r,1.5708,3.1416);c.arc(x+r,y+r,r,3.1416,4.7124);c.close_path()
def ot(c,s,x,y,sz,col=(1,1,1),a=1,al='c',f=EX,ol=.14,sc=1,bold=False):
    if a<=0:return
    c.save();c.translate(x,y);c.scale(sc,sc);c.select_font_face(f,C.FONT_SLANT_NORMAL,C.FONT_WEIGHT_BOLD if bold else C.FONT_WEIGHT_NORMAL);c.set_font_size(sz);w=c.text_extents(s)[4]
    c.move_to({'c':-w/2,'l':0,'r':-w}[al],sz*.36);c.text_path(s);c.set_line_join(C.LINE_JOIN_ROUND);c.set_source_rgba(0,0,0,.92*a);c.set_line_width(sz*ol);c.stroke_preserve();c.set_source_rgba(*col,a);c.fill();c.restore()
def BIG(c,s,y,t,sz,col=(1,1,1),out=None,x=W/2):
    if t<0:return
    p=t/.18;ot(c,s,x,y,sz,col,cl(p*2)*(1 if out is None else 1-cl(out/.2)),sc=1+.40*(1-eo(p)),ol=.10)
# ---- logo: the owner's file, cut along its own two slanted boxes
def mklogo():
    b=cv2.imread('logo.png')[:,:,:3];k=b.shape[0]/1254;m=np.zeros(b.shape[:2],np.uint8)
    for P in([(351,350),(996,350),(908,754),(263,754)],[(297,774),(988,774),(960,905),(257,905)]):cv2.fillPoly(m,[np.int32(np.array(P)*k*16)],255,cv2.LINE_AA,4)
    m=cv2.erode(m,np.ones((3,3),np.uint8));x0,y0,x1,y1=[int(v*k) for v in(250,344,1002,912)];return np.dstack([b,m])[y0:y1,x0:x1],b
LB,LF=mklogo();h_=132;LS=cv2.resize(LB,(int(LB.shape[1]*h_/LB.shape[0]),h_),interpolation=cv2.INTER_AREA)
def put(im,b,x,y,a=1):
    h,w=b.shape[:2];A=(b[...,3:].astype(np.uint16)*int(a*255))//255;q=im[y:y+h,x:x+w];im[y:y+h,x:x+w]=((b[...,:3].astype(np.uint16)*A+q.astype(np.uint16)*(255-A))//255).astype(np.uint8)
def logo(im):
    h,w=LS.shape[:2];x,y=44,166;q=im[y-14:y+h+22,x-14:x+w+22];s=np.zeros((h+36,w+36),np.uint8);s[18:18+h,16:16+w]=LS[...,3];s=cv2.GaussianBlur(s,(0,0),7);q[:]=(q*(1-(s[...,None]/255.*.6))).astype(np.uint8);put(im,LS,x,y)
sat=S.sat;o3=S.o3;beam=S.beam;at=S.at;cross=S.cross;zoom=S.zoom;night=S.night
lerpf=lambda a,b,k:a+(b-a)*k
def lerp(a,b,k):return cv2.addWeighted(a,1-k,b,k,0)
# ---- captions
V=json.load(open('vo.json'));wd=[list(w) for w in V]
CH=[];cur=[]
for w in wd:
    if cur and (w[1]-cur[-1][2]>.35 or len(cur)>=4 or sum(len(x[0])+1 for x in cur)+len(w[0])>17 or cur[-1][0][-1] in'.,?'):CH.append(cur);cur=[]
    cur.append(w)
CH.append(cur)
HID=[(87.8,89.2)]
def caps(c,t):
    if any(a<=t<b for a,b in HID):return
    for i,q in enumerate(CH):
        e=min(q[-1][2]+.45,CH[i+1][0][1]-.04 if i+1<len(CH) else 999)
        if q[0][1]-.04<=t<e:
            sz=98;c.select_font_face(EX);c.set_font_size(sz);ws=[w[0].upper().strip('.,') for w in q];wi=[c.text_extents(s)[4] for s in ws];sp=27;T=sum(wi)+sp*(len(wi)-1);k=min(1,850/T);x=W/2-20-T*k/2;p=cl((t-q[0][1]+.04)/.1);act=max([j for j,w in enumerate(q) if w[1]-.04<=t] or [0])
            for j,(s,z) in enumerate(zip(ws,wi)):
                ot(c,s,x,1405+(1-eo(p))*24,sz*k,YL if j==act else (1,1,1),p,'l',ol=.18);x+=(z+sp)*k
            return
# ---- Farsi Island from space: our own crop, Copernicus Sentinel-2, 1 Jan 2027 07:31 UTC
FI=(50.172,27.994)
R={}
def rimg(k):
    if k not in R:
        b=cv2.imread('/home/claude/tk7/S2C_39RVL_20270101_0_L2A_big.png');b=cv2.resize(b,None,fx=6,fy=6,interpolation=cv2.INTER_LANCZOS4);b=cv2.addWeighted(b,1.9,cv2.GaussianBlur(b,(0,0),4.6),-.9,0)
        if k=='n':b=tone(b,.50,.36,.30)
        R[k]=b
    return R[k]
def rv(k,cx,cy,w,rot=0,oy=800):
    """window of w picture pixels (10 m each) with cx,cy at screen height oy"""
    s=W/(w*6.);c,q=math.cos(rot)*s,math.sin(rot)*s;A=np.float64([[c,-q,W/2-(c*cx*6-q*cy*6)],[q,c,oy-(q*cx*6+c*cy*6)]])
    return cv2.warpAffine(rimg(k),A,(W,H),flags=cv2.INTER_LINEAR if s<1.1 else cv2.INTER_CUBIC,borderMode=cv2.BORDER_REFLECT),(lambda x,y:A[:,:2]@np.array([x*6,y*6])+A[:,2])
IX,IY=175,306
HB=[(198.5,316),(203.6,325),(190.5,335.5),(194,343),(185,342.6),(179.5,328.5)]
CITY=dict(TEHRAN=(51.39,35.70),KARAJ=(50.94,35.83),QOM=(50.88,34.64),ISFAHAN=(51.67,32.65),TABRIZ=(46.29,38.08),MASHHAD=(59.57,36.30),AHVAZ=(48.68,31.32),SHIRAZ=(52.53,29.61),HAMADAN=(48.51,34.80),QAZVIN=(50.00,36.27),ILAM=(46.42,33.64),KERMANSHAH=(47.07,34.31),KHORRAMABAD=(48.35,33.49),MARIVAN=(46.18,35.52),BANDAR=(56.28,27.18))
TLV=(34.85,31.95);ALK=(47.58,24.06);RIY=(46.68,24.71);ACH=(70.63,34.07)
def dot(g,c,p,t,col=RD):q=c.pt(*p);pin(g,q[0],q[1],t,col)
def mid3(a,b,k):return [a[i]+(b[i]-a[i])*k for i in range(3)]
def reticle(im,q,R_,a=1,col=(60,60,255),rot=0):
    ov=im.copy();x,y=int(q[0]),int(q[1]);cv2.circle(ov,(x,y),int(R_),col,7,cv2.LINE_AA)
    for j in range(4):
        r=rot+j*math.pi/2;u=np.array([math.cos(r),math.sin(r)]);p1,p2=np.array([x,y])+u*R_*.78,np.array([x,y])+u*R_*1.25;cv2.line(ov,tuple(int(v) for v in p1),tuple(int(v) for v in p2),col,9,cv2.LINE_AA)
    return cv2.addWeighted(ov,a,im,1-a,0)
def i_size(t):    # it carries 18,000 7.84-9.06 pounds of explosive 9.9 ; drawn to scale: 30 ft = 880 px, man 6 ft
    yy=np.linspace(1,.35,H)[:,None,None];im=np.broadcast_to(np.array([62,52,22])*yy,(H,W,3)).astype(np.uint8).copy();g=G(im);c=g.c;f=880/30.
    c.set_line_width(1.5);c.set_source_rgba(.6,.9,.85,.13)
    for i in range(-2,40):x=100+i*f*2-20*t;c.move_to(x,0);c.line_to(x,H);c.stroke()
    for i in range(34):y=i*f*2;c.move_to(0,y);c.line_to(W,y);c.stroke()
    e=eo(t/.35);X=100-(1-e)*900;Y=640;r=1.7*f;L=880
    gr=C.LinearGradient(0,Y-r,0,Y+r)
    for p,v in((0,.62),(.3,.80),(.65,.46),(1,.20)):gr.add_color_stop_rgb(p,v*.72,v*.78,v*.60)
    # body: rear at the left, pointed nose at the right
    c.move_to(X+150,Y-r);c.line_to(X+610,Y-r);c.curve_to(X+740,Y-r,X+830,Y-r*.45,X+L,Y);c.curve_to(X+830,Y+r*.45,X+740,Y+r,X+610,Y+r);c.line_to(X+150,Y+r);c.line_to(X+20,Y+r*.55);c.line_to(X+20,Y-r*.55);c.close_path();c.set_source(gr);c.fill_preserve();c.set_source_rgba(0,0,0,.7);c.set_line_width(4);c.stroke()
    c.set_source_rgba(.93,.45,.10,.95);c.move_to(X+815,Y-r*.44);c.curve_to(X+840,Y-r*.3,X+860,Y-r*.15,X+L,Y);c.curve_to(X+860,Y+r*.15,X+840,Y+r*.3,X+815,Y+r*.44);c.close_path();c.fill()
    for s in(-1,1):     # lattice fins and short wings
        c.rectangle(X+34,Y+(s*r*.55 if s>0 else -r*.55-74),26,74);c.set_source_rgba(.45,.49,.40,1);c.fill_preserve();c.set_source_rgba(0,0,0,.7);c.set_line_width(3);c.stroke()
        for j in range(1,5):y=Y+s*(r*.55+15*j);c.move_to(X+34,y);c.line_to(X+60,y);c.stroke()
    c.move_to(X+300,Y-5);c.line_to(X+560,Y-5);c.line_to(X+520,Y+12);c.line_to(X+300,Y+12);c.close_path();c.set_source_rgba(.30,.33,.27,1);c.fill()
    # man, same scale
    a=eo((t-.35)/.3);h=6*f;mx_,gy=300,Y+r+60+h
    if a>0:
        c.save();c.translate(mx_,gy);c.set_source_rgba(1,1,1,a);c.new_path();c.arc(0,-h+12,12.5,0,7);c.fill();c.set_line_cap(C.LINE_CAP_ROUND)
        for w_,P_ in((34,[(0,-h+46),(0,-h+84)]),(15,[(-9,-h+88),(-11,-8)]),(15,[(9,-h+88),(11,-8)]),(11,[(-22,-h+44),(-27,-h+92)]),(11,[(22,-h+44),(27,-h+92)])):c.set_line_width(w_);c.move_to(*P_[0]);c.line_to(*P_[1]);c.stroke()
        c.restore();c.set_source_rgba(1,1,1,.5*a);c.set_line_width(3);c.move_to(100,gy+4);c.line_to(980,gy+4);c.stroke()
    BIG(c,'18,000 LB',1190,t-.75,235,YL);return g.out()
def i_afg(t):     # before this it was used in war only once 16.06-18.9 ; Afghanistan 19.66 ; 2017 20.7
    k=eio((t-1.3)/2.6);c=Cam(*mid3((53.5,29.6,6.0),(67.2,33.6,6.25+.03*t),k));im=ground(c)
    for r in M.CT['AF']:
        if len(r)>25 and t>2.6:im=glow(im,c.pts(list(r)+[r[0]]),YB,eio((t-2.6)/1.3),6,.95)
    im=name(im,c,'AFGHANISTAN',65.9,33.4,800,eo((t-3.9)/.3));p=c.pt(*ACH);im=boom(im,p,t-4.98,330);g=fin(im);dot(g,c,FI,t+.5);dot(g,c,ACH,t-4.98);BIG(g.c,'2017',1190,t-5.0,260,YL);return g.out()
def i_tgt(t):     # and this was the target 22.24-23.6
    im,f=rv('d',IX,IY,lerpf(330,96,eo(t/.9))-3*t,.35*(1-eo(t/.9)));q=f(IX,IY);e=eo((t-.55)/.35);im=reticle(im,q,lerpf(620,300,e),e*.95,rot=.9*(1-e)) if e>0 else im;return G(vig(im)).out()
def i_gulf(t):    # one tiny island 24.2-25.3 ; in the middle of the Persian Gulf 27.1 : pull back from the island
    k=eio((t-.35)/1.9);c=Cam(50.172+.9*k,27.994-.35*k,lerpf(10.4,6.55,k)-.02*t);im=ground(c);im=name(im,c,'PERSIAN GULF',51.6,26.75,420,eo((t-2.3)/.3),.0);im=name(im,c,'IRAN',54.2,30.6,330,eo((t-1.9)/.3));im=name(im,c,'SAUDI ARABIA',47.0,25.2,520,eo((t-1.9)/.3));g=fin(im);dot(g,c,FI,t-.25);im=g.out();q=1-eo((t-.40)/.3)
    return lerp(im,G(vig(rv('d',IX,IY,lerpf(93,335,eio(t/.7)))[0])).out(),q) if q>0 else im
def i_sat(t):     # a satellite took this picture 27.9-29.3 ; on Friday morning 29.34-30.5
    w=lerpf(315,205,eio(t/3.5));im,f=rv('d',IX,IY+6,w,0,900);q=f(IX,IY);s=np.array([300+70*t,400.]);b=eo((t-.45)/.4)*(1-eo((t-2.0)/.4))
    if b>0:im=beam(im,s+[0,50],q,1,BB,9,.8*b)
    im=sat(im,s[0],s[1],560,-8);g=G(vig(im));return g.out()
def i_fall(t):    # that same night 31.08-31.9 the bomb fell 32.26-33.0
    k=eio((t-.05)/.55);w=205-22*t;A,f=rv('d',IX,IY+6,w,0,900);B,_=rv('n',IX,IY+6,w,0,900);im=lerp(A,B,k);q=f(IX-3,IY);u=t-1.42
    if .0<t<1.42:
        v=cl((t-.7)/.72);p=np.array([q[0]+260*(1-v),-60+(q[1]+60)*v**1.5]);p0=np.array([q[0]+260*(1-max(v-.12,0)),-60+(q[1]+60)*max(v-.12,0)**1.5])
        if v>0:im=glow(im,[p0,p],(120,200,255),1,9,.95)
    if u>=0:
        im=boom(im,q,min(u*.55,1.5),640);im=boom(im,q,u*.8,330);r=90+900*eo(u/1.3);ov=im.copy();cv2.circle(ov,(int(q[0]),int(q[1])),int(r),(225,240,255),10,cv2.LINE_AA);im=cv2.addWeighted(ov,.8*cl(1-u/1.1),im,1-.8*cl(1-u/1.1),0)
        if u<.14:im=cv2.addWeighted(im,1,np.full_like(im,255),.85*(1-u/.14),0)
    return G(im).out()
def i_farsi(t):   # American officials say 33.88-34.9 it's Farsi Island 35.32-36.1
    k=eio(t/1.5);c=Cam(50.172+.5*(1-k),27.994-.2*(1-k),lerpf(6.6,8.6,k));im=ground(c);g=fin(im);dot(g,c,FI,t+.5);im=g.out();q=eo((t-1.1)/.3)
    if q>0:
        b,f=rv('d',IX,IY,lerpf(330,150,eo((t-1.1)/.9))-3*t,0,840);b=reticle(b,f(IX,IY),lerpf(520,255,eo((t-1.4)/.4)),eo((t-1.4)/.2),YB);g=G(vig(b));T0(g.c,'FARSI ISLAND',W/2,520,128,'OswaldHL700',(1,1,1),eo((t-1.66)/.2),'c',3);im=lerp(im,g.out(),q)
    return im
def i_base(t):    # Iran's Revolutionary Guards kept a base there 36.78-39.3 ; for fast boats 39.42-40.6
    k=eio((t-.2)/1.9);im,f=rv('d',lerpf(IX,190,k),lerpf(IY,328,k),lerpf(110,62,k)-1.2*t,0,840);P=np.array([f(*p) for p in HB]);im=glow(im,P,RB,eio((t-1.5)/1.0),9,1)
    for i in range(4):   # wakes of small boats leaving the harbour
        u=(t-2.7-.28*i)/1.5
        if u>0:
            a,b=np.array([196.,338.5]),np.array([212+7*i,362-4.5*i]);z=eio(u) if u<1 else 1+.9*(u-1);q=np.array([a+(b-a)*max(z-.55,0),a+(b-a)*z]);im=glow(im,[f(*q[0]),f(*q[1])],(255,245,230),1,7,.85);h_=f(*q[1]);cv2.circle(im,(int(h_[0]),int(h_[1])),11,(60,60,255),-1,cv2.LINE_AA);cv2.circle(im,(int(h_[0]),int(h_[1])),11,(255,255,255),3,cv2.LINE_AA)
    return G(vig(im)).out()
ORD=['TEHRAN','MASHHAD','ISFAHAN','TABRIZ','SHIRAZ','BANDAR','QOM','AHVAZ','KERMANSHAH','KARAJ','HAMADAN','QAZVIN','ILAM','KHORRAMABAD','MARIVAN']
def iran(c,a=1,op=.55):im=ground(c);return country(im,c,'IR',a,op)
def i_cities(t):  # explosions in more than a dozen Iranian cities 51.16-53.9
    c=Cam(53.7,31.9,6.22+.05*t);im=iran(c,eo(t/.25),.45)
    for i,n in enumerate(ORD):
        u=t-.35-.15*i;q=c.pt(*CITY[n])
        if u>0:im=boom(im,q,u*.9,130)
    for n,w,lo,la,t0 in(('TEHRAN',230,52.9,36.05,.5),('MASHHAD',280,58.6,35.55,.6),('ISFAHAN',230,53.3,32.2,.8),('TABRIZ',190,47.6,38.55,.9),('SHIRAZ',200,53.8,29.0,1.0)):im=name(im,c,n,lo,la,w,eo((t-t0)/.25))
    g=fin(im)
    for i,n in enumerate(ORD):dot(g,c,CITY[n],t-.35-.15*i)
    return g.out()
def i_toll(t):    # already count dozens of dead 56.3-57.9
    c=Cam(53.0,33.2,6.5+.05*t);im=tone(iran(c,1,.35),.50,.44,.55);g=fin(im)
    for n in ORD:dot(g,c,CITY[n],t+1)
    return g.out()
def i_mash(t):    # Israel says 58.64-59.1 one of the targets 60.3 was Iran's Supreme Leader 61.9
    k=eio((t-.75)/1.5);c=Cam(*mid3((44.0,33.3,5.95),(59.4,36.0,7.0),k));im=ground(c);im=country(im,c,'IL',1,.8);im=country(im,c,'IR',1,.40);im=name(im,c,'ISRAEL',33.2,31.3,260,1);im=name(im,c,'MASHHAD',59.57,35.75,240,eo((t-2.0)/.3));g=fin(im);dot(g,c,CITY['MASHHAD'],t-.5);im=g.out();e=eo((t-2.1)/.4);return reticle(im,c.pt(*CITY['MASHHAD']),lerpf(480,190,e),e,rot=.8*(1-e)) if e>0 else im
def i_who(t):     # when we made this video 62.48-63.5 nobody could say if he was alive 64-65.4
    c=Cam(59.4+.02*t,36.0,7.0+.10*t);im=tone(ground(c),.55,.48,.48);im=name(im,c,'MASHHAD',59.57,35.75,240,1);im=reticle(im,c.pt(*CITY['MASHHAD']),190+10*math.sin(t*5),.9);g=fin(im);T0(g.c,'ALIVE OR DEAD?',W/2,1250,130,EX,(1,1,1),eo((t-1.75)/.2),'c',1);return g.out()
IRQ=(48.8,33.6)
def shots(im,c,P,t,n=5,gap=.16,d=.95,sp=.9,h=.17,R_=150,seed=1):
    """missile trails: a bright head with a tail along curved lines, a flash at the end"""
    r=np.random.RandomState(seed)
    for i in range(n):
        A=(IRQ[0]+r.uniform(-1.2,1.6),IRQ[1]+r.uniform(-1.6,1.4)) if seed!=3 else (51.2+r.uniform(-1,1),29.6+r.uniform(-.7,.7));B=(P[0]+r.uniform(-.28,.28),P[1]+r.uniform(-.3,.3));u=(t-gap*i)/d
        if u<=0:continue
        L=c.pts(arc(A,B,70,h+r.uniform(-.03,.05)));m=min(u,1);i1=max(int(m*69),1);i0=int(max(u*69-46*(1 if u<1 else 1),0));
        if i0<i1:im=glow(im,L[i0:i1+1],(70,150,255),1,8,.95)
        if u<1:q=L[i1];cv2.circle(im,(int(q[0]),int(q[1])),10,(235,250,255),-1,cv2.LINE_AA)
        elif u>=1:im=boom(im,L[-1],(u-1)*d*.9,R_)
    return im
def i_fire(t):    # Iran fired back 66.38-67.7 ; Israel 68.32-69.3 ; Saudi Arabia 69.84-71.1 where American troops are based 73.0
    k=eio((t-3.35)/.9);z0=(45.6,33.0,5.98);c=Cam(*mid3(z0,(48.2,27.2,6.28),k));im=ground(c);im=country(im,c,'IR',eo(t/.3),.55);im=country(im,c,'IL',1,.85)
    im=country(im,c,'SA',eo((t-3.95)/.3),.55) if t>3.95 else im
    im=name(im,c,'ISRAEL',33.3,31.0,270,eo((t-2.5)/.25)*(1-eo((t-3.9)/.3)));im=name(im,c,'IRAN',54.2,32.6,330,1);im=name(im,c,'SAUDI ARABIA',44.4,23.1,620,eo((t-4.35)/.3)*(1-eo((t-5.8)/.2)))
    im=shots(im,c,TLV,t-1.1,7,.17,1.3);im=shots(im,c,ALK,t-4.0,6,.18,1.15,seed=3,h=-.12);g=fin(im);dot(g,c,TLV,t-2.3)
    if t>4.9:dot(g,c,ALK,t-4.9,(.30,.62,1))
    BIG(g.c,'U.S. TROOPS',1190,t-5.95,190,(.55,.78,1));return g.out()
def i_riy(t):     # drones 73.58 at the American Embassy 74.34-75.1 in Riyadh 75.46-76.0
    c=Cam(46.9,24.75,7.02+.10*t);im=ground(c);im=name(im,c,'RIYADH',46.68,24.30,170,eo((t-2.2)/.25));e=c.pt(*RIY);im=boom(im,e,(t-1.95)*.8,210);im=boom(im,e+np.array([12,-10]),(t-2.3)*.8,170);g=fin(im);dot(g,c,RIY,t+.3);im=g.out()
    for i,(A,d) in enumerate((((50.3,27.1),1.95),((50.9,25.9),2.3))):
        L=c.pts(arc(A,RIY,80,.10*(1-2*i)));u=(t+.35)/(d+.35)
        if u<1:im=glow(im,L,(60,170,255),u,5,.6);q,r=at(L,u);im=obj(im,'geran',q[0],q[1],180,r,1,(16,26))
    return im
def i_proof(t):   # it hasn't shown the proof 80.82-82.1 ; Iran denies it 82.68-83.6
    b=t>=2.2;c=Cam(53.7,32.0,6.25+.04*t);im=ground(c);im=country(im,c,'IR',1 if b else .9,.75 if b else .25);im=im if b else tone(im,.60,.54,.54);g=fin(im)
    if not b:BIG(g.c,'NO PROOF',1190,t-.75,225,YL)
    return g.out()
def i_fin(t):     # follow Terrafile 87.94-88.7 ; this map is changing every hour 89.32-91.5
    c=Cam(46.6,30.6,5.98+.02*t);im=ground(c);im=country(im,c,'IR',1,.5);im=country(im,c,'SA',1,.35);im=country(im,c,'IL',1,.6)
    for j in range(3):im=shots(im,c,(TLV,ALK,TLV)[j],t-.2-1.5*j,4,.2,1.3,seed=(1,3,5)[j],h=(.17,-.12,.2)[j],R_=120)
    g=fin(im)
    for n in ORD[:7]:dot(g,c,CITY[n],t+2)
    dot(g,c,FI,t+1,YL);im=g.out();im=cv2.convertScaleAbs(im,alpha=1-.28*eo(t/.3))
    h=int(330*(.86+.14*back(t/.4)));L=cv2.resize(LB,(int(LB.shape[1]*h/LB.shape[0]),h),interpolation=cv2.INTER_AREA);put(im,L,(W-L.shape[1])//2,330-h//2+40);g=G(im);c=g.c
    f_=t-.75;z=(.9+.1*back((t-.05)/.3))*(1-.07*math.sin(3.14*cl(f_/.25)) if f_>0 else 1);c.save();c.translate(W/2,1180);c.scale(z,z);rr(c,-300,-88,600,176,34);c.set_source_rgba(*((.90,.03,.07) if f_<=.12 else (.16,.66,.40)),1);c.fill();T0(c,'+  FOLLOW' if f_<=.12 else 'FOLLOWING',0,38,104,EX,(1,1,1),1,'c',1,sh=0);c.restore();return g.out()
# big words over real clips: clip -> (words, start inside the clip, size)
OVR={'v_d':('30 FEET',.67,250)}
# ---- frame
yg=np.arange(H)/H;SHD=np.clip(1-.50*np.clip((.20-yg)/.15,0,1)-.45*np.clip((yg-.60)/.35,0,1),0,1);SHD=cv2.merge([np.repeat((SHD*255).astype(np.uint8)[:,None],W,1)]*3)
class Vid:
    k=None
    def get(s,k,n):
        if s.k!=k:s.k=k;s.c=cv2.VideoCapture(D+k+'.mp4');s.i=-1;s.f=None
        if n<s.i:s.c.set(1,0);s.i=-1
        while s.i<n:
            ok,f=s.c.read();s.i+=1
            if ok:s.f=f
            else:print('SHORT',k,n)
        return s.f.copy()
VD=Vid()
def frame(n):
    t=n/FPS
    for q in SH:
        k,a,b=q[:3]
        if a<=t+1e-6<b:break
    u=t-a
    if k[:2]=='i_':im=globals()[k](u)
    else:
        im=cv2.multiply(VD.get(k,int(round(u*FPS))),SHD,scale=1/255);z=1.0+.05*u/(b-a);im=cv2.warpAffine(im,np.float32([[z,0,W/2*(1-z)],[0,z,H/2*(1-z)]]),(W,H),flags=cv2.INTER_LINEAR)
    sx=sy=0;z=1+.05*(1-eo(u/.22)) if k not in('i_fin',) and t>.2 else 1
    for tb_ in(.03,32.37,43.32,47.42):
        if tb_<=t<tb_+.45:q=1-(t-tb_)/.45;z+=.03*q;sx=18*q*math.sin(t*95);sy=14*q*math.cos(t*81)
    if z>1.0005 or sx:im=cv2.warpAffine(im,np.float32([[z,0,W/2*(1-z)+sx],[0,z,H/2*(1-z)+sy]]),(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT)
    if t>.2 and u<.09 and k!='zz':im=cv2.addWeighted(im,1,np.full_like(im,255),.14*(1-u/.09),0)
    if k!='i_fin':logo(im)
    g=G(im);c=g.c
    if k in OVR:BIG(c,OVR[k][0],1190,u-OVR[k][1],OVR[k][2],YL)
    caps(c,t);im=g.out()
    if t>END-.35:im=cv2.convertScaleAbs(im,alpha=cl((END-t)/.35))
    return im
if __name__=='__main__':
    if sys.argv[1]=='s':
        r=[]
        T=[float(x) for x in sys.argv[3:]] or [a+(b-a)*f for q in SH for a,b,f in[(q[1],q[2],.8)]]
        for t in T:r.append(cv2.resize(frame(int(t*30)),(270,480),interpolation=cv2.INTER_AREA));cv2.putText(r[-1],f'{t:.1f}',(4,474),0,.45,(0,255,255),1)
        while len(r)%8:r.append(r[0]*0)
        cv2.imwrite(sys.argv[2],np.vstack([np.hstack(r[i:i+8]) for i in range(0,len(r),8)]),[1,85])
    else:
        a,b,o=int(sys.argv[2]),min(int(sys.argv[3]),N),sys.argv[4]
        p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r','30','-i','-','-c:v','libx264','-preset','medium','-crf','16','-pix_fmt','yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-color_range','tv','-vf','scale=out_color_matrix=bt709:out_range=tv',o],stdin=subprocess.PIPE)
        for n in range(a,b):p.stdin.write(frame(n).tobytes())
        p.stdin.close();p.wait();print('done',a,b)
