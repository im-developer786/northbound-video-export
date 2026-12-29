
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

# ---------------- NB39 maps ----------------
TIK=(33.53,59.64);CRO=(29.60,61.60);HIT=(25.95,63.40);SPB=(30.32,59.94);P200=(32.10,60.25)
RT=np.array([lerp(TIK,P200,u) for u in np.linspace(0,1,40)]+[lerp(P200,CRO,u) for u in np.linspace(0,1,80)][1:]);RT=smooth(RT,240,14)
RF=np.array([lerp(CRO,HIT,u) for u in np.linspace(0,1,120)]);RALL=smooth(np.vstack([RT,RF]),400,10)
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
    for k in(0,.45,.9):
        u=((t+k)%1.35)/1.35;q=g.c;q.new_path();q.arc(x,y,20+330*u,0,7);q.set_source_rgba(1,.2,.15,.75*(1-u));q.set_line_width(7);q.stroke()
    q=g.c;q.new_path();q.arc(x,y,15,0,7);q.set_source_rgb(1,.2,.15);q.fill_preserve();q.set_source_rgb(1,1,1);q.set_line_width(4);q.stroke();clock(g,W*.22,H*.50,150,650+28*eio((t-.4)/2.2),1);bigL(g,'28 MINUTES',W*.55,H*.86,t-1.9,130);return g.out()
def m_tik(t,d):
    region('f');e=eio((t-4.6)/2.6);c=Cam(*lerp(lerp((32.6,59.8,7.4),(33.0,59.75,8.0),eo(t/2)),(30.9,60.75,7.25),e));im=ground(c);im=country(im,c,'FI',eo((t-6.9)/.4),.5);im=name(im,c,'TIKHVIN',33.53,59.40,72+38*e,eo((t-2.7)/.35));im=name(im,c,'SAINT PETERSBURG',30.3,59.68,150,eo((t-4.4)/.35));im=name(im,c,'FINLAND',27.9,62.0,200,eo((t-7.0)/.35));im=name(im,c,'LADOGA',32.25,61.12,105,eo((t-9.4)/.35));g=fin(im);x,y=c.pt(*TIK);t>1.9 and ring(g,x,y,t-1.9,RUC,24);return g.out()
def m_clock(t,d):
    # 71.9 = 0: 11:00 at .4, 11:10 at 3.4, 11:18 at 5.5, "destroyed" at 9.4, border at 15.2, 28 minutes at 16.4
    region('f');c=Cam(*lerp((32.5,60.2,7.75),(29.9,61.45,7.75),eio((t-1.0)/14.6)));im=ground(c);im=country(im,c,'FI',.45+.55*eo((t-14.9)/.4),.35+.3*eo((t-14.9)/.4));im=name(im,c,'LADOGA',32.25,61.12,105,.9);im=name(im,c,'FINLAND',27.5,61.75,150,eo((t-16.3)/.4))
    mn=float(np.interp(t,[0,.4,2.6,3.5,5.0,5.9],[656,660,664,670,674,678]));u=float(np.interp(t,[0,5.9,9.4,15.3,18.5],[.10,.52,.66,.995,1.06]));R=np.vstack([RT,RF[1:40]]);f=u*len(RT)/len(R);im=glow(im,c.pts(R),(60,140,255),f,6,.9)
    p,_=at(c.pts(R),f)
    im=boom(im,p[0]+70,p[1]+30,t-9.5,1.5);im=ride(im,c,R,f,KH,190,1,(12,18));g=fin(im);clock(g,W*.145,H*.30,140,mn,1-eo((t-16.2)/.3))
    if t<16.2:bigL(g,'11:00' if t<3.4 else '11:10' if t<5.5 else '11:18',W*.145,H*.53,1,86)
    if 14.9<t:x,y=c.pt(*CRO);ring(g,x,y,t-14.9,RUC,26)
    bigL(g,'28 MINUTES',W*.5,H*.86,t-16.4,140);return g.out()
