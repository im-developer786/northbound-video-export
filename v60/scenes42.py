
import cv2,numpy as np,math,os
import nbmap as M
from hlib import *
from nbmap import *
from nbmap import obj,glow,name,country,edges,ground,push,Cam,over

SHADE=None
def vig(im):
    global SHADE
    if SHADE is None:
        y,x=np.mgrid[0:270,0:480];r=np.hypot((x-240)/300,(y-135)/170);SHADE=cv2.resize(np.clip(1.06-.30*np.clip(r-.45,0,2)**1.4,0,1)*255,(W,H)).astype(np.uint8);SHADE=cv2.merge([SHADE]*3)
    return cv2.multiply(im,SHADE,scale=1/255)
SATC='Map: Sentinel-2 cloudless 2016 · Borders: Natural Earth'
def fin(im,c=None):
    g=G(vig(im))
    if c!='':T0(g.c,'Imagery: Sentinel-2 cloudless 2016 by EOX (CC BY 4.0), contains modified Copernicus data · Natural Earth',W-40,H-18,13,'Inter',(.86,.89,.93),.55,'r',0,False,.4)
    return g
def big(g,t,x,y,sz,col=(1,1,1),a=1,al='c',f='OswaldHL700'):
    c=g.c;w=tw(c,t,sz,f);x=x-w/2 if al=='c' else x-w if al=='r' else x
    c.move_to(x,y);c.text_path(t);c.set_line_width(sz*.13);c.set_source_rgba(0,0,0,.7*a);c.stroke_preserve();c.set_source_rgba(*col,a);c.fill()
YL=(1,.824,.235);RUC=(1,.165,.122)
_TC={}
def T0(c,t,x,y,sz,font='Inter',col=(1,1,1),a=1,al='l',ls=0,bold=False,sh=.85):
    if a<=0:return
    k=(t,sz,font,col,al,ls,bold,sh)
    if k not in _TC:
        sf=C.ImageSurface(C.FORMAT_ARGB32,2000,int(sz*2)+20);cc=C.Context(sf);T1(cc,t,{'l':20,'c':1000,'r':1980}[al],int(sz*1.4)+8,sz,font,col,1,al,ls,bold,sh);_TC[k]=sf
    c.set_source_surface(_TC[k],x-{'l':20,'c':1000,'r':1980}[al],y-int(sz*1.4)-8);c.paint_with_alpha(a)
def T1(c,t,x,y,sz,font='Inter',col=(1,1,1),a=1,al='l',ls=0,bold=False,sh=.85):
    if a<=0:return
    c.select_font_face(font,C.FONT_SLANT_NORMAL,C.FONT_WEIGHT_BOLD if bold else C.FONT_WEIGHT_NORMAL);c.set_font_size(sz)
    w=c.text_extents(t)[4]+ls*len(t);x0=x-w/2 if al=='c' else x-w if al=='r' else x
    def go():
        if ls:
            q=x0
            for ch in t:c.move_to(q,y);c.show_text(ch);q+=c.text_extents(ch)[4]+ls
        else:c.move_to(x0,y);c.show_text(t)
    for d,k in((3,.10),(2,.18),(1,.30)):   # soft dark halo instead of a box
        c.set_source_rgba(0,0,0,k*sh*a)
        for dx,dy in((d,0),(-d,0),(0,d),(0,-d)):c.save();c.translate(dx,dy);go();c.restore()
    c.set_source_rgba(*col,a);go()
def pillL(g,s,x,y,col=YL,a=1):
    if a<=0:return
    c=g.c;c.select_font_face('OswaldHL700');c.set_font_size(30);e=c.text_extents(s);w=e[4]+30
    def rr(x0,y0,ww,h,r):c.new_path();c.arc(x0+ww-r,y0+r,r,-1.5708,0);c.arc(x0+ww-r,y0+h-r,r,0,1.5708);c.arc(x0+r,y0+h-r,r,1.5708,3.1416);c.arc(x0+r,y0+r,r,3.1416,4.7124);c.close_path()
    for d,k in((8,.08),(5,.12),(2,.16)):rr(x-w/2-d,y-24-d+5,w+2*d,46+2*d,10+d);c.set_source_rgba(0,0,0,k*a);c.fill()
    rr(x-w/2,y-24,w,46,10);c.set_source_rgba(.031,.055,.094,.86*a);c.fill();c.rectangle(x-w/2,y-24,6,46);c.set_source_rgba(*col,a);c.fill()
    c.set_source_rgba(1,1,1,a);c.move_to(x+3-e[4]/2,y+10);c.show_text(s)
fa=lambda t,out=None:cl(t/.3)*(1 if out is None else 1-cl(out/.25))
def bot(g,s,t,out=None,y=H-150):pillL(g,s,W/2,y,YL,fa(t,out))
def bigL(g,s,x,y,t,sz=104,out=None):
    a=fa(t,out)
    if a<=0:return
    c=g.c;c.save();c.translate(x,y);c.select_font_face('OswaldHL700');c.set_font_size(sz);e=c.text_extents(s);c.move_to(-e[4]/2,sz*.36);c.text_path(s);c.set_line_join(C.LINE_JOIN_ROUND);c.set_line_width(10);c.set_source_rgba(0,0,0,.65*a);c.stroke_preserve();c.set_source_rgba(1,1,1,a);c.fill();c.restore()
def pinL(g,x,y,s,t,col=RUC,dy=-56):
    a=fa(t)
    if a<=0:return
    c=g.c;c.new_path();c.arc(x,y,11,0,7);c.set_source_rgba(*col,a);c.fill_preserve();c.set_line_width(4);c.set_source_rgba(1,1,1,a);c.stroke()
    if s:pillL(g,s,x,y+dy,col,a)
def capP(g,s):T0(g.c,s,60,H-38,17,'Inter SemiBold',(.92,.94,.97),.82,'l',1)
def pin(g,x,y,t,col=RD):
    c=g.c;k=back(t/.35)
    if t<=0:return
    r=(t%1.3)/1.3;c.new_path();c.arc(x,y,16+60*r,0,7);c.set_source_rgba(*col,.7*(1-r));c.set_line_width(5);c.stroke();c.new_path();c.arc(x,y,17*k,0,7);c.set_source_rgb(*col);c.fill_preserve();c.set_source_rgb(1,1,1);c.set_line_width(5);c.stroke()
#BODY
YB=(40,190,255);RB=(50,50,255);WB=(255,255,255)      # BGR line colours: open question / blocked / plain
def at(q,f):
    """point and heading on a screen polyline"""
    q=np.asarray(q,float);d=np.r_[0,np.cumsum(np.hypot(*np.diff(q,axis=0).T))];L=d[-1]*cl(f);p=np.array([np.interp(L,d,q[:,i]) for i in(0,1)]);e=max(d[-1]*.012,1);a=np.array([np.interp(max(L-e,0),d,q[:,i]) for i in(0,1)]);b=np.array([np.interp(min(L+e,d[-1]),d,q[:,i]) for i in(0,1)]);v=b-a;return p,math.degrees(math.atan2(v[1],v[0]))+90
def ride(im,c,path,f,spr,h,a=1,back_=False,sh=(9,13)):
    p,r=at(c.pts(path),f);return obj(im,spr,p[0],p[1],h,r+(180 if back_ else 0),a,sh)
def route(im,c,path,f=1,col=YB,w=6,a=1):return glow(im,c.pts(path),col,f,w,a)
def badge(g,x,y,n,t,col=YL,out=0):
    a=fa(t)
    if a<=0:return
    k=back(t/.4);q=g.c;q.new_path()
    for d,o_ in((9,.10),(5,.18)):q.arc(x,y,(25+d)*k,0,7);q.set_source_rgba(0,0,0,o_);q.fill()
    q.arc(x,y,25*k,0,7);q.set_source_rgba(.03,.055,.094,.94);q.fill_preserve();q.set_source_rgba(*col,1);q.set_line_width(4);q.stroke();q.select_font_face('OswaldHL700');q.set_font_size(32*k);e=q.text_extents(str(n));q.move_to(x-e[2]/2-e[0],y+11.5*k);q.set_source_rgb(1,1,1);q.show_text(str(n))
