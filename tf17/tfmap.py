import cv2,numpy as np,json,math,os,sys,re
import cairocffi as C
W,H=1920,1080
T='/dev/shm/tl17/';PN=os.environ.get('TF_PNG','/home/claude/northbound-video-export/tf17/png/');AS='/home/claude/northbound-video-export/v51/assets/'
def mx(lo):return (lo+180)/360
def my(la):r=math.radians(la);return (1-math.log(math.tan(r)+1/math.cos(r))/math.pi)/2
cl=lambda x:0. if x<0 else 1. if x>1 else x
eo=lambda x:1-(1-cl(x))**3
eio=lambda x:cl(x)*cl(x)*(3-2*cl(x))
P={}
def plate(z):
    if z in P:return P[z]
    zk=z;z=int(re.sub('[a-z]','',zk));fs=[f for f in os.listdir(T) if f.startswith(f'{zk}_')];xy=[tuple(map(int,f[:-4].split('_')[1:])) for f in fs]
    x0=min(x for x,_ in xy);x1=max(x for x,_ in xy);y0=min(y for _,y in xy);y1=max(y for _,y in xy)
    M=np.zeros(((y1-y0+1)*256,(x1-x0+1)*256,3),np.uint8)
    for f,(x,y) in zip(fs,xy):
        t=cv2.imread(T+f)
        if t is not None:M[(y-y0)*256:(y-y0)*256+256,(x-x0)*256:(x-x0)*256+256]=t
    # natural grade: a little contrast and saturation, slightly darker
    hsv=cv2.cvtColor(M,cv2.COLOR_BGR2HSV);hsv[...,1]=cv2.convertScaleAbs(hsv[...,1],alpha=1.12);M=cv2.cvtColor(hsv,cv2.COLOR_HSV2BGR)
    lut=np.clip(((np.arange(256)/255.)**1.08*1.06)*255-4,0,255).astype(np.uint8);M=cv2.LUT(M,lut)
    if z>6 and zk[0] in 'dkcvugsbm':M=cv2.LUT(M,np.clip((np.arange(256)/255.)**.80*262,0,255).astype(np.uint8))
    if z>6:
        m=M.reshape(-1,3).mean(0);M=cv2.convertScaleAbs(cv2.addWeighted(M,1.55,np.full_like(M,np.uint8(np.clip(m,0,255))),-.55,0));hsv=cv2.cvtColor(M,cv2.COLOR_BGR2HSV);hsv[...,1]=cv2.convertScaleAbs(hsv[...,1],alpha=1.12);M=cv2.cvtColor(hsv,cv2.COLOR_HSV2BGR)
    M=cv2.addWeighted(M,1.35,cv2.GaussianBlur(M,(0,0),1.4),-.35,0)
    P[zk]=(M,x0/2**z,y0/2**z);return P[zk]
ZK=['w4','e5','m6','u7','g7','m7','s8','d9','m10','d11','s11'];ZI=lambda k:int(k[1:])
# slight tilt: the far (top) edge is a little narrower
Q=cv2.getPerspectiveTransform(np.float32([[0,0],[W,0],[W,H],[0,H]]),np.float32([[W*.045,0],[W*.955,0],[W*1.03,H],[-W*.03,H]])).astype(float)
class Cam:
    def __init__(s,lo,la,z,rot=0):
        k=256*2**z;c,q=math.cos(rot),math.sin(rot);s.z=z
        s.A=np.array([[k*c,-k*q,W/2-k*c*mx(lo)+k*q*my(la)],[k*q,k*c,H/2-k*q*mx(lo)-k*c*my(la)],[0,0,1]]);s.M=Q@s.A
    def pt(s,lo,la):
        v=s.M@np.array([mx(lo),my(la),1]);return v[:2]/v[2]
    def pts(s,p):
        p=np.asarray(p,float);r=np.radians(p[:,1]);v=np.stack([(p[:,0]+180)/360,(1-np.log(np.tan(r)+1/np.cos(r))/math.pi)/2,np.ones(len(p))],1)@s.M.T;return v[:,:2]/v[:,2:]
