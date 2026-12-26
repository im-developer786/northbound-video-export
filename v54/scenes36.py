import sys;pass
import cv2,numpy as np,math,os
import nbmap as M
from hlib import *
from nbmap import *
from nbmap import obj,glow,name,country,edges,ground,push,Cam,over
SRC='/dev/shm/n/src/'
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
# ---------------- NB36 geography ----------------
P0=(29.50,61.55);XD=(25.87,63.52);DEP=(25.32,63.75);SPB=(30.32,59.94);HEL=(24.94,60.17);POR=(25.66,60.10);LAUN=(39.9,59.55);LAD=(31.45,60.80)
Rr=(50,50,255)          # hostile track, BGR
_im=lambda y:math.degrees(2*math.atan(math.exp(math.pi*(1-2*y)))-math.pi/2)
_D=(25.32,63.75);_u=np.linspace(-.80,1.0,1300)               # one straight line: Ladoga, Parikkala, Haapajarvi
FIN=np.array([(P0[0]+(_D[0]-P0[0])*u,_im(my(P0[1])+(my(_D[1])-my(P0[1]))*u)) for u in _u])
K=[0.]
for a_,b_ in zip(FIN[:-1],FIN[1:]):K.append(K[-1]+km([a_,b_]))
K=np.array(K);kb=K[np.argmin(np.hypot(FIN[:,0]-P0[0],FIN[:,1]-P0[1]))];KX=287.;KD=317.;SPD=287/35.8   # km from the border; km a minute
def pk(k):return (float(np.interp(k+kb,K,FIN[:,0])),float(np.interp(k+kb,K,FIN[:,1])))
DEP=pk(KD);XD=pk(KX);S0=pk(-kb+1)
def seg(a,b,n=160):return np.array([pk(k) for k in np.linspace(a,b,n)])
IN=smooth([LAUN,(37.8,59.35),(35.6,59.25),(33.9,59.55),S0],500,60)      # launch area to the lake (approximate)
def hd(c,p,q):a,b=c.pt(*p),c.pt(*q);v=b-a;return math.degrees(math.atan2(v[1],v[0]))+90
def at_k(im,c,k,spr,h,side=0,back_=0,a=1,sh=(9,13)):
    """object on the straight track; side/back in screen pixels"""
    p=c.pt(*pk(k));r=hd(c,pk(k-4),pk(k+4));u=math.radians(r);f=np.array([math.sin(u),-math.cos(u)]);s=np.array([math.cos(u),math.sin(u)]);p=p-f*back_+s*side
    return obj(im,spr,p[0],p[1],h,r,a,sh),p
def missile(im,c,k,h=120,a=1):return at_k(im,c,k,'p1_kh101',h,0,0,a)
def jets(im,c,k,h=118,b=190,w=95,a=1):
    im,_=at_k(im,c,k,'p2_hornet',h,-w,b,a);return at_k(im,c,k,'p2_hornet',h,w,b+46,a)[0]
def clk(g,mn,k,t=9,a=1):
    """running clock top right: Finnish time and distance left to the depot"""
    a=a*fa(t);q=g.c;L_=C.RadialGradient(W-190,120,20,W-190,120,330);L_.add_color_stop_rgba(0,0,0,0,.62*a);L_.add_color_stop_rgba(1,0,0,0,0);q.save();q.translate(0,40);q.scale(1,.66);q.set_source(L_);q.paint();q.restore();s=f'{int(mn)//60}:{int(mn)%60:02d}';T0(g.c,s,W-96,136,76,'OswaldHL700',(1,1,1),a,'r',2)
    if k is not None:T0(g.c,f'{max(int(round(k)),0)} KM TO THE DEPOT',W-96,182,30,'OswaldHL700',YL,a,'r',1)
def ring(g,x,y,t,col=YL,r=26):
    a=fa(t)
    if a<=0:return
    c=g.c;u=(t%1.4)/1.4;c.new_path();c.arc(x,y,r+34*u,0,7);c.set_source_rgba(*col,.7*(1-u));c.set_line_width(4);c.stroke();c.new_path();c.arc(x,y,r*back(t/.35),0,7);c.set_line_width(5);c.set_source_rgba(*col,a);c.stroke()
