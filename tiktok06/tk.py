"""Terrafile TikTok 06, vertical 1080x1920. No source text on screen (owner, 29 Dec). Map names = locked printed style. No paper scenes (owner, 30 Dec)."""
import sys,os,json,math,subprocess
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from scenes19 import *
import scenes19 as S
from cut import SH,END
FPS=30;N=int(END*FPS);D='/home/claude/tk6/c/';EX='OswaldEX700'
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
HID=[(81.0,200)]
def caps(c,t):
    if any(a<=t<b for a,b in HID):return
    for i,q in enumerate(CH):
        e=min(q[-1][2]+.45,CH[i+1][0][1]-.04 if i+1<len(CH) else 999)
        if q[0][1]-.04<=t<e:
            sz=98;c.select_font_face(EX);c.set_font_size(sz);ws=[w[0].upper().strip('.,') for w in q];wi=[c.text_extents(s)[4] for s in ws];sp=27;T=sum(wi)+sp*(len(wi)-1);k=min(1,850/T);x=W/2-20-T*k/2;p=cl((t-q[0][1]+.04)/.1);act=max([j for j,w in enumerate(q) if w[1]-.04<=t] or [0])
            for j,(s,z) in enumerate(zip(ws,wi)):
                ot(c,s,x,1405+(1-eo(p))*24,sz*k,YL if j==act else (1,1,1),p,'l',ol=.18);x+=(z+sp)*k
            return
# ---- satellite pictures of the airfield: our own crops, Copernicus Sentinel-2, 7 Sep 2025 (a) and 22 Oct 2026 (b)
R={}
def rimg(k):
    if k not in R:
        b=cv2.imread(f'/home/claude/tk6/sat/rw_{k[0]}.png').astype(np.float32)
        b=np.clip((np.clip(b/255.-(.045 if k[0]=='a' else .008),0,1))**(.80 if k[0]=='a' else .70)*(430 if k[0]=='a' else 380)-6,0,255).astype(np.uint8)
        b=cv2.resize(b,None,fx=4,fy=4,interpolation=cv2.INTER_LANCZOS4);b=cv2.addWeighted(b,1.7,cv2.GaussianBlur(b,(0,0),3.2),-.7,0)
        if len(k)>1:g=cv2.cvtColor(b,cv2.COLOR_BGR2GRAY);b=cv2.addWeighted(tone(cv2.merge([cv2.convertScaleAbs(g,alpha=1.35,beta=-18)]*3),1.0,.86,.76),.88,b,.12,0)
        R[k]=b
    return R[k]
def rv(k,cx,cy,w,rot=0):
    """window of w picture pixels (10 m each) around cx,cy ; gives the picture and a function for points"""
    s=W/(w*4.);c,q=math.cos(rot)*s,math.sin(rot)*s;M=np.float64([[c,-q,W/2-(c*cx*4-q*cy*4)],[q,c,820-(q*cx*4+c*cy*4)]])
    return cv2.warpAffine(rimg(k),M,(W,H),flags=cv2.INTER_LINEAR if s<1.1 else cv2.INTER_CUBIC,borderMode=cv2.BORDER_REFLECT),(lambda x,y:M[:,:2]@np.array([x*4,y*4])+M[:,2])
RA,RZ=(302,443),(338,687);CX,CY=318,565
BOX=[(296,440),(325,440),(362,688),(306,696),(285,600),(271,478)]
def outline(im,f,k,col=RB,w=7,a=1):return glow(im,np.array([f(*p) for p in BOX+BOX[:1]]),col,k,w,a)
AF=(28.011,58.817);TAL=(24.745,59.437)
def near():
    b=np.array(M.border('EE','RU'));d=np.hypot((b[:,0]-AF[0])*.518,b[:,1]-AF[1]);return b,tuple(b[d.argmin()])
BD,BP=near()
def i_dead(t):    # dead 1.4 ; sixteen years 2.5
    im,f=rv('ag',CX,CY,lerpf(600,285,eo(t/2.2))-6*t,.5*(1-eo(t/2.2)));g=G(vig(im));BIG(g.c,'16 YEARS',1190,t-2.05,235,(1,.34,.28));return g.out()
def i_back(t):    # now 3.42 ; somebody is back 3.72-4.6
    im,f=rv('b',CX,CY,275-14*t);h=eo((t-.25)/.35);im=outline(im,f,eio((t-.15)/.7),RB,9);g=G(vig(im));return g.out()
