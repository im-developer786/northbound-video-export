"""Terrafile TikTok 02, vertical 1080x1920. No source text on screen (owner, 29 Dec). Map names = locked printed style."""
import sys,os,json,math,subprocess
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import scenes17 as S17
from scenes17 import *
from cut import SH,END
FPS=30;N=int(END*FPS);D='/dev/shm/k/c/';EX='OswaldEX700'
# ---- the wooden table, turned upright so it stays at full sharpness
_T=[None]
def tb(t=0,z=.008,dim_=1.):
    if _T[0] is None:_T[0]=cv2.rotate(cv2.imread(M.PN+'table.jpg'),cv2.ROTATE_90_CLOCKWISE)
    s=1.02+z*t;im=cv2.warpAffine(_T[0],np.float64([[s,0,W*.5*(1-s)],[0,s,H*.5*(1-s)]]),(W,H),flags=cv2.INTER_LINEAR)
    return im if dim_==1 else cv2.convertScaleAbs(im,alpha=dim_)
S17.tb=tb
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
for w,a,b in V:
    if w.startswith(',') and wd:wd[-1][0]+=w;wd[-1][2]=b
    else:wd.append([w,a,b])
for w in wd:
    if w[0]=='1,200':w[0]='$1,200'
CH=[];cur=[]
for w in wd:
    if cur and (w[1]-cur[-1][2]>.35 or len(cur)>=4 or sum(len(x[0])+1 for x in cur)+len(w[0])>17 or cur[-1][0][-1] in'.,?'):CH.append(cur);cur=[]
    cur.append(w)
CH.append(cur)
HID=[(1.05,3.9),(8.5,10.3),(55.6,60.2),(94.3,95.4),(97.4,200)]
KEY=('$60,000','COMMANDERS','RECEIPTS','MIKA','DONETSK','WIFE','SUBSCRIPTION','KILLED','MISSING','$12,000','$1,200','$1,000','$8,000','18','HIDING','NEVER','CHANCE')
def caps(c,t):
    if any(a<=t<b for a,b in HID):return
    for i,q in enumerate(CH):
        e=min(q[-1][2]+.45,CH[i+1][0][1]-.04 if i+1<len(CH) else 999)
        if q[0][1]-.04<=t<e:
            sz=98;c.select_font_face(EX);c.set_font_size(sz);ws=[w[0].upper().strip('.,') for w in q];wi=[c.text_extents(s)[4] for s in ws];sp=27;T=sum(wi)+sp*(len(wi)-1);k=min(1,850/T);x=W/2-20-T*k/2;p=cl((t-q[0][1]+.04)/.1);act=max([j for j,w in enumerate(q) if w[1]-.04<=t] or [0])
            for j,(s,z) in enumerate(zip(ws,wi)):
                y=1405+(1-eo(p))*24
                ot(c,s,x,y,sz*k,YL if j==act else (1,1,1),p,'l',ol=.18);x+=(z+sp)*k
            return
# ---- money counter
TOT=[(18.15,27.3,0,1000,18.3),(29.6,32.1,1000,9600,30.1),(32.2,36.1,9600,17900,33.4),(75.36,77.4,17900,60000,75.5)]
def counter(c,t):
    for a,b,v0,v1,j in TOT:
        if a<=t<b:
            v=v0+(v1-v0)*eo((t-j)/.75);p=(t-j)/.75;k=1+.10*math.sin(3.14*cl(p));al=min(cl((t-a)/.15) if v0==0 or a in(29.6,75.36) else 1,cl((b-t)/.12));rr(c,W-44-376,172,376,120,18);c.set_source_rgba(.02,.04,.10,.80*al);c.fill();ot(c,'$'+format(int(round(v/100))*100,','),W-44-188,232,86,YL,al,sc=k,ol=.05)
