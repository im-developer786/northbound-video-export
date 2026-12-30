"""Terrafile TikTok 04, vertical 1080x1920. No source text on screen (owner, 29 Dec). Map names = locked printed style. No paper scenes (owner, 30 Dec)."""
import sys,os,json,math,subprocess
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from scenes19 import *
import scenes19 as S
from cut import SH,END
FPS=30;N=int(END*FPS);D='/home/claude/tk4/c/';EX='OswaldEX700'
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
def lerp(a,b,k):return cv2.addWeighted(a,1-k,b,k,0)
# ---- captions
V=json.load(open('vo.json'));wd=[list(w) for w in V]
CH=[];cur=[]
for w in wd:
    if cur and (w[1]-cur[-1][2]>.35 or len(cur)>=4 or sum(len(x[0])+1 for x in cur)+len(w[0])>17 or cur[-1][0][-1] in'.,?'):CH.append(cur);cur=[]
    cur.append(w)
CH.append(cur)
HID=[(75.0,76.2),(79.8,200)]
def caps(c,t):
    if any(a<=t<b for a,b in HID):return
    for i,q in enumerate(CH):
        e=min(q[-1][2]+.45,CH[i+1][0][1]-.04 if i+1<len(CH) else 999)
        if q[0][1]-.04<=t<e:
            sz=98;c.select_font_face(EX);c.set_font_size(sz);ws=[w[0].upper().strip('.,') for w in q];wi=[c.text_extents(s)[4] for s in ws];sp=27;T=sum(wi)+sp*(len(wi)-1);k=min(1,850/T);x=W/2-20-T*k/2;p=cl((t-q[0][1]+.04)/.1);act=max([j for j,w in enumerate(q) if w[1]-.04<=t] or [0])
            for j,(s,z) in enumerate(zip(ws,wi)):
                ot(c,s,x,1405+(1-eo(p))*24,sz*k,YL if j==act else (1,1,1),p,'l',ol=.18);x+=(z+sp)*k
            return
# ---- scenes, t = seconds from the start of the scene
_B={}
def earth(t,n='bgA',v=.5,x0=656,al=1.35):
    """upright window of the night Earth clip"""
    k=(n,int(t*v*30));f=S.bgv(n,t*v)[:,x0:x0+608];f=cv2.resize(f,(W,H),interpolation=cv2.INTER_CUBIC);return cv2.convertScaleAbs(f,alpha=al,beta=3)
def aim(g,x,y,R,k,col=RD):
    """red aiming mark that closes on the satellite"""
    if k<=0:return
    c=g.c;e=eo(k);r=R*(2.1-1.1*e)
    for w,a in((26,.18),(9,1)):
        c.set_source_rgba(*col,a*e);c.set_line_width(w);c.new_path();c.arc(x,y,r,0,7);c.stroke()
        for q in range(4):u,v=math.cos(q*1.5708),math.sin(q*1.5708);c.new_path();c.move_to(x+u*r*.72,y+v*r*.72);c.line_to(x+u*r*1.28,y+v*r*1.28);c.stroke()
def i_tgt(t):     # satellites 1.80 ; a target 2.68 -> 1.06
    im=earth(t+1);x,y=W/2+8*t,800+6*t;im=sat(im,210+6*t,470,330,-10,.95);im=sat(im,905+5*t,1120,300,6,.95);im=sat(im,x,y,820+20*t,-5);g=fin(im);aim(g,x-30,y,330,(t-.62)/.34);im=g.out()
    return im
def i_safe(t):    # not because of a threat 66.54
    im=earth(t+5);x,y=W/2+8*t,800+4*t;im=sat(im,x,y,840,-5);g=fin(im);k=1-eo((t-.75)/.4)
    if k>0:aim(g,x-30,y,330,1,(1*k+.35*(1-k),.23*k+.35*(1-k),.19*k+.4*(1-k)))
    cross(g,x-30,y,eo((t-.62)/.2)*1,300,34) if t>.62 else None
    return g.out()
DP4=[(230,690),(790,770),(330,930),(850,1040),(400,1190)]
def i_dark(t,off0=1.72):    # Ukraine's drones 4.66 ; went dark 5.42-6.0 -> 1.72 ; in the air 6.5
    c=Cam(34.1+.05*t,48.15,7.55+.03*t);im=night(ground(c));im=S.fline(im,c,eio((t+.6)/1.2),.9,8);P=[];SS=np.array([W*.60,330.])
    for i,(lo,la) in enumerate(DP4):
        h=t-off0-i*.16;x,y=lo,la;v=62*min(t,off0+i*.16);P.append((np.array([x+v-60,y+70*max(h,0)**1.4]),h))
    for q,h in P:
        if h<0:im=beam(im,SS+[0,40],q,eo((t+.4)/.5),BB,7,.85)
        elif h<.4 and int(t*20)%2:im=beam(im,SS+[0,40],q,1,RB,5,.7)
    im=sat(im,*SS,430,-5)
    for q,h in P:im=o3(im,'drRd' if h>0 else 'drR',q[0],q[1],330,16*eo(h/1.2) if h>0 else 0,1,(18,34))
    return fin(im).out()
