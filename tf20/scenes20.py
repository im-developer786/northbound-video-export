"""Terrafile 20 maps and object scenes. MAP TEXT = LOCKED STYLE: place names only with name(), printed on the ground, when the voice says them; one big number at most."""
import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from lib20 import *
sprite=M.sprite
RB=(50,50,255);YB=(60,200,255);BB=(255,175,80)
NAR=(28.19,59.377);SPB=(30.32,59.94);HEL=(24.95,60.17);IST=(28.98,41.01);RIG=(24.11,56.95)
CDIR='/home/claude/tf20w/t/c/'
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
def o3(im,n,x,y,w,rot=0,a=1,sh=(16,26)):
    b=sprite(n);return obj(im,n,x,y,w*b.shape[0]/b.shape[1],rot,a,sh,1.)
def beam(im,a,b,k=1,col=BB,w=4,al=.8):return glow(im,np.array([a,b],float),col,k,w,al) if al>0 and k>0 else im
GB_=(90,220,110)
EER=np.array(M.border('EE','RU'));LVR=np.array(M.border('LV','RU'));FIR=np.array(M.border('FI','RU'))
if EER[0][1]<EER[-1][1]:EER=EER[::-1]
BW,BE=(28.2027,59.3767),(28.2056,59.37665);CE,CR=(28.2012,59.3752),(28.2066,59.3747)
mk('t34','t34L',True)
def dots(im,p,t,col=(255,255,255),n=14,r=7,sp=.10):
    """dots that run along a route"""
    for i in range(n):
        q,_=at(p,(t*sp+i/n)%1);cv2.circle(im,(int(q[0]*8),int(q[1]*8)),r*8,(0,0,0),-1,cv2.LINE_AA,3);cv2.circle(im,(int(q[0]*8),int(q[1]*8)),(r-2)*8,col,-1,cv2.LINE_AA,3)
    return im
def m_brd(t,d):   # 15.0 Friendship Bridge ; 162 m 17.3 ; mother 19.8 ; daughter 21.5 -23.6
    c=push(t,d,(28.19,59.380,13.1),(28.2042,59.3763,16.35),2.0);im=ground(c);im=name(im,c,'NARVA',28.1990,59.3783,.33,eo((t-1.2)/.4));im=name(im,c,'IVANGOROD',28.2100,59.3783,.40,eo((t-1.6)/.4))
    p=c.pts(np.array([BW,BE]));im=glow(im,p,YB,eio((t-1.9)/.9),9);g=fin(im);m=p.mean(0);bigL(g,'162 METRES',m[0],m[1]+150,t-2.5,120)
    pin(g,p[1][0]+70,p[1][1]+6,t-4.8,RD);pin(g,p[0][0]-70,p[0][1]+6,t-6.5,BL);return g.out()
def m_est(t,d):   # 53.2 Estonia ; EU 54.5 ; NATO 55.9 -57.7
    c=push(t,d,(26.0,58.9,5.4),(26.7,58.95,7.0),1.3);im=ground(c);im=country(im,c,'EE',eo(t/.4),.82);im=name(im,c,'RUSSIA',29.9,58.75,150,eo((t-1.2)/.3));im=name(im,c,'ESTONIA',25.6,58.72,150,eo((t-.2)/.3));im=name(im,c,'NARVA',27.75,59.53,58,eo((t-.8)/.3));g=fin(im);pin(g,*c.pt(*NAR),t-.6,RD);return g.out()
def m_lock(t,d):   # 71.2 border would close in two weeks ; all of it 74.9 ; at least six months 75.8 -78
    c=push(t,d,(27.0,59.0,6.6),(27.35,58.55,7.35),1.5);im=ground(c);im=country(im,c,'EE',1,.72);im=name(im,c,'ESTONIA',25.75,58.75,130,1);im=name(im,c,'RUSSIA',29.3,58.6,130,eo((t-.4)/.4))
    im=glow(im,c.pts(EER),RB,eio((t-.9)/3.2),10);g=fin(im);bigL(g,'6 MONTHS',W*.5,H*.87,t-4.9,150);return g.out()