def m_try(t,d):
    region('f');c=Cam(*lerp((31.9,60.6,8.1),(31.2,60.85,8.25),t/d));im=ground(c);im=country(im,c,'FI',1,.4);u=.40+.36*t/d;im=glow(im,c.pts(RT),(60,140,255),u,6,.9);im=ride(im,c,RT,u,KH,230,1,(14,20));im=name(im,c,'LADOGA',32.3,61.2,95,eo((t-4.0)/.35));A=(32.35,59.98);tg=RT[int(len(RT)*.70)];L=smooth([A,(32.1,60.45),(tg[0]+.42,tg[1]-.02),(tg[0]+.50,tg[1]+.42)],160,20);v=eio((t-1.4)/3.6);im=glow(im,c.pts(L),(235,235,235),v,5,.8)
    if 0<v<1:im=ride(im,c,L,v,'p3_amraam',150,1,(9,14))
    x,y=c.pt(*L[-1]);im=boom(im,x,y,t-5.0,1.6);return fin(im).out()
def m_two(t,d):
    region('f');c=Cam(*lerp((31.8,60.7,7.8),(30.7,61.2,7.7),t/d));im=ground(c);im=country(im,c,'FI',1,.45);R=np.vstack([RT,RF[1:50]])
    for k,(o,s) in enumerate((((.0,.0),0),((.75,-.02),1))):
        Q=R+np.array(o);u=.30+.07*t+(0 if k else .02);a=eo((t-(.3 if k==0 else 3.1))/.3)
        if k==1 and t>5.5:
            p,_=at(c.pts(Q),.30+.07*5.5);im=boom(im,p[0],p[1],t-5.5,1.8);continue
        im=glow(im,c.pts(Q),(60,140,255),u if a>0 else 0,5,.8*a);im=ride(im,c,Q,u,KH,185,a,(12,18))
    return fin(im).out()
def m_d200(t,d):
    region('f');c=Cam(*lerp((31.0,60.6,7.45),(30.9,60.85,7.85),eo(t/2)*.8+.2*t/d));im=ground(c);im=country(im,c,'FI',eo((t-3.4)/.4),.5);im=name(im,c,'FINLAND',28.4,62.0,150,eo((t-3.6)/.35));L=np.array([lerp(P200,CRO,u) for u in np.linspace(0,1,50)]);im=glow(im,c.pts(L),YB,eio((t-5.2)/.7),8);im=ride(im,c,RT,.335,KH,200,eo((t-1.0)/.3),(12,18));g=fin(im);x,y=c.pt(*SPB)
    if 1.9<t<6:ring(g,x,y,t-1.9,YL,22);arrow(g,c.pt(30.15,60.15),c.pt(28.9,61.55),eio((t-3.0)/.9),YL,12,.9)
    if t>5.6:ring(g,*c.pt(*CRO),t-5.6,RUC,18)
    bigL(g,'200 KM',W*.70,H*.40,t-5.5,120);return g.out()
def m_sum(t,d):
    # 131.2 = 0 : 630 km/h at .3 ; 200 km at 5.8 ; 19 minutes at 7.5
    region('f');c=Cam(*lerp((31.1,60.9,7.9),(30.7,61.0,8.05),t/d));im=ground(c);im=country(im,c,'FI',1,.45);L=np.array([lerp(P200,CRO,u) for u in np.linspace(0,1,50)]);u=eio((t-5.4)/3.2);im=glow(im,c.pts(L),WB,1,4,.45);im=glow(im,c.pts(L),YB,u,9);im=ride(im,c,L,max(u,.012),KH,200,1,(12,18));g=fin(im);clock(g,W*.20,H*.40,150,19*u+.01,eo((t-4.9)/.35),0);bigL(g,'630 KM/H',W*.80,H*.40,t-.3,120,t-5.0 if t>5.0 else None)
    if t>5.4:n=int(round(19*u));bigL(g,f'{n} MINUTES',W*.80,H*.40,t-5.4,120)
    if t>9.1:bot(g,'OUR OWN CALCULATION',t-9.1)
    return g.out()