def i_dk2(t):return i_dark(t+1.55,1.75)
SK4=np.array([800.,330.])
def lk(im,q,on,t,w=760,rot=0,dead=0):
    if on:im=beam(im,SK4+[-60,60],q+np.array([-30,-60]),1,BB,9,.9)
    elif int(t*15)%2 and dead<.8:im=beam(im,SK4+[-60,60],q+np.array([-30,-60]),1,RB,6,.6)
    im=sat(im,*SK4,480,-6);return o3(im,'drR' if on else 'drRd',q[0],q[1],w,rot,1,(30,60))
def i_limit(t):   # speed limit 15.26 -> .66 ; too fast 18.32-18.7 -> 3.7 ; Starlink cut them off 19.9 -> 5.3
    v=95 if t<2.9 else 95+66*eio((t-2.9)/2.2);h=t-5.25;on=h<0;im=S.flyer(t,.9+v/110);q=np.array([500+60*eio((t-2.9)/2)+8*math.sin(t*2),880.+(150*h*h+60*h if h>0 else 0)]);im=lk(im,q,on,t,rot=26*eo(h/1.0) if h>0 else 0,dead=max(h,0));g=fin(im)
    BIG(g.c,f'{int(round(v))} KM/H',1215,t-.6,170,(1,1,1) if on else (1,.30,.24));return g.out()
def i_set(t):     # had set the limit itself 62.78 -> .34
    im=S.flyer(t+3,1.5);h=t-.95;im=lk(im,np.array([500.,800.+(120*h*h+40*h if h>0 else 0)]),h<0,t,rot=22*eo(h) if h>0 else 0);g=fin(im);BIG(g.c,'161 KM/H',1215,t-.3,190,(1,.30,.24));return g.out()
def i_call(t):    # she 31.56 ; didn't answer 31.68-32.4 -> .8
    im=base();x,y=W/2+(9*math.sin(t*90) if t<.72 else 0),790;h=1080;im=obj(im,'phone',x,y,h,0,1,(26,34),1.);im=np.ascontiguousarray(im);g=G(vig(im));c=g.c;a=eo((t+.15)/.15);d=eo((t-.78)/.12)
    c.new_path();c.arc(x,y-170,92,0,7);c.set_source_rgba(.24,.30,.42,a);c.fill();c.new_path();c.arc(x,y-196,34,0,7);c.set_source_rgba(.80,.85,.93,a);c.fill();c.save();c.arc(x,y-170,92,0,7);c.clip();c.new_path();c.arc(x,y-88,66,0,7);c.fill();c.restore()
    if d<1:
        for j in range(3):r=((t*1.3+j/3)%1);c.new_path();c.arc(x,y-170,96+80*r,0,7);c.set_source_rgba(.55,.72,1,.6*(1-r)*(1-d));c.set_line_width(4);c.stroke()
    T0(c,'Maria',x,y+20,72,'Inter SemiBold',(1,1,1),a,'c',0,sh=0);T0(c,'No answer' if d>.5 else 'Calling…',x,y+82,40,'Inter',(1,.42,.38) if d>.5 else (.75,.80,.88),a,'c',0,sh=0)
    c.new_path();c.arc(x,y+310,62,0,7);c.set_source_rgba(.88,.16,.16,a);c.fill();c.set_source_rgba(1,1,1,a);c.set_line_width(17);c.new_path();c.arc(x,y+342,36,3.75,5.67);c.stroke();return g.out()
def i_jet(t):     # Russian jet drone 33.2 ; come down 34.54-34.95 -> 1.66
    c=Cam(26.05-.2*eio(t/1.6),50.80,8.15+.25*eio(t/1.6));im=ground(c);p=c.pts(np.array([(30.5,51.2),(28.2,51.25),(26.6,51.05),S.LUT_]));k=.42+.58*eio((t+.25)/1.9);h=t-1.62;q,r=at(p,k);im=glow(im,p,RB,k,9);im=name(im,c,'LUTSK',25.33,50.40,46,1)
    if h<0:im=obj(im,'jetL',q[0],q[1],300,r,1,(24,46),1.)
    im=S.boom(im,q,h,620);return fin(im).out()
