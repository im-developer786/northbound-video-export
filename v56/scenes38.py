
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
#  - copy THIS file for the next episode (not v55, which had boxes) and compare a still with NB38_map_sample before the full render.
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
# ---------------- the maps ----------------
def m_balt(t,d):
    region('b');c=Cam(*lerp((25.0,56.6,5.7),(25.0,56.9,6.35),eo(t/1.0)*.9+.1*t/d));im=ground(c);im=country(im,c,'MRU',1,.35);im=country(im,c,'KAL',1,.35);im=b3(im,c,[eo((t-.02-.16*i)/.3) for i in range(3)],.88);return fin(im).out()
def m_port(t,d):
    # three F-35s in from the north, down to the port of Havana
    region('h');e=eio(t/1.7);z=8.0+6.1*e;k=(2**(14.1-z)-1)/(2**6.1-1);c=Cam(-82.3400+.30*k,23.1405+.62*k,z+.12*t/d);im=ground(c)
    im=name(im,c,'HAVANA',-82.3530,23.1335,1.5,eo((t-1.3)/.4))
    for i,(dx,s) in enumerate(((-330,1.6),(0,1.45),(330,1.6))):
        u=cl((t-.15)/s);y=H+260-(H+620)*u;x=W/2+dx+40
        im=obj(im,'p1_f35',x,y+abs(dx)*.5,250,0,1,(46,70))
    x,y=c.pt(-82.3362,23.1412)
    for j,(dx,dy) in enumerate(((-26,-8),(22,12),(48,-20),(4,30))):im=boom(im,x+dx,y+dy,t-1.9-.17*j,.55)
    g=fin(im);bigL(g,'32 BOMBS',W*.5,H*.86,t-1.2,120);return g.out()
def m_three(t,d):
    region('b');c=Cam(*lerp((25.3,56.9,5.55),(25.2,56.95,6.2),eo((t-.8)/1.8)*.9+.1*t/d));im=ground(c);im=country(im,c,'MRU',eo((t-.3)/.4),.35);im=country(im,c,'KAL',eo((t-.3)/.4),.35);im=b3(im,c,[eo((t-s)/.35) for s in(2.9,4.0,4.8)],.9)
    for n,p,w,s in NM3:im=name(im,c,n,*p,w,eo((t-s)/.35))
    return fin(im).out()
SEA=['US','GB','n_France','n_Spain','n_Portugal','n_Netherlands','n_Norway','n_Italy','CA']
def m_sea(t,d):
    region('w');c=Cam(*lerp((12,43,3.10),(13,44,3.16),t/d));im=ground(c);im=tint(im,c,SEA,(210,130,40),eo((t-4.3)/.5),.6);im=tint(im,c,['RU','KAL'],(50,45,205),eo((t-6.2)/.5),.62);im=name(im,c,'SEA POWERS',-36,41,3300,eo((t-4.9)/.35));im=name(im,c,'LAND POWERS',64,58,2700,eo((t-6.8)/.35));return fin(im).out()
def m_arms(t,d):
    region('w');c=Cam(*lerp((-22,41,3.35),(-24,40.5,3.45),t/d));im=ground(c);im=country(im,c,'CU',eo((t-3.0)/.4),.9);im=country(im,c,'RU',eo((t-6.2)/.4),.6);im=tint(im,c,['IR'],(60,150,60),eo((t-6.9)/.4),.6)
    for P,s in((smooth([(37.6,55.7),(5,62),(-35,52),(-68,34),(-82.3,23.1)],260,40),5.6),(smooth([(51.4,35.7),(20,38),(-20,36),(-60,27),(-82.3,23.1)],260,40),6.3)):
        u=eio((t-s)/2.6);im=glow(im,c.pts(P),(60,140,255),u,5,.8)
        for j in range(4):
            v=u-.10*j
            if .02<v<.97:im=ride(im,c,P,v,'p5_drone',88)
    im=name(im,c,'CUBA',-79.5,15.6,1500,eo((t-3.9)/.35));im=name(im,c,'RUSSIA',62,58.8,1700,eo((t-6.8)/.35));im=name(im,c,'IRAN',54,32.3,1300,eo((t-7.5)/.35));g=fin(im);bigL(g,'300+ DRONES',W*.30,H*.80,t-5.1,124);bot(g,'US INTELLIGENCE, REPORTED BY AXIOS',t-1.2,None,H-120);return g.out()
