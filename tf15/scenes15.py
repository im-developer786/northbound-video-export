import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from lib15 import *
VIL=(25.28,54.69);KYB=(22.765,54.645);KGD=(20.51,54.71);PLB=(23.45,54.13);HEL=(24.94,60.17);STR=(7.75,48.58);VIS=(22.72,54.455)
def sm(P,n=26):
    """smooth line through lon/lat points"""
    P=np.array(P,float);Q=np.vstack([2*P[0]-P[1],P,2*P[-1]-P[-2]]);o=[]
    for i in range(1,len(Q)-2):
        a,b,c,d=Q[i-1:i+3]
        for u in np.linspace(0,1,n,endpoint=False):o.append(.5*((2*b)+(c-a)*u+(2*a-5*b+4*c-d)*u*u+(3*b-a-3*c+d)*u**3))
    return np.vstack([o,P[-1:]])
R_N=sm([VIL,(24.98,54.98),(24.76,55.25),(24.36,55.73),(23.31,55.93)]);R_W=sm([VIL,(24.66,54.79),(23.92,54.92),(23.05,55.36),(22.2,55.6),(21.16,55.71)]);R_S=sm([VIL,(24.75,54.50),(24.05,54.40),(23.55,54.23),PLB,(22.98,53.84)])
R1=sm([(25.66,54.54),(25.45,54.60),(25.18,54.62),(24.93,54.62),(24.53,54.58),(24.17,54.60),(23.94,54.63),(23.62,54.55),(23.35,54.56),(23.03,54.65),KYB])
R2=sm([(25.36,54.25),(25.36,54.40),(25.18,54.62)])
RAIL=sm([(27.55,53.90),(26.85,54.30),(25.64,54.64),VIL,(24.45,54.86),(23.90,54.88),(23.49,54.75),(23.20,54.70),KYB,(21.81,54.63),KGD])
YB=(60,200,255);RB=(50,50,255);GB=(110,225,120);BB=(255,170,80)
def at(p,f):
    """point and heading (deg, 0 = up) on a screen line at fraction f"""
    d=np.r_[0,np.cumsum(np.hypot(*np.diff(p,axis=0).T))];L=d[-1]*min(max(f,0),1);i=max(min(np.searchsorted(d,L),len(p)-1),1);k=(L-d[i-1])/max(d[i]-d[i-1],1e-6);q=p[i-1]+(p[i]-p[i-1])*k;v=p[i]-p[i-1];return q,math.degrees(math.atan2(v[0],-v[1]))
def frac(p,R,lon):
    d=np.r_[0,np.cumsum(np.hypot(*np.diff(p,axis=0).T))];return d[np.abs(R[:,0]-lon).argmin()]/d[-1]
def head(p,f,w=.03):
    a,_=at(p,f-w);b,_=at(p,f+w);v=b-a;return at(p,f)[0],math.degrees(math.atan2(v[0],-v[1]))
def cars(im,p,fs,h,side=0,a=1,alt=True):
    for i,f in enumerate(fs):
        if 0<=f<=1:
            q,r=head(p,f);n=np.array([math.cos(math.radians(r)),math.sin(math.radians(r))])*side;im=obj(im,'car2' if (i%3==1 and alt) else 'car',q[0]+n[0],q[1]+n[1],h,r,a,(3,4))
    return im
def step(p,h,gap=1.35):return h*gap/np.hypot(*np.diff(p,axis=0).T).sum()
def lab(g,cam,p,s,t,col=YL,dy=62,dx=0):
    if t>0:x,y=cam.pt(*p);pillL(g,s,x+dx,y+dy,col,fa(t))
def dotp(g,cam,p,t,col=YL):x,y=cam.pt(*p);pin(g,x,y,t,col)
def m_tease(t,d):   # 13.7 three ways ; north 15.5 west 16.7 south 18.2 Poland 19.9
    c=fly(t,d,(24.55,54.95,8.0),(24.1,54.75,7.75),4.0,2.0,.10);im=ground(c);im=country(im,c,'LT',.85*eo(t/.4),.42);im=country(im,c,'PL',eo((t-6.0)/.5),.85)
    for R,t0 in((R_N,1.6),(R_W,2.8),(R_S,4.4)):
        p=c.pts(R);im=glow(im,p,GB,eio((t-t0)/1.5),8)
        im=cars(im,p,[((t-t0-.3)*.13-k*.11) for k in range(5) if (t-t0-.3)*.13-k*.11>0],60)
    im=name(im,c,'POLAND',22.6,53.45,150,eo((t-6.2)/.4));g=fin(im);dotp(g,c,VIL,t+.2);lab(g,c,VIL,'VILNIUS',t-.1,YL,64);return g.out()
