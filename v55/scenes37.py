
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
    k=back(t/.5);c=g.c;c.save();c.translate(x,y);c.scale(k,k);c.select_font_face('OswaldHL700');c.set_font_size(sz);e=c.text_extents(s);c.move_to(-e[4]/2,sz*.36);c.text_path(s);c.set_line_join(C.LINE_JOIN_ROUND);c.set_line_width(10);c.set_source_rgba(0,0,0,.65*a);c.stroke_preserve();c.set_source_rgba(1,1,1,a);c.fill();c.restore()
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
YB=(40,190,255);RB=(50,50,255);WB=(255,255,255);Rr=(50,50,255);GB=(120,230,120)
def at(q,f):
    q=np.asarray(q,float);d=np.r_[0,np.cumsum(np.hypot(*np.diff(q,axis=0).T))];L=d[-1]*cl(f);p=np.array([np.interp(L,d,q[:,i]) for i in(0,1)]);e=max(d[-1]*.012,1);a=np.array([np.interp(max(L-e,0),d,q[:,i]) for i in(0,1)]);b=np.array([np.interp(min(L+e,d[-1]),d,q[:,i]) for i in(0,1)]);v=b-a;return p,math.degrees(math.atan2(v[1],v[0]))+90
def ride(im,c,path,f,spr,h,a=1,sh=(9,13)):
    p,r=at(c.pts(path),f);return obj(im,spr,p[0],p[1],h,r,a,sh)
def lerp(a,b,e):return tuple(a[i]+(b[i]-a[i])*e for i in range(len(a)))
def cross(g,x,y,t,s=30):
    if t<=0:return
    k=eo(t/.3);q=g.c;q.set_line_cap(C.LINE_CAP_ROUND)
    for w,cc in((15,(0,0,0)),(9,RUC)):
        q.set_line_width(w);q.set_source_rgba(*cc,1 if w<15 else .45);q.new_path();q.move_to(x-s,y-s);q.line_to(x-s+2*s*cl(k*2),y-s+2*s*cl(k*2));q.stroke()
        if k>.5:q.move_to(x+s,y-s);q.line_to(x+s-2*s*cl(k*2-1),y-s+2*s*cl(k*2-1));q.stroke()
def ring(g,x,y,t,col=YL,r=26):
    a=fa(t)
    if a<=0:return
    c=g.c;u=(t%1.4)/1.4;c.new_path();c.arc(x,y,r+34*u,0,7);c.set_source_rgba(*col,.7*(1-u));c.set_line_width(4);c.stroke();c.new_path();c.arc(x,y,r*back(t/.35),0,7);c.set_line_width(5);c.set_source_rgba(*col,a);c.stroke()
def stand(im,n,x,y,h,a=1,dim=0,flip=0):
    """object standing on the map: feet at x,y, soft contact shadow, thin light rim so it reads on dark ground"""
    if a<=0 or h<4:return im
    k=(n,'r',flip,dim)
    if k not in SPR:
        b=M.sprite(n).copy();b=cv2.copyMakeBorder(b,12,12,12,12,cv2.BORDER_CONSTANT)
        if flip:b=b[:,::-1].copy()
        if n=='p6_tower':b[...,:3]=cv2.convertScaleAbs(b[...,:3],alpha=1.25,beta=18)
        if n=='p5_soldier':b[...,:3]=cv2.convertScaleAbs(b[...,:3],alpha=1.35,beta=10)
        if dim:b[...,:3]=cv2.convertScaleAbs(b[...,:3],alpha=.42)
        if n!='p6_tower':
            o=cv2.GaussianBlur(cv2.dilate(b[...,3],np.ones((11,11),np.uint8)),(0,0),2);al=b[...,3:].astype(np.float32)/255;b[...,:3]=(b[...,:3]*al+235*(1-al)).astype(np.uint8);b[...,3]=np.maximum(b[...,3],cv2.convertScaleAbs(o,alpha=.8))
        SPR[k]=b
    b=SPR[k];bh,bw=b.shape[:2];w=h*bw/bh;ov=np.zeros((40,120,4),np.uint8);cv2.ellipse(ov,(60,20),(50,13),0,0,360,(0,0,0,170),-1);ov=cv2.GaussianBlur(ov,(0,0),4)
    im=over(im,ov,np.float32([[0,0],[120,0],[120,40],[0,40]]),np.float32([[x-w*.85,y-h*.06],[x+w*.95,y-h*.06],[x+w*.95,y+h*.06],[x-w*.85,y+h*.06]]),a)
    return over(im,b,np.float32([[0,0],[bw,0],[bw,bh],[0,bh]]),np.float32([[x-w/2,y-h],[x+w/2,y-h],[x+w/2,y],[x-w/2,y]]),a)