def cross(g,x,y,t,s=30):
    if t<=0:return
    k=eo(t/.3);q=g.c;q.set_line_cap(C.LINE_CAP_ROUND)
    for w,cc in((15,(0,0,0)),(9,RUC)):
        q.set_line_width(w);q.set_source_rgba(*cc,1 if w<15 else .45);q.new_path();q.move_to(x-s,y-s);q.line_to(x-s+2*s*cl(k*2),y-s+2*s*cl(k*2));q.stroke()
        if k>.5:q.move_to(x+s,y-s);q.line_to(x+s-2*s*cl(k*2-1),y-s+2*s*cl(k*2-1));q.stroke()
# MAP TEXT = LOCKED STYLE (claude/terrafile-map-style-locked.md + onscreen-text-locked.md), owner reminder 28 Dec 2026:
#  - country/place names ONLY with name(): printed on the ground, appear when the voice says them. NEVER a pillL/lab box for a name.
#  - no headings on maps. One big number (bigL, fades in, no zoom). At most one small bottom tag, only for a claim or its source.
#  - copy THIS file for the next episode (not v55, which had boxes) and compare a still with NB39 before the full render.
#BODY
YB=(40,190,255);RB=(50,50,255);WB=(255,255,255);Rr=(50,50,255);BL=(230,140,60);RT_=(60,50,215)
def at(q,f):
    q=np.asarray(q,float);d=np.r_[0,np.cumsum(np.hypot(*np.diff(q,axis=0).T))];L=d[-1]*cl(f);p=np.array([np.interp(L,d,q[:,i]) for i in(0,1)]);e=max(d[-1]*.012,1);a=np.array([np.interp(max(L-e,0),d,q[:,i]) for i in(0,1)]);b=np.array([np.interp(min(L+e,d[-1]),d,q[:,i]) for i in(0,1)]);v=b-a;return p,math.degrees(math.atan2(v[1],v[0]))+90
def ride(im,c,path,f,spr,h,a=1,sh=(9,13)):
    p,r=at(c.pts(path),f);return obj(im,spr,p[0],p[1],h,r,a,sh)
def lerp(a,b,e):return tuple(a[i]+(b[i]-a[i])*e for i in range(len(a)))
def cross(g,x,y,t,s=30):
    if t<=0:return
    k=eo(t/.3);q=g.c;q.set_line_cap(C.LINE_CAP_ROUND)
    for w,cc in((s*.5,(0,0,0)),(s*.3,RUC)):
        q.set_line_width(w);q.set_source_rgba(*cc,1 if cc[0] else .45);q.new_path();q.move_to(x-s,y-s);q.line_to(x-s+2*s*cl(k*2),y-s+2*s*cl(k*2));q.stroke()
        if k>.5:q.move_to(x+s,y-s);q.line_to(x+s-2*s*cl(k*2-1),y-s+2*s*cl(k*2-1));q.stroke()
def ring(g,x,y,t,col=YL,r=26):
    a=fa(t)
    if a<=0:return
    c=g.c;u=(t%1.4)/1.4;c.new_path();c.arc(x,y,r+34*u,0,7);c.set_source_rgba(*col,.7*(1-u));c.set_line_width(4);c.stroke();c.new_path();c.arc(x,y,r*back(t/.35),0,7);c.set_line_width(5);c.set_source_rgba(*col,a);c.stroke()
def lab(g,s,p,t,col=YL,dy=0,dx=0,out=None):
    if t>0:pillL(g,s,p[0]+dx,p[1]+dy,col,fa(t,out))
def arrow(g,a,b,f,col,w=16,al=1):
    if f<=0:return
    a=np.array(a,float);b=a+(np.array(b,float)-a)*f;v=b-a;L=np.hypot(*v)
    if L<30:return
    v/=L;n=np.array([-v[1],v[0]]);q=g.c;P=[a+n*w*.35,b-v*w*2.2+n*w*.55,b-v*w*2.4+n*w*1.5,b,b-v*w*2.4-n*w*1.5,b-v*w*2.2-n*w*.55,a-n*w*.35]
    for o,cc,k in(((5,8),(0,0,0),.45),((0,0),col,.95)):
        q.new_path();[q.line_to(*(p+np.array(o))) for p in P];q.close_path();q.set_source_rgba(*cc,k*al);q.fill()
def dark():
    global _DK
    if _DK is None:y,x=np.mgrid[0:H,0:W];r=np.hypot((x-W/2)/1250,(y-H*.45)/800);v=np.clip(1-r*.75,0,1)[...,None];_DK=(np.array([44,28,14])*v+np.array([18,10,5])*(1-v)).astype(np.uint8)
    return _DK.copy()
