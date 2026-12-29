"""Terrafile TikTok 03, vertical 1080x1920. No source text on screen (owner, 29 Dec). Map names = locked printed style. No paper scenes (owner, 30 Dec)."""
import sys,os,json,math,subprocess
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from scenes18 import *
import scenes18 as S
from cut import SH,END
FPS=30;N=int(END*FPS);D='/dev/shm/k/c/';EX='OswaldEX700'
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
# ---- captions
V=json.load(open('vo.json'));wd=[]
FIX={'-year':None,'-old':None,'-16s':None}
for w,a,b in V:
    if w in FIX and wd:wd[-1][0]+=w;wd[-1][2]=b
    else:wd.append([w,a,b])
for w in wd:
    if w[0]=='2' and w[1]<1:w[0]='2 AM'
    if w[0].startswith('Terrif'):w[0]='Terrafile.'
wd=[w for w in wd if not(.45<w[1]<1.1)]   # "in the morning" is said by "2 AM"
CH=[];cur=[]
for w in wd:
    if cur and (w[1]-cur[-1][2]>.35 or len(cur)>=4 or sum(len(x[0])+1 for x in cur)+len(w[0])>17 or cur[-1][0][-1] in'.,?'):CH.append(cur);cur=[]
    cur.append(w)
CH.append(cur)
HID=[(27.9,29.2),(58.36,60.0),(71.5,72.45),(78.86,200)]
def caps(c,t):
    if any(a<=t<b for a,b in HID):return
    for i,q in enumerate(CH):
        e=min(q[-1][2]+.45,CH[i+1][0][1]-.04 if i+1<len(CH) else 999)
        if q[0][1]-.04<=t<e:
            sz=98;c.select_font_face(EX);c.set_font_size(sz);ws=[w[0].upper().strip('.,') for w in q];wi=[c.text_extents(s)[4] for s in ws];sp=27;T=sum(wi)+sp*(len(wi)-1);k=min(1,850/T);x=W/2-20-T*k/2;p=cl((t-q[0][1]+.04)/.1);act=max([j for j,w in enumerate(q) if w[1]-.04<=t] or [0])
            for j,(s,z) in enumerate(zip(ws,wi)):
                ot(c,s,x,1405+(1-eo(p))*24,sz*k,YL if j==act else (1,1,1),p,'l',ol=.18);x+=(z+sp)*k
            return
# ---- softer, deeper flames than the 16:9 version
_FT=None
def fire(t,w,h,seed=0):
    global _FT
    if _FT is None:
        R=np.random.default_rng(11);_FT=[]
        for nx,ny in((5,7),(9,13),(18,26),(40,56)):
            f=cv2.resize(R.random((int(ny*760/640)+1,nx)).astype(np.float32),(360,760),interpolation=cv2.INTER_CUBIC);k=np.linspace(0,1,120,dtype=np.float32)[:,None];_FT.append(np.vstack([f[640:760]*(1-k)+f[:120]*k,f[120:640]]))
    y,x=np.mgrid[0:360,0:360].astype(np.float32);o=0
    for f,k,v in zip(_FT,(.42,.30,.18,.10),(170,260,380,520)):
        f2=np.vstack([f,f[:400]]);s=int((t*v+seed*61)%640);wx=x+9*np.sin(y/38+t*4.1)+5*np.sin(y/17-t*6.3);o=o+k*cv2.remap(f2[s:s+360],wx,y,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT)
    Y=y/360;v=np.clip((o-.60+.52*Y)*2.1,0,1.25);v=cv2.GaussianBlur(v,(0,0),1.2);im=np.dstack([np.clip((v-.78)*1.5,0,1)*150,np.clip((v-.16)*1.02,0,1)**1.35*255,np.clip(v*1.75,0,1)**1.2*255]).astype(np.uint8)
    return cv2.resize(im,(w,h),interpolation=cv2.INTER_CUBIC)