_CL=None
def clouds():
    global _CL
    if _CL is None:
        r=np.random.default_rng(11);w,h=1500,900;n=np.zeros((h,w),np.float32);A=0
        for q,a in((300,1),(150,.62),(76,.42),(38,.27),(19,.17),(9,.10),(4,.06)):n+=a*cv2.resize(r.standard_normal((h//q+3,w//q+3)).astype(np.float32),(w,h),interpolation=cv2.INTER_CUBIC);A+=a*a
        n/=math.sqrt(A);lit=np.clip(.5+.9*(n-np.roll(np.roll(n,5,0),5,1)),0,1);al=np.clip((n+1.45)/1.55,0,1)**1.1
        c=np.dstack([238-52*(1-lit),232-56*(1-lit),226-60*(1-lit)]);_CL=np.dstack([np.clip(c,0,255),al*255]).astype(np.uint8);_CL=cv2.resize(_CL,(3000,1800),interpolation=cv2.INTER_CUBIC)
    return _CL
def cloud(im,dx,dy,a=1,z=1.):
    if a<=0:return im
    M_=np.float64([[z,0,W/2-1500*z+dx],[0,z,H/2-900*z+dy]]);w=cv2.warpAffine(clouds(),M_,(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT_101);m=cv2.convertScaleAbs(w[...,3],alpha=a);m=cv2.merge([m]*3)
    return cv2.add(cv2.multiply(w[...,:3],m,scale=1/255),cv2.multiply(im,255-m,scale=1/255))
def lerp(a,b,e):return tuple(a[i]+(b[i]-a[i])*e for i in range(len(a)))
def bord(im,c,a=1,col=(255,200,90),f=1,w=5):return glow(im,c.pts(FRB),col,f,w,a)
FRB=np.array(shared_border('FI','RU'))
if FRB[0][1]>FRB[-1][1]:FRB=FRB[::-1]
FC=(26.2,63.4,6.75)
# ---------------- maps ----------------
def m_hook(t,d):
    # first picture: the missile already inside Finland, jets behind it
    k=40+22*t;p=pk(k+10);c=Cam(*lerp((p[0]+1.2,p[1]-.4,7.2),(p[0]-.1,p[1]+.05,8.35),eo(t/1.6)));im=ground(c);im=country(im,c,'FI',1,.42);im=glow(im,c.pts(seg(-190,k)),Rr,1,8);im,_=missile(im,c,k,215);im=jets(im,c,k,190,250*cl(1.9-.55*t)+170,150,eo((t-3.2)/.5));return fin(im).out()
def m_ahead(t,d):
    c=Cam(*lerp((27.0,62.85,7.9),(25.75,63.52,8.75),eio(t/2.6)));k=150+9*t;im=ground(c);im=glow(im,c.pts(seg(-100,k)),Rr,1,8);im=glow(im,c.pts(seg(k,KD)),YB,eio((t-.7)/1.5),5,.9);im,_=missile(im,c,k,150);im=jets(im,c,k,130,210,105);g=fin(im);x,y=c.pt(*DEP);ring(g,x,y,t-2.1);pillL(g,'AMMUNITION DEPOT',x,y-82,YL,fa(t-2.5));return g.out()
def m_warn0(t,d):
    c=Cam(*lerp((29.5,60.9,7.0),(29.7,60.9,7.35),t/d));im=ground(c);im=country(im,c,'RU',eo(t/.5),.55);im=country(im,c,'FI',eo((t-.2)/.5),.55);P=[SPB,(28.6,61.05),(26.9,61.4)];im=glow(im,c.pts(smooth(P,120,20)),(255,255,255),eio((t-.9)/1.0),7);g=fin(im);pin(g,*c.pt(*SPB),t-.4,RUC);return g.out()
def m_clock(t,d):
    # the flight runs backwards: 11:55 back to 11:18
    e=eio((t-.2)/(d*.72));m=36.6*(1-e);k=max(m*SPD,0);p=pk(k);c=Cam(*lerp((p[0]+.3,p[1]-.15,8.3),(29.7,61.35,7.7),e));im=ground(c);im=country(im,c,'FI',1,.4);im=glow(im,c.pts(seg(-190,k+.5)),Rr,1,8);im,_=missile(im,c,k,170);g=fin(im);x=678+m;bigL(g,f'{int(x)//60}:{int(x)%60:02d}',W*.74,H*.30,t+.3,170);return g.out()
def m_volog(t,d):
    # Russian bombers over the Vologda region let the missiles go
    c=Cam(*lerp((38.0,58.6,5.6),(39.7,59.45,7.4),eo(t/1.7)*.94+.06*t/d));im=ground(c);im=country(im,c,'RU',cl(1.6-t),.5) if t<1.6 else im
    for j in range(2):
        x=.62*W-190*j-52*t;y=.36*H+215*j;im=obj(im,'p4_tu95',x,y,340,-78,eo((t-.5)/.5),(26,40))
        for i in range(3):
            u=t-3.2-.45*i-.2*j
            if u>0:im=obj(im,'p1_kh101',x-40-150*u-8*u*u,y+26*(i-1)+(-46*u if j==0 and i==0 else 62*u+14*u*u),70,(-70 if j==0 and i==0 else -122),cl(u/.25),(9,14))
    g=fin(im);bot(g,'VOLOGDA REGION, NORTH OF MOSCOW',t-2.0);return g.out()
def m_wrong(t,d):
    # planned direction southwest, one missile northwest
    c=Cam(*lerp((36.6,56.3,5.7),(34.6,57.0,5.55),t/d));im=ground(c);im=edges(im,c,['RU','FI','UA','BY','EE','LV','LT','PL'],.3);im=country(im,c,'UA',eo((t-.1)/.5),.7);g=None
    for i,q in enumerate(((36.2,50.3),(32.8,50.6),(30.8,50.2),(34.8,49.2))):
        P=smooth([LAUN,((LAUN[0]+q[0])/2+1.3,(LAUN[1]+q[1])/2+.2),q],120,20);im=glow(im,c.pts(P),(255,255,255),eio((t-.4-.12*i)/1.2),4,.75)
    im=name(im,c,'UKRAINE',32.0,49.0,520,eo((t-.4)/.4));u=eio((t-2.3)/max(d-2.7,1))
    if u>0:im=glow(im,c.pts(IN),Rr,u,8);im=ride(im,c,IN,u,'p1_kh101',150)
    return fin(im).out()
def m_ladoga(t,d):
    c=Cam(*lerp((34.0,60.0,6.4),(30.9,61.0,7.55),eo(t/2.0)*.95+.05*t/d));im=ground(c);im=country(im,c,'FI',eo((t-2.2)/.5),.6);P=c.pts(np.vstack([IN,seg(-kb,-60)]));f=.42+.26*t/d;im=glow(im,P,Rr,f,8);p,r=at(P,f);im=obj(im,'p1_kh101',p[0],p[1],150,r);im=name(im,c,'LAKE LADOGA',31.45,60.92,105,eo((t-.4)/.4));im=bord(im,c,eo((t-2.0)/.3),(255,200,90),eio((t-2.0)/1.0),6);return fin(im).out()
def m_200(t,d):
    # 200 km from the border; the message leaves Saint Petersburg
    c=Cam(*lerp((31.6,60.75,7.2),(30.6,60.65,7.45),eo(t/1.5)*.9+.1*t/d));im=ground(c);im=bord(im,c);k=-198+3.0*t;im=glow(im,c.pts(IN),Rr,1,6);im=glow(im,c.pts(seg(-kb,k)),Rr,1,8);im=glow(im,c.pts(seg(k,0)),(255,255,255),eio((t-.4)/1.0),4,.8);im,_=missile(im,c,k,140)
    g=fin(im);x,y=c.pt(*pk(-95));pillL(g,'~200 KM',x+120,y-34,YL,fa(t-1.2));return g.out()
MSG=smooth([SPB,(28.9,60.95),(27.0,61.25)],120,25)
def m_msg(t,d):
    c=Cam(*lerp((30.6,60.65,7.45),(29.3,60.6,7.55),eo(t/1.2)*.9+.1*t/d));im=ground(c);im=country(im,c,'FI',eo(t/.5),.5);im=bord(im,c);k=-186+3*t;im=glow(im,c.pts(IN),Rr,1,6,.8);im=glow(im,c.pts(seg(-kb,k)),Rr,1,8);im,_=missile(im,c,k,130)
    im=glow(im,c.pts(MSG),(255,255,255),eio((t-.7)/.9),6)
    g=fin(im)
    for j in range(3):
        u=((t-1.4)*.7+j/3)
        if t>1.4:q,_=at(c.pts(MSG),u%1);g.c.new_path();g.c.arc(q[0],q[1],9,0,7);g.c.set_source_rgba(1,.824,.235,1);g.c.fill()
    x,y=c.pt(*SPB);pin(g,x,y,t-.2,RUC);pillL(g,'SAINT PETERSBURG',x,y+66,RUC,fa(t-.3));return g.out()
def m_cross(t,d):
    c=Cam(*lerp((30.6,61.05,7.6),(29.2,61.72,9.05),eo(t/1.8)*.92+.08*t/d));im=ground(c);im=country(im,c,'FI',eo(t/.4),.38);im=bord(im,c,1,(255,200,90),1,7);k=-30+7.0*t;im=glow(im,c.pts(seg(-200,k)),Rr,1,9);im,_=missile(im,c,k,185);g=fin(im);x,y=c.pt(*P0);ring(g,x,y,t-(30/7.),RUC,30);pillL(g,'PARIKKALA',x+190,y+10,YL,fa(t-4.8));clk(g,11*60+18,KD-max(k,0),t-.3);return g.out()
def m_scr(t,d):
    # two Hornets turn in behind it
    k=22+7*t;p=pk(k);c=Cam(p[0],p[1]-.03,8.9);im=ground(c);im=glow(im,c.pts(seg(-120,k)),Rr,1,8);im,_=missile(im,c,k,165);e=eo(t/2.0);q=c.pt(*pk(k));r=hd(c,pk(k-4),pk(k+4))
    for j,s in enumerate((-1,1)):
        tg=None;u=math.radians(r);f=np.array([math.sin(u),-math.cos(u)]);n=np.array([math.cos(u),math.sin(u)]);E_=q-f*(230+46*j)+n*110*s;S_=np.array([-160.,H*.55+190*j]);C_=np.array([W*.28,H*1.02+90*j]);x=(1-e)**2*S_+2*e*(1-e)*C_+e*e*E_;v=2*(1-e)*(C_-S_)+2*e*(E_-C_);rr=math.degrees(math.atan2(v[1],v[0]))+90
        if e>.97:rr=r
        im=obj(im,'p2_hornet',x[0],x[1],150,rr,1,(12,18))
    g=fin(im);clk(g,11*60+18,KD-k);return g.out()
def m_two(t,d):
    # the claim: shot down over Ladoga. The radar track: still flying
    c=Cam(*lerp((30.4,61.05,7.35),(30.0,61.2,7.5),t/d));im=ground(c);im=bord(im,c);x0=pk(-95);im=glow(im,c.pts(seg(-200,-95)),Rr,1,7,.9)
    k=6+4*max(t-5.0,0)
    if t>5.0:im=glow(im,c.pts(seg(0,k)),YB,1,8);im,_=missile(im,c,k,140,cl((t-5.0)/.3))
    g=fin(im);x,y=c.pt(*x0);cross(g,x,y,t-.5,34);pillL(g,"RUSSIAN OFFICIAL: SHOT DOWN HERE",x+20,y+84,RUC,fa(t-.8))
    if t>5.0:x,y=c.pt(*pk(k));pillL(g,'FINNISH RADAR: STILL FLYING',x-60,y-112,YL,fa(t-5.4))
    return g.out()
def _cl(t,d,lab=None,k0=70,h=170,dens_=.93,mn=None,near=0):
    """the chase above the clouds: jets on top, the target inside, only a radar mark shows it"""
    k=k0+5*t;p=pk(k);c=Cam(p[0]+.05,p[1]-.07,9.1);im=ground(c);im,q=missile(im,c,k,h,1);im=cloud(im,120+70*t,-60+62*t,dens_,1.25);im=jets(im,c,k,h*.98,270-near,128);g=fin(im);x,y=q;u=(t%1.5)/1.5
    s=86;c_=g.c;c_.new_path()
    for sx,sy in((1,1),(1,-1),(-1,1),(-1,-1)):c_.move_to(x+sx*s,y+sy*(s-26));c_.line_to(x+sx*s,y+sy*s);c_.line_to(x+sx*(s-26),y+sy*s)
    for w_,al in((14,.55),(6.5,1)):c_.set_line_width(w_);c_.set_source_rgba(*((0,0,0) if w_>7 else YL),al);c_.stroke_preserve()
    c_.new_path();c_.arc(x,y,s+90*u,0,7);c_.set_source_rgba(*YL,.55*(1-u));c_.set_line_width(4);c_.stroke()
    if lab:pillL(g,lab,x,y-s-46,YL,fa(t-.8))
    if mn is not None:clk(g,mn+t*.0,None)
    return g
def i_cloud(t,d):return _cl(t,d,'RADAR ONLY').out()
def i_cloud2(t,d):return _cl(t,d,None,110).out()
def i_cloud3(t,d):return _cl(t,d,None,150,190,.9,None,60).out()
PLT=[('NOWY LIPOWIEC',(23.05,50.35),0),('RUDNIK NAD SANEM',(22.25,50.44),1),('MOLODYCZ',(22.70,50.16),2)]
PLS=[((23.05,50.35),(26.3,51.0),-52,(80,0)),((22.25,50.44),(26.6,50.5),-54,(-150,0)),((22.75,50.13),(26.0,49.75),58,(0,0))]
def m_pol(t,d):
    c=Cam(*lerp((24.6,50.9,6.3),(23.35,50.4,8.0),eo(t/2.0)*.95+.05*t/d));im=ground(c);im=country(im,c,'PL',eo(t/.4),.45);im=edges(im,c,['PL','UA','BY'],.4);H_=[]
    for i,(e,s,dy,_) in enumerate(PLS):
        P=smooth([s,(s[0]*.45+e[0]*.55,s[1]*.4+e[1]*.6),e],160,20);f=eio((t-.5-.25*i)/2.6);im=glow(im,c.pts(P),Rr,f,6)
        if f<1:im=ride(im,c,P,f,'p1_kh101',120,eo((t-.3)/.3))
        H_.append(c.pt(*e))
    g=fin(im)
    for i,(x,y) in enumerate(H_):pin(g,x,y,t-3.1-.25*i,RUC)
    return g.out()
def m_gri(t,d):
    # the pilot over Poland: cloud, no identification, three minutes
    c=Cam(23.9-.10*t,50.55,8.4);im=ground(c);x,y=W*.40,H*.50;im=obj(im,'p1_kh101',x,y,165,-90);im=cloud(im,420+60*t,-40,.95,1.2);im=obj(im,'p5_gripen',x+400-18*t,y+16,215,-90,1,(18,28));g=fin(im)
    s=84;c_=g.c;c_.new_path()
    for sx,sy in((1,1),(1,-1),(-1,1),(-1,-1)):c_.move_to(x+sx*s,y+sy*(s-26));c_.line_to(x+sx*s,y+sy*s);c_.line_to(x+sx*(s-26),y+sy*s)
    c_.set_line_width(14);c_.set_source_rgba(0,0,0,.55);c_.stroke_preserve();c_.set_line_width(6.5);c_.set_source_rgba(*YL,1);c_.stroke();T0(c_,'?',x,y+34,96,'OswaldHL700',YL,fa(t-.8),'c');bot(g,'ABOUT 3 MINUTES TO DECIDE',t-4.0);return g.out()
def ruler(g,c,k0,k1,f,a=1):
    """a ruler lying along the track"""
    if f<=0:return
    A=c.pt(*pk(k0));B=c.pt(*pk(k1));v=B-A;L=np.hypot(*v);v/=L;n=np.array([-v[1],v[0]])*(1 if v[1]<0 else -1);w=58;E_=A+v*L*f;q=g.c
    P=[A+n*12,E_+n*12,E_+n*(12+w),A+n*(12+w)]
    q.new_path();[q.line_to(*(p+np.array([7,11]))) for p in P];q.close_path();q.set_source_rgba(0,0,0,.35*a);q.fill()
    q.new_path();[q.line_to(*p) for p in P];q.close_path();q.set_source_rgba(1,.86,.42,.80*a);q.fill_preserve();q.set_source_rgba(.25,.18,.02,.9*a);q.set_line_width(2);q.stroke()
    m=int((k1-k0)*f/10)
    for i in range(m+1):
        p=A+v*L*(i*10/(k1-k0));l=30 if i%5==0 else 16;q.new_path();q.move_to(*(p+n*12));q.line_to(*(p+n*(12+l)));q.set_line_width(3 if i%5==0 else 2);q.set_source_rgba(.15,.10,.02,a);q.stroke()
def m_ruler(t,d):
    # straight line: Ladoga, the border, on to Haapajarvi
    c=Cam(*lerp(lerp((29.9,61.6,7.5),(27.7,62.35,6.95),eio((t-1.5)/4.5)),(27.2,62.6,7.0),t/d));im=ground(c);im=bord(im,c,.9);f=eio((t-2.9)/4.8);im=glow(im,c.pts(seg(-150,KD)),Rr,.62*eio(t/2.4)+.38*eio((t-3.6)/3.6),7);g=fin(im);ruler(g,c,-150,KD,f);x,y=c.pt(*DEP)
    ring(g,x,y,t-7.2);return g.out()
def m_haap(t,d):
    c=Cam(*lerp((26.4,63.25,7.6),(25.45,63.68,9.55),eo(t/1.7)*.94+.06*t/d));im=ground(c);im=glow(im,c.pts(seg(150,KD)),YB,1,7);g=fin(im);x,y=c.pt(*DEP);ring(g,x,y,t-.6,YL,34);pillL(g,'HAAPAJÄRVI',x+10,y-98,YL,fa(t-.8));return g.out()
def _run(t,d,m0,m1,z=8.35,h=150,jet=1,line=1,lead=.0):
    """the running clock: minutes m0..m1 after 11:18 pass during the shot"""
    m=m0+(m1-m0)*cl(t/d);k=m*SPD;p=pk(min(k+30/2**(z-8.35)+lead,KD));c=Cam(p[0],p[1],z+.12*t/d);im=ground(c);im=glow(im,c.pts(seg(-60,k)),Rr,1,8)
    if line:im=glow(im,c.pts(seg(k,KD)),YB,1,4,.65)
    im,q=missile(im,c,k,h)
    if jet:im=jets(im,c,k,h*.9,h*1.5,h*.72)
    g=fin(im);x,y=c.pt(*DEP);ring(g,x,y,9 if t>.2 else t);clk(g,678+m,KD-k);return g,c,q
def m_1143(t,d):return _run(t,d,25,25.6,8.0,150)[0].out()
def m_wait(t,d):return _run(t,d,26,30.5,8.45,160)[0].out()
def m_wait2(t,d):return _run(t,d,30.5,33.5,8.7,170)[0].out()
def m_run2(t,d):return _run(t,d,14,18.5,8.2,165,1,0)[0].out()
def m_m14(t,d):
    g,c,q=_run(t,d,25.6,26,8.0,150);return g.out()
def i_cloudq(t,d):
    p=pk(130);c=Cam(p[0]+.05,p[1]-.07+.02*t,9.0);im=cloud(ground(c),120+70*t,-60+50*t,.97,1.35);im=obj(im,'p2_hornet',W*.70-26*t,H*.74-20*t,215,-42,1,(24,36));g=fin(im);x,y=W*.46,H*.44;s=95;c_=g.c;c_.new_path()
    for sx,sy in((1,1),(1,-1),(-1,1),(-1,-1)):c_.move_to(x+sx*s,y+sy*(s-26));c_.line_to(x+sx*s,y+sy*s);c_.line_to(x+sx*(s-26),y+sy*s)
    c_.set_line_width(14);c_.set_source_rgba(0,0,0,.55);c_.stroke_preserve();c_.set_line_width(6.5);c_.set_source_rgba(*YL,1);c_.stroke();T0(c_,'?',x,y+46,130,'OswaldHL700',YL,fa(t-.5),'c');return g.out()
KIM=None
def m_kerch(t,d):
    global KIM
    if KIM is None:KIM=cv2.convertScaleAbs(cv2.imread(SRC+'kerch.jpg'),alpha=1.15)
    B=smooth([(1431,987),(1227,1053),(994,1053),(895,1028),(889,962),(854,900),(796,867),(717,797),(615,689),(522,602),(411,581),(295,560)],300,6);e=t/d;z=1.55+.35*e;cx,cy=870-190*e,850-70*e;A=np.float64([[z,0,W/2-cx*z],[0,z,H/2-cy*z]]);im=cv2.warpAffine(KIM,A,(W,H),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REFLECT);im=glow(im,B@A[:,:2].T+A[:,2],YB,eio(t/1.6),7);g=fin(im);bot(g,'CRIMEAN BRIDGE',t-.6,t-4.2 if t>4.2 else None);bot(g,'COMMENT BY ROGER THOMSON',t-4.6);return g.out()
def m_1118(t,d):return _run(t,d,8,14,8.1,150,1,0)[0].out()
def m_fire(t,d):
    # one Hornet fires; the AMRAAM runs into the cloud
    m=35;k=m*SPD+1.2*t;p=pk(k);c=Cam(p[0]+.03,p[1]-.04,9.3);im=ground(c);im,q=missile(im,c,k,185,1 if t<3.35 else 0);im=cloud(im,40+60*t,30+52*t,.9,1.3);im=jets(im,c,k,185,330,150);r=hd(c,pk(k-4),pk(k+4));u=math.radians(r);f=np.array([math.sin(u),-math.cos(u)]);s=np.array([math.cos(u),math.sin(u)]);A=q-f*330-s*105;T_=1.8;e=cl((t-T_)/1.5)
    if t>T_-.15:
        e2=e*e*.75+.25*e;x=A+(q-A)*e2
        for i in range(16):
            v=max(e2-.028*(i+1),0);y=A+(q-A)*v;rr=5+1.5*i;ov=im.copy();cv2.circle(ov,(int(y[0]),int(y[1])),int(rr),(235,235,235),-1,cv2.LINE_AA);im=cv2.addWeighted(ov,.30*(1-i/16)*cl(e*8),im,1-.30*(1-i/16)*cl(e*8),0)
        rt=math.degrees(math.atan2((q-A)[1],(q-A)[0]))+90
        if e<1:im=obj(im,'p3_amraam',x[0],x[1],112,rt,1,(10,15))
    if e>=1:
        v=t-T_-1.5;R=int(40+120*eo(v/.5));gl=np.zeros((H//4,W//4,3),np.uint8);cv2.circle(gl,(int(q[0]/4),int(q[1]/4)),R//4,(120,200,255),-1);gl=cv2.resize(cv2.GaussianBlur(gl,(0,0),R/14+2),(W,H));im=cv2.add(im,cv2.convertScaleAbs(gl,alpha=max(0,1.15-1.0*v)))
    g=fin(im);clk(g,11*60+53,KD-m*SPD);return g.out()
def m_fall(t,d):
    c=Cam(*lerp((26.1,63.4,8.3),(25.83,63.55,9.9),eo(t/1.8)*.94+.06*t/d));im=ground(c);im=glow(im,c.pts(seg(120,KX)),Rr,1,8);g=fin(im);x,y=c.pt(*XD);pin(g,x,y,t-.5,RUC);pillL(g,'HAVUKKAMÄKI',x+20,y-78,RUC,fa(t-.8));clk(g,11*60+55,30);return g.out()
def m_30(t,d):
    c=Cam(*lerp((25.8,63.55,9.7),(25.62,63.63,9.95),eo(t/1.2)));im=ground(c);im=glow(im,c.pts(seg(200,KX)),Rr,1,8);im=glow(im,c.pts(seg(KX,KD)),YB,eio((t-.4)/1.1),7);g=fin(im);x,y=c.pt(*XD);pin(g,x,y,9,RUC);x2,y2=c.pt(*DEP);ring(g,x2,y2,t-1.3,YL,34);pillL(g,'DEPOT',x2,y2-84,YL,fa(t-1.4));bigL(g,'~30 KM',(x+x2)/2+210,(y+y2)/2-20,t-1.0,110);bot(g,'LESS THAN 4 MINUTES',t-4.1);return g.out()
def m_opp(t,d):
    c=Cam(*lerp((34.4,56.9,5.45),(33.4,57.2,5.6),t/d));im=ground(c);im=edges(im,c,['RU','FI','UA','BY','EE','LV','LT','PL'],.3);im=country(im,c,'UA',1,.6);im=country(im,c,'FI',eo((t-1.4)/.5),.6);q=(33.4,50.4);P=smooth([LAUN,(37.9,55.2),q],120,20);im=glow(im,c.pts(P),(255,255,255),eio((t-.2)/1.0),8,.95);T_=np.vstack([IN,seg(-kb,KX,300)]);im=glow(im,c.pts(T_),Rr,eio((t-1.2)/1.6),8);g=fin(im);x,y=c.pt(36.4,53.9);pillL(g,'WHERE IT WAS PROBABLY MEANT TO GO',x+250,y,(1,1,1),fa(t-.8));return g.out()
def m_line2(t,d):
    c=Cam(*lerp((27.4,62.55,6.9),(25.9,63.45,8.1),eio(t/(d*.9))));im=ground(c);im=country(im,c,'FI',1,.35);im=glow(im,c.pts(seg(-150,KX)),Rr,1,7);im=glow(im,c.pts(seg(KX,KD)),YB,eio((t-1.0)/1.0),6);g=fin(im);x,y=c.pt(*DEP);ring(g,x,y,t-2.0,YL,30);pillL(g,'AMMUNITION DEPOT',x,y-86,YL,fa(t-2.2));return g.out()
def m_told(t,d):
    c=Cam(*lerp((29.3,60.6,7.3),(29.0,60.7,7.6),t/d));im=ground(c);im=country(im,c,'RU',1,.42);im=country(im,c,'FI',1,.42);im=glow(im,c.pts(MSG),(255,255,255),eio((t-.4)/.9),7);g=fin(im);x,y=c.pt(*SPB);pin(g,x,y,t,RUC);pillL(g,'WARNING SENT FROM HERE, 23 DEC',x,y+70,RUC,fa(t-.6));return g.out()
def m_porvoo(t,d):
    c=Cam(*lerp((25.6,60.8,6.8),(25.35,60.12,8.9),eo(t/2.0)*.93+.07*t/d));im=ground(c);a=smooth([(26.6,59.85),(26.1,59.93),(25.5,59.96)],100,10);u=.1+.5*t/d;q=c.pts(a);p,r=at(q,u);cv2.circle(im,(int(p[0]),int(p[1])),11,(50,50,255),-1,cv2.LINE_AA)
    H0=smooth([(24.6,60.55),(25.2,60.25),(25.75,60.02)],100,12)
    for j in range(2):pp,rr=at(c.pts(H0),.08+.62*eio(t/d)-.0*j);o_=np.array([math.cos(math.radians(rr)),math.sin(math.radians(rr))])*(70*(2*j-1));im=obj(im,'p2_hornet',pp[0]+o_[0],pp[1]+o_[1],135,rr,eo((t-.8)/.4),(12,18))
    g=fin(im);ring(g,p[0],p[1],t-.4,RUC,40);pillL(g,'SUSPECTED: RUSSIAN AN-124 TRANSPORT',p[0]+60,p[1]+92,RUC,fa(t-1.0));x,y=c.pt(*POR if False else (25.66,60.39));pinL(g,x,y,'PORVOO',t-1.6,YL,-54);x,y=c.pt(*HEL);pinL(g,x,y,'HELSINKI',t-5.2,YL,-54);return g.out()
def m_flank(t,d):
    c=Cam(*lerp((27.0,55.4,4.95),(26.4,55.2,5.1),t/d));im=ground(c)
    for i,k in enumerate(('FI','EE','LV','LT','PL','RO')):im=country(im,c,k,eo((t-.15*i-.1)/.45),.78)
    return fin(im).out()
def m_flank2(t,d):
    # Poland, Estonia, Romania one after the other
    c=Cam(*lerp((25.0,52.4,5.2),(24.8,52.2,5.32),t/d));im=ground(c)
    for i,k in enumerate(('PL','EE','RO')):im=country(im,c,k,eo((t-1.15-.75*i)/.4),.8)
    return fin(im).out()
def m_first(t,d):
    c=Cam(*lerp((25.0,64.2,5.55),(25.2,64.0,5.8),t/d));im=ground(c);im=country(im,c,'FI',eo(t/.5),.72);im=glow(im,c.pts(seg(-100,KX)),Rr,eio((t-.6)/1.2),6);g=fin(im);pin(g,*c.pt(*XD),t-1.8,RUC);return g.out()
def m_sum(t,d):
    # end: the whole flight once more, clock running
    m=36*eio(t/(d*.95));k=m*SPD;c=Cam(*lerp((28.2,62.2,7.15),(27.2,62.7,7.3),t/d));im=ground(c);im=country(im,c,'FI',1,.35);im=glow(im,c.pts(seg(-190,k)),Rr,1,8);im,_=missile(im,c,min(k,KX),130);im=jets(im,c,k,115,190,90,eo((t-.4)/.4));g=fin(im);x,y=c.pt(*DEP);ring(g,x,y,9 if t>1 else t);clk(g,678+min(m,37),max(KD-k,30));return g.out()
if __name__=='__main__':
    import sys
    A=[('hook',.3,8),('hook',4.5,8),('ahead',3.5,5),('warn0',2.5,4),('clock',2,4),('volog',1.5,7),('volog',4.6,7),('wrong',2,8),('wrong',6,8),('ladoga',1.5,6),('ladoga',4.5,6),('200',2.5,6),('msg',3,6),('cross',1,8),('cross',6,8),('scr',.8,4),('scr',3,4),('two',2,8),('two',6,8),('cloud',2,4),('pol',2,8),('pol',6,8),('gri',3.5,7),('ruler',2.5,10),('ruler',8,10),('haap',3,5),('1143',3,6),('wait',3,6),('fire',1.8,5),('fire',2.8,5),('fall',3,5),('30',4,6),('opp',4,6),('line2',4,6),('told',2,4),('porvoo',4,6),('flank',2,4),('flank2',3,4),('first',3,5),('sum',5,8)]
    w=sys.argv[2:];A=[a for a in A if not w or a[0] in w];r=[]
    for n,t,d in A:
        f=globals().get('m_'+n) or globals()['i_'+n];i=cv2.resize(f(t,d),(800,450) if len(A)<7 else (640,360),interpolation=cv2.INTER_AREA);cv2.putText(i,f'{n} {t}',(8,24),0,.7,(0,255,255),2);r.append(i)
    n=2 if len(A)<7 else 4
    while len(r)%n:r.append(r[0]*0)
    cv2.imwrite(sys.argv[1],np.vstack([np.hstack(r[i:i+n]) for i in range(0,len(r),n)]),[1,86]);print('KD',KD,'KX pos',pk(KX),'min',KD/SPD)