SPR={}
GOM=(31.0,52.43);MIN=(27.56,53.90);KYI=(30.52,50.45);CHE=(31.29,51.49);NGU=(30.96,52.10);WAW=(21.01,52.23);VIL=(25.28,54.69);RIG=(24.11,56.95);MOS=(37.62,55.75)
RT=smooth([(34.2,53.1),(32.3,52.74),(31.0,52.43),(30.70,51.95),(30.70,51.25),(30.52,50.47)],500,50)      # approximate, after the published map
B_={k:np.array(shared_border('BY',k)) for k in('UA','RU','PL','LT','LV')}
def bpt(k,f):return tuple(at(B_[k],f)[0])
def line(im,c,k,f=1,col=YB,w=7,a=1,rev=0):p=B_[k][::-1] if rev else B_[k];return glow(im,c.pts(p),col,f,w,a)
def inside(p,s=.12):return (p[0]+(28.0-p[0])*s,p[1]+(53.6-p[1])*s)
POSTS=[('UA',.10),('UA',.36),('UA',.62),('UA',.88),('PL',.45),('LT',.10),('LT',.45),('LT',.85),('LV',.5),('RU',.12),('RU',.36),('RU',.62),('RU',.86)]
def by(im,c,a=1,op=.62):return country(im,c,'BY',a,op)
BC=(28.1,53.75)
def lab(g,s,p,t,col=YL,dy=0,dx=0,out=None):
    if t>0:pillL(g,s,p[0]+dx,p[1]+dy,col,fa(t,out))
def m_hook(t,d):
    # over Gomel: the missile crosses the city
    u=.02+.96*eio(.10+.84*t/7.2);P=smooth([(31.16,52.485),(31.0,52.436),(30.86,52.385)],300,30);p=at(P,u)[0];c=Cam(*lerp((31.10,52.468,12.75),(30.95,52.415,12.35),eio(t/6.5)));im=ground(c);q,r=at(c.pts(P),u);im=glow(im,c.pts(P),Rr,max(u-.02,.001),5,.55);im=obj(im,'p1_kh101',q[0],q[1],330,r,1,(60,95));return fin(im).out()
def m_where(t,d):
    # Ukraine? no. Russia? no. Belarus
    c=Cam(*lerp((30.9,52.0,7.6),(29.3,52.9,6.35),eo((t-.2)/2.2)*.94+.06*t/d));im=ground(c)
    if t<8.0:im=country(im,c,'UA',eo((t-4.2)/.4)*(1-eo((t-7.6)/.4)),.7);im=country(im,c,'RU',eo((t-6.5)/.4)*(1-eo((t-8.0)/.4)),.7)
    im=by(im,c,eo((t-8.4)/.5),.8);f=.06+.94*eio(t/3.3);im=glow(im,c.pts(RT),Rr,f,7)
    if 0<f<1:im=ride(im,c,RT,f,'p1_kh101',130)
    g=fin(im);x,y=c.pt(*GOM);ring(g,x,y,t-1.5,YL,20);pillL(g,'GOMEL',x+110,y-12,YL,fa(t-1.8));return g.out()
def _posts(im,c,t,h,step=.12,t0=0,n=None,dim=None):
    it=sorted(((c.pt(*inside(bpt(k,f))),k) for k,f in (POSTS[:n] if n is None or isinstance(n,int) else n)),key=lambda e:e[0][1])
    for i,((x,y),k) in enumerate(it):
        a=eo((t-t0-step*i)/.3);im=stand(im,'p5_soldier',x,y+(1-a)*-40,h,a,1 if dim and k in dim else 0,x<W/2 and 0 or 0)
    return im
def m_every(t,d):
    c=Cam(*lerp((28.1,53.6,6.2),(28.1,53.55,6.62),eo(t/1.6)*.9+.1*t/d));im=ground(c);im=by(im,c,1,.6)
    f=eio((t-.3)/2.2)
    for k in B_:im=line(im,c,k,f,YB,7)
    im=_posts(im,c,t,150,.13,1.6);return fin(im).out()
def m_edge(t,d):
    # from the middle of the country out to the edge
    c=Cam(28.1,53.6,6.6+.05*t/d);im=ground(c);im=by(im,c,1,.42)
    for k in B_:im=line(im,c,k,1,YB,6,.8)
    for i,(k,f) in enumerate(POSTS[::2]):
        e=inside(bpt(k,f),.08);P=np.array([lerp(MIN,e,u) for u in np.linspace(0,1,40)]);u=eio((t-.05*i)/2.2);im=glow(im,c.pts(P),WB,u,3,.5);im=ride(im,c,P,u,'p1_truck',105)
    return fin(im).out()
def dark():
    global _DK
    if _DK is None:y,x=np.mgrid[0:H,0:W];r=np.hypot((x-W/2)/1250,(y-H*.45)/800);v=np.clip(1-r*.75,0,1)[...,None];_DK=(np.array([44,28,14])*v+np.array([18,10,5])*(1-v)).astype(np.uint8)
    return _DK.copy()
_DK=None
def i_three(t,d):
    # three answers: holiday, war, fear
    im=dark();X=[W*.2,W*.5,W*.8];T_=[2.3,3.3,4.0]
    for x,s in zip(X,T_):im=stand(im,'p5_soldier',x,H*.72,430,eo((t-.15)/.4),0 if t>s else 1)
    g=G(im)
    for x,s,n in zip(X,T_,('HOLIDAY','WAR','FEAR')):bigL(g,n,x,H*.83,t-s,84);t<s and T0(g.c,'?',x,H*.86,84,'OswaldHL700',(.6,.65,.72),fa(t-.3),'c')
    return g.out()