def m_f35(t,d):
    region('f');c=Cam(*lerp((28.6,62.0,7.1),(27.2,62.7,7.45),eo(t/2.6)));im=ground(c);im=country(im,c,'FI',1,.5);u=eio((t+.4)/2.9);im=glow(im,c.pts(RF),(60,140,255),u,6,.9);h=c.pt(*HIT)
    if t<2.75:im=ride(im,c,RF,min(u,.99),KH,185,1,(12,18))
    F=np.array([lerp((24.2,62.4),(25.6,63.2),v) for v in np.linspace(0,1,40)]);im=ride(im,c,F,eio((t-.6)/2.4),'p2_hornet',170,eo((t-.6)/.3),(14,22));im=boom(im,h[0],h[1],t-2.75,1.9);g=fin(im);bigL(g,'35 MINUTES',W*.68,H*.80,t-1.0,120);return g.out()
def i_four(t,d):
    LN=((.3,'Unidentified'),(1.15,'Ukrainian'),(2.15,'From anywhere'),(4.3,'Ours'))
    def dr(c):
        for i,(s,q) in enumerate(LN):
            y=215+i*225;col=INK if i<3 else (.75,.12,.10);w=wr(c,q,150,y,190,(t-s)/.6,col)
            if i<3 and t>5.6+.25*i and w:c.move_to(130,y-52);c.line_to(130+(w+50)*eo((t-5.6-.25*i)/.3),y-60);c.set_line_width(13);c.set_source_rgba(.75,.12,.10,.9);c.stroke()
        if t>6.6:c.save();c.translate(345,832);c.scale(1,.36);c.new_path();c.arc(0,0,300,-2.4,-2.4+6.5*eo((t-6.6)/.5));c.restore();c.set_line_width(12);c.set_source_rgba(.75,.12,.10,1);c.stroke()
    return bill(1.16+.10*eo(t/1.2)+.05*t/d,770,1200,dr)
def page(g,x,y,s,yr,day,a,hot=0):
    """calendar page"""
    if a<=0:return
    q=g.c;k=back(a);w,h=430*s*k,500*s*k;x0,y0=x-w/2,y-h/2
    def rr(x0,y0,w,h,r):q.new_path();q.arc(x0+w-r,y0+r,r,-1.5708,0);q.arc(x0+w-r,y0+h-r,r,0,1.5708);q.arc(x0+r,y0+h-r,r,1.5708,3.1416);q.arc(x0+r,y0+r,r,3.1416,4.7124);q.close_path()
    for d_,o in((22,.10),(12,.16)):rr(x0-d_/2+4,y0+12-d_/2,w+d_,h+d_,26);q.set_source_rgba(0,0,0,o);q.fill()
    rr(x0,y0,w,h,20);q.set_source_rgb(.96,.96,.95);q.fill();q.save();rr(x0,y0,w,h,20);q.clip();q.rectangle(x0,y0,w,h*.25);q.set_source_rgb(.80,.13,.12);q.fill();q.restore()
    for t_,sz,yy,cc in(('DECEMBER' if not yr else f'DEC {yr}',74,.185,(1,1,1)),(day,300,.80,(.10,.12,.16))):
        q.select_font_face('OswaldHL700');q.set_font_size(sz*s*k);e=q.text_extents(t_);q.move_to(x-e[2]/2-e[0],y0+h*yy);q.set_source_rgb(*cc);q.show_text(t_)
    if hot>0:q.save();q.translate(x,y0+h*.60);q.scale(1,.86);q.new_path();q.arc(0,0,175*s,-2.2,-2.2+6.5*eo(hot/.5));q.restore();q.set_line_width(13*s);q.set_source_rgb(.80,.13,.12);q.stroke()
