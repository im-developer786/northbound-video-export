import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import cv2,numpy as np,math,json
import tfmap as M
from hlib import *
from tfmap import obj,glow,name,country,edges,ground,push,fly,arc,Cam,over
YL=(1,.824,.235);RUC=(1,.165,.122);BL=(.30,.62,1)
HAS=lambda n:os.path.exists(M.PN+f'c_{n}.png')
SHADE=None
def vig(im):
    global SHADE
    if SHADE is None:
        y,x=np.mgrid[0:480,0:270];r=np.hypot((x-135)/190,(y-240)/320);SHADE=cv2.resize(np.clip(1.06-.30*np.clip(r-.45,0,2)**1.4,0,1)*255,(W,H)).astype(np.uint8);SHADE=cv2.merge([SHADE]*3)
    return cv2.multiply(im,SHADE,scale=1/255)
MAPC='Imagery: Sentinel-2 cloudless 2016 by EOX (CC BY 4.0), contains modified Copernicus data · Natural Earth'
def fin(im,c=True):
    g=G(vig(im))
    if c:T0(g.c,MAPC,W-40,H-18,13,'Inter',(.86,.89,.93),.55,'r',0,False,.4)
    return g
# ---- locked text set (copied from v52/scenes34.py) ----
_TC={}
def T0(c,t,x,y,sz,font='Inter',col=(1,1,1),a=1,al='l',ls=0,bold=False,sh=.85):
    if a<=0:return
    k=(t,sz,font,col,al,ls,bold,sh)
    if k not in _TC:
        sf=C.ImageSurface(C.FORMAT_ARGB32,2000,int(sz*2)+20);cc=C.Context(sf);T1(cc,t,{'l':20,'c':1000,'r':1980}[al],int(sz*1.4)+8,sz,font,col,1,al,ls,bold,sh);_TC[k]=sf
    c.set_source_surface(_TC[k],x-{'l':20,'c':1000,'r':1980}[al],y-int(sz*1.4)-8);c.paint_with_alpha(a)
def T1(c,t,x,y,sz,font,col,a,al,ls,bold,sh):
    c.select_font_face(font,C.FONT_SLANT_NORMAL,C.FONT_WEIGHT_BOLD if bold else C.FONT_WEIGHT_NORMAL);c.set_font_size(sz)
    w=c.text_extents(t)[4]+ls*len(t);x0=x-w/2 if al=='c' else x-w if al=='r' else x
    def go():
        if ls:
            q=x0
            for ch in t:c.move_to(q,y);c.show_text(ch);q+=c.text_extents(ch)[4]+ls
        else:c.move_to(x0,y);c.show_text(t)
    for d,k in((3,.10),(2,.18),(1,.30)):
        c.set_source_rgba(0,0,0,k*sh*a)
        for dx,dy in((d,0),(-d,0),(0,d),(0,-d)):c.save();c.translate(dx,dy);go();c.restore()
    c.set_source_rgba(*col,a);go()
def pillL(g,s,x,y,col=YL,a=1):
    if a<=0:return
    c=g.c;c.select_font_face('OswaldEX700');c.set_font_size(30);e=c.text_extents(s);w=e[4]+30
    def rr(x0,y0,ww,h,r):c.new_path();c.arc(x0+ww-r,y0+r,r,-1.5708,0);c.arc(x0+ww-r,y0+h-r,r,0,1.5708);c.arc(x0+r,y0+h-r,r,1.5708,3.1416);c.arc(x0+r,y0+r,r,3.1416,4.7124);c.close_path()
    for d,k in((8,.08),(5,.12),(2,.16)):rr(x-w/2-d,y-24-d+5,w+2*d,46+2*d,10+d);c.set_source_rgba(0,0,0,k*a);c.fill()
    rr(x-w/2,y-24,w,46,10);c.set_source_rgba(.031,.055,.094,.86*a);c.fill();c.rectangle(x-w/2,y-24,6,46);c.set_source_rgba(*col,a);c.fill()
    c.set_source_rgba(1,1,1,a);c.move_to(x+3-e[4]/2,y+10);c.show_text(s)
