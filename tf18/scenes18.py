"""Terrafile 18 maps and object scenes. MAP TEXT = LOCKED STYLE: place names only with name(), printed on the ground, when the voice says them; one big number at most."""
import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from lib18 import *
sprite=M.sprite
RB=(50,50,255);YB=(60,200,255);BB=(255,170,70);GN=(.35,.80,.55)
GAL=(28.045,45.437);CROSS=(28.235,45.432);IZM=(28.835,45.345);REN=(28.29,45.456);PLA=(28.822,45.302);SUL=(29.66,45.155);ANC=(29.80,45.062);PAD=(27.12,44.83);CIU=(27.27,45.80);TB_=(27.90,45.87);VUL=(28.40,45.68);SNA=(30.204,45.255);PLT=(30.45,44.02);CRIM=(33.3,45.25)
IMGS={}
def pic(n):
    if n not in IMGS:IMGS[n]=cv2.imread(M.PN+n+'.jpg')
    return IMGS[n]
def zoom(im,s,cx=W/2,cy=H/2,dx=0,dy=0):return cv2.warpAffine(im,np.float64([[s,0,cx*(1-s)+dx],[0,s,cy*(1-s)+dy]]),(W,H),flags=cv2.INTER_LINEAR)
def tone(im,b,g,r):return cv2.merge([cv2.convertScaleAbs(c,alpha=k) for c,k in zip(cv2.split(im),(b,g,r))])
def lerp(a,b,k):return cv2.addWeighted(a,1-k,b,k,0) if 0<k<1 else (b if k>=1 else a)
def boom(im,q,h,R=150):
    """explosion light: added, no hard discs"""
    if h<0 or h>1.6:return im
    ov=np.zeros((H//4,W//4,3),np.float32);yy,xx=np.mgrid[0:H//4,0:W//4].astype(np.float32);d=np.hypot(xx-q[0]/4,yy-q[1]/4)/(R/4)
    k=(1-cl(h/1.6))**1.5;r1=.25+.75*eo(h/.5);f=np.exp(-(d/r1)**2*2.2)*k;ov[...,2]=f*330;ov[...,1]=f*190*(1-.5*cl(h/.8));ov[...,0]=f*90*(1-cl(h/.35))
    return cv2.add(im,cv2.resize(np.clip(ov,0,255).astype(np.uint8),(W,H),interpolation=cv2.INTER_CUBIC))
_FN=None
def fire(t,w,h,seed=0):
    """procedural flames, brightest at the bottom, BGR uint8"""
    global _FN
    if _FN is None:
        R=np.random.default_rng(5);_FN=[cv2.resize(R.random((n*2,n)).astype(np.float32),(256,592),interpolation=cv2.INTER_CUBIC) for n in(6,13,29)];kk=np.linspace(0,1,80,dtype=np.float32)[:,None];_FN=[np.vstack([f[512:592]*(1-kk)+f[:80]*kk,f[80:512]]) for f in _FN]
        _FN=[np.vstack([f,f[:300]]) for f in _FN]
    o=0
    for f,k,v in zip(_FN,(.55,.32,.2),(150,230,330)):s=int((t*v+seed*61)%512);o=o+k*f[s:s+256]
    y=np.linspace(0,1,256)[:,None];v=np.clip((o-.52+.62*y)*1.9,0,1);im=np.dstack([np.clip(v*2.2-1.35,0,1)*190,np.clip(v*1.55-.35,0,1)*225,np.clip(v*2.3,0,1)*255]).astype(np.uint8)
    return cv2.resize(im,(w,h),interpolation=cv2.INTER_CUBIC)
def drone(im,q,rot,h=110,a=1,n='geran'):return obj(im,n,q[0],q[1],h,rot,a,(18,34),1.)
def trail(im,p,k,col=RB,w=6):return glow(im,p,col,k,w)
def along(p,k):return M_at(p,k)
def M_at(p,f):
    d=np.r_[0,np.cumsum(np.hypot(*np.diff(p,axis=0).T))];L=d[-1]*min(max(f,0),1);i=max(min(np.searchsorted(d,L),len(p)-1),1);k=(L-d[i-1])/max(d[i]-d[i-1],1e-6);v=p[i]-p[i-1];return p[i-1]+v*k,math.degrees(math.atan2(v[0],-v[1]))
def ring(im,q,R,t,col=(70,70,255),a=1):
    if a<=0:return im
    g=np.zeros((H//2,W//2,3),np.uint8)
    for j in range(2):k=((t*.55+j/2)%1);cv2.circle(g,(int(q[0]*4),int(q[1]*4)),int(R*(.35+.65*k)*4),tuple(int(c*(1-k)*a) for c in col),3,cv2.LINE_AA,shift=3)
    cv2.circle(g,(int(q[0]*4),int(q[1]*4)),int(R*.35*4),tuple(int(c*a) for c in col),2,cv2.LINE_AA,shift=3);return cv2.add(im,cv2.resize(cv2.addWeighted(g,1,cv2.GaussianBlur(g,(0,0),5),1.3,0),(W,H)))
def night(im):return tone(im,.62,.50,.42)
# ------------------------------------------------------------------ list, paper
def plist(t,rows,s=1.0,pen=1):
    """rows = [(text, y slot 0..3, alpha, red ring)] on the sheet of paper"""
    im=pic('paper');g=G(im);c=g.c
    for tx,sl,a,rk in rows:
        y=330+sl*150;c.select_font_face('OswaldHL700');c.set_font_size(96);e=c.text_extents(tx);x=960
        if a>0:c.set_source_rgba(.10,.11,.15,a);c.move_to(x-e[4]/2,y+34);c.show_text(tx)
        if rk>0:
            th=np.linspace(-2.6,-2.6+6.6*rk,60);P=np.stack([x+(e[4]/2+60)*np.cos(th)*(1+.02*np.sin(3*th)),y+78*np.sin(th)*(1+.05*np.cos(2*th))],1);path(c,P);c.set_source_rgba(.82,.10,.09,.92);c.set_line_width(9);c.stroke()
    im=g.out();return zoom(im,s*(1.10+.010*t),960,500)
def i_list(t,d):   # 3.9 ; places 5 ; Poland 8.2 ; Romania 10.1 -11.4
    return fin(plist(t,[('POLAND',.5,eo((t-4.2)/.3),0),('ROMANIA',1.9,eo((t-6.1)/.3),eio((t-6.5)/.7))]),0).out()
def i_top(t,d):   # 85.4 ; top of the list 87.5 -88.7
    k=eio((t-2.0)/.8);R=[('—',i+(1 if i<3 else 0)*k*.0,.25,0) for i in range(3)];return fin(plist(t,[('· · ·',0+1*k,.35,0),('· · ·',1+1*k,.35,0),('· · ·',2+1*k,.35,0),('ROMANIA',3-3*k,1,eio((t-2.8)/.6))]),0).out()
def i_money(t,d):   # 16.3 fifty-six 16.3 ; missiles 18.3 ; for Ukraine 19.2 -20.2
    im=pic('paper');g=G(im);c=g.c;a=eo((t-.1)/.3);c.select_font_face('OswaldHL700')
    for tx,sz,y in(('€56',190,440),('MILLION',118,590)):c.set_font_size(sz);e=c.text_extents(tx);c.set_source_rgba(.10,.11,.15,a);c.move_to(960-e[4]/2,y);c.show_text(tx)
    return fin(zoom(g.out(),1.16+.012*t,960,480),0).out()
def i_sign(t,d):   # signature 504.6 ; radar agreement 506.6 -514
    im=pic('paper');g=G(im);c=g.c;c.set_source_rgba(.55,.56,.58,.9)
    for i in range(7):c.rectangle(740,210+i*58,(440,430,445,410,440,436,260)[i],12);c.fill()
    c.set_source_rgba(.15,.16,.2,1);c.rectangle(740,820,440,5);c.fill();g=G(obj(g.out(),'radar',1090,690,170,0,.95,(6,10),1.));bigL(g,'?',850,760,t-3.6,150,None,(.92,.18,.14));return fin(zoom(g.out(),1.10+.010*t,960,520),0).out()
# ------------------------------------------------------------------ the door
D0=np.float32([[918,205],[1205,205],[1205,836],[918,836]])
_DK=None
def i_door(t,d):   # 27.0 ; son woke up 29.0 ; opened the door 30.2 ; only fire 33.4 -35
    global _DK
    B=pic('doorbg');k=eio((t-3.3)/1.5);fl=.90+.10*math.sin(t*9)+.05*math.sin(t*23+1)
    if _DK is None:
        m=np.zeros((H,W),np.uint8);cv2.fillConvexPoly(m,np.int32(D0),255);_DK=m
    lo=cv2.convertScaleAbs(B,alpha=(.55+.55*eo(t/2.5))*fl+.35*k)
    if k>0:
        f=fire(t,300,640);inner=np.zeros_like(B);inner[200:840,912:1212]=f;inner=cv2.add(inner,cv2.merge([np.uint8(_DK*.05),np.uint8(_DK*.20),np.uint8(_DK*.45)]))
        m3=cv2.merge([cv2.GaussianBlur(_DK,(0,0),1.2)]*3);im=cv2.add(cv2.multiply(inner,m3,scale=1/255),cv2.multiply(lo,255-m3,scale=1/255))
        w=287*(1-k)**1.0;w=max(w,18);e=70*math.sin(k*1.57);q=np.float32([[918,205],[918+w,205+e*.55],[918+w,836-e*.55],[918,836]]);H_=cv2.getPerspectiveTransform(D0,q);dr=cv2.warpPerspective(cv2.convertScaleAbs(B,alpha=.75*(1-.55*k)),H_,(W,H));dm=cv2.warpPerspective(_DK,H_,(W,H));dm=cv2.merge([dm]*3);im=cv2.add(cv2.multiply(dr,dm,scale=1/255),cv2.multiply(im,255-dm,scale=1/255))
        gl=np.zeros((H//8,W//8,3),np.uint8);cv2.rectangle(gl,(114,26),(151,104),(int(18*k*fl),int(80*k*fl),int(170*k*fl)),-1);cv2.fillConvexPoly(gl,np.int32([[114,104],[151,104],[190,135],[84,135]]),(int(8*k*fl),int(52*k*fl),int(120*k*fl)));im=cv2.add(im,cv2.resize(cv2.GaussianBlur(gl,(0,0),16),(W,H),interpolation=cv2.INTER_CUBIC))
    else:im=lo
    return zoom(im,1.0+.028*t,1062,520)
# ------------------------------------------------------------------ phone alert
def i_alert(t,d):   # 107.9 buzz 109.9 ; drone from the border 111.3 -113.7
    im=base();sh=7*math.sin(t*95)*(1 if .9<t<2.6 or 3.6<t<4.6 else 0);h=990;x,y=W/2+sh,H/2+10;im=obj(im,'phone',x,y,h,1.5,1,(26,34),1.)
    if 'al' not in IMGS:a=cv2.imread(os.path.join(M.PN,'alert.jpg'));IMGS['al']=np.dstack([a,np.full(a.shape[:2],255,np.uint8)])
    a=IMGS['al'];b=eo((t-.9)/.25);wv=h*458/1020*.93;hv=h*.955;r=math.radians(1.5);R=np.array([[math.cos(r),-math.sin(r)],[math.sin(r),math.cos(r)]]);q=np.array([[-wv/2,-hv/2],[wv/2,-hv/2],[wv/2,hv/2],[-wv/2,hv/2]])@R.T+[x,y]
    im=over(im,a,np.float32([[0,0],[a.shape[1],0],[a.shape[1],a.shape[0]],[0,a.shape[0]]]),np.float32(q),b);g=fin(zoom(im,1+.012*t),0);capP(g,'RO-ALERT warning on a phone in Romania, 15 December 2026');return g.out()
# ------------------------------------------------------------------ the building
WIN={10:[(750,215,797,262),(838,218,888,270),(725,210,745,260)],9:[(608,308,643,350),(667,312,700,352)],7:[(500,488,573,540),(458,484,484,536)]}
_BL={}
def bldg(x,y,h,lit={},fr=0,t=0,night_=True):
    """night picture of the block with lit windows; x,y = centre. returns image and a function sprite->screen"""
    im=base();b=sprite('block');bh,bw=b.shape[:2];s=h/bh;kq=tuple(sorted((k,round(v,2)) for k,v in lit.items()))
    c=b[...,:3].astype(np.float32)*np.array([.36,.30,.25],np.float32)
    for f,v in lit.items():
        if v<=0:continue
        m=np.zeros((bh,bw),np.float32)
        for a in WIN[f]:cv2.rectangle(m,a[:2],a[2:],1,-1)
        gl=cv2.GaussianBlur(m,(0,0),14)[...,None]*.55*v;m=cv2.GaussianBlur(m,(0,0),1.5)[...,None]*v;c=c*(1-m*.75)+m*(b[...,:3]*.35+np.array([95,190,250],np.float32)*.75)+gl*np.array([25,70,110],np.float32)
    B=np.dstack([np.clip(c,0,255).astype(np.uint8),b[...,3]]);M.SP['blockN']=B;M.SP.pop(('blockN','s'),None)
    im=over(im,B,np.float32([[0,0],[bw,0],[bw,bh],[0,bh]]),np.float32([[x-bw*s/2,y-bh*s/2],[x+bw*s/2,y-bh*s/2],[x+bw*s/2,y+bh*s/2],[x-bw*s/2,y+bh*s/2]]),1)
    return im,lambda u,v:np.array([x+(u-bw/2)*s,y+(v-bh/2)*s])
def i_seven(t,d):   # 113.8 ; seventh floor 114.2 ; balcony door 121 ; he didn't open it 124.2
    z=1.0+1.05*eio((t-.5)/2.2)+.02*t;im,f=bldg(W/2,H/2+30,980,{7:eo((t-.7)/.3)});q=f(520,500);return fin(zoom(im,z,q[0],q[1],(W/2-q[0])*min(1,(z-1)*.8)),0).out()
ROOF=(870,45)
def flames(im,q,w,h,t,a=1):
    f=fire(t,int(w),int(h));y0=int(q[1]-h);x0=int(q[0]-w/2);yy,xx=np.mgrid[0:int(h),0:int(w)];v_=yy/h;wob=.05*np.sin(v_*9+t*7)+.03*np.sin(v_*21-t*11);e=np.clip(1-np.abs(xx/w-.5+wob*(1-v_))*2/(.30+.70*v_**.8),0,1)**.8*np.clip(v_*2.2-.08,0,1)*np.clip((1-v_)*14,0,1)*a;f=(f*e[...,None]).astype(np.uint8);X0,Y0=max(x0,0),max(y0,0);X1,Y1=min(x0+int(w),W),min(y0+int(h),H)
    if X1>X0 and Y1>Y0:im[Y0:Y1,X0:X1]=cv2.add(im[Y0:Y1,X0:X1],f[Y0-y0:Y1-y0,X0-x0:X1-x0])
    return im
def i_hit(t,d):   # 131.0 ninth floor ; engine 133.5 three seconds ; hit 137.3 -138.9
    im,f=bldg(W/2+60,H/2+130,900,{7:1,9:eo((t-.4)/.3)});q=f(870,60);k=cl((t-2.4)/3.9);h=t-6.3;A=np.array([-250,60.]);p=A+(q-A)*np.array([k,k**1.7])
    if h<0 and k>0:im=drone(im,p,112+20*k,190)
    im=boom(im,q,h,620)
    if h>.05:im=flames(im,q+np.array([0,25]),330,300,t,eo((h-.05)/.5))
    sh=14*math.exp(-3*h)*math.sin(h*60) if h>0 else 0;return fin(zoom(im,1.02+.008*t,W/2,H/2,sh,sh*.6),0).out()
def shaft(im,f,k,col=(60,200,255)):
    """the lift shaft, lit from the roof down to k"""
    if k<=0:return im
    a=[f(770,60),f(900,60),f(900,60+(800)*k),f(770,60+800*k)];ov=im.copy();cv2.fillConvexPoly(ov,np.int32(np.array(a)*16),col,cv2.LINE_AA,shift=4);im=cv2.addWeighted(ov,.30,im,.70,0);return glow(im,np.array([a[3],a[0],a[1],a[2]]),col,1,5)
def i_lift(t,d):   # 172.4 lift 174.2 ; hit the lift shaft 175.6 ; swallowed the blast 178 -180
    im,f=bldg(W/2,H/2+90,940,{});q=f(835,60);im=shaft(im,f,eio((t-1.2)/1.0));h=t-3.4;k=cl((t-1.6)/1.8);A=np.array([-200,-40.])
    if h<0 and k>0:im=drone(im,A+(q-A)*np.array([k,k**1.7]),112+20*k,180)
    if h>0:
        im=boom(im,q,h,420);u=eo(h/1.6);p=f(835,60+760*u);z=np.zeros((H//4,W//4,3),np.uint8);cv2.line(z,tuple(np.int32(q/4)),tuple(np.int32(p/4)),(20,int(120*(1-.4*u)),int(255*(1-.35*u))),int(26*(1-.55*u)),cv2.LINE_AA);im=cv2.add(im,cv2.resize(cv2.GaussianBlur(z,(0,0),5),(W,H)));im=flames(im,q+np.array([0,20]),240,210,t,eo(h/.5))
    return fin(zoom(im,1.0+.012*t),0).out()
def i_side(t,d):   # 187.6 from the side 188.9 ; destroyed a whole floor 191 -193.2
    im,f=bldg(W/2+40,H/2+60,960,{});h=t-2.9;q=f(20,300);k=cl((t-.6)/2.3);A=np.array([-260,180.])
    if h<0 and k>0:im=drone(im,A+(q-A)*k,92,200)
    if h>0:
        im=boom(im,q,h,480);u=eo((h-.1)/1.1);P=[f(18,275),f(18+1067*min(u*1.25,1),275+82*min(u*1.25,1)),f(18+1067*min(u*1.25,1),355+92*min(u*1.25,1)),f(18,355)];ov=im.copy();cv2.fillConvexPoly(ov,np.int32(np.array(P)*16),(40,60,255),cv2.LINE_AA,shift=4);im=cv2.addWeighted(ov,.55,im,.45,0)
        if u>.8:
            v=cl((u-.8)/.2);P=[f(1085,357),f(1085+225*v,357-30*v),f(1085+225*v,447-38*v),f(1085,447)];ov=im.copy();cv2.fillConvexPoly(ov,np.int32(np.array(P)*16),(30,45,220),cv2.LINE_AA,shift=4);im=cv2.addWeighted(ov,.55,im,.45,0)
    return fin(zoom(im,1.0+.012*t),0).out()
# ------------------------------------------------------------------ the radar in the snow
_RB=None
def i_radar(t,d):   # 203.7 ; sees the missile 206.5 ; top of the list 209.4 ; yes or no 212.7
    global _RB
    B=pic('radarbg')
    if _RB is None:
        h=cv2.cvtColor(B,cv2.COLOR_BGR2HSV);m=(((h[...,0]>165)|(h[...,0]<6))&(h[...,1]>110)).astype(np.uint8)*255;m[:560]=0;m=cv2.GaussianBlur(cv2.dilate(m,np.ones((25,25),np.uint8)),(0,0),12)[...,None]/255.;g=cv2.cvtColor(B,cv2.COLOR_BGR2GRAY);cold=np.dstack([g*.98,g*.76,g*.62]);cold=np.minimum(cold,np.array([150,118,96]));_RB=(B*(1-m)+cold*m).astype(np.uint8)
    im=lerp(_RB,B,eo((t-5.4)/.6));k=cl((t-1.6)/11);p=np.array([1990-900*k,90+110*k]);im=obj(im,'ball',p[0],p[1],46,180-7,eo((t-1.6)/.4),None,1.) if t>1.6 else im
    if t>2.5:
        a=.30*eo((t-2.5)/.5)*(.75+.25*math.sin(t*5));ov=im.copy();cv2.fillConvexPoly(ov,np.int32([(780,400),(p[0]-10,p[1]-70),(p[0]+40,p[1]+90)]),(255,205,120));im=cv2.addWeighted(ov,a,im,1-a,0)
    return zoom(im,1.0+.006*t,776,520)
def i_gun(t,d):   # 282.4 radar gives you ; not a bigger gun 284.9 ; time 286.5 -287.3
    im=base();k=eo((t-2.4)/.4);im=obj(im,'radar',1330,560,720,0,eo((t-.2)/.4),(16,24),1.);im=obj(im,'gepard',560,560,800,0,eo((t-1.9)/.3)*(1-.72*eo((t-3.4)/.4)),(20,28),1.);return fin(zoom(im,1+.012*t),0).out()
# ------------------------------------------------------------------ maps
def pins(g,L):
    for q,t,c in L:pin(g,q[0],q[1],t,c)
RAD=[(16.4,54.2),(22.9,53.7),(26.3,47.6),(28.2,44.35),(18.4,52.0),(21.8,51.0),(22.6,47.1),(23.8,44.3),(19.6,50.2),(21.6,45.6)]
def m_radars(t,d):   # 47.2 ; Poland 48.7 ; Romania 49.4 ; see a missile 52.5-55.6 ; four 57 ; ten 59 ; nothing signed 60 -61.6
    c=push(t,d,(24,49.5,4.9),(25.5,49.3,5.25),1.4);im=ground(c);im=country(im,c,'PL',eo((t-1.3)/.35),.62);im=country(im,c,'RO',eo((t-2.0)/.35),.62);im=name(im,c,'POLAND',19.3,51.9,470,eo((t-1.3)/.3));im=name(im,c,'ROMANIA',24.1,45.9,330,eo((t-2.0)/.3))
    un=eo((t-12.7)/.5)
    mis=arc((41.5,54.5),(31.2,50.3),60,.22);P=c.pts(mis);k=cl((t-5.0)/6.2)
    if t>5.0:
        im=glow(im,P,RB,k,5,.9);q,r=M_at(P,k);im=obj(im,'ball',q[0],q[1],30,r-90,1,(8,16),1.)
        for i in(1,2):
            z=c.pt(*RAD[i]);a=.22*eo((t-6)/.5)*(1-un);ov=im.copy();cv2.fillConvexPoly(ov,np.int32([z,q+np.array([-8,-46]),q+np.array([8,46])]),(255,200,110));im=cv2.addWeighted(ov,a,im,1-a,0)
    for i,(lo,la) in enumerate(RAD):
        t0=3.4+.35*i if i<4 else 11.4+.12*(i-4);a=eo((t-t0)/.3)*(1-.55*un)*(1 if i<4 else .8)
        if a>0:q=c.pt(lo,la);im=obj(im,'radar',q[0],q[1]-26,104 if i<4 else 84,0,a,(8,6),1.)
    return fin(im).out()
def m_strike(t,d):   # 67.9 if NATO attacks ; first strikes 71 ; those radars 73.4 ; Polish 75.4 Romanian 76.4 -78.3
    c=push(t,d,(24.5,49.3,5.2),(23.6,49.2,5.45),1.6);im=ground(c);im=country(im,c,'PL',eo((t-7.4)/.35),.62);im=country(im,c,'RO',eo((t-8.3)/.35),.62);im=name(im,c,'POLAND',19.3,51.9,470,eo((t-7.4)/.3));im=name(im,c,'ROMANIA',24.1,45.9,330,eo((t-8.3)/.3))
    for i,(lo,la) in enumerate(RAD[:4]):
        q=c.pt(lo,la);im=ring(im,(q[0],q[1]),92,t,(60,60,255),eo((t-3.4-.35*i)/.4));im=obj(im,'radar',q[0],q[1]-24,104,0,1,(8,6),1.)
    return fin(im).out()
def m_galati(t,d):   # 90.8 Romania 91 ; Galati 95.3 ; Danube 99.8 ; Ukraine a few miles 101.4 -104.2
    c=fly(t,d,(25.2,45.9,6.3),(28.13,45.43,10.6),2.6,2.4,.12);im=ground(c);a=eo(t/.4)*(1-eo((t-3.0)/.9));im=country(im,c,'RO',a,.6);im=name(im,c,'ROMANIA',25.0,45.95,430,a);im=name(im,c,'GALAȚI',28.02,45.462,9.5,eo((t-4.9)/.3));im=name(im,c,'UKRAINE',28.42,45.425,10,eo((t-10.4)/.3))
    if t>8.6:
        B=np.array(BUA);im=glow(im,c.pts(B),YB,eio((t-10.0)/1.2),4)
    g=fin(im);pin(g,*c.pt(*GAL),t-4.9,RD);return g.out()
def _bua():
    S={(round(x,5),round(y,5)) for r in CT_('UA') for x,y in r};best=[]
    for r in CT_('RO'):
        r=[tuple(p) for p in r];n=len(r);ok=[(round(x,5),round(y,5)) in S and y<45.7 and x>28 for x,y in r];run=[];gap=0
        for k in range(2*n):
            if ok[k%n]:run.append(r[k%n]);gap=0
            else:
                gap+=1
                if gap>3:
                    if len(run)>len(best):best=run
                    run=[]
            if len(run)>=n:break
        if len(run)>len(best):best=run
    return best
CT_=lambda k:M.CT[k]
BUA=_bua()
PTH=[(28.40,45.475),(28.31,45.448),CROSS,(28.16,45.418),(28.09,45.424),GAL]
def curve(P,n=80):
    P=np.array(P,float);u=np.linspace(0,len(P)-1,n);from numpy import interp;x=np.interp(u,range(len(P)),P[:,0]);y=np.interp(u,range(len(P)),P[:,1]);k=np.ones(9)/9;f=lambda v:np.convolve(np.pad(v,4,mode='edge'),k,'valid');return np.stack([f(x),f(y)],1)
def m_four(t,d):   # 231.6 ; at 1:52 233.3 ; crossed 236 ; 1:56 237.2 ; disappeared 239 ; four minutes 241.1 -243
    c=push(t,d,(28.20,45.44,10.7),(28.19,45.435,11.35),1.6);im=night(ground(c));im=glow(im,c.pts(np.array(BUA)),YB,1,3,.75);im=name(im,c,'UKRAINE',28.335,45.485,6.5,.85*eo(t/.4));im=name(im,c,'GALAȚI',28.045,45.462,6,eo(t/.4));p=c.pts(curve(PTH));k=.05+.37*cl(t/4.0)+.50*cl((t-4.0)/3.4);im=glow(im,p,RB,k,6);q,r=M_at(p,k)
    if t<7.4:im=drone(im,q,r,120)
    g=fin(im);n='1:52' if t<5.6 else '1:56'
    if t<9.3:bigL(g,n,W/2,H*.86,t-(1.9 if t<5.6 else 5.7),150,None,(1,1,1))
    bigL(g,'4 MINUTES',W/2,H*.86,t-9.5,160,None,YL);capP(g,'Route: approximate');return g.out()
def m_law(t,d):   # 243.0 ; a law 245 ; may not fire if it could fly on into Ukraine 246.3-251.6 ; river 254.6 ; city asleep 255.4 -261.6
    c=push(t,d,(28.19,45.435,11.2),(28.17,45.435,11.45),1.6);im=night(ground(c))
    u=eo((t-6.0)/.6)
    if u>0:
        z=np.zeros((H,W),np.uint8);cv2.fillPoly(z,[np.int32(np.clip(c.pts(p),-30000,30000)*16) for p in M.CT['UA'] if len(p)>60 and min(q[0] for q in p)<28.5],255,cv2.LINE_AA,shift=4);rd_=np.zeros_like(im);rd_[:]=(30,30,190);a=cv2.merge([cv2.convertScaleAbs(z,alpha=.42*u)]*3);im=cv2.add(cv2.multiply(rd_,a,scale=1/255),cv2.multiply(im,255-a,scale=1/255))
    im=glow(im,c.pts(np.array(BUA)),(60,60,255) if u>.1 else YB,1,5,.9);im=name(im,c,'UKRAINE',28.32,45.485,6.5,eo((t-7.4)/.3))
    v=eo((t-12.3)/.6);q0=c.pt(28.045,45.44)
    if v>0:gl=np.zeros((H//8,W//8,3),np.uint8);cv2.ellipse(gl,(int(q0[0]/8),int(q0[1]/8)),(34,26),0,0,360,(int(60*v),int(150*v),int(230*v)),-1);im=cv2.add(im,cv2.resize(cv2.GaussianBlur(gl,(0,0),9),(W,H)))
    im=name(im,c,'GALAȚI',28.045,45.462,6,eo((t-12.3)/.3));dq=np.array(c.pt(28.19,45.424));im=drone(im,dq+np.array([-14*t,0]),268,110);f=np.array(c.pt(28.15,45.375))+np.array([-5*t,-3*t]);im=obj(im,'f16',f[0],f[1],170,22,1,(24,44),1.)
    g=fin(im);k=eio((t-3.4)/1.0)
    if k>0 and t<12.0:
        a=np.array([f[0]+30,f[1]-80]);e=np.array(c.pt(28.29,45.47));p=np.stack([a+(e-a)*s for s in np.linspace(0,1,40)]);cc=g.c
        for i in range(0,int(39*k),2):cc.new_path();cc.move_to(*p[i]);cc.line_to(*p[i+1]);cc.set_source_rgba(1,.85,.8,.95);cc.set_line_width(5);cc.stroke()
        s=cl((t-6.0)/.3)
        if s>0:
            m_=p[22]
            for sg in(1,-1):cc.new_path();cc.move_to(m_[0]-30*s,m_[1]-30*sg*s);cc.line_to(m_[0]+30*s,m_[1]+30*sg*s);cc.set_source_rgb(1,.2,.16);cc.set_line_width(12);cc.stroke()
    return g.out()
FLD=[(27.00,44.862),(27.07,44.862),(27.14,44.862),(27.00,44.812),(27.07,44.812),(27.14,44.812)]
def i_land(t,d):   # 262.0 guns 263.2 ; at peace 268.6 ; land belongs to people 271.4 ; owner said no 273.9 ; nothing there 275.6 -277
    c=Cam(27.07,44.837,11.75+.012*t);im=ground(c)
    for i,(lo,la) in enumerate(FLD):
        no=i in(1,3,5);k=eo((t-9.3-i*.08)/.3);r=eo((t-11.9-i*.15)/.35) if no else 0;q=c.pts([(lo-.031,la+.021),(lo+.031,la+.021),(lo+.031,la-.021),(lo-.031,la-.021)])
        if k>0:
            col=(60,60,235) if r>.3 else (235,235,235);im=glow(im,np.vstack([q,q[:1]]),col,k,4,.9)
            if r>0:ov=im.copy();cv2.fillConvexPoly(ov,np.int32(q*16),(40,40,200),cv2.LINE_AA,shift=4);im=cv2.addWeighted(ov,.32*r,im,1-.32*r,0)
        m_=c.pt(lo,la);im=land(im,m_,t-.6-i*.14,1-eo((t-13.3-i*.12)/.4) if no else 1)
    return fin(im).out()
def land(im,q,k,a):
    if k<=0:return im
    e=eo(k/.35);return obj(im,'gepard',q[0],q[1]-60*(1-e),235*(1.1-.1*e),0,min(e*1.4,1)*a,(14,20),1.)
def swarm(im,c,A,B,n,t,sp,seed=1,h=58,spread=.35):
    R=np.random.default_rng(seed)
    for i in range(n):
        o=R.uniform(-1,1,2)*np.array([spread,spread*.6]);k=((t*sp+R.uniform(0,1))%1);a=np.array(A)+o;b=np.array(B)+o*.18;pa=np.array(c.pt(*a));pb=np.array(c.pt(*b));q=pa+(pb-pa)*k;r=math.degrees(math.atan2(pb[0]-pa[0],-(pb[1]-pa[1])));im=drone(im,q,r,h,min(cl(k/.12),1-cl((k-.93)/.07)))
    return im
def m_river(t,d):   # 324.6 ; that night attacking Ukraine 326.6 ; other side of the river 329.4 -331
    c=push(t,d,(28.7,45.35,8.9),(28.60,45.38,9.45),1.4);im=night(ground(c));im=country(im,c,'UA',.8*eo((t-1.4)/.4),.42);im=name(im,c,'UKRAINE',28.85,45.62,44,eo((t-2.0)/.3));im=swarm(im,c,(30.2,45.55),(28.95,45.37),7,t,.20,3);p=c.pts(np.array([(29.6,45.62),(28.9,45.55),(28.45,45.48),(28.235,45.432),GAL]));k=eio((t-1.0)/4.6);im=glow(im,p,RB,k,5);q,r=M_at(p,k);im=drone(im,q,r,84);im=name(im,c,'GALAȚI',28.02,45.475,16,eo((t-4.4)/.3));return fin(im).out()
DP=[(29.9,45.35),(29.2,45.18),(28.3,45.02),(27.6,44.90),PAD]
def m_deep(t,d):   # 359.2 ; deep into the country 361 ; Italian fighter 363.4 ; fired first 365.4 ; missed 367.3 ; F-16 369 moved in 371
    c=push(t,d,(28.3,45.0,7.6),(27.95,44.98,8.35),1.8);im=ground(c);im=name(im,c,'ROMANIA',27.25,45.35,110,eo((t-.8)/.3));p=c.pts(curve(DP));k=.05+.72*cl(t/10.8);im=glow(im,p,RB,k,6);q,r=M_at(p,k);im=drone(im,q,r,120)
    e=eo((t-3.6)/1.2);b=np.array([q[0]+330-e*70,q[1]+190-e*30]);a=eo((t-3.6)/.3);x=eo((t-9.0)/1.0)
    im=obj(im,'euro',b[0]+500*x,b[1]+260*x,190,-62+40*x,a*(1-x),(26,48),1.)
    if 6.2<t<8.6:
        h=(t-6.2)/1.5;s=b+(q+np.array([-60,120])-b)*min(h*1.25,1.45);im=glow(im,np.array([b,s]),(210,225,255),1,3,.8*(1-cl((h-1.1)/.4)))
    y=eo((t-9.6)/1.4);im=obj(im,'f16',q[0]+330+500*(1-y),q[1]+90+330*(1-y),200,-72,eo((t-9.6)/.3),(26,48),1.) if t>9.6 else im
    g=fin(im);capP(g,'Route: approximate');return g.out()
def m_fire(t,d):   # 387.8 two minutes past eleven ; he fired 390.0 ; first drone ever 391.2 -394.4
    c=Cam(27.13,44.832,11.55+.02*t);im=ground(c);hx=np.array([W*.40,H*.43]);v=t-2.5;q=hx+np.array([130,-10])*max(-v,0)*np.array([1.,1.]);b=q+np.array([520,150])
    if v<0:im=drone(im,q,266,190)
    if -.7<v<0:s=b+(q-b)*cl((v+.7)/.7);im=glow(im,np.array([b+(s-b)*.0+np.array([-60,-20]),s]),(210,230,255),1,4)
    im=obj(im,'f16',b[0]-(60*max(v,0)),b[1]-(26*max(v,0)),300,-74,1,(34,60),1.);im=boom(im,hx,v,420)
    if v>0:
        R=np.random.default_rng(3)
        for i in range(7):
            u=R.uniform(-1,1,2)*np.array([150,110])*eo(v/1.2);im=drone(im,hx+u+np.array([0,60*v]),R.uniform(0,360)+v*200,34,(1-cl((v-1.2)/1.0)))
    g=fin(im);bigL(g,'11:02',W/2,H*.86,t-.3,160,None,YL);return g.out()
def i_three(t,d):   # 394.6 next day second one 396.4 ; third 399.2 fell into the sea -400.4
    im=base()
    for i,t0 in enumerate((-3,1.7,4.7)):
        x=W/2+(i-1)*560;y=H/2;h=t-t0
        if h<0:im=drone(im,(x,y),0,390)
        else:
            sp=M.SP.setdefault('geranD',np.dstack([(sprite('geran')[...,:3]*.33).astype(np.uint8),sprite('geran')[...,3]]));im=obj(im,'geranD',x,y+20*eo(h),390,9*eo(h),1,(10,12),1.);im=boom(im,(x,y),h,330)
    g=fin(zoom(im,1+.012*t),0);c=g.c
    for i,t0 in enumerate((-3,1.7,4.7)):
        k=eo((t-t0-.15)/.25);x=W/2+(i-1)*560
        if k>0:
            for s in(1,-1):c.new_path();c.move_to(x-110*k,H/2-110*s*k);c.line_to(x+110*k,H/2+110*s*k);c.set_source_rgba(1,.2,.16,.95);c.set_line_width(20);c.stroke()
    return g.out()
LP=[(28.62,45.66),VUL,(28.15,45.78),TB_]
def m_lost(t,d):   # 424.8 lost a drone 425.8 ; not far from the border 427.4 ; helicopter 429.1-431.6 ; alarm over 431.7 -433
    c=push(t,d,(28.0,45.75,8.6),(27.85,45.80,9.0),1.4);im=ground(c);im=glow(im,c.pts(np.array([p for p in M.border('RO','MD') if 45.3<p[1]<46.6])),YB,1,3,.8);p=c.pts(curve(LP));k=eio(t/1.6);im=glow(im,p,RB,k,6);q,r=M_at(p,k)
    if t<1.75:im=drone(im,q,r,120)
    else:im=ring(im,q,190,t-1.75,(150,210,255),.8*(1-eo((t-6.9)/.5)))
    g=fin(im);bigL(g,'?',q[0],q[1]-10,t-1.8,170,None,(1,1,1));capP(g,'Route: approximate');return g.out()
def i_tree(t,d):   # 437.7 ; walnut tree 439.4 ; kennel 441 ; wings smashed 442.6 ; five metres 443.7-445 ; almost five hours 447.4 -449
    im=base();g=np.linspace(0,1,H-850)[:,None,None];im[850:]=np.clip(im[850:]*.6+np.array([26,46,40])*(1.1-.5*g),0,255).astype(np.uint8);
    g_=G(im);c=g_.c;path(c,[(1330,900),(1330,610),(1800,610),(1800,900)],True);c.set_source_rgb(.30,.33,.38);c.fill();path(c,[(1290,622),(1565,430),(1840,622)],True);c.set_source_rgb(.36,.20,.17);c.fill()
    for x_ in(1390,1640):c.rectangle(x_,680,100,95);c.set_source_rgb(.98,.80,.45);c.fill();c.rectangle(x_+47,680,6,95);c.rectangle(x_,724,100,6);c.set_source_rgb(.25,.27,.31);c.fill()
    c.rectangle(1525,700,78,200);c.set_source_rgb(.20,.17,.15);c.fill();im=g_.out();x,y=690,H*.46;im=obj(im,'tree',x,y+34,860,0,1,(10,8),1.);k=eo((t-1.6)/.5);q=np.array([x+70,y-60-260*(1-k)]);im=obj(im,'geran',q[0],q[1],300,152,k,(12,16),1.)
    if k>.2:   # leaves in front of the drone
        b=sprite('tree');n='treeF'
        if n not in M.SP:
            z=b.copy();R=np.random.default_rng(2);bh,bw=z.shape[:2];m=np.zeros((bh,bw),np.uint8)
            for i in range(26):cv2.circle(m,(int(bw*.5+R.uniform(-.06,.22)*bw),int(bh*.40+R.uniform(-.20,.17)*bh)),int(R.uniform(28,64)),255,-1)
            hv=cv2.cvtColor(z[...,:3],cv2.COLOR_BGR2HSV);m[(hv[...,1]<70)]=0;z[...,3]=cv2.min(z[...,3],cv2.GaussianBlur(m,(0,0),2));M.SP[n]=z
        im=obj(im,'treeF',x,y+34,860,0,1,None,1.)
    g=fin(zoom(im,1.02+.004*t,W/2,H*.55),0);c=g.c;u=eio((t-5.9)/.7)
    if u>0 and t<9.4:
        a,e=np.array([830,900]),np.array([1322,900]);e=a+(e-a)*u;c.new_path();c.move_to(*a);c.line_to(*e);c.set_source_rgba(1,1,1,.95);c.set_line_width(6);c.stroke()
        for z in(a,e):c.new_path();c.move_to(z[0],z[1]-22);c.line_to(z[0],z[1]+22);c.stroke()
    bigL(g,'5 METRES',1080,985,t-6.1,110,t-9.2 if t>9.2 else None);bigL(g,'~5 HOURS',W/2,985,t-9.6,130,None,YL);return g.out()
SEA=[(32.2,45.05),(31.0,45.0),(30.3,44.93),(29.95,44.90),(29.72,44.86)]
def m_sea(t,d):   # 456.0 ; early 460.3 far out over the Black Sea 462-464.4 ; jet engines 465.5 ; F-16s already waiting 467.7-470.7
    c=push(t,d,(30.6,44.9,7.1),(30.75,44.95,7.55),1.8);im=ground(c)
    for i,(dy,dl) in enumerate(((0,0),(.13,.05),(-.12,.10),(.05,.17))):
        p=c.pts(np.array(SEA)+[0,dy]);k=.02+.46*cl((t-3.8-dl*6)/11.0);im=glow(im,p,RB,k,3,.55);q,r=M_at(p,k);im=drone(im,q,r,74,eo((t-3.6-dl*3)/.4))
    im=ring(im,c.pt(31.7,45.04),230,t-4,(150,210,255),eo((t-4.0)/.4)*(1-eo((t-9.6)/.6)));im=name(im,c,'BLACK SEA',31.9,43.9,150,eo((t-7.0)/.3))
    for i in range(2):a=t*.55+i*3.14;o=np.array(c.pt(28.95,44.45));q=o+np.array([120*math.cos(a),60*math.sin(a)]);im=obj(im,'f16',q[0],q[1],120,math.degrees(math.atan2(-150*math.sin(a),-70*math.cos(a))),eo((t-11.4)/.4),(18,34),1.)
    g=fin(im);capP(g,'Positions: approximate');return g.out()
def m_shots(t,d):   # 470.8 ; at one minute to six crossed 473.9 ; one minute past, gone 477.8 ; second one 480.4 -481.4
    c=push(t,d,(29.95,44.92,8.3),(29.93,44.92,8.75),1.6);im=ground(c);L=np.array([(30.02,45.22),(30.06,45.05),(30.07,44.85),(30.00,44.60)]);im=glow(im,c.pts(L),YB,1,4,.85)
    for i,(dy,h0) in enumerate(((0,7.2),(.13,9.6))):
        p=c.pts(np.array([(30.62,44.95),(30.3,44.93),(29.95,44.90),(29.72,44.86)])+[0,dy]);k=.04+.60*cl(t/h0)-(.10 if i else 0);q,r=M_at(p,k);h=t-h0;im=glow(im,p,RB,k,4,.7)
        if h<0:im=drone(im,q,r,120)
        im=boom(im,q,h,300)
        f=q+np.array([-330,130 if i==0 else -150])+np.array([10*t,0]);im=obj(im,'f16',f[0],f[1],180,68 if i==0 else 112,1,(26,48),1.)
        if -.55<h<0:im=glow(im,np.array([f+np.array([90,-30]),f+(q-f)*cl((h+.55)/.55)]),(210,230,255),1,3)
    g=fin(im);bigL(g,'2 MINUTES',W/2,H*.87,t-7.3,140,None,YL);capP(g,'Positions and border at sea: approximate');return g.out()
def i_cmp(t,d):   # 481.4 ; a city 483.6 ; walnut tree 484.6 ; open sea 486.4 ; same army 488 ; how early 492.4 -494.8
    im=base();P=[]
    if 'c1' not in IMGS:
        a,_=bldg(W/2,H/2+40,900,{10:1});IMGS['c1']=flames(a,np.array([1080,190]),260,230,2.0);IMGS['c2']=i_tree(4.6,11);IMGS['c3']=m_shots(4.6,10.6)
    for i,(k,t0) in enumerate((('c1',2.0),('c2',3.0),('c3',4.8))):
        a=eo((t-t0)/.35)
        if a<=0:continue
        s=cv2.resize(IMGS[k][:, 420:1500] if k!='c2' else IMGS[k][:,180:1260],(540,540),interpolation=cv2.INTER_AREA);x=int(110+i*580);y=int(200+40*(1-a));dm=eo((t-10.6)/.4)*(i<2)*.55;s=cv2.convertScaleAbs(s,alpha=1-dm);im[y:y+540,x:x+540]=cv2.addWeighted(s,a,im[y:y+540,x:x+540],1-a,0);cv2.rectangle(im,(x,y),(x+540,y+540),(225,225,225),3,cv2.LINE_AA)
    g=G(im);c=g.c
    for i,(w,t0) in enumerate(((.10,10.2),(.16,10.5),(1.,10.8))):
        k=eo((t-t0)/.5);x=110+i*580
        if t>10.0:c.rectangle(x,800,540,20);c.set_source_rgba(1,1,1,.16*eo((t-10.0)/.3));c.fill();c.rectangle(x,800,540*w*k,20);c.set_source_rgba(*(YL if i==2 else (1,.30,.26)),1);c.fill()
    return g.out()
def m_plauru(t,d):   # 497.6 ; Plauru 498.6 ; bank of the Danube 502 ; Izmail 506.4 ; attacks again and again 507.6 -510.7
    c=push(t,d,(28.80,45.32,10.6),(28.825,45.318,12.55),2.2);im=ground(c);im=name(im,c,'PLAURU',28.812,45.2965,1.9,eo((t-1.0)/.3));im=name(im,c,'IZMAIL',28.842,45.352,2.4,eo((t-8.2)/.3));g=0
    if t>9.8:
        im=swarm(im,c,(28.95,45.375),(28.858,45.338),5,t-9.8,.42,6,92,.012)
        for i,(dx,dy) in enumerate(((.022,-.006),(.012,.004),(.030,-.010))):im=boom(im,c.pt(28.838+dx,45.338+dy),(t-10.7-i*.75),190)
    g=fin(im);pin(g,*c.pt(*PLV),t-1.0,RD);return g.out()
PLV=(28.8165,45.3035)
def i_eighty(t,d):   # 602.9 ; pieces of drones 605.8 ; more than any other country 608.4 -611.8
    im=base()
    for i in range(81):x,y=230+(i%18)*86,150+(i//18)*128;im=drone(im,(x,y),0,74,eo((t-.1-i*.016)/.25)) if t>i*.016 else im
    g=fin(im,0);bigL(g,'81 TIMES',W/2,900,t-.2,170,None,YL);return g.out()
def ship(im,c,t,a=1,h=230,rot=28):q=c.pt(*ANC);return obj(im,'tanker',q[0],q[1],h*(1+.004*math.sin(t*1.4)),rot+.8*math.sin(t*.9),a,(18,26),1.),np.array(q)
def m_anchor(t,d):   # 629.8 ; at anchor 631 ; Sulina 633.4 ; up the canal to Ukraine 635.2-637.4 ; inside Romanian waters 640 -641.8
    c=push(t,d,(29.6,45.12,8.8),(29.72,45.115,10.45),2.0);im=ground(c);im=name(im,c,'SULINA',29.62,45.19,11,eo((t-3.4)/.3));p=c.pts(curve([ANC,(29.80,45.12),(29.76,45.152),(29.66,45.157),(29.52,45.175),(29.38,45.18)]));im=glow(im,p,(235,235,235),eio((t-5.2)/2.0),4,.9);im,q=ship(im,c,t);return fin(im).out()
def m_hit(t,d):   # 641.8 the drone hit 642.8 ; bridge 643.5 ; captain's cabin 645 ; rescue ship 647-649.6 ; second drone 652 ; exploded 654.8 -657
    c=Cam(29.99,45.02,12.2+.01*t);im=ground(c);im=tone(im,.95,.95,.95);x,y=W*.54,H*.52;im=obj(im,'tanker',x,y,760,24+.5*math.sin(t*.8),1,(34,46),1.);r=math.radians(24);br=np.array([x-math.sin(r)*245*1.0,y+math.cos(r)*245]);A=np.array([W+250,-120.]);h=t-1.6;k=cl((t+.2)/1.8)
    if h<0:im=drone(im,A+(br-A)*k,235,200)
    im=boom(im,br,h,420)
    if h>.1:im=flames(im,br+np.array([0,60]),230,250,t,eo((h-.1)/.6)*(.95 if t<9 else .7))
    e=eo((t-5.0)/2.6)
    if t>5.0:s=np.array([-200,H*.90])+np.array([W*.37,-H*.10])*e;im=obj(im,'rescue',s[0],s[1],330,64+10*(1-e),1,(22,30),1.)
    if t>8.6:
        a=s+np.array([140,-60]);R=np.random.default_rng(1)
        for i in range(24):u=((t*1.6+R.random())%1);p=a+(br+np.array([-20,20])-a)*u+np.array([0,-120*u*(1-u)*2]);cv2.circle(im,tuple(np.int32(p)),int(5+9*u),(255,250,240),-1,cv2.LINE_AA)
    h2=t-12.6;w=np.array([W*.16,H*.42]);A2=np.array([-250,-150.]);k2=cl((t-10.6)/2.0)
    if t>10.6 and h2<0:im=drone(im,A2+(w-A2)*k2,140,200)
    im=boom(im,w,h2,380)
    if h2>0:
        ov=im.copy()
        for j in range(3):cv2.ellipse(ov,tuple(np.int32(w)),(int((60+90*j)*(.4+eo(h2/1.4))),int((44+66*j)*(.4+eo(h2/1.4)))),0,0,360,(245,240,230),5,cv2.LINE_AA)
        im=cv2.addWeighted(ov,.6*(1-cl(h2/2.2)),im,1-.6*(1-cl(h2/2.2)),0)
    return fin(im).out()
def m_crimea(t,d):   # 663.0 two more ships ; same day 665 ; president said Russian drones 668 ; from Crimea 671.8 -673
    c=push(t,d,(31.3,45.0,6.9),(31.35,45.0,7.35),1.6);im=ground(c);
    im=name(im,c,'CRIMEA',34.1,45.35,120,eo((t-8.6)/.3))
    S=[ANC,(30.12,45.32),(29.95,44.78)]
    for i,s in enumerate(S):
        k=eio((t-5.2-i*.25)/3.2);p=c.pts(arc(CRIM,s,70,.10+.05*i));im=glow(im,p,RB,k,4,.85)
        if 0<k<1:q,r=M_at(p,k);im=drone(im,q,r,80)
    for i,s in enumerate(S):q=c.pt(*s);im=obj(im,'tanker',q[0],q[1],74,20+i*40,1 if i==0 else eo((t-.6-i*.35)/.3),(10,16),1.)
    g=fin(im)
    capP(g,'Routes: approximate');return g.out()
def m_none(t,d):   # 696.0 ; building 697.4 ; tanker 699.8 ; Plauru 702 -703.4
    c=push(t,d,(28.8,45.25,8.2),(28.85,45.24,8.75),1.4);im=ground(c);g=0;a=[(GAL,.6),(ANC,3.0),(PLA,5.4)];q=c.pt(*ANC);im=name(im,c,'GALAȚI',28.10,45.53,24,eo((t-.6)/.3));im=name(im,c,'PLAURU',28.86,45.21,24,eo((t-5.4)/.3));im=obj(im,'tanker',q[0],q[1]-60,120,24,eo((t-3.0)/.3),(12,18),1.)
    g=fin(im)
    for p,t0 in a:pin(g,*c.pt(*p),t-t0,RD)
    return g.out()
def m_launch(t,d):   # 710.0 Russia launches 710.4 ; Europe depends 712.6 ; somebody else 714 ; American satellites 716.2 -717.8
    c=push(t,d,(35,51,4.8),(35,51,4.95),1.6);im=ground(c);im=country(im,c,'RU',eo((t-.6)/.3)*.9,.5);p=c.pts(arc((43,53.5),(31.3,50.2),70,.30));k=cl((t-1.2)/7.6);im=glow(im,p,RB,k,6) if t>1.2 else im
    if t>1.2:q,r=M_at(p,k);im=obj(im,'ball',q[0],q[1],34,r-90,1,(14,30),1.)
    a=eo((t-5.6)/.5)
    if a>0:
        s=np.array([470+10*t,250]);z=c.pt(43,53.5);ov=im.copy();cv2.fillConvexPoly(ov,np.int32([s+np.array([30,20]),np.array(z)+np.array([-90,-50]),np.array(z)+np.array([60,70])]),(255,215,140));im=cv2.addWeighted(ov,.20*a,im,1-.20*a,0);im=obj(im,'sat',s[0],s[1]-200*(1-a),190,-6,a,(30,70),1.)
    return fin(im).out()
def m_see(t,d):   # 723.8 first step ; own eyes 727.3-729.4 ; pass that on to Ukraine 731.6-733.6
    c=push(t,d,(28,49.8,4.75),(28,49.6,5.0),1.6);im=ground(c);p=c.pts(arc((42.5,54),(31.3,50.2),70,.26));k=.15+.75*cl(t/9.8);im=glow(im,p,RB,k,5);q,r=M_at(p,k);R=[(22.9,53.7),(23.9,46.7),(16.4,54.2),(27.2,44.5)];u=eo((t-7.6)/.4);im=country(im,c,'UA',u*.9,.5);im=name(im,c,'UKRAINE',32.9,48.75,440,u)
    for i,z in enumerate(R):
        z=np.array(c.pt(*z));a=.17*eo((t-3.2-i*.2)/.5)
        if a>0:ov=im.copy();cv2.fillConvexPoly(ov,np.int32([z,q+np.array([-8,-40]),q+np.array([8,40])]),(255,205,120));im=cv2.addWeighted(ov,a,im,1-a,0)
        im=glow(im,np.array([z,np.array(c.pt(30.5,49.6))]),(110,230,120),eio((t-7.8-i*.12)/.9),4,.9) if i<2 else im
        im=obj(im,'radar',z[0],z[1]-26,112,0,eo((t-.2-i*.22)/.3),(8,6),1.)
    im=obj(im,'ball',q[0],q[1],34,r-90,1,(12,24),1.);return fin(im).out()
def i_quiet(t,d):   # 734.0 uncomfortable ; doesn't shoot 737.4 ; harder to surprise 739.6 -741.8
    return i_radar(1.7+t*.9 if t<4 else 1.7+t*.9,13)
def m_radhit(t,d):   # 752.2 in a real war 752.6 ; first things hit 755 -757.4
    c=push(t,d,(22.5,49.6,5.2),(22.8,49.4,5.4),1.4);im=ground(c)
    for i,(lo,la) in enumerate(RAD[:4]):q=np.array(c.pt(lo,la));h=t-2.4-i*.45;im=obj(im,'radar',q[0],q[1]-24,120,0,1-.75*cl(h/.5),(8,6),1.);im=boom(im,q-np.array([0,20]),h,200)
    return fin(im).out()
def m_plat(t,d):   # 821.6 August 20 ; sea drone 823.6 ; Romanian coast 825 ; gas platform 827 -828.8
    c=push(t,d,(29.4,44.35,7.0),(29.95,44.12,8.1),2.0);im=ground(c);im=name(im,c,'ROMANIA',28.2,44.35,60,eo((t-3.0)/.3));q=np.array(c.pt(*PLT));g=0;im=obj(im,'seadrone',q[0]+130+6*math.sin(t),q[1]+40,150,-60+3*math.sin(t*.8),eo((t-1.8)/.3),(12,18),1.);g=fin(im);c_=g.c;a=eo((t-5.0)/.3)
    if a>0:pin(g,q[0]-60,q[1]-40,t-5.0,YL)
    capP(g,'Position: approximate');return g.out()
_WV=None
def waves(t):
    """sea seen from above: two sliding layers of ripples"""
    global _WV
    if _WV is None:
        R=np.random.default_rng(8);L=[]
        for sx,sy,k in((26,7,1.0),(9,3.2,.8),(70,30,.9)):
            n=cv2.GaussianBlur(R.standard_normal((H+400,W+400)).astype(np.float32),(0,0),sigmaX=sx,sigmaY=sy,borderType=cv2.BORDER_REFLECT);L.append(n/n.std()*k)
        M_=cv2.getRotationMatrix2D((W/2+200,H/2+200),24,1.25);_WV=[cv2.warpAffine(n,M_,(W+400,H+400),borderMode=cv2.BORDER_REFLECT) for n in L]
    o=0
    for n,(vx,vy) in zip(_WV,((9,5),(-14,8),(4,-3))):a=int(200+vx*t);b=int(200+vy*t);o=o+n[b:b+H,a:a+W]
    v=np.clip(o,-3,4.5)[...,None];return np.clip(np.array([88,60,30])+v*np.array([9.,8.,6.]),0,255).astype(np.uint8)
def i_runs(t,d):   # 839.8 low over the water ; fired 842.2 ; once 844.4 ; twice 845.2 ; third run 846.6 gone 847.8 -848.8
    im=waves(t);q=np.array([W*.5,H*.52]);T0s=(3.7,4.9,6.4);gone=t-7.8
    if gone<.05:im=obj(im,'seadrone',q[0],q[1],330,35+3*math.sin(t*1.3),1,(14,20),1.)
    for i,t0 in enumerate(T0s):
        u=(t-t0+.75)/1.5
        if 0<u<1:A=np.array([(-200,H+200),(W+200,H+150),(-250,-100)][i],float);B=2*q-A;p=A+(B-A)*u;r=math.degrees(math.atan2(B[0]-A[0],-(B[1]-A[1])));fd=(B-A)/np.hypot(*(B-A))
        else:continue
        if .12<u<.44:
            R=np.random.default_rng(int(t*30))
            for j in range(9):e=q+R.uniform(-1,1,2)*np.array([90,60]);cv2.circle(im,tuple(np.int32(e)),int(R.uniform(8,24)),(250,248,240),-1,cv2.LINE_AA);k=R.random();s=p+fd*150+(e-p-fd*150)*k;cv2.line(im,tuple(np.int32(s)),tuple(np.int32(s+fd*46)),(170,235,255),5,cv2.LINE_AA)
        im=obj(im,'f16',p[0],p[1],430,r,1,(60,110),1.)
    im=boom(im,q,gone,560);return fin(im,0).out()
def i_seventy(t,d):   #  863.2 seventy missiles 864.4 ; before New Year 867.5 -868.4
    im=base()
    if 'ballL' not in M.SP:b=sprite('ball');M.SP['ballL']=np.dstack([np.clip(b[...,:3]*1.9+38,0,255).astype(np.uint8),b[...,3]])
    for i in range(70):x,y=235+(i%14)*111,150+(i//14)*122;im=obj(im,'ballL',x,y,25,0,eo((t-.2-i*.015)/.25),(6,9),1.)
    g=fin(im,0);bigL(g,'~70 MISSILES',W/2,880,t-1.0,160,None,YL);return g.out()
def m_leave(t,d):   # 907.0 ; stop coming 910.6 ; closed a door 913-916
    c=push(t,d,(29.85,45.1,9.0),(29.86,45.09,9.6),1.4);im=ground(c);im=name(im,c,'SULINA',29.60,45.22,16,eo((t-4.6)/.3));k=eio((t-2.4)/4.5)
    for i,(lo,la) in enumerate((ANC,(30.05,45.19),(30.10,44.95),(30.30,45.09))):q=np.array(c.pt(lo,la))+np.array([900,120+60*i])*k;im=obj(im,'tanker',q[0],q[1],118,24+90*eio((t-1.6-i*.15)/1.4)+(i*7),1,(12,18),1.)
    p=c.pts(np.array([(29.745,45.25),(29.75,45.16),(29.75,45.08)]));im=glow(im,p,RB,eio((t-6.4)/.7),12);return fin(im).out()
SCN={k[2:]:v for k,v in list(globals().items()) if k[:2] in('m_','i_') and callable(v)}
DUR=dict(list=7.6,top=5.2,money=3.9,sign=9.4,door=8.1,alert=5.9,seven=11.9,hit=7.9,lift=7.6,side=5.7,radar=13.0,gun=5.0,radars=14.4,strike=10.4,galati=13.5,four=11.4,law=18.6,land=15.0,river=6.5,deep=13.0,fire=6.8,three=6.0,lost=7.8,tree=11.4,sea=14.7,shots=10.6,cmp=13.4,plauru=13.2,eighty=8.9,anchor=12.0,hit2=15,crimea=10.1,none=7.4,launch=7.9,see=9.9,quiet=7.9,radhit=5.2,plat=7.3,runs=9.0,seventy=5.3,leave=9.0)
SCN['hit2']=m_hit;SCN['hit']=i_hit
if __name__=='__main__':
    import time;r=[]
    for k in sys.argv[2].split(','):
        k,*q=k.split('@');d=DUR[k]
        for f in [float(v) for v in q] or [d*.45,d*.94]:
            t0=time.time();im=SCN[k](f,d);im=im.copy();cv2.putText(im,f'{k} {f:.1f} {time.time()-t0:.2f}s',(10,40),0,1.2,(0,255,255),3);r.append(cv2.resize(im,(640,360),interpolation=cv2.INTER_AREA))
    while len(r)%3:r.append(r[-1]*0)
    cv2.imwrite(sys.argv[1],np.vstack([np.hstack(r[i:i+3]) for i in range(0,len(r),3)]),[1,86])