def i_dates(t,d):
    g=G(dark());e=eio((t-1.9)/.7);page(g,W/2+430*e,H*.47,1.25,'2026',"28",cl((t-.1)/.4));page(g,W/2-430*e,H*.47,1.25,'2024',"28",cl((t-2.3)/.4),max(0,t-5.0));q=g.c
    if t>2.6:
        a=eo((t-2.6)/.5);q.move_to(W/2-120,H*.47);q.line_to(W/2-120+240*a,H*.47);q.set_line_width(8);q.set_source_rgba(1,.82,.24,1);q.stroke();bigL(g,'2 YEARS',W/2,H*.40,t-2.8,74)
    if t>5.0:page(g,W/2+430,H*.47,1.25,'2026',"28",1,t-5.0)
    return g.out()
BAK=(49.95,40.45);GRZ=(45.75,43.35);AKT=(51.05,43.86)
def m_azer(t,d):
    region('c');c=Cam(*lerp((48.6,41.8,6.6),(48.4,42.7,6.75),eo(t/3)*.7+.3*t/d));im=cv2.convertScaleAbs(ground(c),alpha=.74);im=tint(im,c,['AZ'],(200,150,40),1-.5*eo((t-3)/1),.45);im=tint(im,c,['KZ'],(60,190,235),eo((t-8.9)/.4),.35)
    P=smooth([BAK,(48.4,41.9),(46.6,42.9),GRZ,(45.45,43.75),(46.1,43.95),(47.8,43.55),(49.6,43.7),AKT],300,8);u=float(np.interp(t,[0,5.4,6.6,9.6],[.02,.50,.62,.995]));im=glow(im,c.pts(P),(230,230,230),u,5,.7)
    if t<9.6:im=ride(im,c,P,u,'p2_plane',140,1,(16,26))
    x,y=c.pt(*GRZ);im=boom(im,x+30,y-24,t-6.0,.9);im=name(im,c,'GROZNY',45.55,42.98,120,eo((t-5.8)/.35));im=name(im,c,'KAZAKHSTAN',52.3,44.9,330,eo((t-9.3)/.35));x,y=c.pt(*AKT);im=boom(im,x,y,t-9.6,1.5);g=fin(im);t>9.6 and ring(g,x,y,t-9.6,RUC,24);return g.out()
def i_time(t,d):
    g=G(dark());q=g.c;x0,L=W*.20,W*.66
    for nm,y,s,(d1,s1,t1),(d2,s2,t2) in(('AZERBAIJAN',H*.33,.7,(3,2.7,'SORRY · 3 DAYS'),(285,5.0,'TRUTH · 9 MONTHS')),('FINLAND',H*.66,6.5,(5,8.6,'BOTH · 5 DAYS'),(0,99,''))):
        a=eo((t-s)/.35);T0(q,nm,x0-40,y+20,52,'OswaldHL700',(1,1,1),a,'r');q.rectangle(x0,y-6,L,12);q.set_source_rgba(1,1,1,.10*a);q.fill()
        for D_,s_,tx,cc,dy in((d1,s1,t1,YL,-52),(d2,s2,t2,RUC,-52)):
            if t<=s_ or not tx:continue
            u=eio((t-s_)/(1.3 if D_>50 else .3));xx=x0+L*D_/285*u;q.rectangle(x0,y-10,xx-x0,20);q.set_source_rgba(*cc,.9);q.fill();q.new_path();q.arc(xx,y,17,0,7);q.set_source_rgb(*cc);q.fill_preserve();q.set_source_rgb(1,1,1);q.set_line_width(4);q.stroke();T0(q,tx,xx+(0 if D_<50 else 20),y+dy,46,'OswaldHL700',(1,1,1),eo((t-s_-.15)/.3),'l' if D_<50 else 'r')
    return g.out()
def khbig(t,d,f=None,z=1.):
    im=dark();s=1500*z*(1+.05*t/d);return obj(im,KH,W/2,H*.50,s,90,1,(26,40),1.),s
def i_kh(t,d):
    im,s=khbig(t,d,z=.98);g=G(im);bigL(g,'KH-101',W*.24,H*.80,t-1.6,110);return g.out()
