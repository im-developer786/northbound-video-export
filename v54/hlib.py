import cv2,numpy as np,cairocffi as C,json,math,sys,subprocess
W,H,F=1920,1080,30
S='/tmp/s/'
AM=(1,.706,.122);RD=(1,.23,.19);WH=(1,1,1);TL=(.22,.80,.78)
cl=lambda x:0. if x<0 else 1. if x>1 else x
def eo(x):x=cl(x);return 1-(1-x)**3
def eio(x):x=cl(x);return x*x*(3-2*x)
def back(x):
    x=cl(x);c=1.5;return 1+(c+1)*(x-1)**3+c*(x-1)**2
class G:
    def __init__(s,im):
        s.b=cv2.cvtColor(np.ascontiguousarray(im),cv2.COLOR_BGR2BGRA)
        s.sf=C.ImageSurface.create_for_data(memoryview(s.b).cast('B') if False else s.b,C.FORMAT_RGB24,W,H);s.c=C.Context(s.sf)
        s.c.set_line_join(C.LINE_JOIN_ROUND);s.c.set_line_cap(C.LINE_CAP_ROUND)
    def out(s):s.sf.flush();return cv2.cvtColor(s.b,cv2.COLOR_BGRA2BGR)
def path(c,pts,close=False):
    c.new_path();c.move_to(*pts[0])
    for p in pts[1:]:c.line_to(*p)
    if close:c.close_path()
def partial(pts,f):
    p=np.vstack([pts,pts[:1]]).astype(float);d=np.hypot(*np.diff(p,axis=0).T);L=np.r_[0,np.cumsum(d)];t=L[-1]*f
    i=min(np.searchsorted(L,t),len(p)-1)
    if i==0:return p[:1]
    q=p[i-1]+(p[i]-p[i-1])*((t-L[i-1])/max(d[i-1],1e-6));return np.vstack([p[:i],q])
def border(g,pts,f,col,w=6,a=1):
    if f<=0 or a<=0:return
    c=g.c;q=partial(np.asarray(pts),f)
    if len(q)<2:return
    for ww,aa in((w*5,.07),(w*3.2,.12),(w*1.9,.22)):
        path(c,q,f>=1);c.set_line_width(ww);c.set_source_rgba(*col,aa*a);c.stroke()
    path(c,q,f>=1);c.set_line_width(w);c.set_source_rgba(*col,a);c.stroke()
    path(c,q,f>=1);c.set_line_width(w*.35);c.set_source_rgba(1,1,1,.85*a);c.stroke()
    if f<1:
        x,y=q[-1]
        for r,aa in((22,.18),(12,.4),(6,1)):c.arc(x,y,r,0,7);c.set_source_rgba(1,1,1,aa*a);c.fill()
def fill(g,pts,col,a):
    path(g.c,pts,True);g.c.set_source_rgba(*col,a);g.c.fill()
def tw(c,t,sz,f):c.select_font_face(f);c.set_font_size(sz);return c.text_extents(t)[4]
def tag(g,x,y,t1,t2,t,col=AM,to=None,s1=54,s2=30,al='l',out=None):
    """box opens from the bar; line runs to the object first. t = seconds since start, out = seconds since closing"""
    k=1 if out is None else 1-eo(out/.25)
    if t<=0 or k<=0:return
    c=g.c;w=max(tw(c,t1,s1,'OswaldHL700'),tw(c,t2,s2,'OswaldHL500') if t2 else 0)+58;h=s1*1.32+(s2*1.5 if t2 else 0)+16
    if al=='r':x=x-w
    if to is not None:
        f=eo(t/.3)*k;ax,ay=to;bx=x if ax<x else x+w;by=y+h/2;mx=bx+(-46 if ax<x else 46)
        P=np.array([[ax,ay],[mx,by],[bx,by]],float);d=np.hypot(*np.diff(P,axis=0).T);L=d.sum()*f
        q=[P[0]]
        for i in(0,1):
            if L>=d[i]:q.append(P[i+1]);L-=d[i]
            else:q.append(P[i]+(P[i+1]-P[i])*L/d[i]);break
        for ww,cc,aa in((7,(0,0,0),.45),(3.2,WH,1)):path(c,q);c.set_line_width(ww);c.set_source_rgba(*cc,aa*k);c.stroke()
        c.arc(ax,ay,9*back(t/.25)*k,0,7);c.set_source_rgb(*col);c.fill_preserve();c.set_line_width(3);c.set_source_rgb(1,1,1);c.stroke()
    o=eo((t-.22)/.35)*k
    if o<=0:return
    c.save();ox=x if (to is None or to[0]<x or al!='r') else x+w-w*o
    if al=='r' and to is not None and to[0]>x:c.rectangle(x+w-w*o,y-4,w*o,h+8)
    else:c.rectangle(x,y-4,w*o,h+8)
    c.clip()
    c.rectangle(x,y,w,h);c.set_source_rgba(.024,.045,.09,.90);c.fill()
    bx=x+w-10 if (al=='r' and to is not None and to[0]>x) else x
    c.rectangle(bx,y,10,h);c.set_source_rgb(*col);c.fill()
    tx=x+30 if bx==x else x+24
    c.select_font_face('OswaldHL700');c.set_font_size(s1);c.set_source_rgb(1,1,1);c.move_to(tx,y+s1*1.12+3);c.show_text(t1)
    if t2:c.select_font_face('OswaldHL500');c.set_font_size(s2);c.set_source_rgb(*[.35+.65*v for v in col]);c.move_to(tx,y+s1*1.32+s2*1.12);c.show_text(t2)
    c.restore()