def m_by(t,d):   # 54.7 Vilnius ; border 57.9 ; 30 km 60.9
    c=fly(t,d,(25.2,54.72,9.6),(25.52,54.62,9.75),1.0,2.0,.12);im=ground(c);im=country(im,c,'BY',eo((t-2.8)/.5),.62);b=M.border('LT','BY');im=glow(im,c.pts(b),RB,eio((t-2.4)/1.0),7)
    B=(25.68,54.57);im=glow(im,[c.pt(*VIL),c.pt(*B)],YB,eo((t-5.6)/.6),6);im=name(im,c,'BELARUS',25.93,54.42,26,eo((t-3.4)/.4));g=fin(im);dotp(g,c,VIL,t+.2);lab(g,c,VIL,'VILNIUS',t+.1,YL,-60);x,y=c.pt(25.48,54.63)
    bigL(g,'~30 KM',W/2,H-190,t-5.9,110);return g.out()
def m_empty(t,d):   # 79.9 ; eight to ten 81.4
    c=push(t,d,(25.1,54.72,9.1),(24.85,54.75,8.75),1.1);im=ground(c)
    for j,R in enumerate((R_N,R_W,R_S)):
        p=c.pts(R);im=glow(im,p,GB,1,6,.8);im=cars(im,p,[k*step(p,52)+.012+t*.006 for k in range(int(3+min(t,3.2)*6))],52)
    g=fin(im);dotp(g,c,VIL,t+1);bigL(g,'8 TO 10 DAYS',W/2,H*.82,t-1.4,140);return g.out()
def m_speed(t,d):   # 100.2 ; 160 km 103.5 ; that speed 106.6 ; 16 hours 107.6 ; to 113.3
    c=fly(t,d,(24.9,54.55,9.0),(24.35,54.43,8.75),1.6,2.4,.12);im=ground(c);im=country(im,c,'PL',eo((t-1.8)/.5),.7);p=c.pts(R_S[:105]);im=glow(im,p,YB,eio((t-.2)/2.6),7)
    im=cars(im,p,[k*step(p,58)+t*.0035+.01 for k in range(int(min(40,2+t*6)))],58)
    g=fin(im);dotp(g,c,VIL,t+.4);lab(g,c,VIL,'VILNIUS',t-.2,YL,-60);lab(g,c,PLB,'POLISH BORDER',t-2.9,BL,66)
    bigL(g,'~160 KM',W/2,H*.86,t-3.0,130,t-6.9 if t>6.9 else None);bigL(g,'~16 HOURS',W/2,H*.86,t-7.3,140,None,YL);return g.out()
def m_kal(t,d):   # 117.8 ; Kaliningrad 119.7 ; Russia 121.5 ; doesn't touch 125.3 ; Poland 130 Lithuania 130.8 ; NATO 131.7
    if t<7.3:c=fly(t,d,(21.3,54.75,6.9),(21.3,54.8,7.15),0,2,.06)
    else:c=fly(t-7.3,d,(21.3,54.8,7.2),(27.5,55.4,5.15),0,1.5,.05) if t<10.2 else fly(t-10.2,d,(27.5,55.4,5.18),(21.9,54.4,6.75),0,1.2,.08)
    im=ground(c);im=country(im,c,'KAL',eo((t-1.7)/.4),.85);im=country(im,c,'RU',eo((t-7.4)/.5)*(1-eo((t-10.4)/.5)),.62);im=country(im,c,'PL',eo((t-12.1)/.4),.85);im=country(im,c,'LT',eo((t-12.9)/.4),.85)
    im=name(im,c,'KALININGRAD',21.3,55.18 if t<10.2 else 55.1,190,eo((t-1.9)/.35)*(1-eo((t-7.3)/.3)));im=name(im,c,'RUSSIA',39,56.2,900,eo((t-8.0)/.4)*(1-eo((t-10.2)/.3)));im=name(im,c,'POLAND',20.8,53.0,300,eo((t-12.3)/.35));im=name(im,c,'LITHUANIA',23.9,55.35,250,eo((t-13.1)/.35))
    g=fin(im);return g.out()
def clock(g,x,y,r,f,a,txt=None,col=YL):
    """ring clock, f = share already used"""
    if a<=0:return
    c=g.c;c.new_path();c.arc(x,y,r+16,0,7);c.set_source_rgba(.03,.05,.09,.86*a);c.fill();c.arc(x,y,r,0,7);c.set_source_rgba(1,1,1,.20*a);c.set_line_width(16);c.stroke()
    c.arc(x,y,r,-1.5708,-1.5708+6.2832*max(f,.001));c.set_source_rgba(*col,a);c.set_line_width(16);c.stroke()
    for i in range(24):
        q=i*math.pi/12;c.move_to(x+(r-20)*math.cos(q),y+(r-20)*math.sin(q));c.line_to(x+(r-(34 if i%6==0 else 27))*math.cos(q),y+(r-(34 if i%6==0 else 27))*math.sin(q));c.set_source_rgba(1,1,1,.6*a);c.set_line_width(3);c.stroke()
    if txt:T0(c,txt,x,y+22,62,'OswaldHL700',(1,1,1),a,'c')