def m_tank(t,d):   # 177.0 a tank ; stone base 180 ; memorial 181.3 ; 2022 184 -185.2
    c=push(t,d,(28.2085,59.3765,14.6),(28.2105,59.3757,16.0),1.3);im=ground(c);im=cv2.convertScaleAbs(im,alpha=.8);im=name(im,c,'NARVA',28.2000,59.3780,.36,eo((t-.2)/.3));im=name(im,c,'IVANGOROD',28.2150,59.37915,.46,eo((t-.4)/.3))
    k=eo((t-.15)/.45);im=o3(im,'t34L',W*.66,H*.60-40*(1-k),900,0,k,(16,24));g=fin(im);bigL(g,'2022',W*.66,H*.87,t-6.9,110)
    capP(g,'Tank: illustration of a Soviet T-34 · exact position not shown');return g.out()
def m_gun(t,d):   # 189.4 gun points across the river ; at Estonia 191.6 -192.9
    c=push(t,d,(28.2105,59.3757,16.0),(28.2068,59.3755,15.9),1.2);im=ground(c);im=cv2.convertScaleAbs(im,alpha=.85);im=name(im,c,'NARVA',28.1985,59.3783,.42,1)
    im=o3(im,'t34L',W*.79,H*.60,640,0,1,(12,18));a=np.array([W*.79-318,H*.60-62]);b=np.array([W*.12,H*.60-62]);im=glow(im,np.array([a,b]),RB,eio((t-.5)/1.0),6,.95);g=fin(im);capP(g,'Tank: illustration of a Soviet T-34 · exact position not shown');return g.out()
def m_cas(t,d):   # 195.8 two castles ; one on each side 197.7 ; 500 years 201 ; narrowest 203 ; less than 100 m 205.8 -207.5
    c=push(t,d,(28.203,59.376,14.6),(28.2040,59.3750,16.5),1.5);im=ground(c);A,B=np.array(c.pt(*CE)),np.array(c.pt(*CR));im=name(im,c,'NARVA CASTLE',28.1999,59.37605,.17,eo((t-1.9)/.3)*(1-eo((t-7)/.3)));im=name(im,c,'IVANGOROD FORTRESS',28.2082,59.37565,.20,eo((t-2.4)/.3)*(1-eo((t-7)/.3)))
    p=c.pts(np.array([(28.20215,59.3749),(28.20395,59.3749)]));im=glow(im,p,YB,eio((t-8.6)/.7),10);g=fin(im);pin(g,*A,t-1.7,BL);pin(g,*B,t-2.2,RD);m=p.mean(0);bigL(g,'< 100 METRES',m[0],m[1]+170,t-9.6,120);return g.out()
EP_=np.random.default_rng(7)
PT=[(24.75,59.43),(25.1,59.35),(26.9,59.37),(27.2,59.36),(26.72,58.38),(24.5,58.38),(25.6,58.9),(27.0,57.85),(22.5,58.25),(23.5,58.95),(25.4,58.1),(26.3,59.2),(25.9,57.85),(24.3,59.3),(27.9,59.38)]
def m_att(t,d):   # 329.2 at least 30 attacks ; since 2022 332 ; blamed on Russia 332.8 -335.2
    c=push(t,d,(25.6,58.9,6.3),(25.5,58.75,7.25),1.3);im=ground(c);im=country(im,c,'EE',1,.78);g=fin(im);bigL(g,f'{int(round(30*eo((t-.3)/1.6)))}+',W*.5,H*.47,t-.3,300,None,(1,.36,.30));bigL(g,'ATTACKS AND INCIDENTS SINCE 2022',W*.5,H*.70,t-1.9,64);return g.out()