KW=(-81.80,24.555)
def m_argA(t,d):
    # Washington's reason
    region('h');c=Cam(*lerp((-80.9,25.9,6.25),(-81.9,24.0,7.55),eo((t-2.4)/2.0)*.94+.06*t/d));im=ground(c);im=country(im,c,'US',eo((t-.6)/.4)*(1-.35*eo((t-3.2)/.4)),.6);im=country(im,c,'CU',eo((t-3.2)/.4),.85);im=name(im,c,'CUBA',-81.05,22.62,125,eo((t-3.7)/.35));im=name(im,c,'FLORIDA',-81.35,26.6,150,eo((t-1.2)/.35));P=np.array([lerp(HAV,KW,u) for u in np.linspace(0,1,40)]);im=glow(im,c.pts(P),YB,eio((t-4.2)/.8),7,1-eo((t-7.3)/.4)*.6);h=c.pt(*HAV)
    for j,(q,s) in enumerate((((-80.9,25.0),5.7),((-81.9,24.75),6.0),((-82.9,25.1),6.3))):
        R=smooth([HAV,((HAV[0]+q[0])/2+.1*(j-1),(HAV[1]+q[1])/2),q],90,9);u=eio((t-s)/2.4)*.8
        if u>0:im=glow(im,c.pts(R),(60,140,255),u,4,.7);im=ride(im,c,R,u,'p5_drone',120)
    u=(t-7.2)/1.0
    if u>0:im=obj(im,'p1_f35',h[0]+150-150*cl(u),h[1]-560+560*cl(u) if u<1 else h[1]+900*(u-1),190,184,1,(26,40))
    im=boom(im,h[0],h[1],t-8.15,1.3);g=fin(im);m=c.pt(*lerp(HAV,KW,.5));bigL(g,'90 MILES',W*.80,H*.50,t-4.8,100,t-6.9 if t>6.9 else None);return g.out()
ULP=[smooth([(30.5,51.2),(27.6,53.6),(26.6,56.0),(27.0,58.6),ULU],160,16),smooth([(28.6,50.9),(24.9,54.6),(24.6,57.0),(26.0,59.2),PRI],160,16),smooth([(32.0,51.6),(29.2,54.5),(27.9,57.3),(28.0,59.0),ULU],160,16)]
def m_argB(t,d):
    # Moscow's reason: the claim about drones through Baltic airspace
    region('b');c=Cam(*lerp((28.3,56.0,5.35),(27.4,57.2,5.95),eo((t-3.4)/2.4)*.93+.07*t/d));im=ground(c);im=country(im,c,'MRU',eo((t-.7)/.4)*(1-.5*eo((t-3.6)/.5)),.55);im=country(im,c,'KAL',eo((t-.7)/.4)*.6,.55);im=b3(im,c,eo((t-4.1)/.4),.8);im=country(im,c,'UA',eo((t-5.2)/.4),.6);im=name(im,c,'RUSSIA',33.0,57.6,330,eo((t-3.1)/.35));im=name(im,c,'UKRAINE',30.2,50.7,360,eo((t-5.4)/.35))
    for j,R in enumerate(ULP):
        u=eio((t-6.2-.3*j)/3.2);im=glow(im,c.pts(R),(60,140,255),u,5,.7)
        for k in(0,1):
            v=u-.12*k
            if .01<v<.985:im=ride(im,c,R,v,'p5_drone',104)
    im=n3(im,c,eo((t-4.3)/.35));g=fin(im)
    if t>8.4:
        for p in(ULU,PRI):x,y=c.pt(*p);ring(g,x,y,t-8.4,RUC,20)
    bot(g,'MOSCOW’S CLAIM',t-2.2);return g.out()