_DK=None;SPR={}
def boom(im,x,y,v,s=1):
    if v<0 or v>1.6:return im
    gl=np.zeros((H//4,W//4,3),np.uint8);cv2.circle(gl,(int(x/4),int(y/4)),int((7+16*eo(v/.5))*s),(90,180,255),-1);gl=cv2.resize(cv2.GaussianBlur(gl,(0,0),9*s),(W,H));return cv2.add(im,cv2.convertScaleAbs(gl,alpha=max(0,1.35-.85*v)))
def stand(im,x,y,h,a=1):
    if a<=0:return im
    k='nato'
    if k not in SPR:
        b=cv2.copyMakeBorder(M.sprite('nato').copy(),12,12,12,12,cv2.BORDER_CONSTANT);o=cv2.GaussianBlur(cv2.dilate(b[...,3],np.ones((11,11),np.uint8)),(0,0),2);al=b[...,3:].astype(np.float32)/255;b[...,:3]=(cv2.convertScaleAbs(b[...,:3],alpha=1.12,beta=6)*al+235*(1-al)).astype(np.uint8);b[...,3]=np.maximum(b[...,3],cv2.convertScaleAbs(o,alpha=.8));SPR[k]=b
    b=SPR[k];bh,bw=b.shape[:2];w=h*bw/bh;ov=np.zeros((40,120,4),np.uint8);cv2.ellipse(ov,(60,20),(50,13),0,0,360,(0,0,0,170),-1);ov=cv2.GaussianBlur(ov,(0,0),4)
    im=over(im,ov,np.float32([[0,0],[120,0],[120,40],[0,40]]),np.float32([[x-w*.7,y-h*.05],[x+w*.8,y-h*.05],[x+w*.8,y+h*.05],[x-w*.7,y+h*.05]]),a)
    return over(im,b,np.float32([[0,0],[bw,0],[bw,bh],[0,bh]]),np.float32([[x-w/2,y-h],[x+w/2,y-h],[x+w/2,y],[x-w/2,y]]),a)
def fcard(im,k,x,y,w,a=1):
    """small flag card"""
    if a<=0:return im
    f=M.flag(k);h=w*.625;b=np.dstack([f,np.full(f.shape[:2],255,np.uint8)]);b=cv2.copyMakeBorder(b,14,14,14,14,cv2.BORDER_CONSTANT,value=(255,255,255,255));z=back(a) if a<1 else 1
    bh,bw=b.shape[:2];q=np.float32([[x-w/2*z,y-h/2*z],[x+w/2*z,y-h/2*z],[x+w/2*z,y+h/2*z],[x-w/2*z,y+h/2*z]]);sh=np.zeros((60,90,4),np.uint8);sh[12:48,12:78,3]=150;sh=cv2.GaussianBlur(sh,(0,0),6)
    im=over(im,sh,np.float32([[12,12],[78,12],[78,48],[12,48]])*1.,q+np.array([5,8]),cl(a)) if 0 else im
    return over(im,b,np.float32([[0,0],[bw,0],[bw,bh],[0,bh]]),q,cl(a*2))
def person(q,x,y,s,col,a,hollow=0):
    if a<=0:return
    q.new_path();q.arc(x,y-.62*s,.23*s,0,7)
    def body():
        w,h,r=.62*s,.86*s,.22*s;x0,y0=x-w/2,y-.32*s;q.new_path();q.arc(x0+w-r,y0+r,r,-1.5708,0);q.arc(x0+w-r*.6,y0+h-r*.6,r*.6,0,1.5708);q.arc(x0+r*.6,y0+h-r*.6,r*.6,1.5708,3.1416);q.arc(x0+r,y0+r,r,3.1416,4.7124);q.close_path()
    for i in(0,1):
        if i:body()
        if hollow:q.set_source_rgba(*col,min(1,.95*a+.0));q.set_line_width(max(2.5,s*.055));q.stroke()
        else:q.set_source_rgba(0,0,0,.5*a);q.set_line_width(max(3,s*.12));q.stroke_preserve();q.set_source_rgba(*col,a);q.fill()
EE=(25.6,58.75);LV=(25.2,56.95);LT=(23.9,55.35);KG=(20.51,54.71);MOS=(37.62,55.75);HAV=(-82.345,23.139);PAB=(25.77,54.98);ULU=(28.40,59.68);PRI=(28.63,60.35)
B3=('EE','LV','LT');NM3=(('ESTONIA',(25.75,58.68),225,3.0),('LATVIA',(25.0,56.86),225,4.1),('LITHUANIA',(23.85,55.33),250,4.9))
def n3(im,c,a=1):
    for n,p,w,_ in NM3:im=name(im,c,n,*p,w,a)
    return im
def b3(im,c,a=1,op=.8):
    for i,k in enumerate(B3):im=country(im,c,k,a[i] if hasattr(a,'__len__') else a,op)
    return im
# ---------------- NB40 maps ----------------
BRG=[(37.02,45.232),(36.93,45.231),(36.85,45.231),(36.79,45.222),(36.72,45.206),(36.64,45.206),(36.606,45.212),(36.604,45.228),(36.592,45.243),(36.572,45.256),(36.5435,45.277),(36.526,45.288),(36.519,45.2928),(36.5067,45.3073),(36.505,45.310),(36.5015,45.314),(36.498,45.318),(36.495,45.3208),(36.4884,45.3238),(36.478,45.3268),(36.465,45.330),(36.44,45.332),(36.40,45.333)]
FER=[(36.665,45.337),(36.655,45.345),(36.64,45.352),(36.618,45.356)]
KAV=[(37.02,45.40),(36.90,45.42),(36.80,45.43),(36.745,45.41),(36.715,45.372),(36.69,45.35),(36.672,45.340)]
R280=[(39.72,47.23),(38.92,47.24),(38.2,47.13),(37.55,47.12),(37.2,47.0),(36.8,46.79),(36.33,46.75),(35.85,46.80),(35.37,46.84),(35.12,46.70),(34.85,46.42),(34.66,46.23),(34.58,46.08),(34.553,45.99),(34.50,45.86),(34.40,45.72)]
CHO=(34.553,45.988);SYV=(34.455,45.942);HEN=(34.813,46.160);ARMP=(33.655,46.135)
ARM=[(35.12,46.70),(34.6,46.50),(34.1,46.33),(33.80,46.27),(33.66,46.21),(33.655,46.135),(33.69,46.08),(33.75,46.02),(33.86,45.92)]
ARB=[(34.62,46.25),(34.72,46.215),(34.79,46.18),(34.813,46.160),(34.824,46.13),(34.8349,46.0609),(34.8563,45.9798),(34.8963,45.8934),(34.9507,45.7955),(34.9983,45.7122),(35.0541,45.6428),(35.1273,45.5806),(35.1994,45.5131),(35.279,45.4285),(35.3666,45.3631),(35.4358,45.3161),(35.5139,45.2858)]
BRs,FEs,KAs,R2s,ARMs,ABs=[smooth(p) for p in(BRG,FER,KAV,R280,ARM,ARB)]
KH='p1_kh101'
def clock(g,x,y,r,mn,a=1,frm=650):
    """round clock; mn = minutes after midnight; amber wedge from frm to mn"""
    if a<=0:return
    q=g.c;q.new_path();q.arc(x+4,y+8,r+10,0,7);q.set_source_rgba(0,0,0,.45*a);q.fill();q.arc(x,y,r+8,0,7);q.set_source_rgba(.05,.08,.13,.96*a);q.fill();q.arc(x,y,r,0,7);q.set_source_rgba(.95,.96,.97,a);q.fill()
    an=lambda m:(m%60)/60*2*math.pi-math.pi/2
    if mn>frm:
        q.new_path();q.move_to(x,y);q.arc(x,y,r*.93,an(frm),an(frm)+(mn-frm)/60*2*math.pi);q.close_path();q.set_source_rgba(1,.23,.17,.62*a);q.fill()
    for i in range(12):
        z=i/12*2*math.pi;q.set_line_width(6 if i%3==0 else 3);q.set_source_rgba(.1,.12,.16,a);q.move_to(x+math.cos(z)*r*.82,y+math.sin(z)*r*.82);q.line_to(x+math.cos(z)*r*.93,y+math.sin(z)*r*.93);q.stroke()
    for ang,L,w in(((mn/60%12)/12*2*math.pi-math.pi/2,.50,11),(an(mn),.78,7)):q.set_line_width(w);q.move_to(x,y);q.line_to(x+math.cos(ang)*r*L,y+math.sin(ang)*r*L);q.stroke()
    q.arc(x,y,9,0,7);q.set_source_rgba(1,.23,.17,a);q.fill()
def _com(f,t,d):
    im=dark();a=cv2.imread(os.path.dirname(os.path.abspath(__file__))+'/'+f);h,w=a.shape[:2];s=1.42+.05*t/d;p=eo(t/.4);W2,H2=w*s+90,h*s+70;x,y=W/2,H*.47+(1-p)*60
    g=G(im);q=g.c;x0,y0,r=x-W2/2,y-H2/2,26;q.new_path();q.arc(x0+W2-r,y0+r,r,-1.5708,0);q.arc(x0+W2-r,y0+H2-r,r,0,1.5708);q.arc(x0+r,y0+H2-r,r,1.5708,3.1416);q.arc(x0+r,y0+r,r,3.1416,4.7124);q.close_path();q.set_source_rgba(1,1,1,p);q.fill();im=g.out()
    m=np.float32([[s,0,x-w*s/2],[0,s,y-h*s/2]]);f=cv2.warpAffine(a,m,(W,H),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_CONSTANT,borderValue=(255,255,255));k=np.zeros((H,W),np.uint8);cv2.rectangle(k,(int(x-w*s/2)+2,int(y-h*s/2)+2),(int(x+w*s/2)-2,int(y+h*s/2)-2),255,-1);k3=cv2.merge([cv2.convertScaleAbs(k,alpha=p)]*3)
    im=cv2.add(cv2.multiply(f,k3,scale=1/255),cv2.multiply(im,255-k3,scale=1/255));g=G(im);T0(g.c,'Comment on our last video',60,H-38,17,'Inter SemiBold',(.92,.94,.97),.82,'l',1);return g.out()

def night(im,k):
    """k 0 = day, 1 = night"""
    if k<=0:return im
    n=cv2.transform(im,np.float32([[.34,.20,.08],[.09,.20,.07],[.05,.09,.13]]));n=cv2.add(n,(16,8,3,0));return cv2.addWeighted(n,k,im,1-k,0) if k<1 else n

def smoke(im,x,y,t,s=1):
    """dark smoke that grows after a hit"""
    if t<=0:return im
    m=np.zeros((H//4,W//4),np.uint8);n=9
    for i in range(n):
        u=(t*.32+i/n)%1;r=(6+26*u)*s;cv2.circle(m,(int((x+90*u*s+10*math.sin(i*9+t))/4),int((y-120*u*s)/4)),int(r*.62),int(215*(1-u)*cl(t/1.0)),-1)
    m=cv2.resize(cv2.GaussianBlur(m,(0,0),5),(W,H));q=cv2.merge([cv2.convertScaleAbs(m,alpha=.85)]*3);k=np.empty_like(im);k[:]=(30,30,34);return cv2.add(cv2.multiply(k,q,scale=1/255),cv2.multiply(im,255-q,scale=1/255))

def hit(im,x,y,t,s=1.3):
    if t<0:return im
    im=smoke(im,x,y,t-.25,s*1.15);f=cl((t-.2)/.5)
    if f>0:
        gl=np.zeros((H//4,W//4,3),np.uint8);cv2.circle(gl,(int(x/4),int(y/4)),int(9*s*(1+.12*math.sin(t*17))),(30,120,255),-1);cv2.circle(gl,(int(x/4),int(y/4)),int(4.5*s),(110,215,255),-1);im=cv2.add(im,cv2.convertScaleAbs(cv2.resize(cv2.GaussianBlur(gl,(0,0),4*s),(W,H)),alpha=f*(.85+.12*math.sin(t*23+x))))
    return boom(im,x,y,t,s)

def tick(g,x,y,t,s=40):
    if t<=0:return
    k=eo(t/.35);q=g.c;P=np.array([[x-s,y],[x-s*.25,y+s*.7],[x+s*1.1,y-s*.8]]);p=partial(P,1) if 0 else P;n=2 if k<.4 else 3;Z=[P[0],P[0]+(P[1]-P[0])*min(1,k/.4)]+([P[1]+(P[2]-P[1])*(k-.4)/.6] if k>.4 else [])
    for w,cc,al in((s*.5,(0,0,0),.45),(s*.3,(.25,.85,.40),1)):
        q.new_path();q.move_to(*Z[0]);[q.line_to(*z) for z in Z[1:]];q.set_line_width(w);q.set_source_rgba(*cc,al);q.stroke()
# ---------------- NB41: satellite pictures and maps ----------------
RW='/dev/shm/n/raw/';IMS={}
FL_=np.array([(37.62,50.32),(37.55,50.0),(37.75,49.65),(37.95,49.25),(38.05,48.92),(37.82,48.60),(37.45,48.42),(37.10,48.20),(36.75,47.98),(36.25,47.72),(35.80,47.50),(35.30,47.52),(34.60,47.55),(33.95,47.25),(33.40,46.80),(32.65,46.58),(31.95,46.50),(31.45,46.25)]);FLs=smooth(FL_)
KH=(40.035,44.677);MAY=(40.10,44.61);BOR=(42.18,51.365);MAR=(43.79,48.64);ZAP=(35.14,47.84)
AZR=smooth([(36.4,46.75),(37.3,46.35),(38.15,46.0),(38.75,45.62),(39.22,45.30),(39.69,45.22),(39.87,44.85),KH],300,14)
def pic(n):
    if n not in IMS:
        a=cv2.imread(RW+n);IMS[n]=a
        if n=='r2_01_after.jpg':   # the analyst's Ukrainian label in English, same place
            g=np.full((60,360,3),(38,34,46),np.uint8);sf=C.ImageSurface(C.FORMAT_RGB24,720,120);c=C.Context(sf);c.set_source_rgb(.18,.13,.15);c.paint();c.select_font_face('Inter',C.FONT_SLANT_NORMAL,C.FONT_WEIGHT_BOLD);c.set_font_size(58);e=c.text_extents('Probably a Su-34');c.move_to(360-e[4]/2,80);c.set_source_rgb(1,1,1);c.show_text('Probably a Su-34');sf.flush();b=np.frombuffer(sf.get_data(),np.uint8).reshape(120,720,4)[...,:3]
            u=cv2.resize(a,None,fx=4,fy=4,interpolation=cv2.INTER_LANCZOS4);u=cv2.addWeighted(u,1.5,cv2.GaussianBlur(u,(0,0),3),-.5,0);x0,y0,x1,y1=474*4,123*4,650*4,152*4;m=np.zeros(u.shape[:2],np.uint8);cv2.rectangle(m,(x0+16,y0),(x1-16,y1),255,-1);cv2.rectangle(m,(x0,y0+16),(x1,y1-16),255,-1);[cv2.circle(m,q,16,255,-1) for q in((x0+16,y0+16),(x1-16,y0+16),(x0+16,y1-16),(x1-16,y1-16))]
            t=u.copy();t[y0:y1,x0:x1]=cv2.resize(b,(x1-x0,y1-y0),interpolation=cv2.INTER_AREA);u[m>0]=t[m>0];IMS[n]=u
        else:
            k=min(4,max(1,3200/a.shape[1]));u=cv2.resize(a,None,fx=k,fy=k,interpolation=cv2.INTER_LANCZOS4) if k>1 else a
            IMS[n]=cv2.addWeighted(u,1.4,cv2.GaussianBlur(u,(0,0),2.5),-.4,0) if k>1 else u
        IMS[n+'k']=IMS[n].shape[1]/a.shape[1]
    return IMS[n],IMS[n+'k']
def view(n,keys,t,part=None):
    """camera over a still; keys = [(t,(cx,cy,width))] in the original pixels; returns picture and a map to the screen"""
    a,k=pic(n)
    if part:a=a[int(part[0]*a.shape[0]):int(part[1]*a.shape[0])]
    q=keys[-1][1]
    for (t0,p),(t1,r) in zip(keys,keys[1:]):
        if t<t1:e=eio((t-t0)/(t1-t0)) if t>t0 else 0;q=tuple(p[i]+(r[i]-p[i])*e for i in range(3));break
    s=W/q[2]
    if s/k<.6:r_=max(s/k*1.4,.1);a=cv2.resize(a,None,fx=r_,fy=r_,interpolation=cv2.INTER_AREA);k=k*r_
    m=np.float64([[s/k,0,W/2-q[0]*s],[0,s/k,H/2-q[1]*s]]);im=cv2.warpAffine(a,m,(W,H),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REFLECT);return im,lambda x,y:(W/2+(x-q[0])*s,H/2+(y-q[1])*s),s
def dimx(im,polys,k):
    if k<=0:return im
    m=np.zeros((H//4,W//4),np.uint8)
    for p in polys:cv2.fillPoly(m,[np.int32(np.array(p)/4)],255)
    m=cv2.resize(cv2.GaussianBlur(m,(0,0),2),(W,H));q=cv2.convertScaleAbs(m,alpha=.58*k,beta=255*(1-.58*k));return cv2.multiply(im,cv2.merge([q]*3),scale=1/255)
circ=lambda f,x,y,r,s,ry=None:[(f(x,y)[0]+r*s*math.cos(a),f(x,y)[1]+(ry or r)*s*math.sin(a)) for a in np.linspace(-1.6,4.68,60)]
box=lambda f,x0,y0,x1,y1:[f(x0,y0),f(x1,y0),f(x1,y1),f(x0,y1)]
def card(n,rc,t,d,w=1300,cy=.46,zz=.05):
    """crop of a real screenshot as a clean card on the dark ground"""
    im=dark();a,k=pic(n);x0,y0,x1,y1=[int(v*k) for v in rc];a=a[y0:y1,x0:x1];z=w/a.shape[1]*(1+zz*t/d);p=eo(t/.4);hh=a.shape[0]*z;x=W/2-w*(1+zz*t/d)/2;y=H*cy-hh/2+(1-p)*50;o=cv2.warpAffine(a,np.float64([[z,0,x],[0,z,y]]),(W,H),flags=cv2.INTER_AREA if z<1 else cv2.INTER_CUBIC);m=np.zeros((H,W),np.uint8);cv2.rectangle(m,(int(x)+2,int(y)+2),(int(x+a.shape[1]*z)-2,int(y+hh)-2),255,-1);m3=cv2.merge([cv2.convertScaleAbs(m,alpha=p)]*3);im=cv2.add(cv2.multiply(o,m3,scale=1/255),cv2.multiply(im,255-m3,scale=1/255));return im,(x,y,z*k,rc)
# ---------------- NB42: Zaporizhzhia ----------------
DNI=(35.04,48.46);KRE=(33.42,49.07);CHE=(32.06,49.44);KAN=(31.47,49.76);ZOL=(32.04,49.67)
RIV=smooth([(30.55,50.50),(30.62,50.25),(30.95,49.98),(31.45,49.77),(31.75,49.62),(32.06,49.50),(32.55,49.30),(33.0,49.12),(33.42,49.06),(33.95,48.88),(34.35,48.68),(34.75,48.50),(35.05,48.47),(35.18,48.38),(35.10,48.15),(35.13,47.95),(35.09,47.86),(35.08,47.78),(34.75,47.60),(34.35,47.53),(33.95,47.35),(33.55,46.90),(33.35,46.76),(32.75,46.64),(32.3,46.52)],500,7)
CR0='Satellite: Copernicus Sentinel-2, 6 December 2026'
def endS(im,cred):g=G(vig(im));capP(g,cred);return g
def satz():
    if 'satz.png' not in IMS:
        a=cv2.imread(RW+'s1_01.jpg').astype(np.float32)/255;a=np.clip(a,0,1)**1.55*.74;a=a*np.float32([1.10,1.0,.92])+np.float32([.085,.055,.025]);cv2.imwrite(RW+'satz.png',np.clip(a*255,0,255).astype(np.uint8))
def sat(keys,t):satz();return view('satz.png',keys,t)
DAMp=[(600,349),(622,338),(650,336),(672,350),(690,384)];PREp=[(583,632),(600,618),(655,594),(672,586)];CABp=[(553,905),(572,890),(594,868),(600,850)]
RVp=smooth([(655,250),(648,345),(640,430),(632,520),(626,600),(650,672),(735,765),(850,850),(960,935),(1060,1040)],200,9)
on=lambda f,P:np.array([f(*p) for p in P])
def nm(g,s,p,t,sz=46,col=(1,1,1)):big(g.c and g,s,p[0],p[1],sz,col,eo(t/.35)) if t>0 else None
def spr(im,n,x,y,w,a=1,rot=0,flip=False):
    """cut-out seen from the side, w = width on the screen, x,y = its centre"""
    if a<=0:return im
    b=sprite(n);b=b[:,::-1] if flip else b;bh,bw=b.shape[:2];h=w*bh/bw;r=math.radians(rot);R=np.array([[math.cos(r),-math.sin(r)],[math.sin(r),math.cos(r)]]);q=np.array([[-w/2,-h/2],[w/2,-h/2],[w/2,h/2],[-w/2,h/2]])@R.T+np.array([x,y]);return over(im,b,np.float32([[0,0],[bw,0],[bw,bh],[0,bh]]),np.float32(q),a)
_BG={}
def sky(k='n'):
    if k not in _BG:
        y=np.linspace(0,1,H)[:,None];x=np.linspace(-1,1,W)[None];hz=.70
        A,B=((np.array([34,20,10]),np.array([92,60,34])) if k=='n' else (np.array([120,88,60]),np.array([190,168,148])))
        u=np.clip(y/hz,0,1)**1.6*(1-.25*x*x);im=A*(1-u[...,None])+B*u[...,None];w=np.clip((y-hz)/(1-hz),0,1)*(1-.0*x);wa=(B*.62)*(1-w[...,None])+(A*.55)*w[...,None];im=np.where((y>hz)[...,None]*np.ones((1,W,1),bool),wa,im);_BG[k]=np.clip(im,0,255).astype(np.uint8)
    return _BG[k].copy()
BY=.525;BW=1840;B2=(W/2,H*.64,1640)
def brg(im,x=W/2,y=H*BY,w=BW,hole=0,refl=True):
    h=w*514/2024
    if refl:
        b=sprite('n_arch')[::-1];q=np.float32([[x-w/2,y+h*.42],[x+w/2,y+h*.42],[x+w/2,y+h*1.05],[x-w/2,y+h*1.05]]);im=over(im,b,np.float32([[0,0],[2024,0],[2024,514],[0,514]]),q,.20)
    if hole<1:im=spr(im,'n_arch',x,y,w,1)
    if hole>0:im=spr(im,'n_archhole',x,y,w,hole)
    return im
HX,HY=W/2+BW*.085,H*BY-BW*.118;DX,DY=W/2+1640*.085,H*.64-1640*.118;CW,CH=640,474      # the hole in the upper deck on the screen
def ripple(im,t):
    y0=int(H*.70);n=H-y0;yy,xx=np.mgrid[0:n,0:W].astype(np.float32);d=(3+5*yy/n)*np.sin(yy*.16+t*2.2+np.sin(xx*.006+t)*1.4);im[y0:]=cv2.remap(im[y0:],xx+d,yy,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT);return im
def bar(im,x,y,w,ang):
    """barrier: the arm turns on its post"""
    b=sprite('n_barrier');h0,w0=b.shape[:2];s=w/w0;base=b.copy();base[:,int(w0*.212):]=0;post=b.copy();post[:,:int(w0*.915)]=0;post[:int(h0*.43)]=0;arm=b.copy();arm[:,:int(w0*.212)]=0;arm[int(h0*.43):]=0
    px,py=w0*.20,h0*.335;r=math.radians(ang);R=np.array([[math.cos(r),math.sin(r)],[-math.sin(r),math.cos(r)]]);Z=np.float32([[0,0],[w0,0],[w0,h0],[0,h0]])
    f=lambda q:np.float32((q-np.array([w0/2,h0/2]))*s+np.array([x,y]))
    im=over(im,post,Z,f(Z),1);im=over(im,arm,Z,f((Z-np.array([px,py]))@R.T+np.array([px,py])),1);return over(im,base,Z,f(Z),1)
def i_close(t,d):   # 2.5 = 0 : closed 2.6
    im=sky();z=1+.05*t/d;im=ripple(brg(im,W/2,H*.44,BW*.92*z),t);k=eio((t-.9)/1.3);im=bar(im,W*.46,H*.765,1180,72*(1-k));g=G(vig(im));r=.5+.5*math.sin(t*7);c=g.c;c.new_path();c.arc(W*.46-1180*.41,H*.765-1180*.175,26+20*r,0,7);c.set_source_rgba(1,.15,.1,.35*r);c.fill();bigL(g,'11:00 PM',W*.80,H*.16,t-.3,120);return g.out()
def tl(g,y,lab,x0,x1,col,k,a):
    c=g.c;T0(c,lab,x0,y-64,46,'OswaldHL700',(1,1,1),a,'l',1)
    if k>0:c.new_path();c.rectangle(x0,y-36,(x1-x0)*k,72);c.set_source_rgba(*col,.95*a);c.fill()
def i_clk(t,d):   # 12.6 = 0 : as long as the truce 1.6
    g=G(dark());k=eio((t-.3)/2.2);x0,x1=W*.17,W*.83;tl(g,H*.40,'BRIDGE CLOSED',x0,x1,(.92,.18,.14),k,fa(t));tl(g,H*.64,'TRUCE',x0,x1,(.20,.62,.86),k,fa(t-.2));bigL(g,f'{int(round(48*k))} HOURS',W/2,H*.84,t-.4,110);c=g.c
    for x in(x0,x0+(x1-x0)*k):c.set_source_rgba(1,1,1,.55*fa(t));c.set_line_width(3);c.move_to(x,H*.30);c.line_to(x,H*.70);c.stroke()
    return cv2.copyTo(vig(g.out()),None)
def pair(t,top,A,B):
    g=G(dark());T0(g.c,top,W/2,H*.20,58,'OswaldHL700',(.80,.85,.92),fa(t),'c',4);c=g.c;c.set_source_rgba(1,1,1,.16);c.set_line_width(3);c.move_to(W/2,H*.32);c.line_to(W/2,H*.76);c.stroke()
    for x,(lb,tm,t0,col) in((W*.27,A),(W*.73,B)):
        T0(c,lb,x,H*.40,52,'OswaldHL700',col,fa(t-t0),'c',2);bigL(g,tm,x,H*.58,t-t0-.15,210)
    return vig(g.out())
RR=(1,.36,.30);BB=(.42,.78,1)
def i_tm(t,d):return pair(t,'DECEMBER 30',('BRIDGE CLOSED','11:00 PM',5.9,RR),('TRUCE BEGINS','11:01 PM',2.4,BB))
def i_tm2(t,d):return pair(t,'JANUARY 1',('BRIDGE OPENS','11:00 PM',2.6,RR),('TRUCE ENDS','11:01 PM',.2,BB))
def m_city(t,d):   # 49.5 = 0 : Zaporizhzhia .5 ; 700,000 2.2
    region('a');e=eio(t/3.4);c=Cam(*lerp((32.0,48.6,5.9),(35.1,47.85,7.6),e));im=ground(c);im=country(im,c,'UA',1,.62*(1-.75*eo((t-1.6)/1.5)));x,y=c.pt(*ZAP);im=name(im,c,'ZAPORIZHZHIA',35.12,48.03+.30*(1-e),130+150*(1-e),eo((t-.4)/.35));g=fin(im);ring(g,x,y,t-.5,RUC,18);bigL(g,'700,000 PEOPLE',W/2,H*.82,t-2.3,130);return g.out()
def m_front(t,d):   # 56.3 = 0 : 13 miles 1.9 ; river 4.0 ; Dnipro 4.9
    region('z');c=Cam(*lerp((35.25,47.80,8.9),(35.18,47.74,9.35),eio(t/5)));im=ground(c);im=glow(im,c.pts(FLs),RB,eio((t-.2)/1.0),8,.95);im=name(im,c,'ZAPORIZHZHIA',35.44,47.83,62,1);im=glow(im,c.pts([(35.20,47.74),(35.22,47.535)]),YB,eio((t-1.4)/.7),7,1-.6*eo((t-4)/.5))
    if t>3.9:im=glow(im,c.pts(RIV),(235,170,70),eio((t-3.9)/1.5),12,.9);im=name(im,c,'DNIPRO',34.86,48.06,44,eo((t-4.9)/.35))
    g=fin(im);bigL(g,'13 MILES',W*.76,H*.66,t-2.0,140,t-4.0 if t>4 else None);return g.out()
def s_halves(t,d):   # 63.9 = 0 : center .8 ; other side 2.6
    im,f,s=sat([(0,(660,620,1290)),(d,(640,620,1230))],t);im=glow(im,on(f,RVp),(240,180,80),1,9,.55);g=endS(im,CR0);nm(g,'CITY CENTER',f(880,560),t-.7,64);nm(g,'KHORTYTSKYI DISTRICT',f(255,770),t-2.7,58);return g.out()
def s_three(t,d):   # 71 = 0 : three 0-2 ; no longer worked 6.0 ; one 12
    im,f,s=sat([(0,(650,622,1270)),(3,(650,622,1250)),(8.2,(650,622,1250)),(d,(630,600,620))],t);o=eo((t-8.0)/.7)
    for P,t0,bad in((DAMp,.4,5.0),(CABp,1.0,6.0),(PREp,1.6,99)):im=glow(im,on(f,P),RB if t>bad else YB,eio((t-t0)/.6),11,1-(.55*o if bad<99 else 0))
    g=endS(im,CR0);q=1-.75*o
    for s_,p,t0 in(('THE DAM',(775,345),.7),('CABLE-STAYED BRIDGE',(775,905),1.3),('PREOBRAZHENSKY BRIDGE',(835,645) if t<8.2 else (730,650),1.9)):
        if t>t0:big(g,s_,*f(*p),46,(1,1,1),eo((t-t0)/.35)*(q if 'PRE' not in s_ else 1))
    for P,t0 in((DAMp,5.0),(CABp,6.0)):p=f(*P[2]);cross(g,p[0],p[1],t-t0,34)
    if t>8.4:p=f(627,606);ring(g,p[0],p[1],t-8.4,YL,70)
    return g.out()
def m_det(t,d):   # 87.2 = 0 : through another city .8 ; 4 to 5 hours 2.9
    region('z');c=Cam(*lerp((35.1,48.12,8.55),(35.1,48.12,8.75),t/d));im=ground(c);P=smooth([(35.02,47.83),(34.88,48.0),(34.80,48.22),(34.93,48.43),(35.07,48.475),(35.22,48.40),(35.28,48.2),(35.24,48.0),(35.18,47.85)]);im=glow(im,c.pts(P),YB,eio((t-.2)/3.0),9);im=name(im,c,'ZAPORIZHZHIA',35.12,47.70,105,1);im=name(im,c,'DNIPRO',35.04,48.62,62,eo((t-1.1)/.35));g=fin(im);bigL(g,'4–5 HOURS',W*.76,H*.50,t-2.7,150);return g.out()
_r2=np.random.default_rng(8);HT=[(_r2.uniform(.04,.96),_r2.uniform(.05,.95),_r2.uniform(0,3.4)) for _ in range(46)]
def s_count(t,d):   # 94.4 = 0 : 5,000 5.4 (voice 99.5)
    im,f,s=sat([(0,(675,700,1330)),(d,(675,640,1150))],t);im=cv2.convertScaleAbs(im,alpha=.62)
    for x,y,t0 in HT:
        v=t-t0*1.35
        if 0<v<1.5:im=boom(im,x*W,y*H,v,.7)
    g=endS(im,CR0);n=5000*eio((t-1.2)/3.6);bigL(g,f'{int(n):,}+ STRIKES' if n>4990 else f'{int(n):,}',W/2,H*.50,t-.9,210);bot(g,'DECEMBER 14–20, CITY AND REGION',t-2.0);return g.out()
def jet(im,t,t0,th,x1=HX,y1=HY,w=300,x0=W*1.15,y0=H*.06):
    """a jet drone comes from the right and hits at th"""
    u=(t-t0)/(th-t0)
    if 0<=u<1:x,y=x0+(x1-x0)*u,y0+(y1-y0)*u**1.25;im=spr(im,'n_jetdrone',x,y-8,w,1,-math.degrees(math.atan2((y1-y0)*1.25*u**.25,x0-x1)))
    return im
def i_crew(t,d):   # 138 = 0 : repair crew 1.6 ; working 6 ; hit 8.0
    th=8.1;im=ripple(brg(sky('d'),*B2,hole=1),t);k=eo((t-.3)/.8);sw=14*math.sin(t*.9);im=spr(im,'n_crane42',DX+175,DY-CH/2+8+(1-k)*60,CW,k);im=spr(im,'n_mixer',DX-430,DY-58,290,eo((t-.8)/.6));im=jet(im,t,6.6,th,DX,DY)
    if t>th:im=hit(im,DX,DY-10,t-th,2.0)
    return G(vig(im)).out()
def i_jet(t,d):   # 183 = 0 : missiles 2.0 ; pounds 3.2
    im=sky();im=spr(im,'n_jetdrone',W*(.56-.03*t),H*(.40+.01*math.sin(t*2)),1250,1,-2);g=G(vig(im));bigL(g,'A FEW HUNDRED POUNDS',W/2,H*.80,t-3.3,130);return g.out()
def i_hole(t,d):   # 188.9 = 0 : tear a hole .9 ; not enough 2.8
    th=1.3;im=ripple(brg(sky(),hole=eo((t-th-.1)/.3)),t);im=jet(im,t,.1,th);im=hit(im,HX,HY-6,t-th,1.5) if t>th else im;g=G(vig(im));bot(g,'THE BRIDGE STILL STANDS',t-4.0);return g.out()
def i_loop(t,d):   # 203 = 0 : hole .5 ; fill 1.9 ; another 2.9
    h=eo((t-.55)/.2) if t<1.7 else 1-eo((t-1.7)/.5) if t<3.0 else eo((t-3.05)/.2);im=ripple(brg(sky(),hole=h),t)
    if t<1.6:im=jet(im,t,-.5,.5);im=boom(im,HX,HY,t-.5,1.8) if t>.5 else im
    elif t<3.0:im=spr(im,'n_mixer',HX-250,HY-62,300,eo((t-1.6)/.2)*(1-eo((t-2.8)/.2)))
    else:im=boom(im,HX,HY,t-3.0,1.8)
    if 2.3<t<3.0:im=jet(im,t,2.3,3.0)
    return G(vig(im)).out()
def m_north(t,d):   # 212.7 = 0 : river north 2.3
    region('a');c=Cam(*lerp((34.9,47.95,7.7),(33.4,48.75,7.0),eio(t/3.2)));im=ground(c);im=glow(im,c.pts(RIV[::-1][150:]),(235,170,70),eio((t-.3)/2.6),9);im=name(im,c,'ZAPORIZHZHIA',35.7,47.66,210,1);return fin(im).out()
def s_sar(t,d):   # 220.7 = 0
    A=(360,300);ks=[(0,(190,300,400)),(d,(175,312,330))];a,f,s=view('s2_05.jpg',ks,t);b,_,_=view('s2_03.jpg',ks,t);k=eio((t-.9)/.7);x=int(W*k);im=a.copy();im[:,:x]=b[:,:x];im=cv2.convertScaleAbs(im,alpha=1.25,beta=6);im=cv2.transform(im,np.float32([[1.0,0,0],[.0,.86,0],[0,0,.72]]));g=endS(im,'Radar satellite: Copernicus Sentinel-1, '+('26 November 2026' if k<.5 else '2 December 2026'))
    if 0<k<1:c=g.c;c.set_source_rgba(1,.82,.23,1);c.set_line_width(5);c.move_to(x,0);c.line_to(x,H);c.stroke()
    bot(g,'NOVEMBER 26',t,t-1.1 if t>1.1 else None);bot(g,'DECEMBER 2',t-1.4);return g.out()
def m_det2(t,d):   # 224.1 = 0 : longer one 2.4 ; 154 3.6 ; across the water 6.3
    region('z');c=Cam(*lerp((32.75,49.27,8.5),(32.75,49.27,8.62),t/d));im=ground(c);P=smooth([(32.05,49.46),(32.35,49.28),(32.75,49.08),(33.15,48.98),(33.40,49.03),(33.45,49.12),(33.25,49.28),(32.9,49.42),(32.45,49.58),(32.05,49.67)]);im=glow(im,c.pts(P),YB,eio((t-2.2)/3.2),9);im=name(im,c,'CHERKASY',31.84,49.36,52,1);g=fin(im);p=c.pt(32.06,49.55);cross(g,p[0],p[1],t-.3,32);bigL(g,'154 MILES',W*.50,H*.83,t-3.6,150);return g.out()
def m_kan(t,d):   # 253.5 = 0
    region('z');c=Cam(*lerp((31.78,49.62,8.9),(31.75,49.64,9.1),t/d));im=ground(c);P=smooth([(32.03,49.44),(31.85,49.52),(31.62,49.66),(31.47,49.755),(31.55,49.82),(31.75,49.78),(32.02,49.68)]);im=glow(im,c.pts(P),YB,eio((t-.3)/2.0),9);im=name(im,c,'CHERKASY',32.02,49.365,46,1);im=name(im,c,'KANIV',31.40,49.87,30,1);p=c.pt(*KAN);im=hit(im,p[0],p[1],t-.2,1.0);g=fin(im);q=c.pt(32.06,49.55);cross(g,q[0],q[1],t,30);return g.out()
def m_six(t,d):   # 257.9 = 0 : six bridges 1.4 ; 12 days 4.6
    region('a');c=Cam(*lerp((33.4,48.75,6.95),(33.5,48.65,7.15),t/d));im=cv2.convertScaleAbs(ground(c),alpha=.72);im=glow(im,c.pts(RIV),(235,170,70),eio(t/1.4),10);g=fin(im);bigL(g,'6 BRIDGES',W/2,H*.42,t-1.5,220);bigL(g,'12 DAYS',W/2,H*.64,t-4.2,140);return g.out()
def m_west(t,d):   # 263.8 = 0 : cuts in two 2.3 ; east 5.2 ; west 7.7 ; cross 10.4
    region('a');c=Cam(*lerp((32.3,48.7,5.95),(32.9,48.5,6.25),eio(t/d)));im=ground(c);im=edges(im,c,['UA'],.9);im=glow(im,c.pts(RIV),(235,170,70),eio((t-1.6)/1.6),10);im=glow(im,c.pts(FLs),RB,eio((t-5.2)/1.2),8,.95) if t>5.2 else im;g=fin(im)
    for i,(a,b) in enumerate((((24.8,49.9),(31.0,49.3)),((25.2,48.9),(32.6,48.5)),((26.6,50.6),(30.0,50.4)))):
        if t>7.7:arrow(g,c.pt(*a),c.pt(*b),eio((t-7.7-.25*i)/1.3),(.30,.72,1),24,.95)
    return g.out()
def m_blog(t,d):   # claim: through another city ; +120 miles
    region('z');c=Cam(*lerp((35.0,48.15,8.2),(35.0,48.12,8.4),t/d));im=ground(c);P=smooth([(33.9,47.95),(34.3,48.2),(34.75,48.42),(35.05,48.47),(35.35,48.35),(35.42,48.1),(35.25,47.88)]);im=glow(im,c.pts(P),YB,eio((t-.6)/3.0),9);im=name(im,c,'ZAPORIZHZHIA',35.15,47.70,75,1);im=name(im,c,'DNIPRO',35.05,48.60,40,eo((t-1.6)/.35));g=fin(im);bigL(g,'+120 MILES',W*.76,H*.36,t-4.2,140);bot(g,'A RUSSIAN BLOGGER’S CLAIM, NOT CONFIRMED',t-.5);return g.out()
def dome(g,x,y,r,a,col=(.35,.80,1)):
    c=g.c
    for i in range(3):c.new_path();c.arc(x,y,r*(1-.28*i),0,7);c.set_source_rgba(*col,(.10+.05*i)*a);c.fill_preserve();c.set_source_rgba(*col,(.75-.2*i)*a);c.set_line_width(4);c.stroke()
def m_ad(t,d):   # 304.7 = 0 : isn't guarding the front 2.6 ; sending more 5.0
    region('z');c=Cam(*lerp((35.9,47.9,7.9),(35.8,47.88,8.05),t/d));im=ground(c);im=glow(im,c.pts(FLs),RB,1,8,.95);im=name(im,c,'ZAPORIZHZHIA',34.95,48.16,110,1);g=fin(im);z=c.pt(*ZAP)
    for i,(p,mv) in enumerate((((35.5,47.68),0),((36.0,47.78),1),((36.5,47.98),0),((37.0,48.25),1))):
        a=c.pt(*p);k=eio((t-3.2-1.2*(i//2))/1.5) if mv else 0;b=(z[0]-40+80*(i//2),z[1]+10);dome(g,a[0]+(b[0]-a[0])*k,a[1]+(b[1]-a[1])*k,92,eo((t-.2*i)/.4))
        if mv and k>.9:q=g.c;q.new_path();q.arc(a[0],a[1],92,0,7);q.set_dash([16,14]);q.set_source_rgba(1,.3,.25,.9*(k-.9)*10);q.set_line_width(5);q.stroke();q.set_dash([])
    return g.out()
def i_144(t,d):   # 340.5 = 0 : do the math 1.8 ; 144 5.0 ; take them away 8.0
    im=sky();n=int(144*eio((t-2.4)/3.0));off=eio((t-8.0)/1.1)
    for i in range(n):r,c_=divmod(i,18);x=W*.045+c_*W*.0536+off*W*1.15*(1+.15*((i*7)%5)/5);y=H*.09+r*H*.083;im=spr(im,'n_jetdrone',x,y+3*math.sin(t*3+i),92,.85,0,True) if x<W+60 else im
    g=G(vig(im))
    if t<2.2:bigL(g,'EVERY 20 MINUTES',W/2,H*.45,t,170,t-2.0 if t>2 else None)
    bigL(g,f'{n}' if n<144 else '144 DRONES',W/2,H*.86,t-2.5,150,t-8.0 if t>8 else None);return g.out()
def i_conc(t,d):   # 354 = 0 : pour .6 ; harden 3.0
    im=ripple(brg(sky('d'),*B2,hole=1-eio((t-1.6)/1.6)),t);im=spr(im,'n_crane42',DX+175,DY-CH/2+8,CW,1);im=spr(im,'n_mixer',DX-240-210*(1-eo(t/.9)),DY-58,290,1);return G(vig(im)).out()
def i_cal(t,d):   # 394.9 = 0 : Sunday .3 ; first day after the truce 2.6
    g=G(dark());c=g.c;T0(c,'DECEMBER',W/2,H*.22,58,'OswaldHL700',(.80,.85,.92),fa(t),'c',4)
    for i,n in enumerate((24,25,26,27,28,29)):
        x=W/2+(i-2.5)*262;y=H*.50;col=(.16,.42,.62) if n in(25,26) else (.14,.52,.27) if n==27 and t>.4 else (.10,.14,.21);a=fa(t-.06*i);c.new_path();c.rectangle(x-118,y-150,236,300);c.set_source_rgba(*col,.95*a);c.fill();T0(c,str(n),x,y+48,150,'OswaldHL700',(1,1,1),a,'c')
    T0(c,'TRUCE',W/2-262,H*.50+215,46,'OswaldHL700',BB,fa(t-2.6),'c',2);T0(c,'NO TRAFFIC JAMS',W/2+131,H*.50+215,46,'OswaldHL700',(.55,.95,.65),fa(t-.8),'c',2);return vig(g.out())
def m_crim(t,d):   # 425.2 = 0 : road for cars 4.2 ; on top of the railway 7.0
    region('c');c=Cam(*lerp((36.68,45.255,9.9),(36.56,45.275,10.9),eio(t/6)));im=ground(c);q=c.pts(BRs);im=glow(im,q,(225,225,230),1,7,.8);im=name(im,c,'CRIMEAN BRIDGE',36.60,45.17,20,eo((t-.5)/.35)) if 1 else im;im=glow(im,q,(90,230,120),eio((t-4.2)/2.2),14,.95) if t>4.2 else im;g=fin(im);bot(g,'CARS ON THE RAILWAY TRACK, DECEMBER 25',t-5.4);return g.out()
def i_two(t,d):   # 441.6 = 0 : two bridges 1.2 ; same idea 2.5 ; cranes 7.2
    im=sky()
    for i,(x,lb) in enumerate(((W*.265,'UKRAINE'),(W*.735,'RUSSIA'))):
        k=eo((t-.2-.9*i)/.5);im=spr(im,'n_arch',x,H*.60+(1-k)*40,860,k);u=eio((t-2.6)/1.6);im=spr(im,'n_crane42',x+110,H*.60-102-190-(1-u)*40,520,u)
    g=G(vig(im))
    for i,(x,lb) in enumerate(((W*.265,'UKRAINE'),(W*.735,'RUSSIA'))):T0(g.c,lb,x,H*.83,64,'OswaldHL700',(1,1,1),fa(t-.3-.9*i),'c',2)
    return g.out()
def s_adm(t,d):   # 458.1 = 0 : building 3.4
    im,f,s=sat([(0,(860,640,1000)),(3.6,(1047,682,360)),(d,(1047,682,330))],t);p=f(1047,682);im=jet(im,t,1.6,4.2,p[0]-90,p[1]-120,330);g=endS(im,CR0);ring(g,p[0],p[1],t-2.2,RUC,46);nm(g,'REGIONAL GOVERNMENT',(p[0],p[1]+130),t-2.6,54);return g.out()
def s_cut(t,d):   # 507.3 = 0 : trying 3.3 ; it did 5.8
    im,f,s=sat([(0,(620,600,1150)),(d,(630,600,900))],t);im=glow(im,on(f,RVp),RB,eio((t-.3)/2.0),16,.95);im=glow(im,on(f,PREp),YB,1,12,1-.85*eo((t-5.0)/.4)+.85*eo((t-6.5)/.5)*0);g=endS(im,CR0);p=f(627,606);cross(g,p[0],p[1],t-5.1,44);return g.out()
def i_fill(t,d):   # 514.6 = 0 : hole 2.6 ; fills it 6.6
    h=eo((t-2.5)/.25)*(1-eio((t-4.9)/1.5));im=ripple(brg(sky('d'),*B2,hole=h),t);im=jet(im,t,1.2,2.4,DX,DY);im=boom(im,DX,DY,t-2.4,2.0) if t>2.4 else im;im=spr(im,'n_crane42',DX+175,DY-CH/2+8,CW,eo((t-4.2)/.5));im=spr(im,'n_mixer',DX-240-300*(1-eo((t-4.2)/1)),DY-58,290,eo((t-4.2)/.3));return G(vig(im)).out()
def still(n,keys,t,cred):im,f,s=view(n,keys,t);return endS(im,cred)
def s_old(t,d):return still('a2_02.jpg',[(0,(900,640,1500)),(d,(980,560,1180))],t,'The destroyed bridge in Zaporizhzhia, July 1946 (archive)').out()
def s_pho(t,d):return still('r3_01.jpg',[(0,(470,330,900)),(d,(520,320,780))],t,'Preobrazhensky Bridge, Zaporizhzhia · Inform.zp.ua (archive)').out()
def s_post(t,d):   # 21.1 = 0 : technical reasons 1.9
    im,_=card('r12_01.png',(590,0,1500,512),t,d,1180,.38);g=G(im);capP(g,'Zaporizhzhia regional administration, 30 Dec 2026 · Telegram');bigL(g,'“TECHNICAL REASONS”',W/2,H*.86,t-1.9,110);return g.out()
def date(t,a,b,t1,col=YL):g=G(dark());bigL(g,a,W/2,H*.42,t,230);T0(g.c,b,W/2,H*.68,84,'OswaldHL700',col,fa(t-t1),'c',3);return vig(g.out())
def i_w1(t,d):return date(t,'JANUARY 1','TRAFFIC AFTER 11:00 PM?',2.6)
def i_w2(t,d):return date(t,'JANUARY 6','THIRD TRUCE',2.0)
def m_w3(t,d):   # 570.2 = 0 : Cherkasy shut 1.9 ; more of the load 3.6 ; goes down 6.0
    region('z');c=Cam(*lerp((33.0,49.15,7.75),(33.3,49.1,8.15),eio(t/d)));im=ground(c);im=glow(im,c.pts(RIV),(235,170,70),1,8,.7);im=name(im,c,'KREMENCHUK',34.02,48.84,115,eo((t-.2)/.35));im=name(im,c,'CHERKASY',31.95,49.27,92,eo((t-1.9)/.35));g=fin(im);p=c.pt(32.06,49.55);cross(g,p[0],p[1],t-2.2,34);k=c.pt(33.42,49.065);ring(g,k[0],k[1],t-.4,YL,36)
    for i,(a,b) in enumerate((((32.55,49.72),(33.30,49.20)),((32.50,48.80),(33.28,49.0)))):arrow(g,c.pt(*a),c.pt(*b),eio((t-3.6-.3*i)/1.2),(.30,.72,1),20,.95)
    return g.out()
def i_com(t,d):return _com('comment_kdm.png',t,d)