def m_latv(t,d):   # 357.5 eight people ; didn't come over this bridge 360.3 ; they lived in Latvia 362.6 ; border still open 364.5 -368.1
    c=fly(t,d,(27.2,59.1,7.0),(26.6,57.75,6.95),1.9,1.6,.08);im=ground(c);a=eo((t-4.9)/.4);im=country(im,c,'EE',1,.6);im=country(im,c,'LV',a,.78);im=name(im,c,'ESTONIA',25.6,58.75,130,1);im=name(im,c,'LATVIA',25.3,56.85,135,a);p=c.pts(EER);im=glow(im,p,RB,1,8)
    z=eio((t-5.2)/1.2);P=c.pts(np.vstack([(24.6,57.1),(25.2,57.6),(25.6,58.2),(25.4,58.9)]))
    if z>0:im=glow(im,P,YB,z,5,.8);im=dots(im,P,t,(255,255,255),8,9,.16) if z>=1 else im
    im=glow(im,c.pts(LVR),GB_,eio((t-7.3)/1.0),10);im=name(im,c,'RUSSIA',29.9,57.15,120,eo((t-7.2)/.3));g=fin(im);bigL(g,'OPEN',*(np.array(c.pt(29.9,56.55))),t-8.2,130,None,(.42,.95,.50));return g.out()
D1=np.array([NAR,(28.6,59.38),(29.1,59.52),(29.8,59.75),SPB]);D2=np.array([NAR,(27.4,59.35),(26.9,58.9),(26.75,58.4),(27.0,57.85),(27.2,57.5),(27.5,57.3),(27.85,57.05),(28.35,57.35),(28.4,57.82),(28.9,58.3),(29.7,58.75),(30.1,59.3),SPB])
def smooth(P,n=160):
    from scipy.interpolate import splprep,splev
    k,_=splprep([P[:,0],P[:,1]],s=0,k=3);return np.stack(splev(np.linspace(0,1,n),k),1)
D1,D2=smooth(D1),smooth(D2)
def m_det(t,d):   # 443.0 Narva to St Petersburg 445 ; two and a half hours 446 ; 150 km 449 ; south through Latvia 451.2 ; +400 km 455.5 -459.4
    c=fly(t,d,(29.2,59.55,7.9),(28.3,58.35,6.95),7.6,1.6,.06);im=ground(c);im=country(im,c,'EE',.8,.5);im=country(im,c,'LV',eo((t-8.6)/.4),.55);im=name(im,c,'NARVA',27.55,59.56,62,eo((t-.6)/.3));im=name(im,c,'ST. PETERSBURG',30.35,60.16,110,eo((t-1.6)/.3));im=name(im,c,'LATVIA',26.0,56.95,95,eo((t-9.0)/.3))
    z=1-.75*eo((t-7.4)/.5);im=glow(im,c.pts(D1),GB_,eio((t-1.2)/1.8),8,z);im=glow(im,c.pts(D2),RB,eio((t-8.4)/3.6),9);im=dots(im,c.pts(D2),t,(255,255,255),10,10,.06) if t>12 else im
    g=fin(im);pin(g,*c.pt(*NAR),t-.5,BL);pin(g,*c.pt(*SPB),t-1.5,RD)
    if t<7.6:bigL(g,'150 KM',W*.50,H*.78,t-5.7,140,t-7.3 if t>7.3 else None)
    bigL(g,'+ 400 KM',W*.66,H*.80,t-12.3,150,None,(1,.42,.36));capP(g,'Roads simplified');return g.out()
IR=np.vstack([M.arc(SPB,IST,70,.13),M.arc(IST,HEL,70,.17)[1:]])
def m_ist(t,d):   # 470.7 Igor ; left St Petersburg 472.7 ; lives in Finland 475.4 ; mother 477.2 ; flew to Turkey 482 ; all the way up again 485.5 -487.9
    c=fly(t,d,(27.6,60.2,6.1),(28.0,51.6,4.35),10.6,1.6,.04);im=ground(c);im=country(im,c,'FI',eo((t-4.9)/.4),.72);im=country(im,c,'TR',eo((t-12.0)/.4),.75);im=name(im,c,'FINLAND',26.2,62.3,170 if t<11 else 420,eo((t-5.0)/.3));im=name(im,c,'ST. PETERSBURG',31.9 if t<11 else 41.5,60.45 if t<11 else 60.3,210 if t<11 else 850,eo((t-2.0)/.3));im=name(im,c,'ISTANBUL',36.5,43.6,800,eo((t-12.2)/.3))
    S=c.pts(np.array([SPB,(28.0,60.45),HEL]))
    if t<10.6:im=glow(im,S,YB,eio((t-3.0)/1.6),6,1-eo((t-10.2)/.4))
    p=c.pts(IR);f=.5*eio((t-11.4)/2.5)+.5*eio((t-14.5)/2.6);im=glow(im,p,YB,f,8) if f>0 else im
    if f>0:
        q,_=at(p,f);cv2.circle(im,(int(q[0]),int(q[1])),13,(255,255,255),-1,cv2.LINE_AA)
    g=fin(im);pin(g,*c.pt(*SPB),t-1.9,RD);pin(g,*c.pt(*HEL),t-4.8,BL)
    if t>12:pin(g,*c.pt(*IST),t-13.4,AM)
    capP(g,'Flight route simplified');return g.out()