_G2=[None]
def two(e,k,num,t0,t):
    if _G2[0] is None:
        L=[]
        for nm in('drnR','drnRd'):
            b=base()
            for i in range(78):x,y=90+(i%6)*180,76+(i//6)*148;b=o3(b,nm,x,y,168,0,1,(8,12))
            L.append(np.ascontiguousarray(b))
        _G2[0]=L
    A,B=_G2[0];im=lerp(A,B,e) if 0<e<1 else (A if e<=0 else B).copy()
    if k<1:n=int(13*k)*148+2;im[n:]=base()[n:]
    im=cv2.convertScaleAbs(im,alpha=1-.38*eo((t-t0+.3)/.4));g=fin(im);BIG(g.c,num,850,t-t0,330,(1,1,1) if e<.5 else (1,.40,.34));return g.out()
def i_two(t):return two(0,cl((t+.1)/.75),'2,000',.26,t)   # 2,000 44.24
def i_two2(t):return two(eo((t-.62)/.3),1,'2,000',-9,t)   # stuck 48.6
def i_now(t):     # now you 75.08
    im=earth(t+2,'bgA',.5,656,2.3);g=fin(im);BIG(g.c,'NOW YOU',860,t-.06,235,YL);return g.out()
def i_one(t):     # one man's satellites 78.08-79.5
    im=earth(t+7);R=np.random.default_rng(5)
    for i in range(9):
        k=eo((t-.05-i*.10)/.3)
        if k>0:im=sat(im,150+(i%3)*380+R.uniform(-60,60)+8*t,330+(i//3)*350+R.uniform(-60,60)-60*(1-k),300+R.uniform(-40,60),R.uniform(-12,10),k)
    return fin(im).out()
def i_vote(t):   # yes 79.92 -> .06 ; or no 80.72 -> .80
    g=G(cv2.convertScaleAbs(zoom(earth(8+t,'bgA',.5,656,3.2),1.05,W/2,900),alpha=.45));c=g.c
    for s,y,t0,col in(('YES',800,.04,(.16,.66,.40)),('NO',1080,.72,(.80,.15,.13))):
        p=t-t0
        if p>0:c.save();c.translate(W/2,y);k=.9+.1*back(p/.25)+.015*math.sin(t*8);c.scale(k,k);rr(c,-350,-115,700,230,115);c.set_source_rgba(*col,cl(p/.1));c.fill();T0(c,s,0,54,150,EX,(1,1,1),cl(p/.1),'c',1,sh=0);c.restore()
    return g.out()
_E=[None]
def heart(c,x,y,s,col,a):
    c.save();c.translate(x,y);c.scale(s,s);c.new_path();c.move_to(0,.9);c.curve_to(-1.5,-.1,-.95,-1.1,-.42,-.95);c.curve_to(-.15,-.88,0,-.62,0,-.5);c.curve_to(0,-.62,.15,-.88,.42,-.95);c.curve_to(.95,-1.1,1.5,-.1,0,.9);c.close_path();c.set_source_rgba(*col,a);c.fill();c.restore()
def i_end(t):    # like 82.84 -> 1.62 ; follow 83.82 -> 2.6 ; full story written only, 3.3
    if _E[0] is None:
        bg=np.zeros((H,W,3),np.uint8);bg[:]=LF[60,60];s=1254/LF.shape[0];n=900;L=cv2.resize(LF[int(40/s):-int(40/s),int(40/s):-int(40/s)],(n,n),interpolation=cv2.INTER_AREA);m=np.zeros((n,n),np.float32);cv2.circle(m,(n//2,n//2),n//2-4,1,-1);m=cv2.GaussianBlur(m,(0,0),9)[...,None];y,x=250,(W-n)//2;bg[y:y+n,x:x+n]=(L*m+bg[y:y+n,x:x+n]*(1-m)).astype(np.uint8);_E[0]=bg
    k=.80+.20*back(t/.45)+.006*t;im=cv2.warpAffine(_E[0],np.float64([[k,0,W/2*(1-k)],[0,k,700*(1-k)]]),(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE);g=G(im);c=g.c
    a=eo((t-.25)/.25);hit=t-1.62;z=1+.35*math.sin(3.14*cl(hit/.35)) if hit>0 else 1;heart(c,250,1275,72*z,(.98,.17,.30) if hit>0 else (.55,.62,.75),a);T0(c,'LIKE',250,1425,58,EX,(1,1,1),a,'c',1,sh=0)
    if 0<hit<.8:
        for i in range(8):q=i*.785;r=90+130*eo(hit/.6);heart(c,250+r*math.cos(q),1270+r*math.sin(q),17,(.98,.17,.30),1-cl(hit/.7))
    f=t-2.58;z=1-.07*math.sin(3.14*cl(f/.25)) if f>0 else 1;c.save();c.translate(665,1275);c.scale(z,z);rr(c,-285,-80,570,160,30);c.set_source_rgba(*((.90,.03,.07) if f<=.12 else (.16,.66,.40)),a);c.fill();T0(c,'+  FOLLOW' if f<=.12 else 'FOLLOWING',0,34,92,EX,(1,1,1),a,'c',1,sh=0);c.restore();T0(c,'@TERRAFILE' if False else 'TERRAFILE',665,1425,58,EX,(1,1,1),a,'c',1,sh=0)
    p=(t-3.3)/.2
    if p>0:BIG(c,'FULL STORY ON YOUTUBE',1555,t-3.3,78,YL)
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
    sx=sy=0;z=1+.05*(1-eo(u/.22)) if k not in('i_vote','i_end','i_one') and t>.2 else 1
    for tb_ in(2.58,5.42,19.88,34.76,50.36):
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