def m_drive(t,d):   # 138.0 ; clock 145.4 ; other side 149.5 ; 235 km 151.9 ; three hours 156.5 ; other 21 158-160.9
    c=fly(t,d,(25.6,54.6,8.6),(24.2,54.55,8.75),2.2,3.0,.05);im=ground(c);im=country(im,c,'LT',.8*eo((t-1.0)/.5)*(1-.55*eo((t-3)/1)),.45);im=country(im,c,'KAL',eo((t-11.4)/.5),.85);p=c.pts(R1);f=eio((t-7.0)/11.5) if t<18.6 else 1.;f=max(f,.012*cl(t/1.5))
    im=glow(im,p,(255,255,255),1,3,.35*eo((t-2)/.6));im=glow(im,p,YB,f,7);q,r=head(p,min(max(f,.03),.985),.02);im=obj(im,'car',q[0],q[1],104,r)
    g=fin(im);lab(g,c,(25.66,54.54),'BELARUS BORDER',t-.3,RUC,74,40);lab(g,c,KYB,'KYBARTAI',t-11.5,YL,66,30);k=eo((t-7.2)/.35)
    u=(3/24)*eio((t-15.4)/2.2);full=eio((t-20.0)/1.6);clock(g,W-250,250,132,u,k,('24 H' if t<17.0 else '3 H') if t<20.2 else '21 H')
    if full>0:
        cc=g.c;cc.new_path();cc.arc(W-250,250,132,-1.5708+6.2832/8,-1.5708+6.2832/8+6.2832*.875*full);cc.set_source_rgb(*RUC);cc.set_line_width(16);cc.stroke()
    bigL(g,'235 KM',W/2,H*.86,t-14.2,130,t-19.9 if t>19.9 else None);return g.out()