def m_fin(t,d):   # 497.5 Finland closed its border 2023 ; only two weeks 501.4 ; three years ago 504.2 -506.2
    c=push(t,d,(27.5,64.0,4.7),(28.0,64.3,5.55),1.4);im=ground(c);im=country(im,c,'FI',1,.78);im=name(im,c,'FINLAND',26.2,62.9,250,eo((t-.1)/.3));im=name(im,c,'RUSSIA',36.5,63.5,250,eo((t-.8)/.3));im=glow(im,c.pts(FIR),RB,eio((t-.9)/1.8),10);g=fin(im)
    if t<6.6:bigL(g,'2 WEEKS',W*.5,H*.86,t-4.6,150,t-6.4 if t>6.4 else None)
    else:bigL(g,'3 YEARS',W*.5,H*.86,t-6.75,170,None,(1,.42,.36))
    return g.out()
def m_two(t,d):   # 561.9 Elena job in Russia ; family in Estonia 563.5 ; Alla 565.6 ; 568.4 both ; 162 m 571.8 -575.7
    c=push(t,d,(28.2042,59.3763,15.5),(28.2042,59.37655,16.35),1.3);im=ground(c);im=cv2.convertScaleAbs(im,alpha=.85);im=name(im,c,'NARVA',28.1990,59.3799,.33,1);im=name(im,c,'IVANGOROD',28.2100,59.3799,.40,1);p=c.pts(np.array([BW,BE]));im=glow(im,p,YB,1,7,.55+.45*eo((t-9.7)/.4))
    def way(y,l,k,col,txt,out):
        nonlocal im
        if k<=0:return
        a,b=(p[1]+[250,y],p[0]+[-250,y]) if l else (p[0]+[-250,y],p[1]+[250,y]);im=glow(im,np.array([a,b]),col,k,9);q=a+(b-a)*k;s=-1 if l else 1;im=glow(im,np.array([q-[s*34,26],q,q-[s*34,-26]]),col,1,9)
    way(-120,True,eio((t-.2)/2.4),(255,190,90),'',0);way(120,False,eio((t-3.7)/2.4),(120,130,255),'',0);g=fin(im);m=p.mean(0);bigL(g,'ELENA',m[0],m[1]-205,t-.2,84);bigL(g,'ALLA',m[0],m[1]+205,t-3.7,84);bigL(g,'162 METRES',m[0],H*.90,t-10.3,110,None,YL);return g.out()