def m_bordq(t,d):
    c=Cam(*lerp((27.9,53.7,6.7),(28.3,53.2,6.75),t/d));im=ground(c);im=by(im,c,1,.35);a=eo((t-2.6)/.4)
    if a>0:
        for k in B_:im=line(im,c,k,1,Rr,8,a)
        im=_posts(im,c,t,135,.05,2.8)
    g=fin(im);x,y=c.pt(*MIN);ring(g,x,y,t-.6,YL,26);pillL(g,'MINSK: HOLIDAY',x,y-72,YL,fa(t-.9));return g.out()
def m_76(t,d):
    # the attack of 23 December: numbers
    c=Cam(*lerp((32.2,50.0,5.95),(32.0,50.2,6.05),t/d));im=ground(c);im=country(im,c,'UA',eo(t/.4),.6);S_=[((36.5,53.6),(31.0,50.6)),((38.2,52.0),(32.0,50.2)),((39.5,50.2),(33.0,49.6)),((34.5,54.4),(30.4,50.7)),((37.5,46.3),(33.5,48.6)),((39.8,48.2),(34.6,49.6)),((35.4,54.0),(30.0,50.0))]
    for i,(a,b) in enumerate(S_):
        P=smooth([a,((a[0]+b[0])/2,(a[1]+b[1])/2+.3),b],100,15);u=eio((t-.12*i)/2.6);dr=i in(4,5,2);im=glow(im,c.pts(P),Rr if not dr else (60,140,255),u,5,.8)
        if 0<u<1:im=ride(im,c,P,u,'p4_drone' if dr else 'p1_kh101',92)
    g=fin(im);bigL(g,'76 MISSILES',W*.28,H*.885,t-1.1,104);bigL(g,'240+ DRONES',W*.72,H*.885,t-3.1,104);return g.out()
def m_short(t,d):
    # the shortcut over the corner of Belarus
    c=Cam(*lerp((32.0,52.0,6.75),(31.2,51.95,7.55),eo(t/2.4)*.93+.07*t/d));im=ground(c);im=by(im,c,eo((t-.2)/.5),.6);im=edges(im,c,['UA','RU'],.4);P=c.pts(RT)
    for j in range(3):
        u=eio((t-1.6-1.15*j)/5.4)
        if u>0:
            im=glow(im,P,Rr,u,7) if j==0 else im
            if u<1:im=ride(im,c,RT,u,'p1_kh101',150)
    g=fin(im);x,y=c.pt(*GOM);ring(g,x,y,t-4.4,YL,24);pillL(g,'GOMEL REGION',x+175,y-10,YL,fa(t-4.7));x,y=c.pt(*KYI);pinL(g,x,y,'KYIV',t-.6,YL,-52);return g.out()
def fan(g,x,y,ang,sp,R,t,col,a=1):
    q=g.c
    for i in range(3):
        u=((t*.55+i/3)%1);q.new_path();q.arc(x,y,R*u,math.radians(ang-sp),math.radians(ang+sp));q.set_source_rgba(*col,.8*a*(1-u));q.set_line_width(5);q.stroke()
    q.new_path();q.move_to(x,y);q.arc(x,y,R,math.radians(ang-sp),math.radians(ang+sp));q.close_path();q.set_source_rgba(*col,.22*a);q.fill()
def m_radar(t,d):
    # radars look at Russia, not at the neighbour
    c=Cam(*lerp((32.6,51.2,6.35),(32.2,51.4,6.65),eo(t/2.0)*.9+.1*t/d));im=ground(c);im=country(im,c,'UA',1,.42);im=country(im,c,'RU',eo((t-2.6)/.4)*(1-eo((t-6.4)/.5)),.45);im=by(im,c,eo((t-6.4)/.5),.7)
    f=eio((t-7.6)/2.2);im=glow(im,c.pts(RT),Rr,f,7)
    if 0<f<1:im=ride(im,c,RT,f,'p1_kh101',130)
    g=fin(im)
    for (lo,la),an in(((33.4,51.4),-35),((35.2,50.9),-28),((36.5,49.9),-15),((37.4,48.6),0)):
        x,y=c.pt(lo,la);a=eo((t-2.0)/.4);fan(g,x,y,an,34,210,t,(.45,.85,1),a);g.c.new_path();g.c.arc(x,y,9,0,7);g.c.set_source_rgba(.6,.9,1,a);g.c.fill()
    x,y=c.pt(28.6,52.7);pillL(g,'SAYS IT IS NOT FIGHTING',x+40,y,YL,fa(t-7.0));return g.out()
def m_sixty(t,d):
    c=Cam(*lerp((30.4,51.2,7.5),(30.55,50.95,8.25),eo(t/1.6)*.92+.08*t/d));im=ground(c);im=by(im,c,1,.6);A=(30.56,51.27);P=np.array([lerp(A,KYI,u) for u in np.linspace(0,1,40)]);im=glow(im,c.pts(P),YB,eio((t-.7)/1.3),8);g=fin(im);x,y=c.pt(*KYI);pinL(g,x,y,'KYIV',t-.5,YL,62);a=c.pt(*A);bigL(g,'~60 MILES',(a[0]+x)/2+290,(a[1]+y)/2,t-1.9,116);return g.out()