def i_split(t,d):
    # the two maps side by side, the same three words on both
    A=[]
    region('h');c=Cam(-81.4,24.6,6.95+.08*t/d);im=ground(c);im=country(im,c,'CU',eo((t-2.0)/.4),.85);im=name(im,c,'CUBA',-81.0,22.35,150,eo((t-2.2)/.35));h=c.pt(*HAV)
    for q,s in(((-81.1,25.2),3.4),((-82.0,25.0),3.55)):R=smooth([HAV,q],60,5);u=eio((t-s)/1.3)*.85;im=glow(im,c.pts(R),(60,140,255),u,4,.7);im=ride(im,c,R,u,'p5_drone',128,eo((t-s)/.2))
    g=G(vig(im));t>4.2 and ring(g,*c.pt(-80.6,26.4),t-4.2,RUC,34);A.append(g.out())
    region('b');c=Cam(27.2,57.6,6.0+.08*t/d);im=ground(c);im=b3(im,c,eo((t-2.0)/.4),.85)
    for q,p,s in((ULU,(25.6,56.6),3.4),(PRI,(24.7,57.7),3.55)):R=smooth([p,q],60,5);u=eio((t-s)/1.3)*.85;im=glow(im,c.pts(R),(60,140,255),u,4,.7);im=ride(im,c,R,u,'p5_drone',128,eo((t-s)/.2))
    im=n3(im,c,eo((t-2.2)/.35));g=G(vig(im));t>4.2 and ring(g,*c.pt(28.6,60.0),t-4.2,RUC,34);A.append(g.out())
    o=np.empty((H,W,3),np.uint8);o[:,:W//2]=A[0][:,W//4:W//4*3];o[:,W//2:]=A[1][:,W//4:W//4*3];k=eo(t/.5)
    if k<1:o[:,W//2:]=np.roll(o[:,W//2:],int((1-k)*W/2),1)
    g=G(o);q=g.c;q.rectangle(W/2-3,0,6,H);q.set_source_rgb(1,1,1);q.fill()
    if t>5.9:
        a=fa(t-5.9);q.new_path();q.arc(W/2,H*.42,74*back((t-5.9)/.4),0,7);q.set_source_rgba(.03,.055,.094,.95*a);q.fill_preserve();q.set_source_rgba(*YL,a);q.set_line_width(6);q.stroke()
        for y in(-17,17):q.rectangle(W/2-34,H*.42+y-7,68,14);q.set_source_rgba(1,1,1,a);q.fill()
    T0(q,'Imagery: Sentinel-2 cloudless 2016 by EOX (CC BY 4.0), contains modified Copernicus data · Natural Earth',W-40,H-18,13,'Inter',(.86,.89,.93),.55,'r',0,False,.4);return g.out()
def m_kal(t,d):
    region('b');c=Cam(*lerp((24.5,55.8,5.4),(21.4,54.75,7.6),eo((t-.3)/2.0)*.94+.06*t/d));im=ground(c);im=country(im,c,'PL',eo((t-3.4)/.35),.6);im=country(im,c,'LT',eo((t-4.2)/.35),.6);im=country(im,c,'KAL',eo((t-.5)/.4),.9)
    if t>5.1:im=country(im,c,'MRU',eo((t-5.1)/.4),.6)
    im=name(im,c,'KALININGRAD',21.25,54.70,112,eo((t-1.0)/.35));im=name(im,c,'POLAND',21.3,53.80,170,eo((t-3.8)/.35));im=name(im,c,'LITHUANIA',23.6,55.45,190,eo((t-4.6)/.35));return fin(im).out()
def _figs(g,n,cols,x0,y0,dx,dy,s,col,f):
    for i in range(n):
        x=x0+(i%cols)*dx;y=y0+(i//cols)*dy;a,h,cc=f(i);person(g.c,x,y,s,cc or col,a,h)
def m_army(t,d):
    # Kyiv's claim: a new army for the region, forty figures = 40,000
    region('b');c=Cam(*lerp((21.3,54.75,7.3),(21.3,54.75,7.5),t/d));im=ground(c);im=country(im,c,'KAL',1,.8);im=name(im,c,'KALININGRAD',21.25,54.70,112,1-eo((t-3.3)/.5));im=cv2.convertScaleAbs(im,alpha=.95-.38*eo((t-3.3)/.6));g=fin(im);_figs(g,40,20,W/2-9.5*72,H*.36,72,118,74,(1,.30,.24),lambda i:(eo((t-3.9-.022*i)/.25),1,None));bigL(g,'40,000+',W*.5,H*.68,t-4.4,130);bot(g,'KYIV’S CLAIM · DOCUMENTS NOT PUBLISHED',t-1.4);return g.out()
KPA=smooth([(33.5,60.2),(29.5,60.0),(26.0,59.75),(21.8,58.9),(19.6,57.0),(19.75,55.6),(20.55,54.92)],400,44)
def m_planes(t,d):
    region('b');c=Cam(*lerp((25.4,57.4,5.75),(24.2,57.2,6.0),t/d));im=ground(c);im=country(im,c,'MRU',1,.4);im=country(im,c,'KAL',1,.75);im=edges(im,c,B3,.4);im=glow(im,c.pts(KPA),WB,eio((t-.6)/2.2),4,.55)
    for j in range(8):
        u=(t-.9-.95*j)/4.6
        if 0<u<1:im=ride(im,c,KPA,u,'p2_il76',178,min(1,(1-u)*6),(16,26))
    im=name(im,c,'KALININGRAD',21.3,54.05,240,eo((t-.4)/.35));n=int(round(20*eio((t-1.2)/3.0)));g=fin(im);bigL(g,f'{max(n,1)} FLIGHTS',W*.30,H*.80,t-1.2,120);return g.out()
def i_flights(t,d):
    # the same ten months: 148 and 151
    im=dark();L=W*.60;x0=W*.17;B=[(H*.36,148,3.2,'2025',(.62,.70,.80)),(H*.62,151,7.6,'2026',YL)]
    for y,v,s,n,col in B:
        u=eio((t-s)/1.6)
        if u>0:im=obj(im,'p2_il76',x0+L*v/151*u+52,y,150,90,1,(8,14))
    g=G(im);q=g.c
    for y,v,s,n,col in B:
        u=eio((t-s)/1.6);T0(q,n,x0-34,y+20,58,'OswaldHL700',(1,1,1),1,'r');q.rectangle(x0,y-30,L,60);q.set_source_rgba(1,1,1,.07);q.fill();T0(q,'?',x0+44,y+24,64,'OswaldHL700',(.6,.65,.72),1-cl((t-s)/.2),'c')
        if u>0:q.rectangle(x0,y-30,L*v/151*u-22,60);q.set_source_rgba(*col,.92);q.fill();big(g,str(int(round(v*u))),x0+L*v/151*u+140,y+42,112,(1,1,1),1,'l')
    T0(q,'Source: Lithuanian defence minister',60,H-38,17,'Inter SemiBold',(.92,.94,.97),.82,'l',1);return g.out()
def m_shrink(t,d):
    region('b');c=Cam(*lerp((21.3,54.75,7.45),(21.3,54.75,7.7),t/d));im=ground(c);im=country(im,c,'KAL',1,.8);im=cv2.convertScaleAbs(im,alpha=.70);g=fin(im);k=11.0
    def f(i):
        gone=i%5!=2;v=eo((t-k-.05*(i%10)-.12*(i//10))/.35) if gone else 0;return (eo((t-3.4-.05*i)/.25)*(1-.62*v),1 if v>.5 else 0,None)
    _figs(g,20,10,W/2-4.5*132,H*.34,132,196,122,(1,.34,.27),f);bigL(g,'~20,000',W*.5,H*.74,t-3.8,130,t-10.7 if t>10.7 else None);bigL(g,'DOWN 80%',W*.5,H*.74,t-11.5,140);bot(g,'EARLY 2022' if t<5.4 else 'EUROPEAN OFFICIAL, TO THE INTERNATIONAL CRISIS GROUP',t-1.6 if t<5.4 else t-5.6);return g.out()
def m_shield(t,d):
    region('b');c=Cam(*lerp((21.4,54.75,7.0),(21.3,54.75,7.35),t/d));im=ground(c);im=country(im,c,'KAL',1,.9);im=edges(im,c,['LT','PL'],.5);P=np.vstack([M.CT['KAL'][0],M.CT['KAL'][0][:1]]);im=glow(im,c.pts(P),YB,eio((t-1.6)/1.5),11);im=name(im,c,'KALININGRAD',21.25,54.70,112,1);return fin(im).out()
def m_none(t,d):
    # no force for an attack
    region('b');c=Cam(*lerp((22.6,55.2,6.7),(22.9,55.3,6.95),t/d));im=ground(c);im=b3(im,c,1,.6);im=country(im,c,'KAL',1,.85);im=name(im,c,'KALININGRAD',21.2,54.62,112,1);g=fin(im);a=c.pt(21.6,54.85)
    for j,p in enumerate(((24.2,55.0),(24.2,56.9))):
        u=eio((t-.8-.3*j)/1.0);arrow(g,a,c.pt(*p),u,RUC,17,.95-.55*eo((t-2.6)/.4));x,y=c.pt(*lerp((21.6,54.85),p,.55));cross(g,x,y,t-2.6-.15*j,40)
    return g.out()
SGL=np.array(shared_border('PL','LT'))
RD1=smooth([(22.75,53.72),(22.95,54.12),(23.05,54.30),(23.35,54.55),(23.75,54.85)],200,16);RD2=smooth([(23.0,53.62),(23.36,54.02),(23.52,54.24),(23.95,54.40),(24.3,54.6)],200,16);RL=smooth([(22.55,53.80),(22.93,54.10),(23.28,54.22),(23.35,54.42),(23.62,54.75),(23.85,54.92)],200,16)
def m_suw(t,d):
    # the strip: forty miles, two roads, one railway
    region('b');c=Cam(*lerp((24.0,55.8,5.7),(23.2,54.22,8.55),eo((t-1.0)/2.6)*.95+.05*t/d));im=ground(c);im=country(im,c,'PL',1,.38);im=country(im,c,'LT',1,.38);im=country(im,c,'KAL',eo((t-9.4)/.4),.85);im=country(im,c,'BY',eo((t-11.6)/.4),.8);im=glow(im,c.pts(SGL),WB,eio((t-2.9)/1.3),8,.9);im=glow(im,c.pts(RD1),YB,eio((t-6.4)/.9),8);im=glow(im,c.pts(RD2),YB,eio((t-6.7)/.9),8);v=eio((t-7.7)/.9);im=glow(im,c.pts(RL),(255,220,120),v,6)
    if t>8.0:im=ride(im,c,RL,.08+.62*eio((t-8.0)/6.0),'p4_train',300)
    im=name(im,c,'KALININGRAD',22.03,54.52,66,eo((t-9.5)/.35));im=name(im,c,'BELARUS',24.78,53.80,62,eo((t-11.7)/.35));g=fin(im);bigL(g,'~40 MILES',W*.5,H*.22,t-4.7,110,t-6.3 if t>6.3 else None);return g.out()
BYLT=np.array(shared_border('BY','LT'));_i=np.argmin(np.hypot((BYLT[:,0]-PAB[0])*math.cos(math.radians(55)),BYLT[:,1]-PAB[1]));NB=tuple(BYLT[_i])
def m_pab(t,d):
    region('b');c=Cam(*lerp((25.6,54.9,8.6),(25.82,54.93,10.2),eo(t/1.0)*.93+.07*t/d));im=ground(c);im=country(im,c,'BY',1,.7);P=np.array([lerp(PAB,NB,u) for u in np.linspace(0,1,30)]);im=glow(im,c.pts(P),YB,eio((t-.5)/.6),9);x,y=c.pt(*PAB)
    for j,(dx,dy) in enumerate(((-250,-70),(-170,40),(-330,50))):im=obj(im,'p3_abrams',x+dx,y+dy,150,100,eo((t-.1*j)/.25),(9,13))
    im=name(im,c,'BELARUS',26.13,54.875,16,eo((t-1.6)/.35));g=fin(im);bigL(g,'7 MILES',W*.5,H*.84,t-.9,130);return g.out()
def _four(im,c,T_,t,h=225):
    for (k,p),s in zip((('GB',(25.6,58.75)),('CA',(25.4,56.85)),('DE',(22.9,55.45)),('US',(25.3,54.95))),T_):
        a=eo((t-s)/.35);x,y=c.pt(*p);im=stand(im,x,y+92,h*(.75+.25*a),a);im=fcard(im,k,x+92,y-62,104,cl((t-s-.12)/.35))
    return im
def m_four(t,d):
    region('b');c=Cam(*lerp((25.6,56.6,6.35),(25.6,56.55,6.55),t/d));im=ground(c);im=b3(im,c,1,.6);im=country(im,c,'MRU',eo((t-2.7)/.4),.5);im=country(im,c,'KAL',eo((t-2.7)/.4),.6);im=_four(im,c,(5.55,6.5,7.3,8.15),t);g=fin(im);u=eio((t-3.4)/1.0);z=1-.75*eo((t-5.4)/.4)
    for a,b in(((31.6,58.2),(28.3,57.9)),((31.6,56.6),(28.6,56.5))):arrow(g,c.pt(*a),c.pt(*b),u,RUC,20,z)
    return g.out()
def m_art5(t,d):
    region('w');c=Cam(*lerp((-22,52,3.3),(-20,52,3.4),t/d));im=ground(c);K_=['n_'+n for n in M.NATO if 'n_'+n in M.CT];im=tint(im,c,K_,(200,110,30),eo((t-.3)/.5),.42);v=t-2.0
    if v>0:im=tint(im,c,['EE'],(50,50,255),min(1,v/.2),.9)
    w=t-3.6
    if w>0:im=tint(im,c,K_,(60,190,255),eo(w/.35)*(1-.45*eo((w-.35)/.8)),.55)
    g=fin(im)
    if v>0:x,y=c.pt(25.6,58.8);ring(g,x,y,v,RUC,30)
    return g.out()
def m_spend(t,d):
    region('b');c=Cam(*lerp((24.6,56.9,6.1),(24.6,56.9,6.3),t/d));im=ground(c);im=b3(im,c,[eo((t-1.3-.25*i)/.35) for i in range(3)],.92);im=n3(im,c,eo((t-1.6)/.35));g=fin(im);bigL(g,'TOP 3',W*.5,H*.88,t-2.9,120);return g.out()
def m_ukr(t,d):
    region('b');c=Cam(*lerp((29.0,52.6,5.3),(31.0,49.6,5.75),eo(t/.9)*.9+.1*t/d));im=ground(c);im=country(im,c,'UA',eo((t-.05)/.35),.95);im=name(im,c,'UKRAINE',31.0,49.3,560,eo((t-.3)/.35));return fin(im).out()
def m_end(t,d):
    region('b');c=Cam(*lerp((23.0,55.6,6.6),(25.2,56.6,6.45),eo((t-2.6)/1.2)));im=ground(c);im=b3(im,c,.6+.4*eo((t-2.6)/.4),.62);im=country(im,c,'KAL',1,.85);im=_four(im,c,(5.5,5.85,6.2,6.55),t);g=fin(im);x,y=c.pt(21.0,54.72);cross(g,x,y,t-1.2,46);return g.out()
WPA=smooth([PAB,(25.1,54.75),(24.0,54.5),(23.1,54.15),(22.4,53.8)],200,20)
def m_tanks(t,d):
    # they stay, or they pack up
    region('b');c=Cam(*lerp((24.9,54.7,7.6),(24.7,54.75,7.75),t/d));im=ground(c);im=country(im,c,'LT',1,.5);im=country(im,c,'BY',1,.45);im=country(im,c,'KAL',1,.6);im=name(im,c,'LITHUANIA',23.55,55.42,170,eo((t-2.3)/.35));x,y=c.pt(*PAB);go=eio((t-5.1)/3.4)
    if go<=0:
        for j,(dx,dy) in enumerate(((-150,-10),(-40,30),(60,-20))):im=obj(im,'p3_abrams',x+dx,y+dy,168,20,eo((t-.5-.15*j)/.3),(9,13))
        im=fcard(im,'US',x-40,y-170,120,cl((t-.8)/.35))
    else:
        for j in range(3):
            u=go*1.1-.09*j;im=ride(im,c,WPA,max(u,0),'p3_abrams',168,1 if u<.95 else max(0,1-(u-.95)*12)) if u>-.2 else im
    g=fin(im)
    if t>6.6:arrow(g,c.pt(28.0,55.0),c.pt(25.9,54.95),eio((t-6.6)/.9),RUC,24)
    return g.out()
# ---------------- the paper bill ----------------
BQ=np.float32([[572,820],[1436,908],[1072,1592],[48,1444]]);BILL=None
def bill(z,cx,cy,draw,slide=1.):
    """draw(ctx) writes on a 1200x1000 sheet; camera (z,cx,cy) on the table photo"""
    global BILL
    if BILL is None:BILL=cv2.imread('/dev/shm/n/png/p6_bill.png')
    s=C.ImageSurface(C.FORMAT_ARGB32,1200,1000);draw(C.Context(s));s.flush();tx=np.frombuffer(s.get_data(),np.uint8).reshape(1000,1200,4)
    A=np.array([[z,0,W/2-cx*z],[0,z,H/2-cy*z],[0,0,1.]]);im=cv2.warpPerspective(BILL,A,(W,H),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE);im=cv2.convertScaleAbs(im,alpha=.93)
    P=cv2.getPerspectiveTransform(np.float32([[0,0],[1200,0],[1200,1000],[0,1000]]),BQ);w=cv2.warpPerspective(tx,A@P,(W,H),flags=cv2.INTER_AREA).astype(np.float32);al=w[...,3:]/255;return vig(np.clip(w[...,:3]+im*(1-al*.96),0,255).astype(np.uint8))
INK=(.10,.13,.36)
def wr(c,s,x,y,sz,f,col=INK,font='CaveatNB'):
    """handwriting that appears from left to right"""
    if f<=0:return
    c.select_font_face(font);c.set_font_size(sz);e=c.text_extents(s)
    if x+e[4]>1130:sz*=(1130-x)/e[4];c.set_font_size(sz);e=c.text_extents(s)
    c.save();c.rectangle(x-10,y-sz*1.1,(e[4]+30)*cl(f),sz*1.6);c.clip();c.move_to(x,y);c.set_source_rgba(*col,1);c.show_text(s);c.restore();return e[4]
def mark(c,x,y,w,h,f,col=(1,.80,.10)):
    if f>0:c.rectangle(x,y,w*cl(f),h);c.set_source_rgba(*col,.55);c.fill()
def i_bill(t,d):
    def dr(c):
        wr(c,'You take:  Cuba',90,240,158,(t-1.6)/.8);wr(c,'We take:  the Baltics',90,430,158,(t-2.6)/1.0)
        for i,(s,q) in enumerate(((4.9,'Who’s selling?'),(6.05,'Can he deliver?'),(7.3,'Who’s in the way?'))):
            y=610+i*130
            if t>s:c.rectangle(120,y-62,60,60);c.set_line_width(7);c.set_source_rgba(.75,.12,.10,1);c.stroke()
            wr(c,q,225,y,112,(t-s)/.6,(.75,.12,.10))
    e=eo(t/1.2);return bill(1.20+.10*e+.05*t/d,790,1190,dr)
def i_words(t,d):
    def dr(c):
        mark(c,95,590,950,150,(t-5.7)/.5 if t>4.5 else 0);wr(c,'You take Cuba.',110,250,160,(t-2.1)/.6);wr(c,'We take the Baltic states.',110,460,128,(t-3.5)/1.0);wr(c,'Or something else.',110,700,165,(t-.1)/.9,(.75,.12,.10))
    return bill(1.30+.12*t/d,760,1200,dr)
def i_blank(t,d):
    def dr(c):
        wr(c,'Price:',110,480,230,(t-2.2)/.6)
        if t>2.8:c.move_to(560,490);c.line_to(560+520*cl((t-2.8)/.5),490);c.set_line_width(9);c.set_source_rgba(*INK,1);c.stroke()
        if t>5.3:wr(c,'?',760,460,280,(t-5.3)/.35,(.75,.12,.10))
    return bill(1.12+.24*eo((t-1.2)/3.0),790-30*eo((t-1.2)/3),1170,dr)
def i_stamp(t,d):
    def dr(c):
        wr(c,'You take:  Cuba',90,240,158,1);wr(c,'We take:  the Baltics',90,430,158,1)
        v=t-1.15
        if v>0:
            k=1+1.3*(1-eo(v/.16));c.save();c.translate(620,640);c.rotate(-.20);c.scale(k,k);c.select_font_face('OswaldHL700');c.set_font_size(250);e=c.text_extents('BLUFF');a=min(1,v/.08)*.88;c.rectangle(-e[4]/2-50,-190,e[4]+100,270);c.set_line_width(20);c.set_source_rgba(.80,.08,.08,a);c.stroke();c.move_to(-e[4]/2,50);c.show_text('BLUFF');c.restore()
    sh=0 if not 1.3<t<1.55 else 7*math.sin(t*90);return bill(1.24+.06*t/d,790+sh,1190+sh,dr)
def i_split2(t,d):return i_split(t+1.9,d+1.9)
def m_by(t,d):
    region('b');c=Cam(*lerp((28.0,54.2,5.6),(28.0,53.6,6.3),eo(t/1.6)*.9+.1*t/d));im=ground(c);im=country(im,c,'BY',eo((t-.6)/.4),.9);im=name(im,c,'BELARUS',28.0,53.45,330,eo((t-1.4)/.35));return fin(im).out()
def i_com(t,d):
    im=dark();a=cv2.imread('/dev/shm/n/src/com.png');h,w=a.shape[:2];s=2.45+.10*t/d;p=eo(t/.4);W2,H2=w*s+70,h*s+60;x,y=W/2,H*.47+(1-p)*60
    g=G(im);q=g.c;x0,y0,r=x-W2/2,y-H2/2,26;q.new_path();q.arc(x0+W2-r,y0+r,r,-1.5708,0);q.arc(x0+W2-r,y0+H2-r,r,0,1.5708);q.arc(x0+r,y0+H2-r,r,1.5708,3.1416);q.arc(x0+r,y0+r,r,3.1416,4.7124);q.close_path();q.set_source_rgba(1,1,1,p);q.fill();im=g.out()
    m=np.float32([[s,0,x-w*s/2],[0,s,y-h*s/2]]);f=cv2.warpAffine(a,m,(W,H),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_CONSTANT,borderValue=(255,255,255));k=np.zeros((H,W),np.uint8);cv2.rectangle(k,(int(x-w*s/2)+2,int(y-h*s/2)+2),(int(x+w*s/2)-2,int(y+h*s/2)-2),255,-1);k3=cv2.merge([cv2.convertScaleAbs(k,alpha=p)]*3)
    im=cv2.add(cv2.multiply(f,k3,scale=1/255),cv2.multiply(im,255-k3,scale=1/255));g=G(im);T0(g.c,'Comment on our last video',60,H-38,17,'Inter SemiBold',(.92,.94,.97),.82,'l',1);return g.out()
def scene(n):return globals()['m_'+n] if 'm_'+n in globals() else globals()['i_'+n]