def ground(cam):
    """widest plate that fills the frame first, then every sharper plate that touches the frame, soft edges"""
    Mi=np.linalg.inv(cam.M);co=np.array([[-30,-30,1],[W+30,-30,1],[W+30,H+30,1],[-30,H+30,1.]])@Mi.T;co=co[:,:2]/co[:,2:]
    X0,Y0=co.min(0);X1,Y1=co.max(0);need=min([ZI(k) for k in ZK if ZI(k)>=cam.z-.35] or [14]);full=[];part=[]
    for k in ZK:
        if ZI(k)>need:continue
        im,ox,oy=plate(k);u=1/(256*2**ZI(k));ex,ey=ox+im.shape[1]*u,oy+im.shape[0]*u
        if X0>ox and X1<ex and Y0>oy and Y1<ey:full.append(k)
        elif X1>ox and X0<ex and Y1>oy and Y0<ey:part.append(k)
    base=full[-1] if full else 'w4';use=[base]+[k for k in part if ZI(k)>ZI(base)];out=None
    for key in use:
        z=ZI(key);im,ox,oy=plate(key);k=1/(256*2**z);N=np.array([[k,0,ox],[0,k,oy],[0,0,1]]);M=cam.M@N;sc=2**(cam.z-z)
        if sc<.5:
            im2=P.get((key,'h'))
            if im2 is None:im2=cv2.resize(im,None,fx=.5,fy=.5,interpolation=cv2.INTER_AREA);P[(key,'h')]=im2
            im=im2;M=M@np.diag([2,2,1.])
        w=cv2.warpPerspective(im,M,(W,H),flags=cv2.INTER_CUBIC if sc>1.15 else cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE if out is None else cv2.BORDER_CONSTANT)
        if out is None:out=w;continue
        h,ww=im.shape[:2];q=np.float32([[0,0],[ww,0],[ww,h],[0,h]]);v=cv2.perspectiveTransform(q[None],M)[0]
        m=np.zeros((H//4+80,W//4+80),np.uint8);cv2.fillConvexPoly(m,np.int32(np.clip(v/4+40,-30000,30000)),255);m=cv2.GaussianBlur(cv2.erode(m,np.ones((25,25),np.uint8)),(0,0),10)[40:-40,40:-40];m=cv2.resize(m,(W,H))
        m3=cv2.merge([m]*3);out=cv2.add(cv2.multiply(w,m3,scale=1/255),cv2.multiply(out,255-m3,scale=1/255))
    return out
# ---------- countries ----------
def topo():
    t=json.load(open('/home/claude/northbound-video-export/node_modules/world-atlas/countries-10m.json'));sx,sy=t['transform']['scale'];tx,ty=t['transform']['translate'];A=[]
    for a in t['arcs']:
        x=y=0;o=[]
        for d in a:x+=d[0];y+=d[1];o.append((x*sx+tx,y*sy+ty))
        A.append(o)
    G={}
    for g in t['objects']['countries']['geometries']:
        ar=g.get('arcs')
        if not ar:continue
        def ring(r):
            o=[]
            for i in r:
                q=A[i] if i>=0 else A[~i][::-1];o+=q[1:] if o else q
            return o
        G[g['properties']['name']]=[ring(p[0]) for p in (ar if g['type']=='MultiPolygon' else [ar])]
    return G
_g=topo()
def rings(n):return _g[n]
RUK=[r for r in rings('Russia') if any(19<x<23 and 54<y<55.5 for x,y in r)]   # Kaliningrad
KAL=max(RUK,key=len)
CT={'PL':rings('Poland'),'LT':rings('Lithuania'),'LV':rings('Latvia'),'EE':rings('Estonia'),'BY':rings('Belarus'),'UA':rings('Ukraine'),'DE':rings('Germany'),'KAL':[KAL],'RU':[[(x+360 if x<-30 else x,y) for x,y in r] for r in rings('Russia') if len(r)>60 and r is not KAL],'GB':rings('United Kingdom'),'FR':[r for r in rings('France') if all(-6<x<10 for x,_ in r)],'US':[r for r in rings('United States of America') if len(r)>60 and all(-128<x<0 for x,_ in r)],'FI':rings('Finland')}
RG=json.load(open(os.path.dirname(os.path.abspath(__file__))+'/regions.json'));CT['BUR']=RG['Buryat'];CT['SAM']=RG['Samara'];CT['ULY']=RG["Ul'yanovsk"]
CRI=[r for r in CT['RU'] if all(32<x<37 and 44<y<46.6 for x,y in r)];assert CRI;CT['RU']=[r for r in CT['RU'] if not any(r is q for q in CRI)];CT['UA']=CT['UA']+CRI
CT['RUA']=CT['RU']+[KAL]
EU=[x for n in ('Poland','Germany','France','Spain','Italy','Sweden','Norway','Finland','Denmark','Netherlands','Belgium','Czechia','Austria','Slovakia','Hungary','Romania','Bulgaria','Greece','Portugal','Ireland','United Kingdom','Lithuania','Latvia','Estonia','Croatia','Slovenia','Switzerland') for x in rings(n) if len(x)>60 and all(-12<q[0]<40 and q[1]>34 for q in x)]
CT['EU_']=EU
FL={}
def flag(k):
    if k not in FL:
        if k=='EU_':FL[k]=np.full((600,960,3),(190,120,50),np.uint8);return FL[k]
        n={'KAL':'ru','RUA':'ru','EU_':'eu','BUR':'ru'}.get(k,k.lower());f=cv2.imread(AS+f'flag_{n}.png');FL[k]=cv2.resize(f,(960,600),interpolation=cv2.INTER_AREA)
    return FL[k]
def runs(px,lift):
    """only the parts of an outline near the frame"""
    o=[]
    for p in px:
        q=np.vstack([p,p[:1]])+lift;v=(np.abs(q-np.array([W/2,H/2]))<2600).all(1);i=0
        while i<len(q):
            if not v[i]:i+=1;continue
            j=i
            while j<len(q) and v[j]:j+=1
            a=max(i-1,0);b=min(j+1,len(q));z=q[a:b].copy()
            for e,f in((0,1),(-1,-2)):
                if len(z)>1:d=z[e]-z[f];L=np.hypot(*d);z[e]=z[f]+d*min(1,3000/max(L,1))
            if len(z)>1:o.append(np.int32(z*16))
            i=j
    return o
def country(im,cam,k,a=1,op=.8):
    """flag inside the real border, slightly raised, soft shadow, thin white edge"""
    if a<=0:return im
    big=[r for r in CT[k] if len(r)>25];px=[cam.pts(r) for r in big];lift=np.array([0,-7*a])
    m=np.zeros((H,W),np.uint8);cv2.fillPoly(m,[np.int32(np.clip(p+lift,-32000,32000)*16) for p in px],255,cv2.LINE_AA,shift=4)
    sh=cv2.GaussianBlur(cv2.resize(m,(W//4,H//4)),(0,0),5);sh=cv2.resize(cv2.warpAffine(sh,np.float32([[1,0,2],[0,1,4]]),(W//4,H//4)),(W,H))
    im=cv2.multiply(im,cv2.merge([255-cv2.convertScaleAbs(sh,alpha=.5*a)]*3),scale=1/255)
    al=max(big,key=len);lo=[p[0] for p in al];la=[p[1] for p in al];x0,x1,y0,y1=min(lo),max(lo),min(la),max(la)
    if k in('RU','RUA'):x0,x1,y0,y1=27,62,42,72
    if k=='US':x0,x1,y0,y1=-125,-67,25,49
    d=cam.pts([(x0,y1),(x1,y1),(x1,y0),(x0,y0)])+lift;f=flag(k)
    w=cv2.warpPerspective(f,cv2.getPerspectiveTransform(np.float32([[0,0],[960,0],[960,600],[0,600]]),np.float32(d)),(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
    # keep the ground's light and shade in the flag
    g=cv2.cvtColor(im,cv2.COLOR_BGR2GRAY);g=cv2.convertScaleAbs(g,alpha=.35,beta=168);w=cv2.multiply(w,cv2.merge([g]*3),scale=1/215)
    q=cv2.merge([cv2.convertScaleAbs(m,alpha=op*a)]*3);im=cv2.add(cv2.multiply(w,q,scale=1/255),cv2.multiply(im,255-q,scale=1/255))
    ov=im.copy();cv2.polylines(ov,runs(px,lift),False,(255,255,255),3,cv2.LINE_AA,shift=4);return cv2.addWeighted(ov,.85*a,im,1-.85*a,0)
def edges(im,cam,ks,a=.35):
    ov=im.copy()
    for k in ks:
        for r in CT[k]:
            if len(r)>25:cv2.polylines(ov,[np.int32(np.clip(cam.pts(r),-32000,32000)*16)],True,(255,255,255),2,cv2.LINE_AA,shift=4)
    return cv2.addWeighted(ov,a,im,1-a,0)
TX={}
def name(im,cam,t,lo,la,kmw,a=1,rot=0):
    """country/place name printed on the ground"""
    if a<=0:return im
    if t not in TX:
        s=C.ImageSurface(C.FORMAT_ARGB32,1600,260);c=C.Context(s);c.select_font_face('OswaldHL700');c.set_font_size(200);e=c.text_extents(t);c.scale(min(1,1540/e[2]),1);w=min(e[2],1540)
        c.move_to((1600/min(1,1540/e[2])-e[2])/2-e[0],210);c.text_path(t);c.set_source_rgba(0,0,0,.75);c.set_line_width(20);c.set_line_join(C.LINE_JOIN_ROUND);c.stroke_preserve();c.set_source_rgb(1,1,1);c.fill();s.flush()
        TX[t]=(np.frombuffer(s.get_data(),np.uint8).reshape(260,1600,4).copy(),w)
    b,w=TX[t];dl=kmw/111.3/math.cos(math.radians(la))*1600/w;dh=dl*260/1600*math.cos(math.radians(la))
    q=cam.pts([(lo-dl/2,la+dh/2),(lo+dl/2,la+dh/2),(lo+dl/2,la-dh/2),(lo-dl/2,la-dh/2)])
    return over(im,b,np.float32([[0,0],[1600,0],[1600,260],[0,260]]),np.float32(q),a,True)
def over(im,b,s,d,a=1,pm=False):
    x0,y0=np.floor(d.min(0)).astype(int)-2;x1,y1=np.ceil(d.max(0)).astype(int)+2;x0,y0=max(x0,0),max(y0,0);x1,y1=min(x1,W),min(y1,H)
    if x1<=x0 or y1<=y0:return im
    M=cv2.getPerspectiveTransform(np.float32(s),np.float32(d-np.array([x0,y0])))
    sc=np.linalg.norm(d[1]-d[0])/max(np.linalg.norm(s[1]-s[0]),1)
    if sc<.5:
        r=max(sc*1.2,.02);b=cv2.resize(b,None,fx=r,fy=r,interpolation=cv2.INTER_AREA);M=cv2.getPerspectiveTransform(np.float32(s*r),np.float32(d-np.array([x0,y0])))
    w=cv2.warpPerspective(b,M,(x1-x0,y1-y0),flags=cv2.INTER_LINEAR).astype(np.float32);al=w[...,3:]/255.*a;c=w[...,:3]*(a if pm else al)
    im=im.copy() if not im.flags.writeable else im
    im[y0:y1,x0:x1]=np.clip(c+im[y0:y1,x0:x1]*(1-al),0,255).astype(np.uint8);return im
SP={}
def sprite(n):
    if n not in SP:SP[n]=cv2.imread(PN+f'c_{n}.png',cv2.IMREAD_UNCHANGED)
    return SP[n]
def obj(im,n,x,y,h,rot=0,a=1,sh=(6,8),sq=.96):
    """photo cut-out seen from above, h = length in screen pixels, rot in degrees (0 = up)"""
    if a<=0:return im
    b=sprite(n);bh,bw=b.shape[:2];w=h*bw/bh;r=math.radians(rot);R=np.array([[math.cos(r),-math.sin(r)],[math.sin(r),math.cos(r)]])
    q=np.array([[-w/2,-h/2],[w/2,-h/2],[w/2,h/2],[-w/2,h/2]])@R.T;q[:,1]*=sq;s=np.float32([[0,0],[bw,0],[bw,bh],[0,bh]])
    if sh:
        k=(n,'s')
        if k not in SP:z=np.zeros_like(b);z[...,3]=cv2.GaussianBlur(cv2.copyMakeBorder(b[...,3],0,0,0,0,cv2.BORDER_CONSTANT),(0,0),8);SP[k]=z
        im=over(im,SP[k],s,np.float32(q+np.array([x+sh[0],y+sh[1]])),.5*a)
    return over(im,b,s,np.float32(q+np.array([x,y])),a)
def glow(im,p,col,f=1,w=5,a=1):
    """glowing line, drawn up to fraction f"""
    p=np.asarray(p,float)
    if f<=0 or len(p)<2:return im
    d=np.r_[0,np.cumsum(np.hypot(*np.diff(p,axis=0).T))];L=d[-1]*f;i=min(np.searchsorted(d,L),len(p)-1);i=max(i,1);q=np.vstack([p[:i],p[i-1]+(p[i]-p[i-1])*((L-d[i-1])/max(d[i]-d[i-1],1e-6))])
    q=np.int32(np.clip(q,-32000,32000)*16)
    g=np.zeros((H//2,W//2,3),np.uint8);cv2.polylines(g,[q//2],False,col,int(w*2.2),cv2.LINE_AA,shift=4);g=cv2.resize(cv2.GaussianBlur(g,(0,0),w*1.3),(W,H));im=cv2.add(im,cv2.convertScaleAbs(g,alpha=.9*a))
    ov=im.copy();cv2.polylines(ov,[q],False,col,w,cv2.LINE_AA,shift=4);cv2.polylines(ov,[q],False,(255,255,255),max(1,w//3),cv2.LINE_AA,shift=4);return cv2.addWeighted(ov,a,im,1-a,0)
def border(a,b,lo=None):
    """shared border of two countries as an ordered line"""
    S={(round(x,5),round(y,5)) for r in CT[b] for x,y in r};best=[]
    for r in CT[a]:
        n=len(r);f=[(round(x,5),round(y,5)) in S for x,y in r]
        if not any(f):continue
        i=0
        st=next((j for j in range(n) if not f[j]),0);cur=[]
        for j in range(st,st+n+1):
            if f[j%n]:cur.append(r[j%n])
            else:
                if len(cur)>len(best):best=cur
                cur=[]
        if len(cur)>len(best):best=cur
    return best
def km(p):
    d=0
    for (a,b),(c,e) in zip(p[:-1],p[1:]):d+=math.hypot((c-a)*111.32*math.cos(math.radians((b+e)/2)),(e-b)*110.9)
    return d
def push(t,d,a,b,k=1.1):
    """fast push-in then slow drift; a,b = (lon,lat,zoom)"""
    e=eo(t/k)*.93+.07*cl(t/d);return Cam(*[a[i]+(b[i]-a[i])*e for i in range(3)])
def fly(t,d,a,b,t0,k,drift=.05):
    """hold on a, then travel to b between t0 and t0+k"""
    e=eio((t-t0)/k);return Cam(*[a[i]+(b[i]-a[i])*e+(drift*t/d if i==2 else 0) for i in range(3)])
def arc(A,B,n=90,h=.16):
    """curved route between two lon/lat points in screen-neutral map space"""
    a=np.array([mx(A[0]),my(A[1])]);b=np.array([mx(B[0]),my(B[1])]);u=np.linspace(0,1,n)[:,None];v=b-a;c=(a+b)/2+np.array([v[1],-v[0]])*h*(1 if v[0]>0 else -1);q=(1-u)**2*a+2*u*(1-u)*c+u*u*b
    return np.stack([q[:,0]*360-180,np.degrees(np.arctan(np.sinh(np.pi*(1-2*q[:,1]))))],1)