S.fire=fire
# ---- scenes, t = seconds from the start of the scene
def wide(f,t,x0,w=607.5):
    """run a 1920x1080 scene and take an upright window out of it"""
    S.W,S.H=1920,1080
    try:im=f(t)
    finally:S.W,S.H=1080,1920
    x0=int(x0);im=cv2.resize(im[:,x0:x0+int(w)],(W,H),interpolation=cv2.INTER_CUBIC);return cv2.addWeighted(im,1.4,cv2.GaussianBlur(im,(0,0),3),-.4,0)
def door(u):return wide(lambda t:S.i_door(t,8),u,760)
def i_door(t):    # opened 2.18 ; behind it 3.9 ; only fire 4.9 -5.95   (scene opens at 3.3)
    return zoom(door(2.4+t if t<.9 else 3.3+(t-2.15)*1.0 if t>2.15 else 3.3),1.0+.03*t,W/2,900)
def i_boy(t):return zoom(door(2.0+t),1.02+.05*t,W/2,900)   # and the boy 66.3
def i_fire(t):    # straight through the flames 14.96-15.4 -> .6 ; barefoot 16.18
    im=door(6.2+t);z=1.05+.42*eio((t-.1)/1.6);return zoom(im,z,W/2,930)
def i_hit(t):     # Russian drone 6.4 ; hit 7.6 -> 1.65
    im,f=bldg(W/2-150,H*.50,1180,{7:1,9:1});q=f(870,60);k=cl((t+.1)/1.75);h=t-1.65;A=np.array([-330,210.]);p=A+(q-A)*np.array([k,k**1.6])
    if h<0:im=drone(im,p,112+18*k,330)
    im=boom(im,q,h,760)
    if h>.05:im=flames(im,q+np.array([0,30]),430,400,t,eo((h-.05)/.5))
    return fin(zoom(im,1.02+.01*t)).out()
def i_nato(t):    # Romania 10.46 -> .12 ; NATO country 11.5
    c=Cam(25.6,45.55,6.75+.10*t);im=ground(c);im=country(im,c,'RO',eo((t-.05)/.3),.7);return fin(name(im,c,'ROMANIA',24.9,45.9,470,eo((t-.12)/.25))).out()
def i_four(t):    # had 27.88 ; four minutes 28.06 -> .3
    c=Cam(28.21,45.418,11.35+.05*t);im=night(ground(c));im=glow(im,c.pts(np.array(BUA)),YB,1,4,.8);im=name(im,c,'UKRAINE',28.325,45.50,6,.9);im=name(im,c,'GALAȚI',28.075,45.462,5.5,1);p=c.pts(curve(PTH));k=.10+.86*cl(t/2.6);im=glow(im,p,RB,k,8);q,r=M_at(p,k);im=drone(im,q,r,190);g=fin(im);BIG(g.c,'4 MINUTES',1185,t-.28,200,YL);return g.out()