def ftone(c):im=ground(c);h=cv2.cvtColor(im,cv2.COLOR_BGR2GRAY);g=cv2.merge([cv2.convertScaleAbs(h,alpha=.55),cv2.convertScaleAbs(h,alpha=.95,beta=8),cv2.convertScaleAbs(h,alpha=.70,beta=4)]);return cv2.addWeighted(im,.25,g,.95,0)
def m_line(t,d):   # 610.5 drive along the border ; fence 613.0 ; 100 m behind 615.4 ; ditches and teeth 617.4 ; stop tanks 620.9 -623.4
    im=ftone(Cam(28.055+.0005*t/d,59.305,15.3));im=cv2.convertScaleAbs(im,alpha=1.35,beta=6);X0=W*.80;k=eio((t-2.2)/1.2)
    if k>0:
        for i in range(int(13*k)):
            y=-30+i*96;cv2.line(im,(int(X0),y),(int(X0),y+96),(210,215,220),4,cv2.LINE_AA);cv2.rectangle(im,(int(X0)-7,y-7),(int(X0)+7,y+7),(70,75,80),-1)
            for j in range(5):cv2.circle(im,(int(X0),y+10+j*19),11,(225,228,232),2,cv2.LINE_AA)
    a=eio((t-4.9)/.9);xT=W*.47
    if a>0:im=glow(im,np.array([(X0-20,H*.86),(xT+160,H*.86)]),YB,a,6)
    for i in range(4):
        z=eo((t-6.9-i*.18)/.4);y=100+i*275
        if z>0:
            ov=im.copy();cv2.rectangle(ov,(int(xT+70),y-150),(int(xT+150),y+140),(28,44,62),-1);cv2.rectangle(ov,(int(xT+84),y-150),(int(xT+128),y+140),(14,22,32),-1);im=cv2.addWeighted(ov,z,im,1-z,0)
    for i in range(4):
        z=eo((t-7.6-i*.2)/.4);im=o3(im,'teeth',xT-110,120+i*275,330,62,z,(10,16))
    g=fin(im);bigL(g,'RUSSIA',W*.90,H*.13,t-.4,70,None,(1,.55,.50));bigL(g,'100 METRES',(X0+xT+140)/2,H*.86-62,t-5.5,76);capP(g,'Illustration, not to scale');return g.out()
def m_zig(t,d):   # 623.4 trenches with bends ; First World War 626.6 -628.7
    im=ftone(Cam(28.062+.0004*t/d,59.307,15.7));im=cv2.convertScaleAbs(im,alpha=1.35,beta=6);z=1+.05*t/d
    for i,(x,y) in enumerate([(.27,.60),(.73,.42)]):k=eo((t-.2-i*.5)/.5);im=o3(im,'trench',W*x,H*y,920*z,-4+i*3,k,(18,26))
    g=fin(im);capP(g,'Illustration');return g.out()
S22=np.array([(28.085,59.362),(28.02,59.352),(27.93,59.335),(27.885,59.31),(27.835,59.285),(27.80,59.26),(27.79,59.235),(27.775,59.205)])
def m_22(t,d):   # 628.7 Estonia's army has dug 22 kilometres ; since the summer -633.1
    c=push(t,d,(27.9,59.2,9.1),(28.03,59.275,11.0),1.3);im=ground(c);im=name(im,c,'NARVA',28.19,59.395,6,1);p=c.pts(smooth(S22,80));im=glow(im,p,YB,eio((t-.4)/2.2),10);g=fin(im);bigL(g,f'{22*eio((t-.4)/2.2):.0f} KM',W*.66,H*.62,t-.5,190);capP(g,'Total length is real, the line on the map is an illustration');return g.out()