def route(im,c,k,s=210,w=7,sp=True):
    P=c.pts(arc(AF,TAL,90,-.10));im=glow(im,P,(60,170,255),k,w,.95);q,r=at(P,k)
    return (obj(im,'geran',q[0],q[1],s,r,1,(16,26)) if sp else im),q
def dot(g,c,p,t,col=RD):q=c.pt(*p);pin(g,q[0],q[1],t,col)
def i_hour(t):    # NATO capital 5.34-6.08 ; one hour 6.36-7.0
    c=Cam(26.42,59.02-.0*t,8.12+.05*t);im=ground(c);im=country(im,c,'EE',eo(t/.3),.55);im=name(im,c,'TALLINN',24.95,59.57,74,eo((t-.25)/.25));im,q=route(im,c,.12+.80*eio((t+.1)/2.9));g=fin(im);dot(g,c,TAL,t-.2,(.30,.62,1));dot(g,c,AF,t+.5);BIG(g.c,'1 HOUR',1190,t-1.34,240,YL);return g.out()
def i_loc(t):     # Smuravyevo 8.72 ; Russia closed it 10.28 ; 2010 11.3
    e=eio(t/1.5);c=Cam(26.9+(AF[0]-26.9)*e,59.0+(AF[1]-.035-59.0)*e,7.6+3.5*e+.05*t);im=ground(c);g=fin(im);dot(g,c,AF,t+.3);im=g.out();im=name(im,c,'SMURAVYEVO',28.01,58.885,9.5,eo((t-1.25)/.3));g=G(im);BIG(g.c,'CLOSED 2010',1190,t-2.75,190,(1,.42,.36));return g.out()
def i_bord(t):    # less than 20 miles 12.66-13.7 ; border with Estonia 14.1-15.2
    c=Cam(27.70,58.87,9.25+.06*t);im=ground(c);im=country(im,c,'EE',1,.55);im=glow(im,c.pts(BD),RB,1,7,.9);a,b=c.pt(*AF),c.pt(*BP);im=glow(im,[a,b],YB,eio((t-.15)/.7),8,1);im=name(im,c,'RUSSIA',28.25,58.68,20,1);im=name(im,c,'ESTONIA',26.98,58.90,24,1);g=fin(im);dot(g,c,AF,t+.5);BIG(g.c,'<20 MILES',1190,t-.55,215,YL);return g.out()
def i_sat(t):     # last spring, satellites saw 15.9-17.7
    c=Cam(AF[0]+.25,AF[1]-.06,9.6+.1*t);im=ground(c);p=c.pt(*AF);s=np.array([250+190*t,420.]);im=beam(im,s+[0,60],p,eo((t-.45)/.4),BB,9,.85);im=sat(im,s[0],s[1],640,-8);g=fin(im);dot(g,c,AF,t+.5);return g.out()
def i_wipe(t):    # an old storage yard had been cleared 18.0-20.3 ; first time in more than ten years 20.7-23
    w=470-20*t;k=eio((t-1.1)/1.5);A,f=rv('a',CX-14,CY,w);B,_=rv('b',CX-14,CY,w);x=int(W*k);im=A.copy();im[:,:x]=B[:,:x]
    if k>0:im=outline(im,f,eio((t-2.5)/1.0),RB,7,.9)
    g=G(vig(im));c=g.c
    if 0<k<1:c.set_source_rgba(1,1,1,1);c.set_line_width(7);c.move_to(x,0);c.line_to(x,H);c.stroke()
    T0(c,'SEPTEMBER 2025' if k<.5 else 'OCTOBER 2026',W-60,250,52,'OswaldHL700',(1,1,1),1,'r',2);return g.out()
def i_band(t):    # repairing old runways 28.1-29.7 ; less than 125 miles 30.94-32.8 ; from his border 33.1
    c=Cam(28.35-.03*t,58.42,7.62+.02*t);im=ground(c);P=BD[(BD[:,1]>57.5)];P=P[np.argsort(-P[:,1])] if P[0,1]<P[-1,1] else P
    k=eio((t-.5)/2.6);Q=P+np.array([3.42*k,0]);pol=np.vstack([c.pts(P),c.pts(Q)[::-1]]);ov=im.copy();cv2.fillPoly(ov,[np.int32(np.clip(pol,-9000,9000))],(40,40,225),cv2.LINE_AA);im=cv2.addWeighted(ov,.42,im,.58,0)
    im=country(im,c,'EE',1,.6);im=glow(im,c.pts(P),RB,1,8,.95);im=glow(im,c.pts(Q),(80,80,255),1,4,.8*k) if k>.02 else im;im=name(im,c,'ESTONIA',26.05,58.72,95,1);im=name(im,c,'RUSSIA',29.75,58.60,95,1);g=fin(im);dot(g,c,AF,t+.5)
    BIG(g.c,'<125 MILES',1190,t-3.4,210,YL);return g.out()