def i_parts(t,d):
    im,s=khbig(t,d);g=G(im);q=g.c;X=lambda u:W/2+s*(.5-u);w=s*746/914
    # nose = right end. fractions measured on the cut-out: nose 0-.13, body .13-.80, wings around .52
    def box(a,x0,x1,y0,y1,nm,tx,ty):
        if a<=0:return
        a=eo(a/.35);q.rectangle(x0,y0,(x1-x0)*a,y1-y0);q.set_source_rgba(1,.82,.24,.20);q.fill_preserve();q.set_source_rgba(1,.82,.24,1);q.set_line_width(5);q.stroke();T0(q,nm,tx,ty,50,'OswaldHL700',(1,1,1),a,'c',1)
    y=H*.50;box(t-.25,X(.86),X(.17),y-s*.050,y+s*.050,'BODY',X(.72),y-s*.050-26);box(t-1.3,X(.16),X(-.01),y-s*.050,y+s*.050,'NOSE CONE',X(.08),y-s*.050-26)
    box(t-2.35,X(.585),X(.465),y-w*.51,y-s*.056,'WINGS',X(.40),y-w*.36);box(t-2.35,X(.585),X(.465),y+s*.056,y+w*.51,'',0,0)
    return g.out()
SMO=(32.04,54.78);KRC=(34.98,53.12)
def m_smol(t,d):
    t=t-1.05
    region('b');c=Cam(*lerp((33.6,54.9,6.5),(32.2,54.75,8.0),eo(t/2.4)*.85+.15*t/d));im=ground(c);im=country(im,c,'BY',1,.35);x,y=c.pt(*SMO)
    for j,(dx,dy) in enumerate(((0,0),(26,-14),(-22,10),(12,22))):im=boom(im,x+dx,y+dy,t-2.3-.35*j,1.3)
    im=name(im,c,'SMOLENSK',32.04,54.50,72,eo((t-4.7)/.35));g=fin(im);t>2.3 and ring(g,x,y,t-2.3,RUC,24);return g.out()
def m_kar(t,d):
    region('b');c=Cam(*lerp((33.3,54.0,6.9),(34.0,53.7,7.35),eo(t/2)*.8+.2*t/d));im=ground(c);im=country(im,c,'UA',1,.4);im=country(im,c,'BY',1,.3);im=name(im,c,'SMOLENSK',32.04,54.52,105,1);im=name(im,c,'KARACHEV',35.0,52.86,110,eo((t-2.3)/.35));x,y=c.pt(*KRC);im=boom(im,x,y,t-1.0,1.6);g=fin(im);ring(g,*c.pt(*SMO),9,RUC,16);t>1.0 and ring(g,x,y,t-1.0,RUC,22);return g.out()
CRH=(23.90,50.69);RIV=(25.82,50.72)
DP=np.array([lerp((24.35,50.73),CRH,u) for u in np.linspace(0,1,40)])
def comet(im,g,p,r,col):pass
def m_pol(t,d):
    region('b');c=Cam(*lerp((21.5,51.6,6.3),(23.85,50.75,8.6),eio((t-1.6)/3.0)*.94+.06*t/d));im=ground(c);im=country(im,c,'PL',1,.5);im=country(im,c,'UA',1,.35);im=name(im,c,'POLAND',20.3,51.9,330,eo((t-5.2)/.35)) if t<3 else im;im=name(im,c,'POLAND',22.75,51.05,62,eo((t-5.2)/.35));u=eio((t-3.0)/2.0);im=glow(im,c.pts(DP),(60,90,255),u,7,.95);x,y=c.pt(*CRH);im=boom(im,x,y,t-5.0,1.3);im=name(im,c,'HRUBIESZOW',23.89,50.835,42,eo((t-6.8)/.35));g=fin(im)
    if 0<u<1:p,_=at(c.pts(DP),u);q=g.c;q.new_path();q.arc(p[0],p[1],10,0,7);q.set_source_rgb(1,1,1);q.fill()
    t>5.0 and ring(g,x,y,t-5.0,RUC,22);return g.out()
