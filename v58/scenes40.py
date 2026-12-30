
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
def rus(im,c,a=.35):return edges(im,c,['FI'],.75)
def m_in(t,d):
    region('f');c=Cam(*lerp((29.6,61.5,7.35),(29.0,61.8,7.6),t/d));im=ground(c);im=country(im,c,'FI',.25+.75*eo((t-.9)/.4),.55);im=name(im,c,'FINLAND',26.7,61.75,170,eo((t-.9)/.35));u=.62+.30*t/d;im=glow(im,c.pts(RALL),(60,140,255),u,6,.9);im=ride(im,c,RALL,u,KH,210,1,(12,18));return fin(im).out()
def m_hook(t,d):
    region('f');c=Cam(*lerp((32.0,60.3,7.2),(32.2,60.2,7.6),t/d));im=ground(c);im=country(im,c,'FI',1,.35);g=fin(im);x,y=c.pt(*TIK)
def tick(g,x,y,t,s=40):
    if t<=0:return
    k=eo(t/.35);q=g.c;P=np.array([[x-s,y],[x-s*.25,y+s*.7],[x+s*1.1,y-s*.8]]);p=partial(P,1) if 0 else P;n=2 if k<.4 else 3;Z=[P[0],P[0]+(P[1]-P[0])*min(1,k/.4)]+([P[1]+(P[2]-P[1])*(k-.4)/.6] if k>.4 else [])
    for w,cc,al in((s*.5,(0,0,0),.45),(s*.3,(.25,.85,.40),1)):
        q.new_path();q.move_to(*Z[0]);[q.line_to(*z) for z in Z[1:]];q.set_line_width(w);q.set_source_rgba(*cc,al);q.stroke()
def m_both(t,d):
    region('b');c=Cam(*lerp((24.5,57.9,5.0),(24.0,58.0,5.12),t/d));im=ground(c);im=country(im,c,'MRU',1,.35);im=country(im,c,'KAL',1,.35);im=country(im,c,'FI',eo((t-2.6)/.35),.9);im=country(im,c,'PL',eo((t-2.9)/.35),.9);im=name(im,c,'FINLAND',26.4,62.3,480,eo((t-4.4)/.35));im=name(im,c,'POLAND',19.4,51.9,460,eo((t-6.5)/.35));g=fin(im);tick(g,*c.pt(26.3,64.6),t-4.9,52);x,y=c.pt(19.5,53.5);cross(g,x,y,t-7.0,40);return g.out()
def _com(f,t,d):
    im=dark();a=cv2.imread(os.path.dirname(os.path.abspath(__file__))+'/../nb40/'+f);h,w=a.shape[:2];s=1.72+.06*t/d;p=eo(t/.4);W2,H2=w*s+90,h*s+70;x,y=W/2,H*.47+(1-p)*60
    g=G(im);q=g.c;x0,y0,r=x-W2/2,y-H2/2,26;q.new_path();q.arc(x0+W2-r,y0+r,r,-1.5708,0);q.arc(x0+W2-r,y0+H2-r,r,0,1.5708);q.arc(x0+r,y0+H2-r,r,1.5708,3.1416);q.arc(x0+r,y0+r,r,3.1416,4.7124);q.close_path();q.set_source_rgba(1,1,1,p);q.fill();im=g.out()
    m=np.float32([[s,0,x-w*s/2],[0,s,y-h*s/2]]);f=cv2.warpAffine(a,m,(W,H),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_CONSTANT,borderValue=(255,255,255));k=np.zeros((H,W),np.uint8);cv2.rectangle(k,(int(x-w*s/2)+2,int(y-h*s/2)+2),(int(x+w*s/2)-2,int(y+h*s/2)-2),255,-1);k3=cv2.merge([cv2.convertScaleAbs(k,alpha=p)]*3)
    im=cv2.add(cv2.multiply(f,k3,scale=1/255),cv2.multiply(im,255-k3,scale=1/255));g=G(im);T0(g.c,'Comment on our last video',60,H-38,17,'Inter SemiBold',(.92,.94,.97),.82,'l',1);return g.out()
def route(im,c,p,f=1,col=YB,w=7,a=1):return glow(im,c.pts(p),col,f,w,a) if f>0 else im
RBR=(34.7955,46.1605);IBR=(34.7988,46.1629);IBa=(34.7974,46.16375);IBb=(34.80015,46.16205);BRC=(36.5055,45.3085)
MAIN=smooth([(34.770,46.1782),(34.780,46.1713),(34.787,46.1662),(34.7925,46.1626),(34.7955,46.1605),(34.7985,46.1577),(34.802,46.1545),(34.8055,46.1505),(34.8077,46.1478),(34.812,46.140),(34.818,46.128),(34.825,46.115)],400,6)
DET=smooth([(34.770,46.1782),(34.780,46.1713),(34.787,46.1662),(34.7915,46.1640),(34.7945,46.1645),(34.7966,46.1642),IBa,IBb,(34.7996,46.1613),(34.7985,46.1601),(34.7975,46.1590),(34.7985,46.1577),(34.802,46.1545),(34.8055,46.1505),(34.8077,46.1478),(34.812,46.140)],500,5)
def fr(c,P,lo,la):
    """share of the way along the path (as seen by the camera) where it passes a place"""
    q=c.pts(P);d=np.r_[0,np.cumsum(np.hypot(*np.diff(q,axis=0).T))];x,y=c.pt(lo,la);return float(d[np.argmin(np.hypot(q[:,0]-x,q[:,1]-y))]/d[-1])