def m_around(t,d):
    # around Belarus or straight through it
    c=Cam(*lerp((32.6,52.0,6.75),(32.2,51.9,6.95),t/d));im=ground(c);im=by(im,c,1,.66);im=edges(im,c,['UA','RU'],.35)
    AR=smooth([(34.2,53.1),(33.3,52.3),(32.6,51.6),(31.6,50.9),(30.6,50.5)],200,24);im=glow(im,c.pts(AR),WB,eio((t-.4)/1.6),5,.75);f=eio((t-2.8)/2.8);im=glow(im,c.pts(RT),Rr,f,9)
    if 0<f<1:im=ride(im,c,RT,f,'p1_kh101',165)
    g=fin(im);x,y=c.pt(32.9,51.8);pillL(g,'THE WAY AROUND',x+190,y+10,(1,1,1),fa(t-1.4));return g.out()
def m_enemy(t,d):
    # the exercise: not Ukraine, not NATO, their own people
    c=Cam(*lerp((27.6,53.0,5.55),(27.8,53.5,6.15),eo((t-4.4)/1.2)));im=ground(c);z=1-eo((t-4.3)/.5);im=country(im,c,'UA',eo(t/.4)*z,.75)
    for k in('PL','LT','LV'):im=country(im,c,k,eo((t-2.6)/.4)*z,.75)
    im=by(im,c,eo((t-4.4)/.5),.85)
    if t>4.7:
        for j,(lo,la) in enumerate(((26.5,53.6),(27.9,53.6),(29.3,53.6))):
            x,y=c.pt(lo,la);im=stand(im,'p5_soldier',x,y+60,235,eo((t-4.8-.12*j)/.3))
    g=fin(im)
    if t<4.5:
        x,y=c.pt(31.2,49.6);cross(g,x,y,t-1.4,60);x,y=c.pt(20.5,52.2);cross(g,x,y,t-3.3,60);x,y=c.pt(24.4,55.6);cross(g,x,y,t-3.3,50)
    return g.out()
def m_col22(t,d):
    # February 2022: from Belarus to Kyiv
    c=Cam(*lerp((30.2,51.6,7.0),(30.2,51.2,7.75),eo(t/2.6)*.9+.1*t/d));im=ground(c);im=by(im,c,1,.6)
    for P,o in((smooth([(29.7,52.1),(29.75,51.5),(30.0,51.1),(30.15,50.75),(30.33,50.55)],160,16),0),(smooth([(31.1,52.2),(31.35,51.75),(31.1,51.35),(30.85,50.9),(30.62,50.58)],160,16),.5)):
        u=eio((t-.5-o)/4.2);im=glow(im,c.pts(P),Rr,u,7)
        for j in range(5):
            v=u-.115*j
            if v>.02:im=ride(im,c,P,v,'p1_truck',84)
    g=fin(im);x,y=c.pt(*KYI);pinL(g,x,y,'KYIV',t-.8,YL,58);bot(g,'FEBRUARY 2022',t-.5);return g.out()
def m_seven(t,d):
    c=Cam(*lerp((27.6,51.9,6.3),(27.7,51.8,6.55),t/d));im=ground(c);im=by(im,c,1,.4);im=country(im,c,'UA',1,.4);im=line(im,c,'UA',eio((t-.3)/2.0),YB,10,1,1);g=fin(im);bigL(g,'~700 MILES',W*.5,H*.76,t-1.3,124);return g.out()
def i_call(t,d):
    # 100,000 people, 700,000 on call: one figure, then seven
    im=dark();n=7;w_=W*.118
    for j in range(n):
        x=W*.5+(j-3)*w_
        if j==3:im=stand(im,'p5_soldier',x,H*.66,470,eo((t-.2)/.4))
        else:im=stand(im,'p5_soldier',x,H*.66,470,eo((t-3.2-.12*abs(j-3))/.35)*.55)
    g=G(im);bigL(g,'100,000',W*.5,H*.80,t-.9,120,t-3.6 if t>3.6 else None);bigL(g,'700,000',W*.5,H*.80,t-3.9,140);T0(g.c,'HIS OWN CLAIM',W*.5,H*.92,30,'OswaldHL500',(.8,.85,.92),fa(t-4.3),'c',2);return g.out()
def m_mili(t,d):
    c=Cam(*lerp((25.8,54.6,6.9),(25.7,54.75,7.45),eo(t/1.8)*.92+.08*t/d));im=ground(c);im=by(im,c,1,.42);im=country(im,c,'LT',eo((t-2.0)/.4),.72);im=line(im,c,'LT',eio((t-.8)/1.4),YB,8)
    for i,f in enumerate((.22,.46,.66,.84)):
        p=bpt('LT',f);x,y=c.pt(*inside(p,.24));im=stand(im,'p1_truck' if 0 else 'p5_soldier',x,y+30,165,eo((t-1.4-.18*i)/.3),0,0)
    g=fin(im);bot(g,'LOCAL MILITIA CHECK, 28 NOVEMBER',t-1.8);return g.out()