fa=lambda t,out=None:cl(t/.3)*(1 if out is None else 1-cl(out/.25))
def bot(g,s,t,out=None,y=H-150):pillL(g,s,W/2,y,YL,fa(t,out))
def bigL(g,s,x,y,t,sz=104,out=None,col=(1,1,1),al='c'):
    a=fa(t,out)
    if a<=0:return
    k=back(t/.5);c=g.c;c.save();c.translate(x,y);c.scale(k,k);c.select_font_face('OswaldEX700' if '₽' in s else 'OswaldHL700');c.set_font_size(sz);e=c.text_extents(s);c.move_to({'c':-e[4]/2,'l':0,'r':-e[4]}[al],sz*.36);c.text_path(s);c.set_line_join(C.LINE_JOIN_ROUND);c.set_line_width(sz*.095);c.set_source_rgba(0,0,0,.65*a);c.stroke_preserve();c.set_source_rgba(*col,a);c.fill();c.restore()
def capP(g,s):T0(g.c,s,60,H-38,17,'Inter SemiBold',(.92,.94,.97),.82,'l',1)
def pin(g,x,y,t,col=RD,dead=0):
    if t<=0:return
    c=g.c;k=back(t/.35);r=(t%1.5)/1.5;col=tuple(v*(1-dead)+.42*dead for v in col)
    if dead<1:c.new_path();c.arc(x,y,16+64*r,0,7);c.set_source_rgba(*col,.7*(1-r)*(1-dead));c.set_line_width(5);c.stroke()
    c.new_path();c.arc(x,y,17*k,0,7);c.set_source_rgb(*col);c.fill_preserve();c.set_source_rgb(1,1,1);c.set_line_width(5);c.stroke()
def dim(im,k):return cv2.convertScaleAbs(im,alpha=1-k)
# ---- photo figures (AI-made cut-outs); without the files the plain icons stay ----
_FG={}
def fig(im,n,x,y,h,mode='c',a=1):
    """stand a cut-out figure with its middle at x,y; mode c colour, g grey and dark, s empty shape"""
    if a<=0:return
    h=int(h);k=(n,h,mode)
    if k not in _FG:
        b=cv2.imread(M.PN+f'c_{n}.png',cv2.IMREAD_UNCHANGED);b=cv2.resize(b,(max(int(b.shape[1]*h/b.shape[0]),1),h),interpolation=cv2.INTER_AREA)
        if mode=='g':q=cv2.cvtColor(b[...,:3],cv2.COLOR_BGR2GRAY);b[...,:3]=cv2.merge([q]*3)//5*2+np.array([22,16,11],np.uint8)
        if mode=='d':q=cv2.convertScaleAbs(cv2.cvtColor(b[...,:3],cv2.COLOR_BGR2GRAY),alpha=1.05,beta=42);b[...,:3]=cv2.merge([cv2.add(q,16),cv2.add(q,8),q])
        if mode=='s':
            e=cv2.dilate(b[...,3],np.ones((5,5),np.uint8));e=cv2.subtract(e,cv2.erode(b[...,3],np.ones((3,3),np.uint8)));b[...,3]=cv2.max(cv2.convertScaleAbs(b[...,3],alpha=.28),e);b[...,:3]=235;b[e<60,:3]=12
        _FG[k]=(b[...,:3].astype(np.uint16),b[...,3:].astype(np.uint16))
    c,al=_FG[k];hh,w=c.shape[:2];x0,y0=int(x-w/2),int(y-hh/2)
    if x0<0 or y0<0 or x0+w>W or y0+hh>H:return
    A=al if a>=1 else (al*a).astype(np.uint16);q=im[y0:y0+hh,x0:x0+w];im[y0:y0+hh,x0:x0+w]=((c*A+q.astype(np.uint16)*(255-A))//255).astype(np.uint8)
def var(p):return [n for n in(p,p+'2',p+'3') if HAS(n)]
_mx=np.random.default_rng(13).integers(0,3,400)
def pick(v,i):return v[int(_mx[i%400])%len(v)]
def crowd(v,lab,yr,n,x0,cols,t,t0,h=118,dx=52,dy=100,base_y=800,im=None,dark=False):
    for i in range(n-1,-1,-1):fig(im,pick(v,i+(7 if dark else 0)),x0+(i%cols)*dx,base_y-(i//cols)*dy,h,'d' if dark else 'c',eo((t-t0-.022*i)/.25))
BGC=None
def base(t=0):
    global BGC
    if BGC is None:
        y,x=np.mgrid[0:H//4,0:W//4].astype(np.float32);r=np.clip(np.hypot((x-W/8)/(W/8),(y-H/8*.9)/(H/8))/1.5,0,1)[...,None];im=np.array([52,36,24],np.float32)*(1-r)+np.array([20,13,8],np.float32)*r
        BGC=cv2.resize(im.astype(np.float32),(W,H));BGC=np.clip(BGC+np.random.default_rng(1).normal(0,1.2,(H,W,1)),0,255).astype(np.uint8)
    return BGC.copy()