def i_num(t,d):   # 658.2 eight hundred ; 1200 in 2027 661.4 ; 200 bunkers 665.0 ; 600 at the end 668.3 -670.9
    if t<6.7:
        im=base();g=fin(im,0);v=800+400*eio((t-4.2)/1.3);bigL(g,f'{int(v):,}',W/2,H*.46,t-.2,330);bigL(g,'BRITISH SOLDIERS IN ESTONIA',W/2,H*.72,t-.9,74,None,YL);bigL(g,'2027',W/2,H*.84,t-3.4,84);return g.out()
    u=t-6.7;im=ftone(Cam(28.058,59.304,15.2));im=cv2.convertScaleAbs(im,alpha=1.1);n=10+20*eio((u-3.6)/1.1);h=130
    for i in range(30):
        a=eo((u-.1-i*.05)/.3) if i<10 else eo((n-i)/1.)
        if a>0:im=o3(im,'bunker',W*.09+(i%10)*W*.091,H*.24+(i//10)*215,150,0,a,(6,10))
    g=fin(im);bigL(g,f'{int(round(200+400*eio((u-3.6)/1.1)))} BUNKERS',W/2,H*.86,u-.3,150);capP(g,'Illustration: 1 symbol = 20 bunkers');return g.out()
def m_rw(t,d):   # 700.8 repairing old runways ; second world war 703.7 ; less than 200 km 705.5 ; launch site for drones 709.6-714.9 ; less than a month 715 -717.2
    c=fly(t,d,(28.9,59.1,7.35),(29.35,58.85,8.75),7.2,1.8,.05);im=ground(c);im=country(im,c,'EE',1,.6);im=name(im,c,'RUSSIA',30.3,59.45,120,eo((t-.3)/.3)*(1-eo((t-7)/.4)));im=name(im,c,'NARVA',27.8,59.52,55,1);A=np.array(c.pt(*NAR));q=c.pts(np.array([(29.20,58.62),(30.00,58.80)]))
    k=eio((t-.7)/1.6)
    if k>0:
        a,b=q[0],q[0]+(q[1]-q[0])*k;n=(b-a)/max(np.hypot(*(b-a)),1);z=np.array([-n[1],n[0]]);w=20*2**(c.z-7.35)*.8;cv2.fillConvexPoly(im,np.int32([a+z*w,b+z*w,b-z*w,a-z*w]),(96,98,102),cv2.LINE_AA);cv2.polylines(im,[np.int32([a+z*w,b+z*w,b-z*w,a-z*w])],True,(190,195,200),2,cv2.LINE_AA)
        L=np.hypot(*(b-a))
        for s in np.arange(20,L-20,46):e=a+n*s;cv2.line(im,tuple(map(int,e)),tuple(map(int,e+n*22)),(235,238,240),4,cv2.LINE_AA)
    m=q.mean(0)
    if t<7.4:im=glow(im,np.array([A,m]),YB,eio((t-4.6)/1.0),5,1-eo((t-7.0)/.4))
    n=(q[1]-q[0])/np.hypot(*(q[1]-q[0]));r=math.degrees(math.atan2(n[0],-n[1]))
    for i in range(5):
        u=t-9.3-i*.4;s=.10+.20*i;e=q[0]+(q[1]-q[0])*s
        if u>0:im=obj(im,'geran',e[0],e[1]-6,84,r-180+90,eo(u/.3),(5,8))
    g=fin(im);pin(g,*A,t+.4,BL)
    if t<7.3:bigL(g,'< 200 KM',*((A+m)/2+[-60,150]),t-5.0,120,t-7.0 if t>7.0 else None)
    bigL(g,'LESS THAN A MONTH',W*.5,H*.88,t-14.3,110,None,(1,.42,.36));capP(g,'Location of the runway: illustration');return g.out()
ARM=[np.array(x) for x in ([(37.2,49.6),(35.5,52.5),(32.5,56.0),(29.6,58.6)],[(36.2,48.3),(33.0,52.8),(31.0,55.5),(28.9,57.7)],[(38.0,50.3),(37.5,54.0),(34.5,57.5),(30.0,59.3)])]
def m_back(t,d):   # 731.5 war will stop ; soldiers go somewhere 734.5 ; back to this border 737.7 ; everything ready 740.2 ; just standing there 746.8 -749.8
    c=fly(t,d,(34.0,51.0,5.2),(29.5,57.9,6.5),5.6,2.6,.05);im=ground(c);im=country(im,c,'UA',1-.5*eo((t-7)/1),.55);im=country(im,c,'EE',1,.75);im=country(im,c,'LV',1,.55);im=name(im,c,'UKRAINE',31.5,49.1,330,1-eo((t-5.8)/.6));im=name(im,c,'ESTONIA',25.7,58.75,130,eo((t-6.2)/.4))
    for i,p in enumerate(ARM):
        k=eio((t-3.1-i*.3)/4.6);q=c.pts(smooth(p,90));im=glow(im,q,RB,k,11)
        if k>0:
            e,r=at(q,k);rr=math.radians(r);f=np.array([math.sin(rr),-math.cos(rr)]);z=np.array([-f[1],f[0]]);cv2.fillConvexPoly(im,np.int32([e+f*30,e-f*12+z*24,e-f*12-z*24]),(60,60,255),cv2.LINE_AA)
    im=glow(im,c.pts(np.vstack([EER,LVR])) if False else c.pts(EER),YB,eo((t-9.5)/.6),7,.8);g=fin(im);capP(g,'Possible movement, as described by Martin Herem · illustration');return g.out()
def m_cnt(t,d):   # 806.7 before the big war ; four million 810 ; 2026 760,000 812.5 ; now zero 817.2 -819.3
    c=push(t,d,(28.2042,59.3763,15.4),(28.2042,59.3766,16.2),1.3);im=ground(c);im=cv2.convertScaleAbs(im,alpha=.72);p=c.pts(np.array([(28.1985,59.37685),BW,BE,(28.2098,59.3766)]));n=26 if t<6 else 6 if t<10.5 else 0;im=glow(im,p[1:3],YB if n else RB,1,8,.9)
    if n:im=dots(im,p,t,(255,255,255),n,9,.07);im=dots(im,p[::-1]+[0,16],t+.4,(120,220,255),n,9,.06)
    g=fin(im);y=H*.30
    if t<5.7:bigL(g,'4,000,000+',W/2,y,t-3.0,230,t-5.5 if t>5.5 else None);bigL(g,'CROSSINGS A YEAR BEFORE THE WAR',W/2,H*.84,t-.6,66,t-5.5 if t>5.5 else None,YL)
    elif t<10.4:bigL(g,'760,000',W/2,y,t-6.3,230,t-10.2 if t>10.2 else None);bigL(g,'2026',W/2,H*.84,t-5.8,90,t-10.2 if t>10.2 else None,YL)
    else:bigL(g,'0',W/2,y,t-10.5,330,None,(1,.36,.30));bigL(g,'NOW',W/2,H*.84,t-10.5,90,None,YL)
    return g.out()
def m_tz(t,d):   # 901.8 eleven in Narva ; midnight on the other side 904.1 ; <200 m 906.7 ; New Year: Elena's side 911.9 ; one hour later Maria's 914.1 -917.7
    c=push(t,d,(28.204,59.3763,14.7),(28.2050,59.3763,15.55),1.5);im=night(ground(c));im=cv2.convertScaleAbs(im,alpha=1.15);RV=np.array([(28.2085,59.3850),(28.2085,59.3805),(28.2070,59.3780),(28.2042,59.3768),(28.2032,59.3752),(28.2042,59.3740),(28.2075,59.3728),(28.2100,59.3705),(28.2098,59.3680)]);im=glow(im,c.pts(smooth(RV,90)),YB,eio((t-.5)/1.2),7)
    for s,t0,col in((1,10.1,(60,70,120)),(-1,12.5,(110,80,50))):
        k=eo((t-t0)/.5)
        if k>0:
            m=np.zeros((H,W),np.uint8);q=c.pts(smooth(RV,90));cv2.fillPoly(m,[np.int32(np.vstack([q,[(W*s*2 if s>0 else -W,q[-1][1]+900),(W*2 if s>0 else -W,q[0][1]-900)]]))],255);m=cv2.GaussianBlur(m,(0,0),3);z=cv2.merge([cv2.convertScaleAbs(m,alpha=.42*k)]*3);cc=np.zeros_like(im);cc[:]=col;im=cv2.add(im,cv2.multiply(cc,z,scale=1/255*2.2))
    g=fin(im);a='23:00' if t<12.5 else '00:00';b='00:00' if t<12.5 else '01:00'
    bigL(g,a,W*.24,H*.50,t-.5 if t<12.5 else t-12.5+.0,190,None,(1,1,1) if t<12.5 else YL);bigL(g,b,W*.77,H*.50,t-2.5 if t<12.5 else t-12.5,190,None,YL if t<12.5 else (1,1,1));T0(g.c,'NARVA',W*.24,H*.66,54,'OswaldHL700',(1,1,1),eo((t-.6)/.3),'c',3);T0(g.c,'IVANGOROD',W*.77,H*.66,54,'OswaldHL700',(1,1,1),eo((t-2.6)/.3),'c',3);return g.out()
def i_gate(t,d):   # 165.0 you're the minister ; that bridge 166.9 ; open 168.2 ; or closed 168.9 ; one word ... 169.4 -173.2
    im=ground(Cam(28.2042,59.3766,15.9+.12*t/d));im=cv2.GaussianBlur(im,(0,0),9);im=cv2.convertScaleAbs(im,alpha=.55);im=o3(im,'gate',W/2,H*.44,1180+20*t/d,0,eo((t-.2)/.4),(16,24));g=fin(im,0)
    bigL(g,'OPEN',W*.30,H*.86,t-3.15,150,None,(.42,.95,.50));bigL(g,'CLOSED',W*.69,H*.86,t-3.85,150,None,(1,.36,.30));bigL(g,'OR',W*.487,H*.865,t-3.6,70);return g.out()
SCN={k[2:]:v for k,v in list(globals().items()) if k[:2] in('m_','i_') and callable(v)}
DUR=dict(brd=8.7,est=4.5,lock=7.1,tank=8.2,gun=3.5,cas=11.7,att=6.0,latv=10.6,det=16.4,ist=17.2,fin=8.7,two=13.8,line=12.9,zig=5.3,num=12.7,rw=16.4,back=18.3,cnt=12.6,tz=15.9,gate=8.2);DUR['22']=4.4
def m_mar(t,d):   # 252.3 Mariupol ; the city Russia bombed and took 254 -257.6
    c=push(t,d,(33,48.6,5.6),(36.2,47.5,7.0),1.4);im=ground(c);im=country(im,c,'UA',1,.62);im=name(im,c,'MARIUPOL',37.55,47.45,170,eo((t-.5)/.3));g=fin(im);pin(g,*c.pt(37.55,47.1),t-.4,RD);return g.out()
def soft(t,z=15.9,k=.5):im=ground(Cam(28.2042+.0002*t,59.3766,z));return cv2.convertScaleAbs(cv2.GaussianBlur(im,(0,0),10),alpha=k)
def i_pet(t,d):   # 398.1 a thousand names ; three days 399.8 ; 4002 at 402.6-405 -405.7
    g=fin(soft(t),0);v=1000*eo((t-.2)/1.5) if t<4.3 else 1000+3002*eio((t-4.3)/1.6);bigL(g,f'{int(round(v)):,}',W/2,H*.44,t-.2,330);bigL(g,'SIGNATURES',W/2,H*.70,t-.5,80,None,YL);bigL(g,'IN 3 DAYS',W/2,H*.83,t-1.8,84,t-4.2 if t>4.2 else None);return g.out()
def i_trol(t,d):   # 581.9 an old woman with a shopping trolley ; back in a couple of weeks 587.6
    im=night(ground(Cam(28.2024+.0006*t/d,59.3767,16.3)));im=cv2.GaussianBlur(im,(0,0),7);x=W*(.30+.36*eio(t/d));im=o3(im,'trolley',x,H*.52,430,5*math.sin(t*5)*.25-3,eo((t-.1)/.4),(20,30));g=fin(im,0);capP(g,'Illustration');return g.out()
def i_n65(t,d):   # 829.9 sixty-five ; old people without help 831.8 -836.2
    g=fin(soft(t),0);bigL(g,'65',W/2,H*.44,t-.2,420);bigL(g,'OLD PEOPLE LEFT WITHOUT HELP',W/2,H*.76,t-2.2,78,None,YL);return g.out()
def i_n200(t,d):   # 849.2 could be more than 200 at 851.3 -853.3
    g=fin(soft(t),0);v=65+135*eio((t-1.3)/1.1);bigL(g,f'{int(round(v))}'+('+' if t>2.4 else ''),W/2,H*.46,t+.5,420);return g.out()
SCN={k[2:]:v for k,v in list(globals().items()) if k[:2] in('m_','i_') and callable(v)}
DUR.update(mar=5.3,pet=7.6,trol=5.9,n65=6.3,n200=4.1)