def cap(g,txt,a=1):
    c=g.c;w=tw(c,txt,24,'OswaldHL500');c.rectangle(W-w-60,H-62,w+36,40);c.set_source_rgba(0,0,0,.55*a);c.fill()
    c.move_to(W-w-42,H-33);c.set_source_rgba(1,1,1,.92*a);c.show_text(txt)
def contour(m,step=3):
    c,_=cv2.findContours(m,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE);c=max(c,key=cv2.contourArea)[:,0].astype(float)
    k=9;p=np.vstack([c[-k:],c,c[:k]]);ker=np.ones(2*k+1)/(2*k+1)
    q=np.stack([np.convolve(p[:,i],ker,'valid') for i in(0,1)],1);return q[::step]
def roll(p,i):return np.roll(p,-i,axis=0)
class Freeze:
    def __init__(s,frame,mask,cx,cy,z=.055):
        s.z=z;s.d=0
        s.f=frame;s.m=mask;s.c=(cx,cy)
        sm=cv2.resize(frame,(W//4,H//4),interpolation=cv2.INTER_AREA);sm=cv2.GaussianBlur(sm,(0,0),3.2)
        gr=cv2.cvtColor(cv2.cvtColor(sm,cv2.COLOR_BGR2GRAY),cv2.COLOR_GRAY2BGR);sm=cv2.addWeighted(sm,.35,gr,.65,0)
        sm=cv2.LUT(sm,(np.arange(256)*.40).astype(np.uint8).reshape(1,-1));tint=np.full_like(sm,(34,18,8));sm=cv2.add(sm,tint)
        s.bg=cv2.resize(sm,(W,H),interpolation=cv2.INTER_CUBIC)
        a=cv2.GaussianBlur(mask,(0,0),1.0);s.a=a
        sh=cv2.GaussianBlur(cv2.resize(mask,(W//4,H//4)),(0,0),7);s.sh=cv2.resize(sh,(W,H))
        s.pts=contour(mask)
    def M(s,k):z=1+(s.z+s.d)*k;return np.float64([[z,0,s.c[0]*(1-z)],[0,z,s.c[1]*(1-z)]])
    def tr(s,p,k):M=s.M(k);return np.asarray(p,float)@M[:,:2].T+M[:,2]
    def draw(s,k,dim=0):
        """k 0..1 how far the object has popped out; dim darkens the object while a part is explained"""
        if k<=0:return s.f.copy()
        M=s.M(k);b=cv2.addWeighted(s.f,1-k,s.bg,k,0)
        sh=cv2.warpAffine(s.sh,M+np.float64([[0,0,10],[0,0,22]]),(W,H));b=cv2.multiply(b,cv2.merge([255-cv2.convertScaleAbs(sh,alpha=.6*k)]*3),scale=1/255)
        f=cv2.warpAffine(s.f,M,(W,H),flags=cv2.INTER_CUBIC);a=cv2.warpAffine(s.a,M,(W,H))
        if dim>0:f=cv2.convertScaleAbs(f,alpha=1-.34*dim)
        a3=cv2.merge([a]*3);return cv2.add(cv2.multiply(f,a3,scale=1/255),cv2.multiply(b,255-a3,scale=1/255))
def flash(im,a):return cv2.addWeighted(im,1-a,np.full_like(im,255),a,0) if a>0 else im

