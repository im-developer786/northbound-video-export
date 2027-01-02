"""Terrafile 19 maps and object scenes. MAP TEXT = LOCKED STYLE: place names only with name(), printed on the ground, when the voice says them; one big number at most."""
import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from lib19 import *
sprite=M.sprite
RB=(50,50,255);YB=(60,200,255);BB=(255,175,80)
LUT_=(25.33,50.75);KOR=(32.25,51.77);ODE=(30.73,46.48);KYI=(30.52,50.45)
CDIR='/home/claude/tf19w/t/c/'
def zoom(im,s,cx=W/2,cy=H/2,dx=0,dy=0):return cv2.warpAffine(im,np.float64([[s,0,cx*(1-s)+dx],[0,s,cy*(1-s)+dy]]),(W,H),flags=cv2.INTER_LINEAR)
def tone(im,b,g,r):return cv2.merge([cv2.convertScaleAbs(c,alpha=k) for c,k in zip(cv2.split(im),(b,g,r))])
def night(im):return tone(im,.62,.50,.42)
def boom(im,q,h,R=150):
    if h<0 or h>1.6:return im
    ov=np.zeros((H//4,W//4,3),np.float32);yy,xx=np.mgrid[0:H//4,0:W//4].astype(np.float32);d=np.hypot(xx-q[0]/4,yy-q[1]/4)/(R/4)
    k=(1-cl(h/1.6))**1.5;r1=.25+.75*eo(h/.5);f=np.exp(-(d/r1)**2*2.2)*k;ov[...,2]=f*330;ov[...,1]=f*190*(1-.5*cl(h/.8));ov[...,0]=f*90*(1-cl(h/.35))
    return cv2.add(im,cv2.resize(np.clip(ov,0,255).astype(np.uint8),(W,H),interpolation=cv2.INTER_CUBIC))
def at(p,f):
    d=np.r_[0,np.cumsum(np.hypot(*np.diff(p,axis=0).T))];L=d[-1]*min(max(f,0),1);i=max(min(np.searchsorted(d,L),len(p)-1),1);k=(L-d[i-1])/max(d[i]-d[i-1],1e-6);v=p[i]-p[i-1];return p[i-1]+v*k,math.degrees(math.atan2(v[0],-v[1]))
def ring(im,q,R,t,col=(70,70,255),a=1):
    if a<=0:return im
    g=np.zeros((H//2,W//2,3),np.uint8)
    for j in range(2):k=((t*.55+j/2)%1);cv2.circle(g,(int(q[0]*4),int(q[1]*4)),int(R*(.35+.65*k)*4),tuple(int(c*(1-k)*a) for c in col),3,cv2.LINE_AA,shift=3)
    cv2.circle(g,(int(q[0]*4),int(q[1]*4)),int(R*.35*4),tuple(int(c*a) for c in col),2,cv2.LINE_AA,shift=3);return cv2.add(im,cv2.resize(cv2.addWeighted(g,1,cv2.GaussianBlur(g,(0,0),5),1.3,0),(W,H)))
def mk(src,n,flip=False,dark=0,light=0):
    """derived sprites: mirrored, dead (dark grey)"""
    if n not in M.SP:
        b=sprite(src).copy()
        if flip:b=b[:,::-1].copy()
        if dark:q=cv2.cvtColor(b[...,:3],cv2.COLOR_BGR2GRAY);b[...,:3]=cv2.merge([q]*3)//2+np.array([14,10,8],np.uint8) if dark==1 else b[...,:3]
        if light:b[...,:3]=cv2.convertScaleAbs(b[...,:3],alpha=light,beta=22)
        M.SP[n]=np.ascontiguousarray(b)
    return n
mk('dr','drR',True);mk('dr','drRd',True,1);mk('drn','drnR',True);mk('drn','drnRd',True,1);mk('geran','geranD',False,1);mk('jet','jetD',False,1);mk('stl','stlL',False,0,1.35);mk('jet','jetL',False,0,1.25);mk('drn','drnD',False,1)
def o3(im,n,x,y,w,rot=0,a=1,sh=(16,26)):
    b=sprite(n);return obj(im,n,x,y,w*b.shape[0]/b.shape[1],rot,a,sh,1.)
def beam(im,a,b,k=1,col=BB,w=4,al=.8):return glow(im,np.array([a,b],float),col,k,w,al) if al>0 and k>0 else im
# ------------------------------------------------------------------ front line (approximate) and the occupied part
FL_=np.array([(37.62,50.32),(37.55,50.0),(37.75,49.65),(37.95,49.25),(38.05,48.92),(37.82,48.60),(37.45,48.42),(37.10,48.20),(36.75,47.98),(36.25,47.72),(35.80,47.50),(35.30,47.52),(34.60,47.55),(33.95,47.25),(33.40,46.80),(32.65,46.58),(31.95,46.50),(31.45,46.25)])
def fline(im,c,k=1,a=.95,w=6):return glow(im,c.pts(FL_),RB,k,w,a)
OCC=np.vstack([FL_,[(31.2,45.6),(32.0,44.0),(37.0,44.0),(41.5,46.5),(41.5,50.5),(38.5,50.6)]])
def occ(im,c,a=.45,col=(40,40,210)):
    if a<=0:return im
    m=np.zeros((H,W),np.uint8);u=np.zeros((H,W),np.uint8);cv2.fillPoly(u,[np.int32(np.clip(c.pts(p),-30000,30000)*16) for p in M.CT['UA'] if len(p)>25],255,cv2.LINE_AA,shift=4);cv2.fillPoly(m,[np.int32(np.clip(c.pts(OCC),-30000,30000)*16)],255,cv2.LINE_AA,shift=4);m=cv2.min(m,u)
    q=cv2.merge([cv2.convertScaleAbs(m,alpha=a)]*3);k=np.zeros_like(im);k[:]=col;return cv2.add(cv2.multiply(k,q,scale=1/255),cv2.multiply(im,255-q,scale=1/255))
FC='Front line: approximate'
# ------------------------------------------------------------------ space
_BV={}
def bgv(n,x):
    """frame at second x of a prepared background clip"""
    c=_BV.get(n)
    if c is None:c=_BV[n]=[cv2.VideoCapture(CDIR+n+'.mp4'),-1,None];c.append(int(c[0].get(7)))
    j=min(max(int(x*30),0),c[3]-1)
    if j!=c[1]:
        if j!=c[1]+1:c[0].set(1,j)
        ok,f=c[0].read();c[1]=j
        if ok:c[2]=f
    return c[2].copy()
def space(t,n='bgA',v=.5):return cv2.convertScaleAbs(zoom(bgv(n,t*v),1.06),alpha=1.35,beta=3)
def sat(im,x,y,w,rot=0,a=1):return o3(im,'stlL',x,y,w,rot,a,None)
def m_hook(t,d):   # 4.0 ; satellites hit our soldiers 5.0-7.5 ; legitimate targets 7.5 -10.6
    im=space(t);S=[(430+10*t,330+3*t,430,-6),(1040+8*t,470+3*t,520,-4),(1560+6*t,250+4*t,330,-9)]
    for i,(x,y,w,r) in enumerate(S):
        k=eo((t-.3-i*.35)/.8);im=beam(im,(x-w*.12,y+w*.12),(x-260+i*90,H+40),k,BB,5,.75*k)
    for x,y,w,r in S:im=sat(im,x,y,w,r)
    g=0
    for i,(x,y,w,r) in enumerate(S):im=ring(im,(x,y),w*.78,t,(60,60,255),eo((t-3.7-i*.35)/.3))
    g=G(vig(im));capP(g,'Background: ESA / Thomas Pesquet, 2021 (archive)');return g.out()
DP=[(33.2,49.15),(35.0,49.0),(32.4,48.45),(34.2,48.35),(35.6,48.2),(33.3,47.75)]
def m_dark(t,d):   # 14.7 ; October 14 16.8 ; fastest drones 18.1 ; went dark 19.8 -21.9 ; -24.2
    c=push(t,d,(33.5,48.6,6.3),(35.7,48.05,7.7),1.6);im=night(ground(c));im=fline(im,c,eio(t/1.6));S=np.array([W*.80+4*t,130.])
    P=[]
    for i,(lo,la) in enumerate(DP):
        off=eo((t-5.2-i*.42)/.25);x0,y0=c.pt(lo,la);v=62*min(t,5.2+i*.42)+18*max(t-5.2-i*.42,0);q=np.array([x0+v-160,y0-10+34*max(t-5.2-i*.42,0)]);P.append((q,off,i))
    for q,off,i in P:
        if off<1:im=beam(im,S+[0,30],q,1,BB,4,.75*(1-off))
        elif t-5.2-i*.42<.5 and int(t*18)%2:im=beam(im,S+[0,30],q,1,RB,3,.6)
    im=sat(im,*S,300,-4)
    for q,off,i in P:im=o3(im,'drRd' if off>.5 else 'drR',q[0],q[1],195,14*eo((t-5.4-i*.42)/1.5),1)
    g=fin(im);capP(g,FC);return g.out()
def m_lutsk(t,d):   # 45.3 west of Ukraine ; Lutsk 48.6 ; 80 km from Poland 50.4 ; front line on the other side 52.8 -55.8
    c=fly(t,d,(25.6,50.8,7.55),(31.2,48.6,6.25),6.7,2.0,.06);im=ground(c);im=country(im,c,'UA',eo(t/.4)*(1-.35*eo((t-6.8)/1)),.42);im=name(im,c,'LUTSK',25.42,51.02,70,eo((t-.2)/.3)*(1-eo((t-6.6)/.5)));im=name(im,c,'LUTSK',25.75,51.25,150,eo((t-8.0)/.4));A,B=c.pt(*LUT_),c.pt(24.08,50.78);k=eio((t-5.0)/.8);z=1-eo((t-6.8)/.4)
    if k>0 and z>0:im=glow(im,np.array([A,B]),YB,k,6,z)
    im=name(im,c,'POLAND',23.15,51.35,95,eo((t-4.9)/.3)*z)
    if t>7.2:im=fline(im,c,eio((t-7.6)/1.3),1,8)
    g=fin(im);pin(g,*A,t-.2,RD)
    if t<7.2:bigL(g,'80 KM',(A[0]+B[0])/2,A[1]+110,t-5.3,120,t-6.7 if t>6.7 else None)
    if t>7.6:capP(g,FC)
    return g.out()
def m_hit(t,d):   # 76.6 quarter to twelve ; debris of a jet drone came down 78.5-81.9 -82.3
    c=push(t,d,(27.6,50.5,7.0),(25.75,50.78,8.6),3.0);im=ground(c);p=c.pts(np.array([(33.0,50.0),(30.0,50.35),(27.3,50.72),LUT_]));k=.35+.65*eio(t/4.6);h=t-4.6;q,r=at(p,k);im=glow(im,p,RB,k,6);im=name(im,c,'LUTSK',25.33,50.86,30,1)
    if h<0:im=obj(im,'jetL',q[0],q[1],150,r,1,(18,34),1.)
    im=boom(im,q,h,420);g=fin(im);capP(g,'Route: approximate');return g.out()
def m_night(t,d):   # 101.3 hours earlier ; hundreds of kilometres away 103.4 ; -107.8
    c=fly(t,d,(25.6,50.6,7.4),(35.9,47.85,8.0),.6,4.2,.10);im=night(ground(c));im=name(im,c,'LUTSK',25.33,50.92,60,1-eo((t-1.2)/.8));im=fline(im,c,eio((t-2.6)/1.8));A=c.pts(np.array([LUT_,(30.5,49.3),(35.9,47.95)]));im=glow(im,A,YB,eio((t-.6)/4.2),4,.55*(1-eo((t-4.9)/.6)));g=fin(im)
    if t<2.2:pin(g,*c.pt(*LUT_),t+.2,RD)
    capP(g,FC);return g.out()
def flyer(t,sp=1.0,x0=0):
    """night ground that slides under a drone in the middle of the picture"""
    return night(ground(Cam(34.6+x0+.085*sp*t,47.95+.012*t,8.75)))
SK=np.array([1560.,150.])
def linkd(im,q,on,dead,t,w=620,n='drR',nd='drRd',rot=0):
    if on>0:im=beam(im,SK+[-60,40],q+np.array([-40,-40]),1,BB,7,.85*on)
    elif int(t*14)%2 and dead<.9:im=beam(im,SK+[-60,40],q+np.array([-40,-40]),1,RB,4,.5)
    im=sat(im,*SK,430,-6);return o3(im,nd if on<=0 else n,q[0],q[1],w,rot,1,(30,60))
def m_link(t,d):   # 116.0 climbed ; faster 117.3 ; connection gone 118.5-119.9 ; ten 120.6 ; twenty 121.8 ; back 123.0 ; gone 124.3 -125.8
    im=flyer(t,1.2);on=1 if t<3.3 or 7.2<t<8.7 else 0;q=np.array([700+70*eio(t/2.5)+8*math.sin(t*2),690-120*eio(t/2.5)+(26*eo((t-3.4)/2) if on==0 else 0)]);im=linkd(im,q,on,0,t);g=fin(im)
    if 4.6<=t<7.1:bigL(g,'10 SECONDS' if t<5.8 else '20 SECONDS',W/2,H*.87,t-(4.6 if t<5.8 else 5.8),120,t-6.9 if t>6.9 else None)
    return g.out()
def m_limit(t,d):   # 128.6 pattern ; slowly fine 130.6-133.5 ; faster than 160 134-137.4 ; link cut 137.5 -139.35
    v=95 if t<4.9 else 95+66*eio((t-4.9)/3.6);im=flyer(t,.8+v/110);on=1 if t<8.75 else 0;q=np.array([760+8*math.sin(t*2)+90*eio((t-4.9)/3.6),600+60*eo((t-8.8)/1.5)]);im=linkd(im,q,on,0,t,rot=8*eo((t-8.9)/1.2));g=fin(im);bigL(g,f'{int(round(v))} KM/H',W/2,H*.88,t-.5,140,None,(1,1,1) if t<8.6 else (1,.30,.24));return g.out()
def i_switch(t,d):   # 151.4 one changed number 152 ; another country ; falling 155.0 -157.8
    h=t-3.5;im=flyer(t+4,1.6 if h<0 else .7);q=np.array([760.,560.]);r=0;w=640
    if h>0:q=q+np.array([170*h,60*h+190*h*h]);r=38*h+20*h*h;w=640*(1-.16*h)
    im=linkd(im,q,1 if h<-.4 else 0,0 if h<.7 else 1,t,max(w,200),rot=r);g=fin(im);bigL(g,'161 KM/H',W/2,H*.88,t-.7,150,None,(1,.30,.24));return g.out()
def cross(g,x,y,k,s=60,w=15):
    if k<=0:return
    c=g.c
    for q in(1,-1):c.new_path();c.move_to(x-s*k,y-s*q*k);c.line_to(x+s*k,y+s*q*k);c.set_source_rgba(1,.2,.16,.95);c.set_line_width(w);c.stroke()
def ten(im,n,nd,t,t0,t1,hit,h=300,y0=H*.44):
    P=[]
    for i in range(10):
        x=W/2+((i%5)-2)*340;y=y0+((i//5)*2-1)*185;a=eo((t-t0-i*.06)/.3);k=eo((t-t1-i*.10)/.25) if i<hit else 0;im=obj(im,nd if k>.5 else n,x,y-30*(1-a),h,0,a,(12,18),1.);P.append((x,y,k))
    return im,P
def i_nine(t,d):   # 183.1 propeller 183.6 ; moped 185.9 ; good at stopping 187 ; nine out of ten 190 -192.1
    t=t-2.7;im=base()
    if t<3.9:return fin(zoom(obj(im,'geran',W/2+6*math.sin(t*3),H/2,860*(1+.012*t),0,1,(24,34),1.),1+.01*t),0).out()
    im,P=ten(im,'geran','geranD',t,3.9,6.4,9);g=fin(im,0)
    for x,y,k in P:cross(g,x,y,k)
    bigL(g,'9 OF 10',W/2,H*.90,t-6.9,140,None,YL);return g.out()
def i_six(t,d):   # 195.7 September ; only six out of ten 200.2-203.3
    im,P=ten(base(),'jetL','jetD',t,.1,4.2,6);g=fin(im,0)
    for x,y,k in P:cross(g,x,y,k)
    bigL(g,'6 OF 10',W/2,H*.90,t-5.0,140,None,YL);return g.out()
def i_bars(t,d):   # 237.2 speed limit ; two thousand 238.9 ; stuck on the ground 241 -242.2
    im=base();n=0;e=eo((t-3.6)/.4)
    if not hasattr(i_bars,'c'):
        L=[]
        for nm in('drnR','drnRd'):
            b=np.zeros((H,W,3),np.uint8);b[:]=base();
            for i in range(180):x,y=70+(i%18)*105,60+(i//18)*96;b=o3(b,nm,x,y,96,0,1,(5,8))
            L.append(b)
        i_bars.c=L
    k=cl((t-.2)/1.9);a=np.zeros((H,W),np.uint8)
    for i in range(int(180*k)):x,y=70+(i%18)*105,60+(i//18)*96;a[max(int(y-48),0):int(y+48),max(int(x-53),0):int(x+53)]=255
    A=cv2.merge([a]*3);src=cv2.addWeighted(i_bars.c[0],1-e,i_bars.c[1],e,0);im=np.where(A>0,src,im);im=cv2.convertScaleAbs(im,alpha=1-.35*eo((t-1.4)/.5));g=fin(im,0);bigL(g,f'{int(2000*eo((t-.2)/2.0)):,}',W/2,H/2,t-.2,280,None,(1,1,1) if e<.5 else (1,.42,.36));return g.out()
def m_near(t,d):   # 248.8 one of those interceptors anywhere near Lutsk -253.6
    c=push(t,d,(26.2,50.7,7.6),(25.7,50.75,8.3),1.5);im=ground(c);im=name(im,c,'LUTSK',25.33,50.86,32,1);R=[(27.6,50.45),(27.2,51.2),(26.9,50.05)]
    for i,(lo,la) in enumerate(R):
        q=c.pt(lo,la);a=eo((t-.5-i*.3)/.3);im=o3(im,'drnR',q[0],q[1],170,0,a*.9)
    g=fin(im);pin(g,*c.pt(*LUT_),t+.5,RD)
    for i,(lo,la) in enumerate(R):q=c.pt(lo,la);bigL(g,'?',q[0],q[1]-78,t-1.2-i*.3,110)
    return g.out()
def m_rusoff(t,d):   # 376.9 within days a speed limit 378 ; Russian drones lost their connection 380.4 -383.3
    c=push(t,d,(37.5,49.1,6.6),(36.6,49.0,7.35),1.6);im=night(ground(c));im=fline(im,c);S=np.array([W*.42,110.]);P=[]
    for i,(lo,la) in enumerate([(38.6,50.1),(39.9,49.5),(38.4,48.95),(40.0,48.45),(38.7,47.85)]):
        h=t-3.4-i*.3;x,y=c.pt(lo,la);v=95*min(t,3.4+i*.3)+20*max(h,0);P.append((np.array([x-v,y+26*max(h,0)]),h))
    for q,h in P:
        if h<0:im=beam(im,S+[0,30],q,1,BB,4,.7)
        elif h<.5 and int(t*18)%2:im=beam(im,S+[0,30],q,1,RB,3,.6)
    im=sat(im,*S,300,-4)
    for q,h in P:im=obj(im,'geranD' if h>0 else 'geran',q[0],q[1],120,-90-20*eo(h/1.5),1,(14,30),1.)
    g=fin(im);capP(g,FC);return g.out()
LAU=[(35.9,52.9),(34.9,53.3),(37.4,53.1),(38.3,51.9),(36.6,52.0),(39.4,52.6),(33.9,52.75),(40.2,51.2)]
def m_launch(t,d):   # 397.0 satellites over Russia 398 ; destroy the launchers 400.6 ; before they fire at our cities 402.5 -404.5
    c=push(t,d,(35.0,50.9,5.9),(36.0,51.5,6.45),1.6);im=ground(c);im=country(im,c,'UA',.8,.5);im=name(im,c,'RUSSIA',38.9,53.75,330,eo((t-.9)/.3));S=np.array([W*.70,120.])
    k=eo((t-.8)/1.0)
    if k>0:ov=im.copy();cv2.fillConvexPoly(ov,np.int32([S,(W*.70-760*k,H*.72),(W*.70+560*k,H*.72)]),(255,190,110),cv2.LINE_AA);im=cv2.addWeighted(ov,.22*k,im,1-.22*k,0)
    for i,(lo,la) in enumerate(LAU):
        h=t-3.9-i*.28;A=np.array(c.pt(33.9+.35*i,50.35));q=np.array(c.pt(lo,la));u=cl((h+1.6)/1.6)
        if -1.6<h<0:im=o3(im,'drR',*(A+(q-A)*u),84,-30,1,(8,14))
        im=boom(im,q,h,95)
    im=sat(im,*S,300,-4);g=fin(im)
    for i,(lo,la) in enumerate(LAU):
        h=t-3.9-i*.28
        if h<.2:pin(g,*c.pt(lo,la),t-1.4-i*.08,RD)
    capP(g,'Positions: illustrative points');return g.out()
def m_fall(t,d):   # 463.6 yours will fall down ; Christmas tree 466.6 -468.8
    im=space(t,'bgB',.5);R=np.random.default_rng(4)
    for i in range(7):
        t0=.5+i*.42;x=220+i*250+R.uniform(-40,40);y=170+R.uniform(-70,70);h=max(t-t0,0);yy=y+30*h+170*h*h;xx=x-40*h
        if h>.15 and yy<H+200:im=glow(im,np.array([(xx+26*h+6,yy-min(260,150*h)),(xx,yy)]),(60,150,255),1,7,.8)
        im=sat(im,xx,yy,235,-6+40*h,1)
    g=G(vig(im));capP(g,'Background: ESA / Thomas Pesquet, 2021 (archive)');return g.out()
def m_num(t,d):   # 484.3 ; four days after that ; somebody changed the number 486.4 -488.2
    h=t-2.0;im=flyer(t+1,1.4);q=np.array([760.,560.+(40*eo(h/1.2) if h>0 else 0)]);im=linkd(im,q,1 if h<.2 else 0,0,t);g=fin(im);bigL(g,'161 KM/H',W/2,H*.88,h,150,None,(1,.30,.24));return g.out()
def m_fast(t,d):   # 510.5 ; more than 400 km/h 512 -514.9
    v=160+245*eio((t-.4)/2.4);im=flyer(t*(1+.25*t),1.6);q=np.array([700+130*eio(t/2.6),580.]);im=linkd(im,q,1,0,t,n='drnR');g=fin(im);bigL(g,f'{int(v)} KM/H' if t<2.8 else '400+ KM/H',W/2,H*.88,t-.1,150,None,YL);return g.out()
SAT4=[(330,300,430,-6,.9),(860,560,470,8,3.9),(1330,280,380,-14,6.0),(1610,700,430,4,7.6)]
def shards(im,q,h,seed,n=150,v=230,dirx=.45,col=(235,235,240)):
    if h<=0:return im
    R=np.random.default_rng(seed);a=R.uniform(0,6.283,n);s=R.gamma(2.0,.5,n)*v;sz=R.uniform(1.2,5.2,n);al=max(1-h/9,.35)
    X=q[0]+(np.cos(a)*s+dirx*v)*h**.9;Y=q[1]+(np.sin(a)*s*.75)*h**.9
    for i in range(n):
        if -20<X[i]<W+20 and -20<Y[i]<H+20:
            b=int((130+120*abs(math.sin(h*4+i)))*al);r=max(int(sz[i]),1);th=h*3+i;p=np.array([[-r,-r*.5],[r,-r*.3],[r*.6,r],[-r*.7,r*.6]])@np.array([[math.cos(th),math.sin(th)],[-math.sin(th),math.cos(th)]])+[X[i],Y[i]];cv2.fillConvexPoly(im,np.int32(p*8),(b,b,min(b+8,255)),cv2.LINE_AA,shift=3)
    return im
def m_domino(t,d):   # 552.8 destroys satellites ; pieces hit other satellites 555.6 ; next ones 557.8 ; domino effect 560.4 -564.9
    im=space(t,'bgC',.45)
    for i,(x,y,w,r,h0) in enumerate(SAT4):
        if t<h0:im=sat(im,x+3*t,y+1.5*t,w,r)
    for i,(x,y,w,r,h0) in enumerate(SAT4):h=t-h0;im=shards(im,(x+3*h0,y+1.5*h0),h,i+3,190,190+20*i,.75 if i<3 else -.2);im=boom(im,(x,y),h,330)
    g=G(vig(im));capP(g,'Background: ESA / Thomas Pesquet, 2021 (archive)');return g.out()
_PL=None
def m_pellets(t,d):   # 593.7 something else ; fill that part of space 597-600 ; tiny metal balls 601 -603.1
    global _PL
    im=space(t,'bgA',.5);S=[(420+6*t,380,430,-6),(1130+5*t,300,380,5),(1500+4*t,690,470,-8),(800+5*t,760,330,3)]
    if _PL is None:R=np.random.default_rng(9);n=2600;_PL=(R.uniform(0,6.283,n),R.uniform(.02,1,n)**.6,R.uniform(.5,1.7,n),R.uniform(.5,1,n))
    for s in S:im=sat(im,*s)
    a,r,z,b=_PL;k=eio((t-2.6)/5.2);n=int(len(a)*cl((t-2.4)/1.0))
    if n:
        X=W*.5+np.cos(a)*r*1250*k+14*t;Y=H*.5+np.sin(a)*r*800*k+4*np.sin(t+a*3)
        ov=np.zeros_like(im)
        for i in range(n):
            if 0<X[i]<W and 0<Y[i]<H:v=int(235*b[i]);cv2.circle(ov,(int(X[i]*8),int(Y[i]*8)),int(z[i]*(1.6+1.2*k)*8),(v,v,min(v+12,255)),-1,cv2.LINE_AA,shift=3)
        im=cv2.add(im,ov)
    g=G(vig(im));capP(g,'Background: ESA / Thomas Pesquet, 2021 (archive)');return g.out()
def m_occ(t,d):   # 644.7 November 10 ; only over the land Russia occupies 647.8-651.6 ; Zelensky said so 652 -654.7
    c=push(t,d,(31.6,48.6,5.9),(32.4,48.4,6.35),1.6);im=ground(c);im=country(im,c,'UA',eo(t/.3),.45);im=name(im,c,'UKRAINE',30.6,49.35,480,eo(t/.4));im=occ(im,c,.60*eo((t-3.4)/.6)*(.88+.12*math.sin(t*3)));im=fline(im,c,eio((t-2.9)/1.0),1,6)
    g=fin(im);capP(g,FC);return g.out()
def m_early(t,d):   # 665.5 many drones from there ; catch them early 668.5 ; never get to the cities ; if you can't 671.4 ; over your own houses 674 -676.7
    c=push(t,d,(33.2,49.0,6.0),(33.6,48.9,6.4),1.6);im=ground(c);im=occ(im,c,.42);im=fline(im,c);T1=[((39.5,50.2),(30.52,50.45)),((39.6,48.4),(30.73,46.48)),((39.2,47.3),(30.6,49.4))]
    for w_,(t0,sp,kill) in enumerate(((.3,3.4,.42),(5.9,4.3,1.0))):
        for i,(A,B) in enumerate(T1):
            p=c.pts(M.arc(A,B,40,.05*(i-1)));k=cl((t-t0-i*.22)/sp);
            if k<=0:continue
            h=t-t0-i*.22-sp*kill;q,r=at(p,min(k,kill));im=glow(im,p,RB,min(k,kill),4,.55*(1-eo((h-1.2)/.5)) if h>0 else .55)
            if kill<1 and h<0:
                f=np.array(c.pt(33.2,B[1]+.5));e=cl((h+1.2)/1.2)
                if e>0:im=o3(im,'drnR',*(f+(q-f)*e),100,0,1,(8,14))
            if h<0:im=obj(im,'jetL',q[0],q[1],92,r,1,(10,20),1.)
            im=boom(im,q,h,105 if kill<1 else 150)
    im=name(im,c,'KYIV',30.52,50.95,110,eo((t-6.6)/.3));im=name(im,c,'ODESA',30.4,46.0,130,eo((t-6.8)/.3));g=fin(im);capP(g,FC+' · routes: illustration');return g.out()
def m_korio(t,d):   # 676.7 two killed in the north, Koriukivka 679.8 ; Odesa 681.2 -683
    c=fly(t,d,(32.0,51.3,7.3),(30.9,46.75,7.6),3.9,1.5,.06);im=night(ground(c));im=name(im,c,'KORIUKIVKA',32.25,51.98,120,eo((t-2.6)/.3)*(1-eo((t-4.2)/.6)));im=name(im,c,'ODESA',30.73,46.66,62,eo((t-4.6)/.3));g=fin(im);pin(g,*c.pt(*KOR),t-1.2,RD);pin(g,*c.pt(*ODE),t-4.6,RD);return g.out()
def i_three(t,d):   # 692.7 two or three times as many drones 693.4 ; one target 695.9 -697.3
    im=base();im=obj(im,'jetL',W*.70,H*.46,560,0,eo((t-.1)/.3),(20,30),1.)
    for i in range(3):k=eo((t-.7-i*.55)/.45);im=o3(im,'drnR',W*.28-300*(1-k),H*(.20+.27*i),430,0,k)
    g=fin(zoom(im,1+.01*t),0);bigL(g,'2 OR 3 FOR 1',W/2,H*.91,t-2.2,130,None,YL);return g.out()
def i_eighty(t,d):   # 712.1 eighty miles 712.3 ; 129 km 714 -716.6
    im=flyer(t+2,1.3);im=linkd(im,np.array([760.,520.]),0,1,t);g=fin(im);bigL(g,'80 MPH' if t<1.8 else '80 MPH = 129 KM/H',W/2,H*.87,t-.1,160,None,YL);return g.out()
def i_sign(t,d):   # 719.0 highest speed limit on the roads ; motorway 722.6 -724.5
    im=cv2.convertScaleAbs(cv2.GaussianBlur(bgv('bgR',t*.36),(0,0),3),alpha=.55);g=G(vig(im));c=g.c;x,y=W/2,H/2-10;R_=330*back((t-.05)/.4)
    if R_>4:
        for d_,k in((40,.10),(24,.16),(10,.25)):c.new_path();c.arc(x,y+12,R_+d_,0,7);c.set_source_rgba(0,0,0,k);c.fill()
        c.new_path();c.arc(x,y,R_,0,7);c.set_source_rgb(.97,.97,.96);c.fill();c.new_path();c.arc(x,y,R_*.86,0,7);c.set_source_rgb(.80,.07,.10);c.set_line_width(R_*.21);c.stroke()
        c.select_font_face('OswaldHL700');c.set_font_size(R_*.80);e=c.text_extents('130');c.move_to(x-e[2]/2-e[0],y+R_*.32);c.set_source_rgb(.06,.06,.07);c.show_text('130')
    capP(g,'Ukraine’s motorway limit: 130 km/h');return g.out()
def i_conn(t,d):   # 726.0 Air Force pays 727 ; three and a half thousand 728.6 -730.9
    im=base();n=int(98*cl((t-.4)/2.4))
    for i in range(n):x,y=100+(i%14)*132,90+(i//14)*150;im=o3(im,'term',x,y,118,0,1,(5,8))
    im=cv2.convertScaleAbs(im,alpha=1-.45*eo((t-1.8)/.5));g=fin(im,0);bigL(g,f'~{int(3500*eo((t-1.6)/1.6)):,}',W/2,H/2,t-1.6,260);return g.out()
def m_brov(t,d):   # 889.6 connection 200 km inside Russia 890.8-893.9 ; seventy or eighty launchers 895 ; within weeks -898.9
    c=push(t,d,(36.0,50.6,6.2),(36.3,51.3,6.65),1.6);im=ground(c);im=country(im,c,'UA',.8,.45);B=[p for p in M.border('RU','UA')];B=np.array([p for p in B if p[0]>32]) if len(B)>5 else np.array([(33.8,52.35),(34.4,51.7),(35.6,50.4),(37.6,50.3),(39.8,49.6)])
    im=name(im,c,'RUSSIA',40.9,52.6,240,eo((t-1.6)/.3));k=eio((t-1.5)/1.4);A=(35.15,51.05);E=(37.3,52.2);qa,qe=np.array(c.pt(*A)),np.array(c.pt(*E));im=glow(im,np.array([qa,qe]),YB,k,8)
    for i in range(24):
        R=np.random.default_rng(i+40);lo,la=R.uniform(34.6,39.6),R.uniform(51.0,53.2);
        if la<50.9+(lo-34.6)*(-.12)+.2:continue
        im=boom(im,c.pt(lo,la),t-5.3-i*.11,75)
    g=fin(im)
    for i in range(24):
        R=np.random.default_rng(i+40);lo,la=R.uniform(34.6,39.6),R.uniform(51.0,53.2)
        if la<50.9+(lo-34.6)*(-.12)+.2:continue
        if t<5.3+i*.11+.15:pin(g,*c.pt(lo,la),t-3.2-i*.05,RD)
    m_=(qa+qe)/2;bigL(g,'200 KM',m_[0]-235,m_[1]-70,t-2.4,130);capP(g,'Launcher positions: illustration');return g.out()
def m_rom(t,d):   # 906.2 radar in Romania 907.8 ; near your home 909.8 -912.5
    c=push(t,d,(25.2,46.0,5.9),(25.0,45.9,6.6),1.5);im=ground(c);im=country(im,c,'RO',eo((t-.2)/.35),.62);im=name(im,c,'ROMANIA',24.3,46.75,300,eo((t-1.6)/.3));q=c.pt(26.3,45.0);im=obj(im,'radar',q[0],q[1],250,0,eo((t-1.3)/.3),(14,18),1.);return fin(im).out()
_CM=None
def i_com(t,d):   # 912.5 doesn't matter what radar 913.4-917 ; minutes 917.1-921.3 : the real comment
    global _CM
    if _CM is None:
        q=cv2.imread(M.PN+'comment.png');s=1560/q.shape[1];q=cv2.resize(q,None,fx=s,fy=s,interpolation=cv2.INTER_CUBIC);q=cv2.addWeighted(q,1.35,cv2.GaussianBlur(q,(0,0),1.6),-.35,0);_CM=q
    q=_CM.copy();s=1560/1170.;L=[((103,48,1148,86),.6,4.2),((103,86,764,122),4.3,8.2)]
    for (x0,y0,x1,y1),a,b in L:
        k=cl((t-a)/(b-a))
        if k>0:x0,x1,y0,y1=[int(v*s) for v in(x0,x1,y0,y1)];z=q[y0:y1,x0:x0+int((x1-x0)*k)];z[:]=cv2.multiply(z,np.full_like(z,(120,232,255)),scale=1/255)
    im=cv2.convertScaleAbs(cv2.GaussianBlur(bgv('bgA',t*.5),(0,0),6),alpha=1.5,beta=18);e=eo(t/.4);h,w=q.shape[:2];x,y=(W-w)//2,int(H*.44-h/2+40*(1-e));sh=np.zeros((H//4,W//4),np.uint8);cv2.rectangle(sh,(x//4-4,y//4),((x+w)//4+4,(y+h)//4+8),190,-1);sh=cv2.resize(cv2.GaussianBlur(sh,(0,0),7),(W,H));im=cv2.multiply(im,cv2.merge([255-sh]*3),scale=1/255)
    im[y:y+h,x:x+w]=cv2.addWeighted(q,e,im[y:y+h,x:x+w],1-e,0);g=G(zoom(im,1+.006*t));capP(g,'Comment on “Russia Warned Romania… They Did the Opposite” · Terrafile');return g.out()
SCN={k[2:]:v for k,v in globals().items() if k[:2] in('m_','i_') and callable(v)}
DUR=dict(hook=6.6,dark=9.5,lutsk=10.5,hit=5.7,night=6.5,link=9.8,limit=10.75,switch=6.4,nine=11.7,six=7.6,bars=5.,near=4.8,rusoff=6.4,launch=7.5,fall=5.2,num=3.9,fast=4.4,domino=12.1,pellets=9.4,occ=10.,early=11.2,korio=6.3,three=4.6,eighty=4.5,sign=5.5,conn=4.9,brov=9.3,rom=6.3,com=8.8)