def i_law(t):     # a pilot 30.8 ; may not fire 31.7-32.4 ; missile 32.7 ; fly on 33.6 ; into Ukraine 34.1-34.8 -> 3.4 ; a city 37.2
    c=Cam(28.19,45.415,11.45+.02*t);im=night(ground(c));u=eo((t-3.3)/.5)
    if u>0:
        z=np.zeros((H,W),np.uint8);cv2.fillPoly(z,[np.int32(np.clip(c.pts(p),-30000,30000)*16) for p in M.CT['UA'] if len(p)>60 and min(q[0] for q in p)<28.5],255,cv2.LINE_AA,shift=4);rd_=np.zeros_like(im);rd_[:]=(30,30,190);a=cv2.merge([cv2.convertScaleAbs(z,alpha=.45*u)]*3);im=cv2.add(cv2.multiply(rd_,a,scale=1/255),cv2.multiply(im,255-a,scale=1/255))
    im=glow(im,c.pts(np.array(BUA)),(60,60,255) if u>.1 else YB,1,5,.9);im=name(im,c,'UKRAINE',28.30,45.50,6,eo((t-3.4)/.25));v=eo((t-5.0)/.5);q0=c.pt(28.06,45.44)
    if v>0:gl=np.zeros((H//8,W//8,3),np.uint8);cv2.ellipse(gl,(int(q0[0]/8),int(q0[1]/8)),(34,30),0,0,360,(int(60*v),int(150*v),int(230*v)),-1);im=cv2.add(im,cv2.resize(cv2.GaussianBlur(gl,(0,0),9),(W,H)))
    im=name(im,c,'GALAȚI',28.075,45.465,5.5,eo((t-5.0)/.3));f=np.array([400+8*t,1190-6*t]);dq=np.array([600-10*t,960.]);im=drone(im,dq,268,170);im=obj(im,'f16',f[0],f[1],270,22,1,(30,50),1.);g=fin(im);k=eio((t-1.4)/1.5)
    if k>0 and t<4.9:
        a=np.array([f[0]+50,f[1]-125]);e=np.array(c.pt(28.31,45.475));p=np.stack([a+(e-a)*s for s in np.linspace(0,1,30)]);cc=g.c
        for i in range(0,int(29*k),2):cc.new_path();cc.move_to(*p[i]);cc.line_to(*p[i+1]);cc.set_source_rgba(1,.88,.82,.95);cc.set_line_width(9);cc.stroke()
        s=cl((t-3.35)/.2)
        if s>0:
            m_=p[18]
            for sg in(1,-1):cc.new_path();cc.move_to(m_[0]-62*s,m_[1]-62*sg*s);cc.line_to(m_[0]+62*s,m_[1]+62*sg*s);cc.set_source_rgb(1,.2,.16);cc.set_line_width(24);cc.stroke()
    return g.out()
def i_put(t):     # in Romania 43.0 -> .75
    c=Cam(25.4,45.4,6.8+.05*t);im=country(ground(c),c,'RO',1,.65);im=name(im,c,'ROMANIA',23.7,45.3,330,eo((t-.7)/.2));k=eo((t-.1)/.3);q=c.pt(27.3,46.9);return fin(obj(im,'radar',q[0],q[1]-60-260*(1-k),430,0,k,(20,18),1.)).out()
def i_see(t):     # see a missile 44.64-45.3 ; much earlier 45.4-46.2
    c=Cam(31.5,48.6,5.55+.03*t);im=ground(c);im=country(im,c,'RO',.8,.55);p=c.pts(arc((41.0,53.6),(31.6,49.6),70,.34));k=cl((t-.1)/3.6);im=glow(im,p,RB,k,8);q,r=M_at(p,k);z=np.array(c.pt(26.9,46.6));a=.30*eo((t-.5)/.3)
    ov=im.copy();cv2.fillConvexPoly(ov,np.int32([z+[0,-40],q+np.array([-14,-70]),q+np.array([14,70])]),(255,205,120));im=cv2.addWeighted(ov,a,im,1-a,0);im=obj(im,'radar',z[0],z[1],270,0,1,(16,14),1.);return fin(obj(im,'ball',q[0],q[1],62,r-90,1,(18,34),1.)).out()
def i_targ(t):    # those radars 51.5 ; get hit first 52.2-52.9 ; Poland 53.78 -> 2.36 ; Romania 55.04 -> 3.62
    c=Cam(22.7,48.6,5.98+.04*t);im=ground(c);im=country(im,c,'PL',eo((t-2.3)/.25),.65);im=country(im,c,'RO',eo((t-3.56)/.25),.65);im=name(im,c,'POLAND',19.2,51.6,470,eo((t-2.36)/.2));im=name(im,c,'ROMANIA',24.3,45.7,360,eo((t-3.62)/.2))
    for i,(lo,la) in enumerate([(16.4,54.0),(22.6,53.5),(26.9,47.8),(28.3,44.4)]):q=c.pt(lo,la);im=ring(im,(q[0],q[1]),120,t+i*.2,(60,60,255),eo((t-.75-.1*i)/.2));im=obj(im,'radar',q[0],q[1]-24,170,0,1,(10,8),1.)
    return fin(im).out()
def i_money(t):   # fifty-six 58.42 ; weapons 60.68 ; for Ukraine 61.14-61.8 -> 3.0
    c=Cam(29.6,46.0,5.72+.04*t);im=ground(c);u=eo((t-3.0)/.25);im=country(im,c,'RO',1,.65);im=country(im,c,'UA',u,.65);im=glow(im,c.pts(arc((25.0,45.9),(31.2,49.0),50,.25)),(120,235,150),eio((t-2.1)/.9),9);im=name(im,c,'ROMANIA',24.8,45.9,430,1);im=name(im,c,'UKRAINE',32.0,48.8,560,u);g=fin(im);BIG(g.c,'€56 MILLION',1230,t-.06,190,YL);return g.out()
_N=[None]
def near(t):
    if _N[0] is None:
        S.W,S.H=1920,1080;S.i_radar(0,13);S.W,S.H=1080,1920;x0=474;cr=lambda b:cv2.addWeighted((q:=cv2.resize(b[:,x0:x0+608],(W,H),interpolation=cv2.INTER_CUBIC)),1.4,cv2.GaussianBlur(q,(0,0),3),-.4,0);_N[0]=(cr(S._RB),cr(pic('radarbg')))
    a,b=_N[0];im=lerp(a,b,eo((t-5.0)/.35))
    if t>5.0:gl=np.zeros((H//8,W//8,3),np.uint8);p=.5+.5*math.sin((t-5)*7);cv2.ellipse(gl,(67,158),(62,17),0,0,360,(20,int(20+10*p),int(90+90*p)),3);im=cv2.add(im,cv2.resize(cv2.GaussianBlur(gl,(0,0),3),(W,H),interpolation=cv2.INTER_CUBIC))
    if t>2.8:
        k=(t-2.8)/5.5;p=np.array([1180-1000*k,150+130*k]);a_=.32*eo((t-3.2)/.3)*(1-eo((t-4.9)/.3));ov=im.copy();cv2.fillConvexPoly(ov,np.int32([(540,560),p+np.array([-20,-90]),p+np.array([40,110])]),(255,205,120));im=cv2.addWeighted(ov,a_,im,1-a_,0);im=obj(im,'ball',p[0],p[1],80,173,1,None,1.)
    return im
def i_near(t):    # now you 71.56 ; radar near your home 72.5 ; sees 74.6 -> 3.1 ; town on the list 76.5-78.4 -> 5.0
    g=G(zoom(near(t),1+.012*t,W/2,900));BIG(g.c,'NOW YOU',1330,t-.06,230,YL,t-.9 if t>.9 else None);return g.out()
def btn(c,s,y,col,a,k=1):
    c.save();c.translate(W/2,y);c.scale(k,k);rr(c,-290,-72,580,144,72);c.set_source_rgba(*col,a);c.fill();T0(c,s,0,32,88,EX,(1,1,1),a,'c',1,sh=0);c.restore()
def i_vote(t):   # yes 78.92 -> .06 ; or no 79.68 -> .82
    g=G(cv2.convertScaleAbs(zoom(near(7.36+t),1.09,W/2,900),alpha=.45));c=g.c
    for s,y,t0,col in(('YES',800,.04,(.16,.66,.40)),('NO',1080,.72,(.80,.15,.13))):
        p=t-t0
        if p>0:c.save();c.translate(W/2,y);k=.9+.1*back(p/.25)+.015*math.sin(t*8);c.scale(k,k);rr(c,-350,-115,700,230,115);c.set_source_rgba(*col,cl(p/.1));c.fill();T0(c,s,0,54,150,EX,(1,1,1),cl(p/.1),'c',1,sh=0);c.restore()
    return g.out()
_E=[None]
def heart(c,x,y,s,col,a):
    c.save();c.translate(x,y);c.scale(s,s);c.new_path();c.move_to(0,.9);c.curve_to(-1.5,-.1,-.95,-1.1,-.42,-.95);c.curve_to(-.15,-.88,0,-.62,0,-.5);c.curve_to(0,-.62,.15,-.88,.42,-.95);c.curve_to(.95,-1.1,1.5,-.1,0,.9);c.close_path();c.set_source_rgba(*col,a);c.fill();c.restore()
def i_end(t):    # like 82.36 -> 1.74 ; follow 83.12 -> 2.5 ; full story 84.64 -> 4.0
    if _E[0] is None:
        bg=np.zeros((H,W,3),np.uint8);bg[:]=LF[60,60];s=1254/LF.shape[0];n=900;L=cv2.resize(LF[int(40/s):-int(40/s),int(40/s):-int(40/s)],(n,n),interpolation=cv2.INTER_AREA);m=np.zeros((n,n),np.float32);cv2.circle(m,(n//2,n//2),n//2-4,1,-1);m=cv2.GaussianBlur(m,(0,0),9)[...,None];y,x=250,(W-n)//2;bg[y:y+n,x:x+n]=(L*m+bg[y:y+n,x:x+n]*(1-m)).astype(np.uint8);_E[0]=bg
    k=.80+.20*back(t/.45)+.006*t;im=cv2.warpAffine(_E[0],np.float64([[k,0,W/2*(1-k)],[0,k,700*(1-k)]]),(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE);g=G(im);c=g.c
    a=eo((t-.25)/.25);hit=t-1.72;z=1+.35*math.sin(3.14*cl(hit/.35)) if hit>0 else 1;heart(c,250,1275,72*z,(.98,.17,.30) if hit>0 else (.55,.62,.75),a);T0(c,'LIKE',250,1425,58,EX,(1,1,1),a,'c',1,sh=0)
    if 0<hit<.8:
        for i in range(8):q=i*.785;r=90+130*eo(hit/.6);heart(c,250+r*math.cos(q),1270+r*math.sin(q),17,(.98,.17,.30),1-cl(hit/.7))
    f=t-2.48;z=1-.07*math.sin(3.14*cl(f/.25)) if f>0 else 1;c.save();c.translate(665,1275);c.scale(z,z);rr(c,-285,-80,570,160,30);c.set_source_rgba(*((.90,.03,.07) if f<=.12 else (.16,.66,.40)),a);c.fill();T0(c,'+  FOLLOW' if f<=.12 else 'FOLLOWING',0,34,92,EX,(1,1,1),a,'c',1,sh=0);c.restore();T0(c,'@TERRAFILE' if False else 'TERRAFILE',665,1425,58,EX,(1,1,1),a,'c',1,sh=0)
    p=(t-3.98)/.2
    if p>0:BIG(c,'FULL STORY ON YOUTUBE',1555,t-3.98,78,YL)
    return g.out()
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
    sx=sy=0;z=1+.05*(1-eo(u/.22)) if k not in('i_vote','i_end') and t>.2 else 1
    for tb_ in(7.6,9.55,34.05,52.3):
        if tb_<=t<tb_+.45:q=1-(t-tb_)/.45;z+=.03*q;sx=18*q*math.sin(t*95);sy=14*q*math.cos(t*81)
    if z>1.0005 or sx:im=cv2.warpAffine(im,np.float32([[z,0,W/2*(1-z)+sx],[0,z,H/2*(1-z)+sy]]),(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT)
    if t>.2 and u<.09 and k!='i_vote':im=cv2.addWeighted(im,1,np.full_like(im,255),.14*(1-u/.09),0)
    if k!='i_end':logo(im)
    g=G(im);c=g.c;caps(c,t);im=g.out()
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