def m_need(t,d):
    # what an invasion needs: five empty places on the border
    c=Cam(*lerp((28.0,52.2,7.1),(28.0,52.25,7.55),eo(t/2.0)*.9+.1*t/d));im=ground(c);im=by(im,c,1,.42);im=line(im,c,'UA',1,YB,6,.8);g=fin(im);q=g.c
    for j,(n,s) in enumerate((('STRIKE FORCE',3.0),('ARMOR',4.7),('FUEL',6.0),('BRIDGES',7.3),('FIELD HOSPITALS',8.6))):
        x=W*(.5+.128*(j-2));y=H*(.33+.05*((j%2)*2-1));a=fa(t-s)
        if a<=0:continue
        e=eo((t-11.6-.12*j)/.4);q.save();q.set_dash([18,13],t*22);q.new_path();q.arc(x,y,88*back((t-s)/.4),0,7);q.set_line_width(7);q.set_source_rgba(0,0,0,.5*a);q.stroke_preserve();q.set_line_width(5);q.set_source_rgba(*[YL[i]*(1-e)+RUC[i]*e for i in range(3)],a);q.stroke();q.restore();q.set_dash([])
        pillL(g,n,x,y+130,YL if e<.5 else RUC,a)
        if t<11.6+.12*j:T0(q,'?',x,y+34,92,'OswaldHL700',YL,a,'c')
        else:cross(g,x,y,t-11.6-.12*j,34)
    bot(g,'UKRAINE’S BORDER GUARD: NOT SEEN',t-12.4,None,H-130);return g.out()
TW=[(24.6,52.35),(26.4,52.15),(28.9,52.15),(30.6,52.35)]          # Brest and Gomel regions, places not exact
def _tow(im,c,on,t,h=250,a=1,skip=()):
    for i,p in enumerate(TW):
        if i in skip:continue
        x,y=c.pt(*p);im=stand(im,'p6_tower',x,y,h,a if not hasattr(a,'__len__') else a[i],0 if on[i] else 1)
    return im
def _sig(g,c,on,t,h=250):
    q=g.c
    for i,p in enumerate(TW):
        if not on[i]:continue
        x,y=c.pt(*p);y-=h*.86
        for j in range(3):u=(t*.8+j/3+i*.17)%1;q.new_path();q.arc(x,y,14+95*u,0,7);q.set_source_rgba(*RUC,.9*(1-u));q.set_line_width(5);q.stroke()
TC=(27.6,51.5,6.85)
def m_relay(t,d):
    c=Cam(*lerp((28.0,52.8,6.4),TC,eo(t/2.4)*.93+.07*t/d));im=ground(c);im=by(im,c,1,.5);im=country(im,c,'UA',1,.3);on=[t>4.6+.3*i for i in range(4)];im=_tow(im,c,[1]*4,t,250,[eo((t-4.3-.3*i)/.35) for i in range(4)])
    for i,(P,o) in enumerate(((smooth([(31.6,51.3),(29.6,51.0),(27.2,50.9),(25.6,50.4)],160,20),6.2),(smooth([(31.9,50.9),(30.2,50.4),(28.8,49.9)],160,20),7.0))):
        u=eio((t-o)/5.5);im=glow(im,c.pts(P),(60,140,255),u,5,.8)
        if 0<u<1:im=ride(im,c,P,u,'p4_drone',118)
    g=fin(im);_sig(g,c,on,t);bigL(g,'7 DAYS',W*.5,H*.80,t-2.4,140,t-5.2 if t>5.2 else None);bot(g,'RELAY STATIONS: PLACES APPROXIMATE',t-6.0,None,H-110);return g.out()
def m_off(t,d):
    c=Cam(*TC[:2],6.92+.05*t/d);im=ground(c);im=by(im,c,1,.5);im=country(im,c,'UA',1,.3);k=[t<.8+.35*i for i in range(4)];b=[0,t>7.0,t>7.4,0];on=[k[i] or b[i] for i in range(4)];im=_tow(im,c,on,t);g=fin(im);_sig(g,c,on,t);bot(g,'JUNE',t-.3,t-4.3 if t>4.3 else None);bot(g,'SEPTEMBER',t-4.8);return g.out()