def night(im,k):
    """k 0 = day, 1 = night"""
    if k<=0:return im
    n=cv2.transform(im,np.float32([[.34,.20,.08],[.09,.20,.07],[.05,.09,.13]]));n=cv2.add(n,(16,8,3,0));return cv2.addWeighted(n,k,im,1-k,0) if k<1 else n
def bridge(im,c,a=1,broken=0):
    A,B=c.pt(*IBa),c.pt(*IBb);m=(A+B)/2;v=B-A;L=np.hypot(*v)*1.10;r=math.degrees(math.atan2(v[1],v[0]))+90
    return obj(im,'n_bridge',m[0],m[1],L,r,a,(7,12))
def crimea(im,c,a=1,op=.30):return tint(im,c,['CRI'],(70,190,240),a,op,.9)
def smoke(im,x,y,t,s=1):
    """dark smoke that grows after a hit"""
    if t<=0:return im
    m=np.zeros((H//4,W//4),np.uint8);n=9
    for i in range(n):
        u=(t*.32+i/n)%1;r=(6+26*u)*s;cv2.circle(m,(int((x+90*u*s+10*math.sin(i*9+t))/4),int((y-120*u*s)/4)),int(r*.62),int(150*(1-u)*cl(t/1.0)),-1)
    m=cv2.resize(cv2.GaussianBlur(m,(0,0),5),(W,H));q=cv2.merge([cv2.convertScaleAbs(m,alpha=.85)]*3);k=np.empty_like(im);k[:]=(38,38,42);return cv2.add(cv2.multiply(k,q,scale=1/255),cv2.multiply(im,255-q,scale=1/255))
def hit(im,x,y,t,s=1.3):return boom(smoke(im,x,y,t-.35,s*.8),x,y,t,s)
_r=np.random.default_rng(7);SW=[(_r.uniform(-1,1),_r.uniform(0,1),_r.uniform(.85,1.15)) for _ in range(30)]
def swarm(im,c,target,t,t0,t1,head,n=30,sz=70,spread=430,sp=330):
    """n drones fly to a point on the map, the first lands at t0 and the last at t1; head = flight direction (0 = up)"""
    x,y=c.pt(*target);h=math.radians(head);dx,dy=math.sin(h),-math.cos(h);px,py=-dy,dx;ex=[]
    for i in range(n):
        a,b,v=SW[i];D=(t0+(t1-t0)*b-t)*sp*v;w=a*spread*min(1,D/1100)
        if D>0:im=obj(im,'n_drone',x-dx*D+px*w,y-dy*D+py*w,sz,head,1,(16,28))
        else:ex.append((x+px*a*26,y+py*a*26,-D/(sp*v)))
    if ex:im=smoke(im,x,y,max(e[2] for e in ex)-.2,1.2)
    for X,Y,u in sorted(ex,key=lambda e:-e[2])[-4:]:im=boom(im,X,Y,u,.42)
    return im
def m_hook(t,d):
    region('h');c=Cam(*lerp((34.835,46.215,11.7),(34.815,46.178,13.1),eo(t/2.6)*.85+.15*t/d));im=ground(c);im=route(im,c,MAIN,1,YB,5,.6);im=night(im,.55);im=name(im,c,'HENICHESK',34.806,46.176,3.1,eo((t-2.4)/.35));im=swarm(im,c,IBR,t,2.0,4.4,165,30,84,620,300);g=fin(im);bigL(g,'30 DRONES',W/2,H*.86,t-.35,140);return g.out()
def m_day(t,d,flip=0):
    region('h');c=Cam(*lerp((34.86,46.02,10.7),(34.87,45.98,10.95),t/d));im=ground(c)
    n=cl((t-2.6)/.8) if not flip else 1-cl((t-1.6)/1.0);im=crimea(im,c,1,.16);im=night(im,n*.92);col=tuple(int(YB[i]*(1-n)+RB[i]*n) for i in range(3));im=route(im,c,ABs,1,col,8,1);im=name(im,c,'CRIMEA',34.45,45.83,17,eo((t-.7)/.35))
    f=(.18+.16*t);P=ABs
    if n<.5:
        for k in range(3):im=ride(im,c,P,(f+.09*k)%1,'n_fueltruck',105,1-n*2,(7,11))
    g=fin(im);x,y=c.pt(34.813,46.160);cross(g,x,y,(t-3.1) if not flip else (9 if t<1.9 else -1),30);return g.out()
def m_night2(t,d):return m_day(t,d,1)
def m_thirty(t,d):
    region('h');c=Cam(*lerp((34.7990,46.1640,15.6),(34.7988,46.1632,15.85),t/d));im=ground(c);im=bridge(im,c);im=night(im,.5);im=swarm(im,c,IBR,t,1.7,4.0,150,30,150,760,420);g=fin(im);bigL(g,'30',W*.80,H*.80,t-1.4,260);return g.out()
def m_detour(t,d):
    region('h');c=Cam(*lerp((34.7965,46.1615,15.0),(34.7976,46.1621,15.9),eio(t/2.6)*.9+.1*t/d));im=ground(c);im=bridge(im,c);x,y=c.pt(*RBR);im=route(im,c,MAIN,1,(150,150,150),6,.55);im=hit(im,x,y,t-.9,1.5);im=route(im,c,DET,eio((t-3.0)/1.6),YB,9)
    for k in range(7):
        f=.03+.105*(t-3.0)-.048*k
        if t>3.0 and .05<f<.95:im=ride(im,c,DET,f,'n_car',74,eo((f-.05)/.03),(6,10))
    g=fin(im);cross(g,x,y,t-1.1,44);bigL(g,'22 DECEMBER',W/2,H*.87,t-1.3,110,t-3.0 if t>3.0 else None);return g.out()
def m_arab(t,d):
    region('h' if False else 'k');f=eio(t/d);k=int(150+f*105);P=ABs[min(k,len(ABs)-1)];c=Cam(P[0]+.05,P[1]-.01,10.6-.6*math.sin(f*math.pi));im=ground(c);im=route(im,c,ABs,1,YB,4,.5);u=(k+22)/len(ABs);im=route(im,c,ABs,min(u,1),YB,9);im=ride(im,c,ABs,min(u,.99),'n_fueltruck',150,1,(10,15));im=name(im,c,'CRIMEA',P[0]-.33,P[1]-.12,26,eo((t-5.4)/.35));g=fin(im);bigL(g,'60+ MILES',W*.74,H*.80,t-2.1,120,t-5.2 if t>5.2 else None);return g.out()
def m_north(t,d):
    region('k');c=Cam(*lerp((34.25,46.05,8.7),(34.5,45.98,9.0),eo(t/2)*.7+.3*t/d));im=ground(c);im=crimea(im,c,1,.22);im=route(im,c,ARMs,1,(150,150,150),5,.7);im=route(im,c,R2s[210:],1,(150,150,150),5,.7)
    pts=[(33.655,46.135),(34.553,45.988)]
    for i,p in enumerate(pts):x,y=c.pt(*p);im=hit(im,x,y,t-.5-.7*i,1.0)
    im=route(im,c,ABs,eio((t-2.3)/1.6),YB,9)
    for k in range(3):
        f=.16+.16*(t-2.6)-.16*k
        if t>2.6 and f>.03:im=ride(im,c,ABs,f,'n_fueltruck',92,1,(6,10))
    im=name(im,c,'CRIMEA',34.25,45.52,95,eo((t-.3)/.35));g=fin(im)
    for i,p in enumerate(pts):x,y=c.pt(*p);cross(g,x,y,t-.7-.7*i,32)
    return g.out()
def m_front(t,d):
    # 110.4 = 0 : back door 0.4, front door 2.6, "go and look" 4.9
    region('k');e=eio((t-4.6)/2.6);c=Cam(*lerp(lerp((35.2,46.0,8.2),(35.5,45.8,8.05),t/4.6 if t<4.6 else 1),(36.50,45.30,11.0),e));im=ground(c);im=crimea(im,c,1-.8*e,.22);im=route(im,c,ABs,1,(110,110,110),5,.8*(1-e));k=.5+.5*math.sin(t*5);im=route(im,c,BRs,eo((t-2.4)/.8),YB,8,1);im=name(im,c,'CRIMEA',34.3,45.35,95,eo((t-.3)/.35)*(1-e));g=fin(im);x,y=c.pt(34.813,46.160)
    if e<.6:cross(g,x,y,9,32)
    if t>2.6:x,y=c.pt(*BRC);ring(g,x,y,t-2.6,YL,30)
    return g.out()
def m_shut(t,d):
    region('e');c=Cam(*lerp((36.50,45.309,13.7),(36.505,45.3085,14.15),t/d));im=ground(c);im=night(im,.88);k=eo((t-2.5)/.4);col=tuple(int(YB[i]*(1-k)+RB[i]*k) for i in range(3));im=route(im,c,BRs,1,col,9)
    for j in range(4):
        f=fr(c,BRs[::-1],36.5150,45.2972)+.010*j+.004*max(2.4-t,0)
        im=ride(im,c,BRs[::-1],f,'n_car',60,1,(5,8))
    g=fin(im);x,y=c.pt(*BRC);cross(g,x,y,t-2.4,54);return g.out()
def m_walk(t,d):
    region('e');c=Cam(*lerp((36.503,45.3095,14.7),(36.5045,45.3088,15.0),t/d));im=ground(c);im=route(im,c,BRs,1,YB,16,.55)
    for j in range(5):
        f=fr(c,BRs[::-1],36.496,45.320)+.0016*t+.017*j;im=ride(im,c,BRs[::-1],f,'n_car',120,1,(10,16))
    g=fin(im);bigL(g,'5 KM/H',W*.75,H*.36,t-1.1,150,t-3.2 if t>3.2 else None);bigL(g,'3 MPH',W*.75,H*.36,t-3.25,170);return g.out()
TAS=(36.905,45.165);RUT=smooth([(38.9,45.05),(38.2,45.02),(37.75,45.13),(37.45,45.05),(37.2,45.07),(37.02,45.11),TAS],300,10)
def m_train(t,d):
    # 185.0 = 0 : 29 Dec 3.9, 12 Jan 6.3, Taman 8.3, Russia 9.7
    region('k');c=Cam(*lerp((37.95,45.15,8.6),(36.95,45.22,9.75),eio(t/7.6)*.95+.05*t/d));im=ground(c);im=crimea(im,c,1,.22);im=route(im,c,RUT,1,YB,6,.8);im=route(im,c,BRs,1,(140,140,140),5,.8);u=eio(t/7.9);im=ride(im,c,RUT,.05+.94*u*.985,'n_train',330,1,(9,14));im=name(im,c,'TAMAN',36.98,45.255,16,eo((t-8.2)/.3));im=name(im,c,'RUSSIA',37.42,45.33,28,eo((t-9.6)/.3));g=fin(im);x,y=c.pt(*TAS);t>7.7 and ring(g,x,y,t-7.7,RUC,26);bigL(g,'UNTIL 12 JANUARY',W*.36,H*.86,t-6.1,110);return g.out()
def m_jan(t,d):
    region('k');c=Cam(*lerp((36.95,45.2,9.9),(36.85,45.22,10.1),t/d));im=ground(c);im=crimea(im,c,1,.22);im=route(im,c,RUT,1,YB,6,.8);im=route(im,c,BRs,1,(140,140,140),5,.8);im=ride(im,c,RUT,.965,'n_train',330,1,(9,14));im=name(im,c,'TAMAN',36.98,45.255,14,1);g=fin(im);x,y=c.pt(*TAS);ring(g,x,y,t+1,RUC,26);bigL(g,'12 JANUARY',W*.36,H*.86,t-.9,130);return g.out()
def m_ways(t,d):
    region('k');c=Cam(*lerp((35.3,45.75,8.05),(35.35,45.75,8.2),t/d));im=ground(c);im=crimea(im,c,1,.22);im=route(im,c,BRs,1,YB,7);im=route(im,c,ABs,1,YB,6,.8);im=route(im,c,R2s,1,YB,6,.8);im=route(im,c,ARMs,1,YB,5,.8);P=[(34.813,46.160),(34.553,45.988),(33.655,46.135)]
    for i,p in enumerate(P):x,y=c.pt(*p);im=hit(im,x,y,t-1.0-.5*i,1.1)
    im=name(im,c,'CRIMEA',34.3,45.35,110,1);g=fin(im);x,y=c.pt(*BRC);ring(g,x,y,t-.1,(.35,.9,.45),30)
    for i,p in enumerate(P):x,y=c.pt(*p);cross(g,x,y,t-1.2-.5*i,32)
    return g.out()
def m_claims(t,d):
    # 278.6 = 0 : shipping .5, missiles 3.7, drone bases 6.1
    region('k');c=Cam(*lerp((34.7,45.1,7.85),(35.2,45.15,7.75),t/d));im=ground(c);im=crimea(im,c,1,.28);im=name(im,c,'CRIMEA',34.25,45.02,80,1);S=[((32.6,44.75),60),((33.0,44.2),110),((34.9,44.35),75),((36.0,44.6),40)]
    for i,(p,r) in enumerate(S):x,y=c.pt(*p);im=obj(im,'n_ship',x,y,120,r,eo((t-.2-.15*i)/.3),(5,8))
    if t>3.4:
        for i,(a,b) in enumerate((((33.5,45.35),(33.2,46.6)),((34.75,45.5),(34.75,46.7)))):P=np.array([lerp(a,b,u) for u in np.linspace(0,1,30)]);im=ride(im,c,P,.05+.12*min(t-3.4,1),'n_missile',125,eo((t-3.4-.2*i)/.3),(10,16))
    if t>6.0:
        for i in range(4):
            P=smooth([(34.2+.25*i,45.15+.12*i),(35.6,45.45+.1*i),(37.6,45.6-.18*i)],80,12);f=eio((t-6.1-.18*i)/2.6);im=route(im,c,P,f,(230,230,230),3,.6);im=ride(im,c,P,f,'n_drone',95,eo((t-6.0)/.3),(12,18))
    g=fin(im)
    for i,(p,r) in enumerate(S):x,y=c.pt(*p);cross(g,x,y,t-1.6-.2*i,24)
    if t>4.6:
        for a in((33.46,45.5),(34.75,45.65)):x,y=c.pt(*a);cross(g,x,y,t-4.6,26)
    return g.out()
SHP=[(30.02,45.08),(29.84,44.80),(30.34,44.74)]
def m_rom(t,d):
    region('k');c=Cam(*lerp((31.2,45.15,7.0),(31.35,45.1,7.2),t/d));im=ground(c);im=country(im,c,'RO',1,.62);im=crimea(im,c,eo((t-2.6)/.4),.45);im=name(im,c,'ROMANIA',28.15,44.45,130,eo((t-.1)/.3))
    for i,(lo,la) in enumerate(SHP):p=c.pt(lo,la);im=obj(im,'n_ship',p[0],p[1],104,60+i*35,1,(5,8))
    for i,(lo,la) in enumerate(SHP):
        A=np.array([33.3-.1*i,45.35-.28*i]);B=np.array([lo+.10,la]);P=smooth([A,(A+B)/2+np.array([0,.18-.12*i]),B],160,30);f=eio((t-.5-i*.25)/3.2);im=route(im,c,P,f,(60,60,255),4,.9)
        if f<1:im=ride(im,c,P,f,'n_drone',95,eo((t-.4)/.3),(12,18))
        x,y=c.pt(*B);im=boom(im,x,y,t-3.7-i*.25,.9)
    im=name(im,c,'CRIMEA',34.25,45.25,120,eo((t-2.9)/.3));g=fin(im)
    return g.out()
def m_sev(t,d):
    region('s');c=Cam(*lerp((33.47,44.605,12.7),(33.466,44.6035,14.5),eo(t/2.4)*.92+.08*t/d));im=ground(c);im=name(im,c,'STRILETSKA BAY',33.4685,44.6145,1.7,eo((t-.4)/.35));x,y=c.pt(33.4590,44.6065);im=obj(im,'n_pantsir',x,y,215,-32,eo((t-4.0)/.35),(10,16));g=fin(im);X,Y=c.pt(33.4625,44.6085);t>1.6 and ring(g,X,Y,t-1.6,YL,30);return g.out()
def m_22(t,d):
    region('k');c=Cam(*lerp((34.35,45.75,8.6),(34.7,46.1,9.7),eo(t/3)*.85+.15*t/d));im=ground(c);im=crimea(im,c,1,.28);A=smooth([(34.25,45.45),(34.40,45.72),(34.50,45.86),(34.553,45.99),(34.58,46.08),(34.66,46.23),(34.85,46.42)],120,8);B=ABs[::-1]
    im=route(im,c,A,eio((t-.2)/2.6),(50,50,255),12);im=route(im,c,B,eio((t-.6)/3.0),(50,50,255),12);im=name(im,c,'CRIMEA',34.25,45.62,55,eo((t-1.2)/.35));im=name(im,c,'HENICHESK',35.02,46.215,30,eo((t-3.6)/.35));g=fin(im);x,y=c.pt(34.813,46.160);t>3.2 and ring(g,x,y,t-3.2,YL,26);return g.out()
def m_same(t,d):
    # 392.06 = 0 : same town 2.6 ; supplies in 5.0
    region('h');c=Cam(*lerp((34.83,46.11,11.5),(34.82,46.13,12.2),eo(t/3)*.8+.2*t/d));im=ground(c);k=cl((t-3.3)/.5);im=route(im,c,ABs[::-1],1,(50,50,255),14,.95*(1-k));im=route(im,c,ABs,.42*eio((t-3.6)/1.2) if t>3.6 else 0,YB,10);im=name(im,c,'HENICHESK',34.80,46.186,5.4,eo((t-.6)/.35))
    if t>3.9:
        for j in range(3):im=ride(im,c,ABs,.085+.05*min((t-3.9)/3,1)-.024*j if False else .10-.028*j+.028*min((t-3.9)/2,1),'n_fueltruck',140,eo((t-3.9)/.3),(9,14))
    x,y=c.pt(34.806,46.156);im=hit(im,x,y,t-5.0,1.5);g=fin(im);cross(g,x,y,t-5.2,46);bigL(g,'2022',W*.80,H*.40,t-.3,170,t-3.2 if t>3.2 else None);bigL(g,'2026',W*.80,H*.40,t-3.5,170);return g.out()
CIT=[(30.52,50.45),(36.23,49.99),(33.39,47.91),(30.73,46.48),(35.05,48.46),(24.03,49.84)]
def m_55(t,d):
    region('u');c=Cam(*lerp((32.6,48.7,6.08),(32.6,48.75,6.2),t/d));im=ground(c);im=country(im,c,'UA',1,.6);im=night(im,.5);S=[(38.5,53.6),(40.5,50.5),(36.6,44.7),(34.0,44.6),(40.0,48.4),(39.0,52.4)]
    rg=np.random.default_rng(3)
    for i in range(18):
        a=S[i%6];b=CIT[(i*5+1)%6] if i%6!=2 else CIT[2];a=(a[0]+rg.uniform(-.9,.9),a[1]+rg.uniform(-.6,.6));m=((a[0]+b[0])/2+rg.uniform(-1.2,1.2),(a[1]+b[1])/2+rg.uniform(-.5,.9));P=smooth([a,m,b],90,18);dr=i>=9;t0=(.1+.22*(i%9)) if not dr else 3.2+.22*(i%9);f=cl((t-t0)/(2.7 if not dr else 4.2))
        if t<t0:continue
        im=route(im,c,P,f,(60,120,255) if not dr else (200,200,220),3,.75)
        if f<1:im=ride(im,c,P,f,'n_missile' if not dr else 'n_drone',92 if not dr else 66,1,(10,16))
        else:x,y=c.pts([b])[0];im=boom(im,x+rg.uniform(-14,14),y,t-t0-(2.7 if not dr else 4.2),.8)
    g=fin(im);bigL(g,'55 MISSILES',W/2,H*.87,t-.2,130,t-3.2 if t>3.2 else None);bigL(g,'350 DRONES',W/2,H*.87,t-3.3,130);return g.out()
def i_stop(t,d):
    # 421.4 = 0 : 38 at 1.0 of 40 at 2.1 ; ballistic 3.9 ; two 5.8
    im=dark();k=eio((t-3.45)/.5);g=None
    def grid(im,n,cols,sz,spr,y0,dx,dy,ox,t0,stop,ts):
        L=[]
        for i in range(n):
            x=W/2+ox+(i%cols-(cols-1)/2)*dx;y=y0+(i//cols)*dy;s=i<stop;a=eo((t-t0-.02*i)/.25);im=obj(im,spr,x,y,sz,0,a*(1-.62*eo((t-ts-.025*i)/.25)*s),(5,8),1);L.append((x,y,s,i))
        return im,L
    if k<1:im,L=grid(im,40,10,128,'n_missile',250,150,150,-W*k,0,38,1.0)
    if k>0:im,Q=grid(im,15,5,200,'p1_kh101' if False else 'p3_amraam',300,190,235,W*(1-k),3.5,2,5.8)
    g=G(im)
    if k<1:
        for x,y,s,i in L:s and cross(g,x,y,t-1.0-.025*i,24)
        bigL(g,'38 OF 40 STOPPED',W/2-W*k,H*.90,t-1.2,110)
    if k>0:
        for x,y,s,i in Q:s and cross(g,x,y,t-5.8-.12*i,40)
        bigL(g,'2 OF 15 STOPPED',W/2+W*(1-k),H*.90,t-5.9,110)
    return g.out()
def m_quiet(t,d):
    region('h');c=Cam(*lerp((34.80,46.158,14.0),(34.799,46.1605,14.5),t/d));im=ground(c);im=bridge(im,c);im=night(im,.55);g=fin(im);clock(g,W*.22,H*.42,170,23*60+1+.02*t if False else 1381,eo(t/.4),1381);bigL(g,'48 HOURS',W*.68,H*.84,t-.5,150);return g.out()
def m_2301(t,d):
    region('h');c=Cam(*lerp((34.80,46.155,13.4),(34.80,46.1585,13.9),t/d));im=ground(c);im=bridge(im,c);im=night(im,.85);g=fin(im);clock(g,W*.22,H*.42,170,1340+41*eio((t-.8)/3.4),eo(t/.4),1390);bigL(g,'23:01',W*.68,H*.82,t-3.4,170);return g.out()
PA=(34.7946,46.1613);PB=(34.7965,46.1597)
def m_pont(t,d):
    region('h');c=Cam(*lerp((34.7966,46.1614,15.7),(34.7960,46.1608,16.2),t/d));im=ground(c);im=bridge(im,c);im=route(im,c,MAIN,1,(150,150,150),6,.5);A,B=c.pt(*PA),c.pt(*PB);v=B-A;L=np.hypot(*v);r=math.degrees(math.atan2(v[1],v[0]))+90;n=5
    for i in range(n):
        p=A+v*(i+.5)/n;u=1-eo((t-.9-.42*i)/.6);im=obj(im,'n_pontoon',p[0]+240*u,p[1]-190*u,L/n*1.5,r,eo((t-.8-.42*i)/.25),(6,10))
    return fin(im).out()
def m_chain(t,d):
    # 519.6 = 0 : trains 1.2 ; railway hit 3.8 ; boats 5.6 ; around the back 7.2, Henichesk 8.7 ; 22 Dec 10.8 ; road hit 11.9
    region('k');e=eio((t-9.0)/1.8);c=Cam(*lerp(lerp((35.9,45.65,8.15),(35.75,45.7,8.25),cl(t/9)),(34.95,46.08,10.0),e));im=ground(c);im=crimea(im,c,1,.22);im=route(im,c,BRs,1,(150,150,150),7,.7);im=name(im,c,'CRIMEA',34.3,45.35,110,1-e)
    TR=np.vstack([RUT,BRs]);im=route(im,c,TR,eio((t-.3)/1.0),YB,7,1-eo((t-3.9)/.4))
    if .4<t<4.2:im=ride(im,c,TR,.10+.17*(t-.4),'n_train',170,eo((t-.4)/.3)*(1-eo((t-3.8)/.4)),(6,9))
    x,y=c.pt(*BRC);im=hit(im,x,y,t-3.8,1.2)
    if t>5.4:im=route(im,c,KAs,1,YB,5,.9*eo((t-5.4)/.4));im=route(im,c,FEs,1,YB,5,.9*eo((t-5.4)/.4))
    for j in range(2):
        f=.05+.22*(t-5.5)-.22*j
        if t>5.5 and 0<f<1:im=ride(im,c,KAs,f,'n_ferry',84,1,(5,8))
    im=route(im,c,ABs,eio((t-7.1)/1.5),YB,8,1)
    for j in range(5):
        f=.05+.075*(t-7.4)-.045*j
        if t>7.4 and f>.02 and not(t>11.9 and f<.2):im=ride(im,c,ABs,f,'n_fueltruck',86,1,(6,9))
    X,Y=c.pt(34.813,46.160);im=hit(im,X,Y,t-11.9,1.5);g=fin(im);cross(g,x,y,t-4,34) if e<.5 else None;cross(g,X,Y,t-12.1,44);bigL(g,'22 DECEMBER',W*.70,H*.84,t-10.7,120);return g.out()
def m_chain2(t,d):
    # 533.2 = 0 : cars 2.0 ; one week later 4.65 ; hit 5.9
    region('h');c=Cam(*lerp((34.7970,46.1618,15.4),(34.7980,46.1624,15.9),eio(t/3)*.8+.2*t/d));im=ground(c);im=bridge(im,c);x,y=c.pt(*RBR);im=route(im,c,MAIN,1,(150,150,150),6,.55);im=route(im,c,DET,eio((t-.6)/1.2),YB,9)
    for k in range(8):
        f=.16+.085*(t-.9)-.045*k
        if t>.9 and .04<f<.95 and not(t>5.9 and .28<f<.60):im=ride(im,c,DET,f,'n_car',74,1,(6,10))
    X,Y=c.pt(*IBR);im=hit(im,X,Y,t-5.75,1.9);g=fin(im);cross(g,x,y,9,40);cross(g,X,Y,t-5.95,52);bigL(g,'29 DECEMBER',W*.72,H*.86,t-4.7,120);return g.out()
def m_left(t,d):
    """what is still open: the coast highway, one slow lane, boats"""
    region('k');c=Cam(*lerp((36.0,46.05,7.6),(36.0,46.0,7.75),t/d));im=ground(c);im=crimea(im,c,1,.28);im=route(im,c,R2s,1,YB,7,.95);im=route(im,c,BRs,1,YB,6,.95);im=route(im,c,KAs,1,YB,4,.8);im=route(im,c,ABs,1,(140,140,140),5,.8);im=name(im,c,'CRIMEA',34.3,45.3,120,1)
    for j in range(5):im=ride(im,c,R2s,(.10+.17*j+.018*t)%1,'n_fueltruck',78,1,(5,8))
    g=fin(im);x,y=c.pt(34.813,46.160);cross(g,x,y,9,32);x,y=c.pt(*BRC);ring(g,x,y,t+1,YL,24);return g.out()
def m_twice(t,d):
    # 18.7 = 0 : road hit 1.6 ; detour hit 4.0
    region('h');c=Cam(*lerp((34.7960,46.1612,15.4),(34.7972,46.1619,15.9),t/d));im=ground(c);im=bridge(im,c);im=route(im,c,MAIN,1,YB if t<1.8 else (150,150,150),7,.8);im=route(im,c,DET,eio((t-2.2)/1.2),YB,9);x,y=c.pt(*RBR);X,Y=c.pt(*IBR);im=hit(im,x,y,t-1.4,1.3);im=hit(im,X,Y,t-3.7,1.5);g=fin(im);cross(g,x,y,t-1.6,44);cross(g,X,Y,t-3.9,50);bigL(g,'22 DECEMBER',W*.72,H*.87,t-.6,110,t-3.0 if t>3.0 else None);bigL(g,'29 DECEMBER',W*.72,H*.87,t-3.1,110);return g.out()
# ---------------- real posts ----------------
PST={}
def post(f,t,d,z0,z1,marks,te=1.4):
    """real screenshot, camera moves from view z0 to z1 (zoom,cx,cy in picture pixels); marks = [(second,x0,y0,x1,y1)]"""
    import glob
    if f not in PST:PST[f]=cv2.imread(glob.glob('/dev/shm/n/keep/'+f+'*')[0])
    a=PST[f].copy()
    for s,x0,y0,x1,y1 in marks:
        k=eo((t-s)/.45)
        x=int(x0+(x1-x0)*k)
        if x>x0+1:r=a[y0:y1,x0:x];q=np.empty_like(r);q[:]=(90,225,255);a[y0:y1,x0:x]=cv2.min(r,q)
    e=eio(t/te)*.94+.06*t/d;z,cx,cy=[z0[i]+(z1[i]-z0[i])*e for i in range(3)];A=np.float64([[z,0,W/2-cx*z],[0,z,H*.46-cy*z]]);h,w=a.shape[:2]
    im=dark();k=np.zeros((h,w),np.uint8);k[4:h-4,20:w-20]=255;k=cv2.warpAffine(k,A,(W,H),flags=cv2.INTER_LINEAR);b=cv2.warpAffine(a,A,(W,H),flags=cv2.INTER_AREA if z<1 else cv2.INTER_CUBIC);sh=cv2.GaussianBlur(cv2.resize(k,(W//4,H//4)),(0,0),8);im=cv2.multiply(im,cv2.merge([255-cv2.convertScaleAbs(cv2.resize(sh,(W,H)),alpha=.6)]*3),scale=1/255);q=cv2.merge([k]*3);return cv2.add(cv2.multiply(b,q,scale=1/255),cv2.multiply(im,255-q,scale=1/255))
BGR=np.clip((np.arange(H,dtype=np.float32)-(H-120))/90,0,1)[:,None]
def cr(im,s):
    k=(255*(1-.86*BGR)).astype(np.uint8);im=cv2.multiply(im,np.repeat(np.repeat(k,W,1)[...,None],3,2),scale=1/255);g=G(im);T0(g.c,s,60,H-38,17,'Inter SemiBold',(.92,.94,.97),.82,'l',1);return g.out()
SAL='Post by Vladimir Saldo, 29 Dec 2026 · Telegram'
def i_post1(t,d):   # 32.4 = 0 : 30 drones 1.1 ; steel frame 4.5 ; seriously damaged 7.2
    e=eio((t-3.6)/.9);A=(1.75,540,235);B=(1.85,540,455)
    return cr(post('CLIP1_01',t,d,(1.45,540,170),lerp(A,B,e),[(1.1,488,292,780,334),(4.6,672,418,808,460),(4.9,142,460,930,502),(7.1,316,418,666,460)],1.0),SAL)
def i_post2(t,d):   # 44.5 = 0 : wasn't being used 4.8
    return cr(post('CLIP1_01',t,d,(1.6,520,460),(2.0,540,480),[(1.9,335,460,640,502)],2.0),SAL)
def i_post3(t,d):   # 71.0
    return cr(post('CLIP1_02',t,d,(1.45,540,220),(1.75,540,270),[(1.6,142,292,880,334)]),SAL)
MOF='Crimean Bridge information channel, 30 Dec 2026 · Telegram'
def i_closed(t,d):    # 136.2 = 0 : closed again 1.2 ; stay calm 4.1 ; no reason 8.0
    return cr(post('r5_01',t,d,(1.45,560,160),lerp((1.75,560,150),(1.75,560,330),eio((t-3.4)/.9)),[(1.2,160,126,490,166),(4.4,160,336,870,378),(4.9,160,378,790,418)]),MOF)
def i_open(t,d):
    return cr(post('r5_02',t,d,(1.55,560,200),(1.6,560,330),[(.4,160,126,430,166),(.9,790,556,1010,592)],1.0),MOF)
CML='Comment on our last video'
def i_com3(t,d):   # not an accident 4.6 ; calculated 7.2, caught 8.9
    e=eio((t-3.7)/1.0);return cr(post('CSTARKEY',t,d,(1.18,600,270),lerp((1.36,621,268),(1.62,640,352),e),[(4.6,1058,302,1166,330),(5.0,142,336,322,366),(7.1,322,336,772,366)],1.0),CML)
def i_com4(t,d):   # three explanations 1.0 ; apology 2.8
    return cr(post('CSTARKEY',t,d,(1.62,640,352),(1.74,640,366),[(-1,1058,302,1166,330),(-1,142,336,772,366),(.15,780,336,1172,366),(.95,142,372,772,402)],3.0),CML)
def i_com1(t,d):return _com('comment_jungen.png',t,d)
def i_com2(t,d):return _com('comment_izzy.png',t,d)
def scene(n):return globals()['m_'+n] if 'm_'+n in globals() else globals()['i_'+n]