def m_d135(t,d):
    region('b');c=Cam(*lerp((24.6,50.8,7.5),(24.85,50.75,7.95),eo(t/2.5)*.8+.2*t/d));im=ground(c);im=country(im,c,'PL',1,.45);im=country(im,c,'UA',1,.4);im=name(im,c,'POLAND',23.05,51.2,75,eo((t-1.2)/.35));im=name(im,c,'UKRAINE',25.9,51.15,95,eo((t-4.8)/.35));L=np.array([lerp(CRH,RIV,u) for u in np.linspace(0,1,40)]);im=glow(im,c.pts(L),YB,eio((t-5.6)/.9),8);x,y=c.pt(*RIV);im=boom(im,x,y,t-3.2,1.5);g=fin(im);ring(g,*c.pt(*CRH),t-.3,RUC,20);t>3.2 and ring(g,x,y,t-3.2,YL,20);m=c.pt(*lerp(CRH,RIV,.5));bigL(g,'135 KM',m[0],m[1]+110,t-6.0,120);return g.out()
def tick(g,x,y,t,s=40):
    if t<=0:return
    k=eo(t/.35);q=g.c;P=np.array([[x-s,y],[x-s*.25,y+s*.7],[x+s*1.1,y-s*.8]]);p=partial(P,1) if 0 else P;n=2 if k<.4 else 3;Z=[P[0],P[0]+(P[1]-P[0])*min(1,k/.4)]+([P[1]+(P[2]-P[1])*(k-.4)/.6] if k>.4 else [])
    for w,cc,al in((s*.5,(0,0,0),.45),(s*.3,(.25,.85,.40),1)):
        q.new_path();q.move_to(*Z[0]);[q.line_to(*z) for z in Z[1:]];q.set_line_width(w);q.set_source_rgba(*cc,al);q.stroke()
def m_both(t,d):
    region('b');c=Cam(*lerp((24.5,57.9,5.0),(24.0,58.0,5.12),t/d));im=ground(c);im=country(im,c,'MRU',1,.35);im=country(im,c,'KAL',1,.35);im=country(im,c,'FI',eo((t-2.6)/.35),.9);im=country(im,c,'PL',eo((t-2.9)/.35),.9);im=name(im,c,'FINLAND',26.4,62.3,480,eo((t-4.4)/.35));im=name(im,c,'POLAND',19.4,51.9,460,eo((t-6.5)/.35));g=fin(im);tick(g,*c.pt(26.3,64.6),t-4.9,52);x,y=c.pt(19.5,53.5);cross(g,x,y,t-7.0,40);return g.out()
AN=smooth([(31.5,59.9),(29.0,59.95),(27.2,60.02),(26.0,60.14),(25.2,60.02),(24.3,59.62),(22.2,59.25),(20.3,58.3),(19.6,56.9),(19.75,55.6),(20.55,54.92)],420,16)
def _dot(g,p,r=13):
    q=g.c
    for k,o in((3.2,.14),(2.1,.25),(1,1)):q.new_path();q.arc(p[0],p[1],r*k,0,7);q.set_source_rgba(1,1,1,o);q.fill()
def m_an(t,d):
    region('f');c=Cam(*lerp((26.6,60.1,7.7),(26.0,60.1,8.1),t/d));im=ground(c);im=country(im,c,'FI',1,.5);im=country(im,c,'EE',1,.35);im=name(im,c,'FINLAND',26.0,60.72,120,eo((t-1.3)/.35));u=.155+.165*eio(t/5.4);im=glow(im,c.pts(AN),(235,235,235),u,6,.8);g=fin(im);p,_=at(c.pts(AN),u);_dot(g,p);bigL(g,'3 MINUTES',W*.5,H*.84,t-3.6,120);return g.out()
def m_an2(t,d):
    region('b');c=Cam(*lerp((23.6,57.9,6.0),(22.2,57.1,6.25),eo(t/2)));im=ground(c);im=country(im,c,'FI',1,.35);im=country(im,c,'KAL',1,.8);im=name(im,c,'KALININGRAD',21.3,54.08,230,eo((t-3.2)/.35));u=.32+.68*eio((t-.4)/3.2);im=glow(im,c.pts(AN),(235,235,235),u,6,.85);g=fin(im);p,_=at(c.pts(AN),min(u,.995));_dot(g,p);return g.out()