def m_hit(t,d):
    # the claim: a Ukrainian drone destroys one station inside Belarus
    c=Cam(*lerp((28.0,51.6,7.0),(28.7,51.75,7.9),eo((t-1.0)/2.4)*.95+.05*t/d));im=ground(c);im=by(im,c,1,.5);im=country(im,c,'UA',1,.3);p=TW[2];x,y=c.pt(*p);T_=6.0;P=smooth([(29.8,50.5),(29.6,51.2),(29.2,51.8),p],140,16);h=300;hit=t>T_
    im=stand(im,'p6_tower',x,y,h,1 if not hit else 1-eo((t-T_-.3)/.8),1 if hit else 0);u=cl((t-2.6)/(T_-2.6))
    if u>0 and not hit:im=glow(im,c.pts(P),YB,u*.97,5,.8);im=ride(im,c,P,u*.97,'p4_drone',130)
    if hit:
        v=t-T_;gl=np.zeros((H//4,W//4,3),np.uint8);cv2.circle(gl,(int(x/4),int((y-h*.45)/4)),int(8+15*eo(v/.5)),(90,180,255),-1);gl=cv2.resize(cv2.GaussianBlur(gl,(0,0),10),(W,H));im=cv2.add(im,cv2.convertScaleAbs(gl,alpha=max(0,1.3-.9*v)))
    g=fin(im);not hit and _sig(g,c,[0,0,1,0],t,0) if 0 else None
    if hit:cross(g,x,y-40,t-T_-.5,40)
    bot(g,'CLAIM BY AN EXILED OPPOSITION FIGURE',t-1.6);return g.out()
def arrow(g,a,b,f,col,w=16):
    if f<=0:return
    a=np.array(a,float);b=a+(np.array(b,float)-a)*f;v=b-a;L=np.hypot(*v)
    if L<30:return
    v/=L;n=np.array([-v[1],v[0]]);q=g.c;P=[a+n*w*.35,b-v*w*2.2+n*w*.55,b-v*w*2.4+n*w*1.5,b,b-v*w*2.4-n*w*1.5,b-v*w*2.2-n*w*.55,a-n*w*.35]
    for o,cc,al in(((5,8),(0,0,0),.45),((0,0),col,.95)):
        q.new_path();[q.line_to(*(p+np.array(o))) for p in P];q.close_path();q.set_source_rgba(*cc,al);q.fill()
def m_squeeze(t,d):
    # pulled by Kyiv and by Moscow
    c=Cam(*lerp((30.2,53.0,5.55),(30.4,53.0,5.75),t/d));im=ground(c);im=by(im,c,1,.85);im=country(im,c,'UA',eo((t-.8)/.4),.6);im=country(im,c,'RU',eo((t-4.6)/.4),.5);g=fin(im);b=c.pt(28.0,53.4);k=c.pt(30.6,50.0);m=c.pt(37.2,55.6);p=.03*math.sin(t*3.2)
    arrow(g,b+np.array([10,40]),k,eio((t-1.4)/.8)*(1+p),YL,20);arrow(g,b+np.array([50,-10]),m,eio((t-5.2)/.8)*(1-p),RUC,20);x,y=k;lab(g,'KYIV',(x,y),t-2.0,YL,56);x,y=m;lab(g,'MOSCOW',(x,y),t-5.8,RUC,-64,20)
    return g.out()
def m_jet(t,d):
    # 16 December: the American envoys land at Gomel
    c=Cam(*lerp((24.5,53.2,5.6),(30.4,52.5,8.6),eio((t-.2)/3.6)*.97+.03*t/d));im=ground(c);im=by(im,c,1,.42);P=smooth([(2.0,53.6),(14,54.6),(24,53.7),(29.6,52.7),(31.0,52.53)],260,30);u=.45+.55*eo((t-.1)/4.3);im=glow(im,c.pts(P),WB,u,5,.8);im=ride(im,c,P,u,'p2_plane',210-70*cl((t-2.8)/1.6),1,(lambda z:(12+30*z,18+44*z))(1-cl((t-1.5)/2.8)));g=fin(im);x,y=c.pt(*GOM);ring(g,x,y,t-3.0,YL,30);pillL(g,'GOMEL',x+20,y+76,YL,fa(t-3.2));bot(g,'16 DECEMBER',t-.4);return g.out()
def m_week(t,d):
    # same city, one week later
    c=Cam(*lerp((30.9,52.45,8.7),(31.0,52.4,8.9),t/d));im=ground(c);im=by(im,c,1,.35);P=smooth([(28.3,52.75),(29.6,52.68),(31.0,52.53)],160,20);a=1-.55*eo((t-3.6)/.5);im=glow(im,c.pts(P),WB,1,5,.7*a);p=c.pts(P)[-1];im=obj(im,'p2_plane',p[0],p[1]-20,150,100,a);R=RT;f=eio((t-3.4)/5.6);im=glow(im,c.pts(R),Rr,f,9)
    for j in range(3):
        u=eio((t-3.4-.8*j)/5.6)
        if 0<u<1:im=ride(im,c,R,u,'p1_kh101',190,1,(26,40))
    g=fin(im);x,y=c.pt(*GOM);ring(g,x,y,t+1,YL,34);x,y=c.pt(29.75,52.67);pillL(g,'16 DECEMBER',x,y-74,(1,1,1),fa(t-.4)*(.55+.45*a));x,y=c.pt(31.9,52.65);pillL(g,'23 DECEMBER',x+40,y+92,RUC,fa(t-4.0));return g.out()
GR=smooth([(29.6,50.4),(29.0,51.3),(28.4,52.0),(27.6,52.9),(26.4,53.7),(25.2,54.7),(22.9,55.4),(21.15,55.7)],400,30)
def m_grain(t,d):
    # Ukrainian grain through Belarus: only if Moscow agrees
    c=Cam(*lerp((26.6,52.7,6.35),(28.6,53.2,5.85),eio((t-7.2)/1.6)*.95+.05*t/d));im=ground(c);im=country(im,c,'UA',1,.4);im=by(im,c,1,.55);im=glow(im,c.pts(GR),YB,eio((t-.4)/2.2),6,.8);u=.10+.24*eo((t-.8)/5.4)
    for j in range(6):
        v=u-.031*j*2**(6.35-c.z)
        if v>0:im=ride(im,c,GR,v,'p3_train',84)
    im=country(im,c,'RU',eo((t-8.0)/.4),.5);g=fin(im);x,y=at(c.pts(GR),u+.035)[0];cross(g,x,y,t-6.6,34)
    if t>8.2:arrow(g,c.pt(28.4,53.6),c.pt(36.9,55.7),eio((t-8.4)/.8),RUC,20);x,y=c.pt(*MOS);pillL(g,'“ASK PUTIN”',x-40,y-74,RUC,fa(t-8.6))
    return g.out()
def m_afraid(t,d):
    c=Cam(*lerp((30.5,52.7,5.5),(29.0,53.4,6.0),eo((t-3.4)/1.0)));im=ground(c);im=country(im,c,'UA',eo((t-.6)/.3)*(1-.6*eo((t-2.0)/.4)),.8);im=country(im,c,'RU',eo((t-2.1)/.3)*(1-.6*eo((t-3.3)/.4)),.65);im=by(im,c,eo((t-3.3)/.3),.9);return fin(im).out()
def m_nato(t,d):
    c=Cam(*lerp((25.4,54.0,5.6),(25.2,54.0,5.85),t/d));im=ground(c)
    for k,s in(('PL',3.2),('LT',4.1),('LV',5.0)):im=country(im,c,k,eo((t-s)/.35),.85)
    im=by(im,c,1,.45)
    for k,s in(('PL',3.4),('LT',4.3),('LV',5.2)):im=line(im,c,k,eio((t-s)/.7),YB,9)
    return fin(im).out()
def m_migr(t,d):
    # attempts at the border this year
    c=Cam(*lerp((24.6,54.0,5.95),(25.2,54.6,6.1),eio((t-7.4)/1.6)));im=ground(c);im=by(im,c,1,.5);im=country(im,c,'PL',eo((t-2.4)/.4)*(1-.5*eo((t-8.4)/.4)),.75);im=country(im,c,'LV',eo((t-8.6)/.4),.85);g=fin(im);p=c.pt(23.5,52.6);q=c.pt(27.4,55.8);s=c.pt(26.6,53.7)
    arrow(g,s,p+np.array([-150,0]),eio((t-2.6)/.7),YL,34*(1-.78*eo((t-5.0)/1.0)));arrow(g,s,q+np.array([-70,-110]),eio((t-9.0)/.8),RUC,34)
    x,y=c.pt(19.9,51.15)
    if t<4.9:bigL(g,'~30,000',x,y,t-3.0 if 0 else t-5.6+2.6,96)
    v=t-5.0
    if v>0:bigL(g,'UNDER 500',x,y,v,100)
    x,y=c.pt(21.6,57.9);bigL(g,'13,000+',x,y+10,t-9.5,110);return g.out()
def m_ltd(t,d):
    c=Cam(*lerp((26.4,54.3,6.8),(25.6,54.6,7.4),eo(t/1.8)*.92+.08*t/d));im=ground(c);im=by(im,c,1,.5);im=country(im,c,'LT',1,.6);P=smooth([(28.0,53.7),(26.8,54.1),(25.6,54.7),(25.0,55.0)],140,16);u=cl((t-.4)/3.2);im=glow(im,c.pts(P),(60,140,255),u,6,.85);q,r=at(c.pts(P),u)
    if u<1:im=obj(im,'p4_drone',q[0],q[1],165,r)
    else:
        v=t-3.6;gl=np.zeros((H//4,W//4,3),np.uint8);cv2.circle(gl,(int(q[0]/4),int(q[1]/4)),int(8+15*eo(v/.5)),(90,180,255),-1);im=cv2.add(im,cv2.convertScaleAbs(cv2.resize(cv2.GaussianBlur(gl,(0,0),10),(W,H)),alpha=max(0,1.3-.8*v)))
    g=fin(im)
    if u>=1:cross(g,q[0],q[1],t-4.0,38)
    bot(g,'SEPTEMBER 2026',t-.3);return g.out()
SGL=np.array(shared_border('PL','LT'))
def m_suw(t,d):
    c=Cam(*lerp((23.2,54.0,6.2),(23.1,54.15,7.5),eo((t-.6)/3.0)*.94+.06*t/d));im=ground(c);im=country(im,c,'PL',1,.4);im=country(im,c,'LT',1,.4);im=country(im,c,'RU',eo((t-8.2)/.4),.85);im=by(im,c,eo((t-10.8)/.4),.85);im=glow(im,c.pts(SGL),YB,eio((t-3.6)/1.4),12);g=fin(im);x,y=c.pt(23.0,54.25);lab(g,'SUWALKI GAP',(x,y),t-5.6,YL,96,-190);x,y=c.pt(21.6,54.72);lab(g,'KALININGRAD',(x,y),t-8.4,RUC,-10);x,y=c.pt(24.7,53.85);lab(g,'BELARUS',(x,y),t-10.9,RUC);return g.out()
def m_caps(t,d):
    c=Cam(*lerp((24.8,54.4,5.9),(24.8,54.5,6.15),t/d));im=ground(c);im=by(im,c,1,.5);im=edges(im,c,['PL','LT','LV'],.6);im=_posts(im,c,t,105,.12,.2,[('PL',.3),('PL',.75),('LT',.35),('LT',.8),('LV',.6)]);g=fin(im)
    for (p,n,s,dy) in((WAW,'WARSAW',2.9,-54),(VIL,'VILNIUS',3.5,-54),(RIG,'RIGA',4.1,-54)):x,y=c.pt(*p);pinL(g,x,y,n,t-s,YL,dy)
    return g.out()
def m_every2(t,d):
    # every border: he named Ukraine, then "other countries"; the longest one stayed out
    c=Cam(*lerp((28.0,53.7,6.35),(28.4,53.6,6.5),t/d));im=ground(c);im=by(im,c,1,.5);im=line(im,c,'UA',eio((t-6.1)/.9),YB,10,1,1)
    for i,k in enumerate(('PL','LT','LV')):im=line(im,c,k,eio((t-7.9-.35*i)/.7),YB,10)
    e=eio((t-14.6)/1.6);im=line(im,c,'RU',e,Rr,14)
    w_=eo((t-3.5)/.4)*(1-eo((t-6.0)/.5))
    if w_>0:
        for k in B_:im=line(im,c,k,1,WB,7,.75*w_)
    if 6.0<t<14.4:im=line(im,c,'RU',1,WB,4,.25)
    g=fin(im);x,y=c.pt(28.6,51.3);lab(g,'NAMED',(x,y),t-6.6,YL,40);x,y=c.pt(23.4,54.9);lab(g,'“OTHER COUNTRIES”',(x,y),t-8.8,YL,-20);x,y=c.pt(32.6,54.2);lab(g,'RUSSIA: NOT MENTIONED',(x,y),t-15.6,RUC,0,150);return g.out()
def m_lock(t,d):
    # the country closes up, piece by piece
    c=Cam(28.1,53.55,6.62-.12*t/d);im=ground(c);im=by(im,c,1,.62);it=sorted([(c.pt(*inside(bpt(k,f))),i) for i,(k,f) in enumerate(POSTS)],key=lambda e:e[0][1])
    for i,k in enumerate(('UA','PL','LT','LV','RU')):im=line(im,c,k,eio((t-.5-.7*i)/.7),Rr if 0 else YB,11)
    for (x,y),i in it:im=stand(im,'p5_soldier',x,y,150,eo((t-.7-.28*i)/.25))
    return fin(im).out()
def m_w1(t,d):
    c=Cam(*lerp((31.4,51.9,6.7),(31.2,51.8,7.05),t/d));im=ground(c);im=by(im,c,1,.6);im=edges(im,c,['UA','RU'],.35);im=glow(im,c.pts(RT),WB,eio((t-4.6)/1.4),4,.45);u=eio((t-8.6)/3.8)
    if u>0:im=glow(im,c.pts(RT),Rr,u,8)
    if 0<u<1:im=ride(im,c,RT,u,'p1_kh101',160)
    g=fin(im);bigL(g,'31 DECEMBER',W*.27,H*.80,t-.5,104);return g.out()
def m_w2(t,d):
    c=Cam(*TC[:2],6.95+.06*t/d);im=ground(c);im=by(im,c,1,.55);im=country(im,c,'UA',1,.3);on=[0,1,1,0];im=_tow(im,c,on,t);P=smooth([(28.0,49.9),(27.4,50.7),(26.6,51.5),TW[1]],140,16);u=cl((t-1.4)/7)*.74;im=glow(im,c.pts(P),YB,u,4,.7);im=ride(im,c,P,u,'p4_drone',122);g=fin(im);_sig(g,c,on,t);x,y=c.pt(*TW[1]);T0(g.c,'?',x+92,y-90,96,'OswaldHL700',YL,fa(t-4.6),'c');return g.out()
def m_w3(t,d):
    # January: home, or still there?
    c=Cam(28.1,53.6,6.55+.05*t/d);im=ground(c);im=by(im,c,1,.42)
    for k in B_:im=line(im,c,k,1,YB,6,.8)
    for i,(k,f) in enumerate(POSTS[::2]):
        e=inside(bpt(k,f),.08);P=np.array([lerp(e,MIN,u) for u in np.linspace(0,1,40)]);z=eio((t-2.2-.05*i)/3.2);b=eio((t-8.5-.03*i)/.9);im=ride(im,c,P,z*.80*(1-b),'p1_truck',105)
    g=fin(im);bigL(g,'JANUARY',W*.5,H*.86,t-.5,110,t-5.6 if t>5.6 else None);return g.out()
def m_fin(t,d):
    c=Cam(*lerp((27.6,62.4,5.7),(27.0,62.7,5.95),t/d));im=ground(c);im=country(im,c,'FI',1,.72);P=smooth([(32.5,60.4),(29.5,61.55),(25.87,63.52)],160,10);u=eio((t-.4)/2.6);im=glow(im,c.pts(P),Rr,u,8);im=ride(im,c,P,u*.99,'p1_kh101',150);g=fin(im);bot(g,'LAST TIME: FINLAND',t-.4);return g.out()
DUR=dict(hook=7.2,where=12.7,every=6.7,edge=3,three=8.2,bordq=5.4,s76=5.8,short=11.6,radar=10.2,sixty=5,around=7,enemy=6.5,col22=6.8,seven=6.4,call=6.2,mili=8.1,need=16,relay=14,off=10.5,hit=10,squeeze=15,jet=8.8,week=14,grain=16.2,afraid=5.4,nato=6.3,migr=12.4,ltd=5.4,suw=13.2,caps=7.2,every2=18,lock=7.7,w1=14.4,w2=9.4,w3=11.8,fin=5.2)
def scene(n):return globals().get('m_'+n) or globals().get('i_'+n) or globals()['m_'+n[1:]]
if __name__=='__main__':
    import sys
    w=sys.argv[2:];A=[]
    for a in w:n,*ts=a.split(':');A+=[(n,float(x)) for x in ts]
    r=[]
    for n,t in A:
        i=cv2.resize(scene(n)(t,DUR.get(n,6)),(800,450),interpolation=cv2.INTER_AREA);cv2.putText(i,f'{n} {t}',(8,24),0,.7,(0,255,255),2);r.append(i)
    while len(r)%3:r.append(r[0]*0)
    cv2.imwrite(sys.argv[1],np.vstack([np.hstack(r[i:i+3]) for i in range(0,len(r),3)]),[1,86])