def i_strip(t):   # what Russia does with a runway 35.1-36.6
    im,f=rv('b',CX,CY,250-8*t);k=max(t-.25,0);u=min((k/1.9)**2,1.6);a,b=np.array(f(*RZ)),np.array(f(*RA));q=a+(b-a)*u;z=1+1.5*max(u-.55,0);r=math.degrees(math.atan2((b-a)[0],-(b-a)[1]))
    im=obj(im,'geran',q[0],q[1],190*z,r,1,(8+90*max(u-.55,0),12+120*max(u-.55,0)));return G(vig(im)).out()
def i_base(t):    # an old airfield can become a drone base 42.8-45 ; less than a month 45.3-46.3
    im,f=rv('b',CX,CY,262-5*t);a,b=np.array(f(*RZ)),np.array(f(*RA));r=math.degrees(math.atan2((b-a)[0],-(b-a)[1]));n=np.array([-(b-a)[1],(b-a)[0]])/np.hypot(*(b-a))
    for i in range(14):
        k=eo((t-.9-.11*i)/.22)
        if k>0:q=a+(b-a)*(.06+.145*(i//2))+n*(62 if i%2 else -62);im=obj(im,'geran',q[0],q[1],128*(1.5-.5*k),r,k,(8,12))
    g=G(vig(im));BIG(g.c,'<1 MONTH',1190,t-3.05,230,YL);return g.out()
def i_line(t):    # draw the line 47.3-48.1 ; runway 49.2 ; Tallinn 49.86 ; 123 miles 51.6-52.9
    c=Cam(26.42,59.02,8.12+.02*t);im=ground(c);im=edges(im,c,['EE'],.7);k=eio((t-.5)/5.0);im=name(im,c,'TALLINN',24.95,59.57,74,eo((t-2.9)/.3));im,q=route(im,c,max(k,.001)*.985,190,9,t>.3);g=fin(im);dot(g,c,TAL,t-2.8,(.30,.62,1));dot(g,c,AF,t+.5)
    if k>.03:n=int(round(123*k));BIG(g.c,f'{n} MILES',1190,t-.5,215,YL if n==123 else (1,1,1))
    return g.out()
def i_q(t):       # one thing nobody has shown 70.6-72.5 ; a picture of a finished runway 73.7-75
    im,f=rv('bg' if t<2.9 else 'b',CX,CY,255+22*t);g=G(vig(im));c=g.c;k=back(cl((t-.9)/.3))
    if t>.9:c.save();c.translate(W/2,800+10*math.sin(t*3));c.scale(k,k);ot(c,'?',0,0,620,(1,.30,.24),1);c.restore()
    return g.out()
def i_fin(t):     # follow Terrafile 79.76 ; watching this map 81.2-82.4
    c=Cam(26.42,58.78,7.75+.03*t);im=ground(c);im=country(im,c,'EE',1,.5);im,q=route(im,c,.25+.12*t,170,8);g=fin(im);dot(g,c,TAL,9,(.30,.62,1));dot(g,c,AF,t+2);im=g.out();im=cv2.convertScaleAbs(im,alpha=1-.28*eo(t/.3))
    h=int(330*(.86+.14*back(t/.4)));L=cv2.resize(LB,(int(LB.shape[1]*h/LB.shape[0]),h),interpolation=cv2.INTER_AREA);put(im,L,(W-L.shape[1])//2,330-h//2+40);g=G(im);c=g.c
    f_=t-.55;z=(.9+.1*back((t-.05)/.3))*(1-.07*math.sin(3.14*cl(f_/.25)) if f_>0 else 1);c.save();c.translate(W/2,1180);c.scale(z,z);rr(c,-300,-88,600,176,34);c.set_source_rgba(*((.90,.03,.07) if f_<=.12 else (.16,.66,.40)),1);c.fill();T0(c,'+  FOLLOW' if f_<=.12 else 'FOLLOWING',0,38,104,EX,(1,1,1),1,'c',1,sh=0);c.restore();return g.out()
# big words over real clips: clip -> (words, start inside the clip, size)
OVR={'v_f':('1 HOUR',1.5,240),'v_e':('600 BUNKERS',.33,160)}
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
    for tb_ in(3.72,41.0,57.1):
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