def i_tgt(t,d):
    if t<2.15:
        im,s=khbig(t,3,z=1.05);im=boom(im,W/2-120,H*.49,max(t-.35,-1)%1.1 if t>.35 else -1,1.2);return G(im).out()
    v=t-2.15;region('b');c=Cam(*lerp((31.5,57.0,5.35),(31.0,57.2,5.5),v/(d-2.15)));im=ground(c);im=country(im,c,'UA',1,.5);im=country(im,c,'FI',1,.5);S=(37.5,60.6);A=smooth([S,(34.5,57.0),(31.5,51.2)],120,20);B=smooth([S,(33.2,60.0),(29.6,61.6),HIT],120,14);im=glow(im,c.pts(A),WB,1,5,.5);u=eio((v-.3)/3.4);im=glow(im,c.pts(B),(60,140,255),u,7);im=ride(im,c,B,max(u,.01),KH,170,1,(10,15));g=fin(im);x,y=c.pt(31.5,51.2);ring(g,x,y,3,YL,26);x,y=c.pt(*HIT);cross(g,x,y,v-3.7,36);return g.out()
def m_iamd(t,d):
    region('w');c=Cam(*lerp((14,55,3.75),(18,57,3.95),t/d));im=ground(c);K_=['n_'+n for n in M.NATO if 'n_'+n in M.CT];im=tint(im,c,[k for k in K_ if k!='n_Finland'],(200,110,30),1,.45);im=tint(im,c,['n_Finland'],(200,110,30),eo((t-1.5)/.4),.45);u=t-1.5
    if u>0:im=tint(im,c,['n_Finland'],(60,190,255),max(0,1-u/1.4),.8);im=name(im,c,'FINLAND',26,62.3,900,eo(u/.35))
    return fin(im).out()
def i_cal(t,d):
    g=G(dark());page(g,W/2-300,H*.48,1.3,'',"22",cl((t-1.5)/.4),max(0,t-2.3));page(g,W/2+300,H*.48,1.3,'',"23",cl((t-3.7)/.4));im=g.out()
    if t>4.6:u=eo((t-4.6)/.5);im=obj(im,KH,W/2+300+500*(1-u),H*.48-300*(1-u),360,-122,cl(u*3),(14,22),1.)
    return im
def m_first(t,d):
    region('w');c=Cam(*lerp((14,54,3.7),(22,59,4.35),eo((t-2.4)/2.6)*.9+.1*t/d));im=ground(c);K_=['n_'+n for n in M.NATO if 'n_'+n in M.CT];im=tint(im,c,K_,(200,110,30),eo(t/.5),.42);im=tint(im,c,['n_Finland'],(60,190,255),eo((t-3.2)/.4),.55);x,y=c.pt(*HIT);im=boom(im,x,y,t-3.6,1.6);g=fin(im);t>3.6 and ring(g,x,y,t-3.6,RUC,26);return g.out()
def m_70(t,d):
    # 589.6 = 0 : 70 at 3.3 ; "it only took one" at 12.4
    region('b');c=Cam(*lerp((32.5,50.3,5.75),(32.0,50.0,5.95),t/d));im=ground(c);im=country(im,c,'UA',eo((t-4.9)/.4)*(1-.6*eo((t-11.2)/.5)),.7);im=name(im,c,'UKRAINE',31.2,49.0,430,eo((t-5.0)/.35)*(1-eo((t-10.8)/.4)));one=eo((t-11.2)/.6)
    for i in range(70):
        r,k=divmod(i,14);x=130+k*128+(64 if r%2 else 0);y=120+r*118;a=eo((t-1.0-.032*i)/.25)
        if i==35:im=obj(im,KH,x+(W/2-x)*one,y+(H*.44-y)*one,104+330*one,200,a,(8,12));continue
        im=obj(im,KH,x,y,104,200,a*(1-one),(8,12)) if a*(1-one)>0 else im
    g=fin(im);bigL(g,'~70 MISSILES',W*.5,H*.78,t-3.3,130,t-10.9 if t>10.9 else None);bigL(g,'1',W*.5,H*.80,t-12.3,170)
    if t<10:bot(g,'KYIV’S INTELLIGENCE WARNING',t-1.4,None,H-110)
    return g.out()