_rc=np.random.default_rng(15)
def i_cars(t,d):   # 160.9 ; 13,000 at 162.0 ; 1,493 at 167.3 ; 360 at 172.6
    im=base();n=130;k=int(n*eo((t-.3)/2.4));bad=sorted(_rc2.permutation(n)[:15].tolist());old=bad[:4]
    for i in range(k):
        x=160+(i%26)*64;y=150+(i//26)*150;b=i in bad and t>6.2+bad.index(i)*.05 if i in bad else False
        if t>11.6 and i in bad and i not in old:b=False
        im=obj(im,'car2' if i%3 else 'car',x,y,118,0,1 if (b or t<6.0) else .30,(3,4),1.)
        if b:g_=cv2.rectangle(im,(x-31,y-66),(x+31,y+66),(45,45,255),5,cv2.LINE_AA)
    g=G(im);bigL(g,'~13,000 CARS',W/2,950,t-1.0,120,t-6.0 if t>6.0 else None);bigL(g,'1,493 VIOLATIONS',W/2,950,t-6.4,120,t-11.4 if t>11.4 else None,(1,.42,.36));bigL(g,'360 THE YEAR BEFORE',W/2,950,t-11.7,120,None,YL)
    capP(g,'Lithuanian border guards, 2025 and 2024 · One car = 100');return g.out()
_rc2=np.random.default_rng(21);_p=_rc2.permutation(130);
class _R:
    def permutation(s,n):return _p
_rc2=_R()
WAN=[sm([(25.18,54.62),(24.4,55.0),(24.36,55.73),(23.3,55.93)]),sm([(24.53,54.58),(23.9,54.9),(22.6,55.4),(21.16,55.71)]),sm([(24.93,54.62),(24.05,54.4),(24.02,54.02)]),sm([(25.18,54.62),(25.6,55.2),(25.6,55.95)]),sm([(23.94,54.63),(23.9,54.9),(23.95,55.3),(22.3,55.98)])]
def m_wander(t,d):   # 174.6 ; around the country 178
    c=push(t,d,(24.0,55.0,7.7),(23.8,55.1,7.45),1.0);im=ground(c);im=country(im,c,'LT',.8,.40);im=glow(im,c.pts(R1),(255,255,255),1,3,.5)
    for j,R in enumerate(WAN):
        p=c.pts(R);f=eio((t-.7-j*.35)/2.6);im=glow(im,p,RB,f,6);q,r=head(p,min(max(f,.03),.97));im=obj(im,'car2' if j%2 else 'car',q[0],q[1],78,r,eo((t-.5-j*.35)/.3))
    return fin(im).out()
def m_two(t,d):   # 183.1 two roads ; both ending 184.9 ; fuel 186.8 ; stay 189 ; leave 190.6 ; detained 192
    c=fly(t,d,(24.35,54.55,8.75),(23.95,54.55,8.9),3,3,.08);im=ground(c);p1=c.pts(R1);p2=c.pts(R2);im=glow(im,p2,GB,eio((t-.4)/1.0),8);im=glow(im,p1,GB,eio((t-.2)/2.0),8)
    f=.10+.42*eio((t-1.8)/5.6);q,r=head(p1,f);off=c.pts(sm([(24.17,54.60),(24.05,54.75),(23.95,54.93)]))
    if t>7.4:
        k=eio((t-7.5)/1.3)*.62;im=glow(im,off,RB,k,7);q,r=head(off,max(k,.02))
    im=obj(im,'car',q[0],q[1],100,r);g=fin(im);dotp(g,c,KYB,t-1.6);lab(g,c,KYB,'KYBARTAI',t-1.8,YL,-62,30)
    if t>8.8:
        cc=g.c;kk=back((t-8.8)/.3);cc.new_path();cc.arc(q[0],q[1],64*kk,0,7);cc.set_source_rgba(1,.2,.16,1);cc.set_line_width(10);cc.stroke();cc.move_to(q[0]-45*kk,q[1]+45*kk);cc.line_to(q[0]+45*kk,q[1]-45*kk);cc.stroke()
    return g.out()
def i_bag(t,d):   # 254.2 tonight ; one thing 256.7
    im=base();im=np.ascontiguousarray(im);a=eo((t-.1)/.35);k=eio((t-2.4)/.8);fig(im,'phone',W/2-560*0,H/2,700,'c',a*(1-k)) if k<1 else None
    if t<2.6:
        g=G(im);q=.5+.5*math.sin(t*9);T0(g.c,'AIR ALERT',W/2,H/2-20,56,'OswaldHL700',(1,1,1),fa(t-.4),'c');T0(g.c,'LEAVE TONIGHT',W/2,H/2+50,34,'OswaldHL500',(1,1,1),fa(t-1.2),'c') if 0 else None;im=np.ascontiguousarray(g.out())
    if k>0:fig(im,'pack',W/2,H/2-20,int(760+10*t),'c',k)
    g=G(im);bigL(g,'+ 1 THING',W/2+610,H/2,t-3.6,120,None,YL);return g.out()
def m_alert(t,d):   # 273.6 suspected drone ; detected near the border 275.3
    c=push(t,d,(25.75,54.72,8.9),(25.7,54.70,9.15),1.1);im=ground(c);b=c.pts(M.border('LT','BY'));im=glow(im,b,RB,1,6);D0=np.array(c.pt(26.25,54.78));D1=np.array(c.pt(25.92,54.82));p=D0+(D1-D0)*eio(t/3.6);im=glow(im,[D0,p+1e-3],RB,1,5)
    g=fin(im);cc=g.c
    for j in range(3):
        r=((t*.7+j/3)%1);cc.new_path();cc.arc(*p,30+110*r,0,7);cc.set_source_rgba(1,.25,.2,.8*(1-r));cc.set_line_width(5);cc.stroke()
    cc.new_path();cc.arc(*p,30,0,7);cc.set_source_rgb(.92,.16,.13);cc.fill_preserve();cc.set_source_rgb(1,1,1);cc.set_line_width(4);cc.stroke();T0(cc,'?',p[0],p[1]+16,46,'OswaldHL700',(1,1,1),1,'c')
    dotp(g,c,VIL,t+.4);lab(g,c,VIL,'VILNIUS',t-.1,YL,64);return g.out()
def i_phone(t,d):   # 277.2 same message ; AIR ALERT 280.2 ; shelter 281.2
    im=np.ascontiguousarray(base());P=[(960,540,760)]+[(x,y,420) for x in(290,1630) for y in(300,780)]+[(x,540,560) for x in(590,1330)]
    for i,(x,y,h) in list(enumerate(P))[::-1]:fig(im,'phone',x,y,h,'c',eo((t-.1-i*.12)/.25))
    g=G(im);a=fa(t-2.6);T0(g.c,'AIR ALERT',960,520,66,'OswaldHL700',(1,1,1),a,'c');T0(g.c,'GO TO A SHELTER',960,590,38,'OswaldHL500',(1,1,1),fa(t-3.6),'c')
    for i,(x,y,h) in enumerate(P[1:]):T0(g.c,'AIR ALERT',x,y+10,34 if h<500 else 46,'OswaldHL700',(1,1,1),fa(t-2.7-i*.05),'c')
    return g.out()
def m_shot(t,d):   # 321.9 ; from Belarus 322.3 ; explosives 325 ; jets 326.8 ; shot 328.9 ; middle 330
    c=push(t,d,(24.9,55.0,7.9),(24.6,55.05,8.0),1.1);im=ground(c);im=country(im,c,'LT',.8,.40);im=country(im,c,'BY',.8,.55);R=sm([(26.3,54.55),(25.6,55.0),(25.0,55.20),(24.72,55.15)]);p=c.pts(R);k=eio((t-.3)/6.6);im=glow(im,p,RB,k,6);q,_=at(p,k);hit=t-7.4
    A=c.pts(sm([(23.39,55.89),(23.75,55.62),(24.25,55.42),(24.55,55.25)]));u=eio((t-4.9)/2.2)
    for s in(-1,1):
        a_,r=head(A,max(u*.92,.03),.05);n=np.array([math.cos(math.radians(r)),math.sin(math.radians(r))])*46*s;im=obj(im,'eurofighter',a_[0]+n[0],a_[1]+n[1],96,r,eo((t-4.7)/.3),(10,14))
    if u>.9 and hit<0:a_,_=head(A,.92,.05);im=glow(im,[a_,a_+(q-a_)*cl((t-6.8)/.6)+1e-3],(255,255,255),1,5)
    g=fin(im);cc=g.c
    if hit<0:
        cc.new_path();cc.arc(*q,26,0,7);cc.set_source_rgb(.92,.16,.13);cc.fill_preserve();cc.set_source_rgb(1,1,1);cc.set_line_width(4);cc.stroke()
    else:
        for r_,al,col in((150*eo(hit/.5),.5*(1-cl(hit/.8)),(1,.7,.25)),(80*eo(hit/.3),1-cl(hit/.7),(1,.95,.75))):cc.new_path();cc.arc(*q,max(r_,1),0,7);cc.set_source_rgba(*col,al);cc.fill()
        cc.set_source_rgba(1,.25,.2,fa(hit-.3));cc.set_line_width(11)
        for s in(1,-1):cc.move_to(q[0]-26,q[1]-26*s);cc.line_to(q[0]+26,q[1]+26*s);cc.stroke()
    lab(g,c,(23.39,55.93),'NATO JETS',t-4.6,BL,-40);return g.out()
def m_kyb(t,d):   # 349.7 back to the town at the end of the road
    c=fly(t,d,(23.6,54.65,8.7),(22.76,54.645,13.0),.3,2.6,.18);im=ground(c);f=eo((t-2.3)/.6);im=country(im,c,'KAL',eo(t/.3)*(1-eo((t-1.5)/.7)),.75);im=glow(im,c.pts(R1),YB,1,7,1-f);g=fin(im);x,y=c.pt(22.765,54.642)
    if t>2.6:lab(g,c,(22.773,54.642),'KYBARTAI',t-2.7,YL,0,0);lab(g,c,(22.727,54.6415),'RUSSIA',t-3.1,RUC,0,0)
    return g.out()
def m_nofly(t,d):   # 409.4 not in Kybartai ; forbidden 414.3 ; pond, next town 415.7
    c=fly(t,d,(22.765,54.643,12.7),(22.80,54.638,12.25),5.6,1.6,.06);im=ground(c);K=np.array(c.pt(22.768,54.641));V=np.array(c.pt(22.832,54.626));k=eio((t-6.6)/1.4);im=glow(im,[K,V],GB,k,6);q=K+(V-K)*k
    hz=np.zeros((H//4,W//4),np.uint8);cv2.ellipse(hz,(int(q[0]/4),int((q[1]-40)/4)),(40,30),0,0,360,200,-1);hz=cv2.resize(cv2.GaussianBlur(hz,(0,0),12),(W,H));im=cv2.add(im,cv2.merge([hz]*3)//2*1);im=obj(im,'drone',q[0],q[1]-40-8*math.sin(t*5),230,0,1,(10,60),1.);g=fin(im);cc=g.c
    if t<6.2:
        kk=back((t-3.8)/.35)*(1-eo((t-5.8)/.4))
        if t>3.8 and kk>0:cc.new_path();cc.arc(K[0],K[1]-40,150*kk,0,7);cc.set_source_rgb(1,.2,.16);cc.set_line_width(16);cc.stroke();cc.move_to(K[0]-106*kk,K[1]-40+106*kk);cc.line_to(K[0]+106*kk,K[1]-40-106*kk);cc.stroke()
    lab(g,c,(22.768,54.641),'KYBARTAI',t-.2,YL,150 if t<6.2 else 100);lab(g,c,(22.727,54.6415),'RUSSIA',t-1.8,RUC,0);lab(g,c,(22.832,54.626),'NEXT TOWN',t-7.0,(.35,.80,.55),90);return g.out()
def m_train(t,d):   # 512.6 ; Russia-Kaliningrad 515.6 ; three hours 518 ; EU 520
    c=fly(t,d,(24.6,54.4,6.7),(23.9,54.65,7.75),3.6,2.0,.08);im=ground(c);im=country(im,c,'LT',eo((t-4.6)/.5),.62);im=country(im,c,'KAL',.9*eo((t-1.0)/.5),.8);p=c.pts(RAIL);im=glow(im,p,(255,255,255),1,3,.55);k=.12+(frac(p,RAIL,22.98)-.12)*eio((t-.2)/8.6);im=glow(im,p,YB,k,6);q,r=head(p,k,.012);im=obj(im,'train',q[0],q[1],230,r)
    im=name(im,c,'KALININGRAD',21.35,54.99,150,eo((t-1.3)/.4)*(1-eo((t-4)/.4)));g=fin(im);bigL(g,'~3 HOURS IN THE EU',W/2,H*.87,t-5.2,112);return g.out()
def i_key(t,d):   # 570.9 ; key 572.4
    im=np.ascontiguousarray(base());k=eo((t-.9)/.5);fig(im,'key',W/2,H/2-10+40*(1-k),int(430+8*t),'c',k) if k>0 else None;g=G(im);return g.out()
def m_jump(t,d):   # 576.0 night ; before Kybartai 577.8 ; opened 579.5
    c=fly(t,d,(23.6,54.72,9.3),(23.02,54.68,10.9),0,4.2,.10);im=ground(c);im=cv2.LUT(im,(np.arange(256)*.55).astype(np.uint8));im=country(im,c,'KAL',.9,.6);p=c.pts(RAIL);im=glow(im,p,(255,255,255),1,3,.5);k=frac(p,RAIL,23.42)+(frac(p,RAIL,22.98)-frac(p,RAIL,23.42))*cl(t/d);im=glow(im,p,YB,k,6);q,r=head(p,k,.006);im=obj(im,'train',q[0],q[1],300,r);g=fin(im);lab(g,c,KYB,'KYBARTAI',t-1.6,YL,66);return g.out()
def i_wagon(t,d):   # 581.1 ; 40 km/h 582.4 ; brake 584 ; 
    if 'B' not in i_wagon.__dict__:
        r=np.random.default_rng(4);b=np.zeros((H,W+600,3),np.uint8)
        y=np.linspace(0,1,H)[:,None];b[:]=np.stack([30+26*y,22+18*y,14+12*y],-1)
        for x in np.arange(0,W+600,30):
            h=int(150+90*r.random());cv2.fillConvexPoly(b,np.int32([[x-46,760],[x,760-h],[x+46,760]]),(16,20,12),cv2.LINE_AA)
        b[755:]=(20,26,20);b[820:]=(16,18,20);i_wagon.B=cv2.GaussianBlur(b,(0,0),3)
    u=t*760;B=i_wagon.B;Wb=B.shape[1];im=np.take(B,(np.arange(W)-int(u*.45))%Wb,1);im=cv2.blur(im,(31,1));im=np.ascontiguousarray(im)
    for x in range(-200,W+300,150):xx=int((x-u)%(W+450))-225;cv2.rectangle(im,(xx,905),(xx+70,925),(30,34,38),-1)
    im=cv2.addWeighted(im,1,cv2.blur(im,(61,1)),0,0);cv2.rectangle(im,(0,893),(W,902),(70,74,80),-1)
    z=1+.03*t/d;ww=1700*z;b=M.sprite('wagon');h=ww*b.shape[0]/b.shape[1];jx=2*math.sin(t*23);x0=W/2;y0=902-h/2+jx
    im=over(im,b,np.float32([[0,0],[b.shape[1],0],[b.shape[1],b.shape[0]],[0,b.shape[0]]]),np.float32([[x0-ww/2,y0-h/2],[x0+ww/2,y0-h/2],[x0+ww/2,y0+h/2],[x0-ww/2,y0+h/2]]))
    im=cv2.LUT(im,np.clip(np.arange(256)*.80,0,255).astype(np.uint8));g=G(vig(im));bigL(g,'~40 KM/H',W/2,250,t-1.2,120);return g.out()
ESC=sm([(23.02,54.68),(23.9,54.95),(24.35,55.75),(24.1,56.95),(24.5,58.4),(24.75,59.44)]);FER=sm([(24.75,59.44),(24.85,59.8),HEL])
def m_escape(t,d):   # 610.3 ; landed 612.2 ; Latvia 617.0 Estonia 617.9 ferry 619 ; June 18 621.8 ; Finland 626.6
    c=fly(t,d,(23.3,54.8,8.0),(24.3,57.5,5.85),3.0,3.6,.10);im=ground(c)
    for k,t0 in(('LV',6.3),('EE',7.3),('FI',15.6)):im=country(im,c,k,eo((t-t0)/.5),.8)
    p=c.pts(ESC);k=eio((t-4.8)/3.8);im=glow(im,p,YB,k,7);f=c.pts(FER);kf=eio((t-8.7)/2.0);im=glow(im,f,YB,kf,7)
    if t<8.7:q,r=head(p,max(k,.02));im=obj(im,'car',q[0],q[1],96,r,eo((t-4.4)/.3))
    else:q,r=head(f,max(kf,.04));im=obj(im,'ferry',q[0],q[1],120,r,1-eo((t-11.5)/.5))
    g=fin(im);dotp(g,c,(23.02,54.68),t+.2);lab(g,c,(23.02,54.68),'THE JUMP · JUNE 17',t-.6,YL,64,20);dotp(g,c,HEL,t-11.2,(.35,.80,.55));lab(g,c,HEL,'HELSINKI · JUNE 18',t-11.6,(.35,.80,.55),-62);return g.out()
def nope(g,x,y,t):
    if t<=0:return
    k=back(t/.3);c=g.c;c.new_path();c.arc(x,y,46*k,0,7);c.set_source_rgba(.85,.13,.11,.96);c.fill();c.set_source_rgb(1,1,1);c.set_line_width(11)
    for s in(1,-1):c.move_to(x-19*k,y-19*k*s);c.line_to(x+19*k,y+19*k*s);c.stroke()
def m_dublin(t,d):   # 627.7 ; Finland 630.6 ; France 632.5 ; first country 636.5 ; Lithuania 638.6
    c=fly(t,d,(17.5,55.6,4.75),(18.6,55.2,4.85),6,3,.05);im=ground(c);im=country(im,c,'FI',.95*eo((t-2.6)/.4),.85);im=country(im,c,'FR',.95*eo((t-4.5)/.4),.85);im=country(im,c,'LT',eo((t-10.4)/.4),.9)
    a1=c.pts(arc(HEL,STR,h=-.12));im=glow(im,a1,YB,eio((t-3.6)/1.0),6);a2=c.pts(arc(STR,(23.9,55.1),h=-.14));im=glow(im,a2,RB,eio((t-9.6)/1.2),7);g=fin(im);nope(g,*c.pt(25.8,63.0),t-3.1);nope(g,*c.pt(2.6,46.6),t-5.0);lab(g,c,(23.9,55.3),'LITHUANIA',t-10.9,YL,70);return g.out()
def m_sov(t,d):   # 673.9 ; bridge 675.6 ; Russia 677.4 ; Lithuania 681
    c=fly(t,d,(21.95,55.07,10.4),(21.895,55.083,13.35),.1,2.0,.20);im=ground(c);g=fin(im);f=t-2.1
    if f>-.4:
        B0,B1=np.array(c.pt(21.8955,55.0812)),np.array(c.pt(21.9040,55.0850));
        lab(g,c,(21.884,55.0765),'SOVETSK · RUSSIA',t-3.3,RUC,0);lab(g,c,(21.905,55.0905),'PANEMUNĖ · LITHUANIA',t-6.6,YL,0)
    return g.out()
def i_fake(t,d):   # 769.9 ; Japanese 776.5 ; no followers 778.4 ; Paris 779.6 ; 2008 785
    im=np.ascontiguousarray(base());k=eo(t/.4);x0,y0,w,h=W/2-400,50,800,880;g=G(im);c=g.c;c.save();c.translate(0,60*(1-k));c.rectangle(x0+14,y0+20,w,h);c.set_source_rgba(0,0,0,.45*k);c.fill();c.rectangle(x0,y0,w,h);c.set_source_rgba(.93,.93,.90,k);c.fill();r=np.random.default_rng(8);y=y0+170;i=0
    while y<y0+h-60:
        a=eo((t-.4-i*.08)/.3)*k;c.rectangle(x0+60,y,90,16);c.set_source_rgba(.25,.30,.42,.75*a);c.fill();c.rectangle(x0+170,y,int(330+230*r.random()),16);c.set_source_rgba(.45,.46,.50,.6*a);c.fill();y+=40;i+=1
    T0(c,'TRANSCRIPT',x0+60,y0+92,54,'OswaldHL700',(.12,.14,.2),k,'l',0,False,0);q=fa(t-15.0)
    if q>0:c.rectangle(x0+540,y0+48,200,58);c.set_source_rgba(1,.83,.25,.75*q);c.fill();T0(c,'2008',x0+640,y0+94,46,'OswaldHL700',(.12,.14,.2),q,'c',0,False,0)
    c.restore();s=t-10.0
    if s>0:
        k2=back(s/.3);c.save();c.translate(W/2,520);c.rotate(-.16);c.scale(k2,k2);c.rectangle(-430,-90,860,180);c.set_source_rgba(.80,.10,.09,.93);c.fill();c.restore();c.save();c.translate(W/2,520);c.rotate(-.16);bigL(g,'“NEVER HAPPENED”',0,0,s,100);c.restore()
    T0(c,'PARIS AND LONDON',W/2,1000,40,'OswaldHL700',(1,1,1),fa(s-.3),'c');return g.out()
def m_troops(t,d):   # 797.5 ; 40,000 at 800 ; Lithuania 801.5 no 804.7 ; several times smaller 806.6 ; sent to Ukraine 811 destroyed 814
    q=eio((t-11.6)/1.6);c=Cam(21.4+7.0*q,54.75-2.3*q,7.7-2.35*q+.06*t/d);im=ground(c);im=country(im,c,'KAL',.95*eo(t/.4),.8);im=country(im,c,'UA',eo((t-12.6)/.5),.8);im=np.ascontiguousarray(im);v=['ru_soldier','ru_soldier2','ru_soldier3'];o=np.array(c.pt(21.35,54.72))
    s_=1-.72*q;k=eo((t-8.6)/.8)
    for i in range(40):
        x=o[0]+((i%10)-4.5)*66*s_;y=o[1]+((i//10)-1.6)*92*s_;keep=i in(12,14,16,18,23,25,27);a=eo((t-1.6-i*.03)/.25);a*=1 if keep else 1-.86*k
        if q>0 and not keep:a=0
        fig(im,v[i%3],x,y,int(128*s_),'c' if keep or k<.5 else 'd',a)
    if q>0:
        A=c.pt(21.4,54.7);B=c.pt(36.5,48.6);im=glow(im,M.np.array(c.pts(arc((21.4,54.7),(36.5,48.6),h=-.08))),RB,eio((t-12.4)/1.4),7)
        for i in range(12):
            u=eio((t-12.6-i*.09)/1.3);P=c.pts(arc((21.4,54.7),(36.5-(i%4)*.9,48.6+(i//4)*.8),h=-.08));z=P[int(89*u)];im=np.ascontiguousarray(im);fig(im,v[i%3],z[0],z[1]-20,76,'c' if t<15.8 else 'g',eo((t-12.6-i*.09)/.2)*(1-eo((t-16.4-i*.05)/.6)))
    g=fin(im);bigL(g,'40,000 ?',W/2,H*.86,t-2.4,130,t-7.4 if t>7.4 else None,YL);bigL(g,'SEVERAL TIMES SMALLER',W/2,H*.86,t-9.0,112,t-11.4 if t>11.4 else None);return g.out()
def m_baltic(t,d):   # 828.3 low 832 ; growing 833 ; highest around the Baltic 834.8
    c=fly(t,d,(18,57,4.6),(20.0,56.8,5.35),4.6,2.0,.10);im=ground(c);k=eo((t-6.2)/.7)
    if k>0:
        if 'P' not in m_baltic.__dict__:m_baltic.P=[(10.5,54.4),(12.5,54.3),(14.3,54.1),(18.5,54.6),(20,55),(21,56),(21.4,57.3),(24,57.4),(23.6,58.7),(27.8,59.6),(29.5,60),(26,60.4),(22.8,59.9),(21.3,61),(21.4,62.5),(19,62.9),(17.3,61.7),(17.3,60.6),(18.8,59.6),(16.8,58.4),(16.4,56.7),(14.4,55.6),(12.8,55.6),(12.2,56.2),(10.8,55.6)]
        m=np.zeros((H//4,W//4),np.uint8);cv2.fillPoly(m,[np.int32(c.pts(m_baltic.P)/4)],255);land=np.zeros_like(m)
        for n in('SEA',):pass
        m=cv2.GaussianBlur(m,(0,0),7);m=cv2.resize(m,(W,H));hsv=cv2.cvtColor(im,cv2.COLOR_BGR2HSV);sea=cv2.inRange(hsv,(90,60,0),(130,255,120));sea=cv2.GaussianBlur(sea,(0,0),2.5);m=cv2.multiply(m,sea,scale=1/255);q=(.42+.12*math.sin(t*3.2))*k;m3=cv2.merge([cv2.convertScaleAbs(m,alpha=q)]*3);im=cv2.add(cv2.multiply(im,255-m3,scale=1/255),cv2.multiply(np.full_like(im,(40,50,255)),m3,scale=1/255))
    g=fin(im);bigL(g,'LOW',W/2,H*.85,t-3.7,150,t-4.9 if t>4.9 else None);bigL(g,'BUT GROWING',W/2,H*.85,t-5.0,140,t-7.6 if t>7.6 else None,(1,.42,.36));return g.out()
SEA=sm([(28.35,59.70),(26.0,59.85),(23.0,59.35),(20.6,58.2),(19.6,56.6),(19.5,55.2),(19.88,54.63)])
def m_sea(t,d):   # 919.4 ; half by ship 921.3 ; 47 bn, two ferries 925.4 ; to 931
    c=push(t,d,(24,57.3,5.35),(23.6,57.2,5.5),1.2);im=ground(c);im=country(im,c,'KAL',eo((t-1.6)/.4),.9);im=country(im,c,'RU',.8*eo((t-.4)/.5),.5);p=c.pts(SEA);im=glow(im,p,BB,eio((t-1.0)/2.4),7)
    for i in range(1 if t<7.6 else 3):
        k=(.10+.062*t+(0 if i==0 else -.17*i-.02));
        if 0<k<1:q,r=head(p,k);im=obj(im,'ferry',q[0],q[1],150,r,1 if i==0 else eo((t-7.6-i*.3)/.35))
    g=fin(im);lab(g,c,(19.88,54.63),'KALININGRAD',t-2.0,RUC,76);lab(g,c,(28.35,59.70),'UST-LUGA',t-1.0,RUC,66);return g.out()
def m_vis(t,d):   # 935.3
    c=fly(t,d,(22.9,54.75,8.6),(22.72,54.455,12.3),.2,2.2,.15);im=ground(c);im=country(im,c,'KAL',.85*(1-eo((t-.9)/.7)),.6);g=fin(im)
    if t>1.9:lab(g,c,(22.735,54.4545),'VIŠTYTIS',t-2.2,YL,0);lab(g,c,(22.690,54.462),'RUSSIA',t-2.6,RUC,0)
    return g.out()
SCN={k[2:]:v for k,v in list(globals().items()) if k[:2] in('m_','i_') and callable(v)}
DUR=dict(tease=8.1,by=8.8,empty=4.0,speed=13.3,kal=16.0,drive=22.9,cars=13.7,wander=5.0,two=11.1,bag=7.2,alert=3.6,phone=5.8,shot=9.6,kyb=5.5,nofly=9.4,train=9.1,key=5.1,jump=5.1,wagon=8.0,escape=17.4,dublin=12.6,sov=8.4,fake=16.9,troops=18.0,baltic=11.0,sea=12.0,vis=5.4)
if __name__=='__main__':
    import time;r=[]
    for k in sys.argv[2].split(','):
        k,*q=k.split('@');d=DUR[k]
        for f in [float(v) for v in q] or [d*.4,d*.92]:
            t0=time.time();im=SCN[k](f,d);print(k,round(f,1),round(time.time()-t0,2));r.append(cv2.resize(im,(640,360),interpolation=cv2.INTER_AREA))
    while len(r)%3:r.append(r[-1]*0)
    cv2.imwrite(sys.argv[1],np.vstack([np.hstack(r[i:i+3]) for i in range(0,len(r),3)]),[1,86])