# ---- graphic scenes (t = seconds from the start of the scene)
FALL=np.random.default_rng(7);FL=[(FALL.uniform(60,1020),FALL.uniform(0,2.4),FALL.uniform(620,980),FALL.uniform(-60,60),FALL.uniform(60,150),FALL.uniform(74,130)) for _ in range(30)]
def rain(im,t):
    for x,d,v,r,w,h in FL:
        y=-120+(t-d)*v*1.15
        if t>d and y<H+150:im=obj(im,'rub',x,y,h,r+w*(t-d),1,(14,22),1.)
    return im
def i_boss(t):   # it went to his own commanders
    g=G(base());c=g.c;person(c,W/2,1130,330,YL,eo(t/.2))
    for i in range(3):
        x=W/2+(i-1)*290;a=eo((t-.15-i*.08)/.25);person(c,x,520,300,(.88,.22,.18),a);c.set_source_rgba(1,.83,.25,a)
        for q in(-1,1):   # shoulder boards
            rr(c,x+q*40-17,461,34,15,4);c.fill()
        rr(c,x-46,362,92,19,8);c.set_source_rgba(.40,.47,.27,a);c.fill();rr(c,x-52,334,104,34,14);c.fill();c.new_path();c.arc(x,362,8,0,7);c.set_source_rgba(1,.83,.25,a);c.fill()
    im=g.out()
    for i in range(9):
        k=eio((t-.35-i*.16)/.65);a=cl((t-.3-i*.16)/.1)*(1-cl((k-.88)/.12));x=W/2+((i%3)-1)*290
        if a>0:im=obj(im,'rub',W/2+(x-W/2)*k,1080+(560-1080)*k,70,-8+16*(i%2),a,(8,12),1.)
    return im
_c=[None]
def i_don(t):   # Donetsk 15.9 -> .75
    ISH_=(69.49,56.112);k=eio(t/1.15);lo=66+(37.80-66)*k;la=55.6+(48.0-55.6)*k;c=Cam(lo,la,5.1+1.5*eio((t-.25)/1.1)+.12*t);im=ground(c);n=90;P=np.array([(ISH_[0]+(DON[0]-ISH_[0])*i/n,ISH_[1]+(DON[1]-ISH_[1])*i/n+2.0*math.sin(3.1416*i/n)) for i in range(n+1)]);im=glow(im,c.pts(P),YB,cl(k*1.02),8);im=name(im,c,'DONETSK',37.80,48.72,250,eo((t-.72)/.2));g=fin(im);pin(g,*c.pt(*DON),t-.75,RD);return g.out()
def i_bill(t):   # $1,000 at 18.2 -> 1.2
    im=tb(t);k=eo((t-.05)/.35);im=slip(im,W/2+300*(1-k),790-120*(1-k),980,-4+14*(1-k),k,'$1,000' if t>1.15 else '',True);return fin(im,0).out()
def i_aid(t):    # humanitarian aid 21.4 -> .1
    im=tb(t);im=slip(im,W/2,790,980,-4,1,'80,000 ₽',True);g=fin(im,0);c=g.c;p=(t-.10)/.2
    if p>0:c.save();c.translate(W/2,1075);c.rotate(-.12);k=1+1.1*(1-eo(p));c.scale(k,k);rr(c,-440,-150,880,300,22);c.set_source_rgba(.93,.12,.12,.10*cl(p));c.fill_preserve();c.set_source_rgba(.86,.08,.08,cl(p*2));c.set_line_width(15);c.stroke();[T0(c,s,0,y,118,EX,(.86,.08,.08),cl(p*2),'c',1,sh=0) for s,y in(('HUMANITARIAN',-18),('AID',112))];c.restore()
    return g.out()
def hfront(im,y,t):
    x=np.linspace(-20,W+20,60);return glow(im,np.stack([x,y+26*np.sin(x/90)+14*np.sin(x/37)],1),RB,eio(t/.35),10)