def m_end28(t,d):
    region('f');c=Cam(*lerp((31.6,60.7,7.4),(30.9,60.9,7.6),t/d));im=ground(c);im=country(im,c,'FI',1,.5);u=eio((t+.2)/2.4);im=glow(im,c.pts(RT),(60,140,255),u,6,.9);im=ride(im,c,RT,min(u,.99),KH,190,1,(12,18));g=fin(im);clock(g,W*.20,H*.36,150,650+28*u,1);bigL(g,'28 MINUTES',W*.55,H*.86,t-1.3,130);return g.out()
def _com(f,t,d):
    im=dark();a=cv2.imread(os.path.dirname(os.path.abspath(__file__))+'/../nb39/'+f);h,w=a.shape[:2];s=1.72+.06*t/d;p=eo(t/.4);W2,H2=w*s+90,h*s+70;x,y=W/2,H*.47+(1-p)*60
    g=G(im);q=g.c;x0,y0,r=x-W2/2,y-H2/2,26;q.new_path();q.arc(x0+W2-r,y0+r,r,-1.5708,0);q.arc(x0+W2-r,y0+H2-r,r,0,1.5708);q.arc(x0+r,y0+H2-r,r,1.5708,3.1416);q.arc(x0+r,y0+r,r,3.1416,4.7124);q.close_path();q.set_source_rgba(1,1,1,p);q.fill();im=g.out()
    m=np.float32([[s,0,x-w*s/2],[0,s,y-h*s/2]]);f=cv2.warpAffine(a,m,(W,H),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_CONSTANT,borderValue=(255,255,255));k=np.zeros((H,W),np.uint8);cv2.rectangle(k,(int(x-w*s/2)+2,int(y-h*s/2)+2),(int(x+w*s/2)-2,int(y+h*s/2)-2),255,-1);k3=cv2.merge([cv2.convertScaleAbs(k,alpha=p)]*3)
    im=cv2.add(cv2.multiply(f,k3,scale=1/255),cv2.multiply(im,255-k3,scale=1/255));g=G(im);T0(g.c,'Comment on our last video',60,H-38,17,'Inter SemiBold',(.92,.94,.97),.82,'l',1);return g.out()
def i_com1(t,d):return _com('comment_pisani.png',t,d)
def i_com2(t,d):return _com('comment_mcfadden.png',t,d)
MEMO=None
def i_memo(t,d):
    global MEMO
    if MEMO is None:MEMO=cv2.imread('/dev/shm/n/raw/r1_03.jpg')
    h,w=MEMO.shape[:2];bg=cv2.GaussianBlur(cv2.resize(MEMO[int(h*.2):int(h*.2)+int(w*9/16)],(W,H)),(0,0),30);bg=cv2.convertScaleAbs(bg,alpha=.35);z=2.25+.25*eo(t/2.5);cy=h*.24;A=np.float32([[z,0,W/2-w/2*z],[0,z,H/2-cy*z-60]]);f=cv2.warpAffine(MEMO,A,(W,H),flags=cv2.INTER_CUBIC);k=cv2.warpAffine(np.full((h,w),255,np.uint8),A,(W,H));k3=cv2.merge([k]*3);im=cv2.add(cv2.multiply(f,k3,scale=1/255),cv2.multiply(bg,255-k3,scale=1/255));g=G(vig(im));T0(g.c,'Official safety notice, Leningrad region, 23 Dec 2026 · Governor Drozdenko, Telegram',60,H-38,17,'Inter SemiBold',(.92,.94,.97),.82,'l',1);return g.out()
def scene(n):return globals()['m_'+n] if 'm_'+n in globals() else globals()['i_'+n]