def i_back(t):   # moved him back 24.6 -> .2 ; away from the front 25.5
    im=hfront(base(),330,t+.2);g=G(im);c=g.c;k=eio((t-.45)/1.2)
    for i in range(9):
        if i!=4:person(c,200+(i%5)*170+(85 if i>4 else 0),520+(i//5)*210,170,(.80,.84,.90),eo((t+.1-i*.02)/.15)*(1-.55*k))
    person(c,W/2,520+k*560,170+110*k,YL,1)
    if k>0:
        c.set_source_rgba(1,.83,.25,.85*cl(k*3));c.set_line_width(9);c.set_dash([26,20]);c.move_to(W/2+190,560);c.line_to(W/2+190,560+k*470);c.stroke();c.set_dash([]);y=560+k*470;c.move_to(W/2+160,y-6);c.line_to(W/2+220,y-6);c.line_to(W/2+190,y+44);c.close_path();c.fill()
    return g.out()
def i_cont(t):im=land(tb(t),'container',W/2,800,560*(1+.02*t),t+.02);return fin(im,0).out()
def i_gen(t):im=land(tb(t),'gen',W/2,800,790*(1+.02*t),t+.02);return fin(im,0).out()
def i_wife(t):   # 8,000 at 32.4 ; officer's wife 34.6
    im=tb(t);im=land(im,'phone',W/2,700,760,t+.3,3)
    for i in range(6):
        k=eio((t-.45-i*.22)/.75);a=1-cl((k-.86)/.14);x0,y0=(W/2+((i%3)-1)*310,1155+(i//3)*135)
        if a>0:im=obj(im,'rub',x0+(W/2-x0)*k,y0+(740-y0)*k,128*(1-.35*k),-3+3*(i%3),a*eo((t+.2-i*.03)/.15),(12,16),1.)
    g=fin(im,0);c=g.c;p=(t-2.35)/.2
    if p>0:c.save();c.translate(W/2,700);c.rotate(.052);k=.9+.1*back(p);c.scale(k,k);c.new_path();c.arc(0,-90,84,0,7);c.set_source_rgba(.16,.72,.42,cl(p));c.fill();c.set_source_rgba(1,1,1,cl(p));c.set_line_width(17);c.set_line_cap(C.LINE_CAP_ROUND);c.move_to(-36,-88);c.line_to(-9,-60);c.line_to(39,-118);c.stroke();T0(c,'To: officer’s wife',0,64,33,'Inter',(1,1,1),cl(p),'c',0,True,sh=0);c.restore()
    return g.out()
def i_rear(t):   # to be moved to the rear 40.65 ; $12,000 at 41.8 -> 1.2
    im=tb(t)
    for i in range(2):im=land(im,'rub',W/2,560+i*330,290,t-.15-i*.25,(-4,3)[i])
    g=fin(im,0);BIG(g.c,'$12,000',1170,t-1.2,230,YL);return g.out()
def i_month(t):  # $1,200 more 45.0 -> .8 ; every month 46.6 -> 2.4
    im=tb(t)
    for i in range(12):im=land(im,'rub',200+(i%3)*340,430+(i//3)*170,118,t-.55 if i==0 else t-2.35-i*.12,0,(8,10))
    g=fin(im,0);BIG(g.c,'$1,200',1170,t-.8,230,YL);return g.out()
def bub(c,x,y,w,ln,a,t,sz=62,col=(.17,.47,.86),h=None):
    bh=h or len(ln)*sz*1.36+56;s=.90+.10*back(t/.3);c.save();c.translate(x,y+bh);c.scale(s,s);c.translate(-x,-y-bh);rr(c,x,y,w,bh,38);c.set_source_rgba(*col,a);c.fill()
    for i,q in enumerate(ln):T0(c,q,x+40,y+28+sz*(1.0+1.36*i),sz,'Inter',(1,1,1),a,'l',0,True,sh=0)
    c.restore();return bh
def ph(t,h=1560,cy=960):
    im=tb(t);return fin(obj(im,'phone',W/2,cy,h*(1+.006*t),0,1,(26,34),1.),0)
def i_sub(t):    # subscription 50.8 -> 1.7
    g=ph(t);c=g.c;x=230;w=620;a=eo((t-.15)/.25);rr(c,x,520,w,560,40);c.set_source_rgba(.12,.15,.22,a);c.fill();T0(c,'STAY IN THE REAR',W/2,640,60,EX,(1,1,1),a,'c',1,sh=0);T0(c,'$1,200',W/2,805,140,EX,YL,a,'c',1,sh=0);T0(c,'every month',W/2,875,42,'Inter',(.75,.80,.88),a,'c',0,True,sh=0);p=(t-1.6)/.2;rr(c,x+45,935,w-90,105,52);c.set_source_rgba(*((.16,.72,.42) if p>0 else (.28,.33,.42)),a);c.fill();T0(c,'SUBSCRIBED' if p>0 else 'SUBSCRIBE',W/2,1007,56,EX,(1,1,1),a,'c',1,sh=0);return g.out()
def i_mum(t):    # If I don't pay by tomorrow 55.7 -> .2 ; zero me out 58.4 -> 2.9
    g=ph(t);c=g.c;T0(c,'Mum',W/2,420,54,'Inter',(1,1,1),1,'c',0,True,sh=0);c.set_source_rgba(1,1,1,.18);c.rectangle(230,455,620,2);c.fill()
    if t>.12:bub(c,236,520,610,['If I don’t pay','by tomorrow,'],cl((t-.12)/.12),t-.12,76)
    if t>2.85:bub(c,236,810,610,['they’ll zero','me out.'],cl((t-2.85)/.12),t-2.85,84,(.86,.14,.13))
    return g.out()
def i_out(t):    # money ran out 76.2 -> .9
    im=tb(t)
    for i in range(15):
        a=1-eo((t-.55-i*.065)/.14)
        if a>0:im=obj(im,'rub',200+(i%3)*340,480+(i//3)*185,128,(-3,2,-2,3,-1)[i%5],a,(12,16),1.)
    return fin(im,0).out()
def i_hit(t):    # a drone hit his truck 77.6 .. 78.0 hit -> .62
    im=tb(t);h=t-.66;q=7*math.sin(t*95)*max(0,1-h/.5) if h>0 else 0;im=obj(im,'pickup',W/2+q,960+q*.6,930/ar('pickup'),0,1,(18,28),1.)
    if h<0:
        k=(t+.12)/.78;k=k*k;im=obj(im,'fpv',-60+(W/2+60)*k,330+(900-330)*k,300,120,1,(40,70),1.)
    g=fin(im,0);c=g.c
    if h>=0:
        for r_,al,col in((720*eo(h/.5),.62*(1-cl(h/.9)),(1,.55,.18)),(420*eo(h/.35),.95*(1-cl(h/.7)),(1,.93,.70))):c.new_path();c.arc(W/2,930,max(r_,1),0,7);c.set_source_rgba(*col,al);c.fill()
    im=g.out();return cv2.convertScaleAbs(im,alpha=1-.35*eo((h-.3)/.5)) if h>.3 else im
def i_car(t):    # sold his car 80.1 -> .8 ; one more chance 82
    im=tb(t);k=eio((t-.75)/.65)
    if k<1:im=obj(im,'car',W/2-1300*k,800,S_CAR,0,1,(16,26),1.)
    im=land(im,'rub',W/2,800,370,t-1.45,-4);return fin(im,0).out()
def i_empty(t):  # nothing left to sell 84.3 -> 1.6
    im=tb(t,.014);a=1-eo((t-1.1)/.35);b=1-eo((t-1.7)/.35);im=obj(im,'rub',W/2,560,300,-4,a,(14,18),1.);im=obj(im,'car',W/2,1010,S_CAR*.86,0,b,(14,22),1.);return fin(im,0).out()
def ar(n):b=M.sprite(n);return b.shape[1]/b.shape[0]
S_CAR=960/ar('car')
def btn(c,s,y,col,a,k=1):
    c.save();c.translate(W/2,y);c.scale(k,k);rr(c,-290,-72,580,144,72);c.set_source_rgba(*col,a);c.fill();T0(c,s,0,32,88,EX,(1,1,1),a,'c',1,sh=0);c.restore()
def i_vote(t):   # message is on your phone 95.5 ; pay by tomorrow 97.5 -> 2.08 ; would you pay 99.1 -> 3.7
    g=ph(t);c=g.c
    if t<2.08 and t>.3:
        q=.5+.5*math.sin(t*9);c.new_path();c.arc(W/2,760,70+16*q,0,7);c.set_source_rgba(.17,.47,.86,.30);c.fill();c.new_path();c.arc(W/2,760,58,0,7);c.set_source_rgba(.17,.47,.86,1);c.fill();T0(c,'1',W/2,783,66,'Inter',(1,1,1),1,'c',0,True,sh=0)
    if t>=2.05:bub(c,236,500,610,['Pay by','tomorrow.'],cl((t-2.05)/.12),t-2.05,96,(.86,.14,.13))
    if t>3.62:
        BIG(c,'WOULD YOU PAY?',925,t-3.66,136,YL);p=t-3.80
        if p>0:btn(c,'YES',1070,(.16,.66,.40),cl(p/.12),.9+.1*back(p/.25)+.02*math.sin(t*8));btn(c,'NO',1245,(.80,.15,.13),cl(p/.12),.9+.1*back(p/.25)+.02*math.sin(t*8+2))
    return g.out()
_E=[None]
def heart(c,x,y,s,col,a):
    c.save();c.translate(x,y);c.scale(s,s);c.new_path();c.move_to(0,.9);c.curve_to(-1.5,-.1,-.95,-1.1,-.42,-.95);c.curve_to(-.15,-.88,0,-.62,0,-.5);c.curve_to(0,-.62,.15,-.88,.42,-.95);c.curve_to(.95,-1.1,1.5,-.1,0,.9);c.close_path();c.set_source_rgba(*col,a);c.fill();c.restore()
def i_end(t):    # like 102.6 -> 2.2 ; follow 103.4 -> 3.0 ; full story 104.9 -> 4.55
    if _E[0] is None:
        bg=np.zeros((H,W,3),np.uint8);bg[:]=LF[60,60];s=1254/LF.shape[0];n=900;L=cv2.resize(LF[int(40/s):-int(40/s),int(40/s):-int(40/s)],(n,n),interpolation=cv2.INTER_AREA);m=np.zeros((n,n),np.float32);cv2.circle(m,(n//2,n//2),n//2-4,1,-1);m=cv2.GaussianBlur(m,(0,0),9)[...,None];y,x=250,(W-n)//2;bg[y:y+n,x:x+n]=(L*m+bg[y:y+n,x:x+n]*(1-m)).astype(np.uint8);_E[0]=bg
    k=.80+.20*back(t/.45)+.006*t;im=cv2.warpAffine(_E[0],np.float64([[k,0,W/2*(1-k)],[0,k,700*(1-k)]]),(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE);g=G(im);c=g.c
    a=eo((t-.25)/.25);hit=t-2.15;z=1+.35*math.sin(3.14*cl(hit/.35)) if hit>0 else 1;heart(c,250,1275,72*z,(.98,.17,.30) if hit>0 else (.55,.62,.75),a);T0(c,'LIKE',250,1425,58,EX,(1,1,1),a,'c',1,sh=0)
    if 0<hit<.8:
        for i in range(8):q=i*.785;r=90+130*eo(hit/.6);heart(c,250+r*math.cos(q),1270+r*math.sin(q),17,(.98,.17,.30),1-cl(hit/.7))
    f=t-2.98;z=1-.07*math.sin(3.14*cl(f/.25)) if f>0 else 1;c.save();c.translate(665,1275);c.scale(z,z);rr(c,-285,-80,570,160,30);c.set_source_rgba(*((.90,.03,.07) if f<=.12 else (.16,.66,.40)),a);c.fill();T0(c,'+  FOLLOW' if f<=.12 else 'FOLLOWING',0,34,92,EX,(1,1,1),a,'c',1,sh=0);c.restore();T0(c,'@TERRAFILE' if False else 'TERRAFILE',665,1425,58,EX,(1,1,1),a,'c',1,sh=0)
    p=(t-4.5)/.2
    if p>0:BIG(c,'FULL STORY ON YOUTUBE',1555,t-4.5,78,YL)
    return g.out()
# ---- frame
yg=np.arange(H)/H;SHD=np.clip(1-.50*np.clip((.20-yg)/.15,0,1)-.45*np.clip((yg-.60)/.35,0,1),0,1);SHD=cv2.merge([np.repeat((SHD*255).astype(np.uint8)[:,None],W,1)]*3)
_r=np.arange(1034);FD=cv2.merge([np.repeat((np.clip(np.minimum(_r/110,(1033-_r)/260),0,1)*255).astype(np.uint8)[:,None],W,1)]*3)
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
        im=VD.get(k,int(round(u*FPS)))
        if k in('a1','a2'):   # the speaker in the upper half, soft copy of the picture behind
            b_=cv2.convertScaleAbs(cv2.resize(cv2.GaussianBlur(cv2.resize(im[:,250:830],(135,240)),(0,0),9),(W,H),interpolation=cv2.INTER_CUBIC),alpha=.42);b_[110:1144]=cv2.add(cv2.multiply(im,FD,scale=1/255),cv2.multiply(b_[110:1144],255-FD,scale=1/255));im=b_
        if k=='e6':
            q=eo((t-73.6)/.5);g_=cv2.cvtColor(im,cv2.COLOR_BGR2GRAY);im=cv2.addWeighted(im,1-q,cv2.merge([cv2.convertScaleAbs(g_,alpha=.62)]*3),q,0)
        im=cv2.multiply(im,SHD,scale=1/255);z=1.0+.05*u/(b-a)
        if k in('b2','a2','e2','e4','f4'):z=1.0+.08*u/(b-a)
        im=cv2.warpAffine(im,np.float32([[z,0,W/2*(1-z)],[0,z,H/2*(1-z)]]),(W,H),flags=cv2.INTER_LINEAR)
        if k in('a1','a2'):im=rain(im,t-1.05)
    sx=sy=0;z=1+.05*(1-eo(u/.22)) if k not in('a2','i_aid','i_month','i_end','i_empty') and t>.2 else 1
    for tb_ in(1.35,21.42,59.05,78.08,97.55):
        if tb_<=t<tb_+.45:q=1-(t-tb_)/.45;z+=.03*q;sx=15*q*math.sin(t*95);sy=12*q*math.cos(t*81)
    if z>1.0005 or sx:im=cv2.warpAffine(im,np.float32([[z,0,W/2*(1-z)+sx],[0,z,H/2*(1-z)+sy]]),(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT)
    if t>.2 and u<.09 and k not in('a2','i_aid'):im=cv2.addWeighted(im,1,np.full_like(im,255),.16*(1-u/.09),0)
    if k!='i_end':logo(im)
    g=G(im);c=g.c
    if t<3.92:BIG(c,'$60,000',1240,t-1.1,270,YL);BIG(c,'TO STAY ALIVE',1445,t-2.6,140)
    if k=='b1':BIG(c,'HE KEPT',1240,t-8.58,150);BIG(c,'THE RECEIPTS',1415,t-9.0,166,YL)
    if k=='e4' and int(t*2.5)%2==0:c.new_path();c.arc(W-110,232,22,0,7);c.set_source_rgba(.95,.1,.1,1);c.fill()
    if k=='f5':BIG(c,'NOW YOU',1380,t-94.36,230,YL)
    counter(c,t);caps(c,t);im=g.out()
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
