import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from lib16 import *
MIR=(23.9047,50.6528);MIE=(23.8175,50.6594);HRU=(23.892,50.806);WYR=(23.37,51.565);PRZ=(23.934,50.471);MAL=(19.027,54.036);KGD=(20.51,54.71);BEL=(36.587,50.595);WAW=(21.01,52.23);SZC=(14.55,53.43);RZE=(22.0,50.04);HEL=(24.94,60.17)
def sm(P,n=26):
    P=np.array(P,float);Q=np.vstack([2*P[0]-P[1],P,2*P[-1]-P[-2]]);o=[]
    for i in range(1,len(Q)-2):
        a,b,c,d=Q[i-1:i+3]
        for u in np.linspace(0,1,n,endpoint=False):o.append(.5*((2*b)+(c-a)*u+(2*a-5*b+4*c-d)*u*u+(3*b-a-3*c+d)*u**3))
    return np.vstack([o,P[-1:]])
YB=(60,200,255);RB=(50,50,255);GB=(110,225,120);BB=(255,170,80);GN=(.35,.80,.55)
PUB=M.border('PL','UA');PUBL=[q for q in PUB if 50.15<q[1]<51.35]
# drone track: from the border westwards to the village, about 20 km (approximate)
TRK=sm([(24.62,50.80),(24.30,50.755),(24.08,50.715),(23.95,50.685),MIE])
def at(p,f):
    d=np.r_[0,np.cumsum(np.hypot(*np.diff(p,axis=0).T))];L=d[-1]*min(max(f,0),1);i=max(min(np.searchsorted(d,L),len(p)-1),1);k=(L-d[i-1])/max(d[i]-d[i-1],1e-6);q=p[i-1]+(p[i]-p[i-1])*k;v=p[i]-p[i-1];return q,math.degrees(math.atan2(v[0],-v[1]))
def lab(g,cam,p,s,t,col=YL,dy=62,dx=0,out=None):
    if t>0:x,y=cam.pt(*p);pillL(g,s,x+dx,y+dy,col,fa(t,out))
def dotp(g,cam,p,t,col=YL):x,y=cam.pt(*p);pin(g,x,y,t,col)
def blip(g,q,t,r=20,col=(.92,.16,.13),a=1):
    c=g.c
    for j in range(2):
        k=((t*.8+j/2)%1);c.new_path();c.arc(*q,r+70*k,0,7);c.set_source_rgba(1,.25,.2,.7*(1-k)*a);c.set_line_width(4);c.stroke()
    c.new_path();c.arc(*q,r,0,7);c.set_source_rgba(*col,a);c.fill_preserve();c.set_source_rgba(1,1,1,a);c.set_line_width(4);c.stroke()
def boom(g,q,h,R=150):
    if h<0:return
    c=g.c
    for r_,al,col in((R*eo(h/.6),.55*(1-cl(h/1.0)),(1,.6,.2)),(R*.55*eo(h/.35),1-cl(h/.8),(1,.95,.75))):c.new_path();c.arc(*q,max(r_,1),0,7);c.set_source_rgba(*col,al);c.fill()
def missile(im,q,r,h=74,col=(235,235,235),a=1):
    """simple cruise-missile shape seen from above, r in degrees (0 = up)"""
    if a<=0:return im
    r=math.radians(r);R=np.array([[math.cos(r),-math.sin(r)],[math.sin(r),math.cos(r)]]);B=np.array([[0,-.5],[.055,-.40],[.055,-.06],[.30,.06],[.30,.12],[.055,.07],[.055,.36],[.16,.46],[.16,.5],[-.16,.5],[-.16,.46],[-.055,.36],[-.055,.07],[-.30,.12],[-.30,.06],[-.055,-.06],[-.055,-.40]])*h@R.T
    ov=im.copy();cv2.fillPoly(ov,[np.int32((B+q+np.array([5,9]))*16)],(10,10,10),cv2.LINE_AA,shift=4);im=cv2.addWeighted(ov,.4*a,im,1-.4*a,0);ov=im.copy();cv2.fillPoly(ov,[np.int32((B+q)*16)],col,cv2.LINE_AA,shift=4);cv2.polylines(ov,[np.int32((B+q)*16)],True,(30,30,30),2,cv2.LINE_AA,shift=4);return cv2.addWeighted(ov,a,im,1-a,0)
def person(c,x,y,h,col,a=1):
    c.new_path();c.arc(x,y-h*.36,h*.13,0,7);c.set_source_rgba(*col,a);c.fill();w=h*.17;t=y-h*.19;b=y+h*.5;r=h*.10
    c.new_path();c.arc(x-w+r,t+r,r,3.1416,4.7124);c.arc(x+w-r,t+r,r,-1.5708,0);c.line_to(x+w,y+h*.17);c.line_to(x+h*.10,y+h*.17);c.line_to(x+h*.09,b);c.line_to(x-h*.09,b);c.line_to(x-h*.10,y+h*.17);c.line_to(x-w,y+h*.17);c.close_path();c.set_source_rgba(*col,a);c.fill()
def grid(g,lit,t,x0=300,y0=175,dx=69.5,dy=145,h=112,col=GN,off=(.42,.46,.54),part=0,ring=0,ra=0):
    """100 people, lit of them coloured"""
    c=g.c
    for i in range(100):
        x=x0+(i%20)*dx;y=y0+(i//20)*dy;a=eo((t-i*.008)/.25)
        if a<=0:continue
        person(c,x,y,h,off,a*.92)
        if i<ring and i>=lit and ra>0:
            person(c,x,y,h,(.16,.42,.32),a*ra)
        k=cl(lit-i)
        if k>0:person(c,x,y,h,col,a) if k>=1 else (c.save(),c.rectangle(x-h*.2,y+h*.5-h*k,h*.4,h*k+2),c.clip(),person(c,x,y,h,col,a),c.restore())
def put(im,n,x,y,w,a=1):
    b=M.sprite(n);return fig(im,n,x,y,int(w*b.shape[0]/b.shape[1]),'c',a)
def warp(im,n,cx,cy,w,a=1,al=1.):
    """cut-out with sub-pixel motion; width w"""
    b=M.sprite(n);bh,bw=b.shape[:2];h=w*bh/bw;return over(im,b,np.float32([[0,0],[bw,0],[bw,bh],[0,bh]]),np.float32([[cx-w/2,cy-h/2],[cx+w/2,cy-h/2],[cx+w/2,cy+h/2],[cx-w/2,cy+h/2]]),a)
# ------------------------------------------------------------------------------------------------
def i_four(t,d):   # 27.1 warning ; about four people 32.8 ; 96 at 37
    g=G(base());grid(g,4*eo((t-2.2)/.6),t);bigL(g,'4 IN 100',W/2,955,t-2.4,118,None,YL);return g.out()
def m_where(t,d):   # 42.3 ; far east 45.5 ; twenty km from Ukraine 47.5 -50.4
    c=fly(t,d,(20.6,51.6,6.0),(23.98,50.66,10.4),1.1,2.6,.12);im=ground(c);k=1-eo((t-2.6)/.8);im=country(im,c,'PL',eo(t/.4)*max(k,.0),.82);im=country(im,c,'UA',eo((t-4.6)/.5),.45);im=glow(im,c.pts(PUBL),(255,255,255),1,3,.7)
    im=name(im,c,'UKRAINE',24.42,50.62,24,eo((t-5.0)/.4));g=fin(im)
    if t>2.6:dotp(g,c,MIR,t-2.6);lab(g,c,MIR,'MIRCZE',t-2.9)
    return g.out()
def m_path(t,d):   # 56.7 crossed 57.6 ; 2.5 minutes 61 ; twenty km 64 ; Mietkie 67.6-69.4
    c=push(t,d,(24.15,50.72,10.0),(24.02,50.70,10.75),1.1);im=ground(c);im=country(im,c,'UA',.8,.40);im=glow(im,c.pts(PUBL),RB if t>1.0 else (255,255,255),1,6 if t>1 else 3)
    p=c.pts(TRK);k=.60*eio(t/1.7)+.40*eio((t-1.5)/8.4);im=glow(im,p,RB,k,6);q,_=at(p,k);g=fin(im);hit=t-9.9
    if hit<0:blip(g,q,t)
    else:boom(g,q,hit);pin(g,*c.pt(*MIE),hit-.1,RD)
    if t>3.2:clockm(g,W-250,250,132,2.5/60*0+cl((t-3.2)/3.0),fa(t-3.2),'%d:%02d'%divmod(int(150*cl((t-3.2)/3.0)),60))
    bigL(g,'20 KM',W/2,H*.86,t-7.0,130);lab(g,c,MIE,'MIĘTKIE-KOLONIA',t-10.9,YL,70);return g.out()
def clockm(g,x,y,r,f,a,txt,col=YL):
    if a<=0:return
    c=g.c;c.new_path();c.arc(x,y,r+16,0,7);c.set_source_rgba(.03,.05,.09,.86*a);c.fill();c.arc(x,y,r,0,7);c.set_source_rgba(1,1,1,.20*a);c.set_line_width(16);c.stroke();c.arc(x,y,r,-1.5708,-1.5708+6.2832*max(f,.001));c.set_source_rgba(*col,a);c.set_line_width(16);c.stroke();T0(c,txt,x,y+24,68,'OswaldHL700',(1,1,1),a,'c')
def m_jam(t,d):   # 98.4 probably Russian ; jamming 101.4 ; off course 103.4
    c=push(t,d,(24.6,50.72,9.0),(24.35,50.71,9.7),1.1);im=ground(c);im=country(im,c,'UA',.8,.40);im=glow(im,c.pts(PUBL),(255,255,255),1,3,.8)
    A=sm([(25.6,50.95),(25.1,50.90),(24.62,50.80)]);plan=c.pts(sm([(24.62,50.80),(24.55,50.60),(24.45,50.30)]));p=c.pts(np.vstack([A,TRK[1:]]));k=eio((t-.2)/5.3);J=np.array(c.pt(24.72,50.66))
    im=glow(im,p,RB,k,6);q,_=at(p,k)
    if t>2.6:im=dash(im,plan,(235,235,235),eo((t-2.8)/.8)*.75)
    g=fin(im);cc=g.c
    if t>2.6:
        for j in range(4):
            r=((t*.55+j/4)%1);cc.new_path();cc.arc(*J,30+230*r,0,7);cc.set_source_rgba(.45,.75,1,.85*(1-r)*fa(t-2.6));cc.set_line_width(5);cc.stroke()
        lab(g,c,(24.72,50.66),'JAMMING',t-2.9,BL,0)
    blip(g,q,t);return g.out()
def dash(im,p,col,a):
    if a<=0:return im
    ov=im.copy();L=np.r_[0,np.cumsum(np.hypot(*np.diff(p,axis=0).T))]
    for s in np.arange(0,L[-1],34):
        P=[at(p,min((s+u)/L[-1],1))[0] for u in(0,18)];cv2.line(ov,tuple(int(v) for v in P[0]),tuple(int(v) for v in P[1]),col,5,cv2.LINE_AA)
    return cv2.addWeighted(ov,a,im,1-a,0)
def m_three(t,d):
    t=max(t-1.1,0)   # 128.0 ; 129.1 Nov 20 ; three missiles 131 ; Warsaw asked 135.5 ; Why wait 138.2 ; Why not shoot earlier 140.6 ; -144.8
    c=push(t,d,(25.3,51.0,6.9),(24.9,51.0,7.25),1.1);im=ground(c);im=country(im,c,'PL',.9*eo(t/.4),.72);im=country(im,c,'UA',.9*eo(t/.4),.42);im=glow(im,c.pts(PUB),(255,255,255),1,4,.9)
    P=[sm([(29.5,51.15),(26.5,51.3),(23.6,51.4),(22.75,51.42)]),sm([(29.7,50.9),(26.6,50.9),(23.9,50.85),(22.95,50.8)]),sm([(29.4,49.6),(26.4,50.1),(23.8,50.3),(22.7,50.3)])];late=t>11.2;hits=[]
    for i,R in enumerate(P):
        p=c.pts(R)
        if not late:k=eio((t-1.2-i*.25)/3.6)
        else:k=.52*eio((t-11.2-i*.15)/1.7)
        if k<=0:continue
        im=glow(im,p,RB,k,5);q,r=at(p,k);done=(not late and k>=.999) or (late and k>=.519)
        if not done:im=missile(im,q,r,84)
        hits.append((q,t-(1.2+i*.25+3.55) if not late else t-(12.9+i*.15)))
        if late:
            S=np.array(c.pt(22.6,51.9-i*.75));u=eio((t-11.7-i*.12)/1.2);e=np.array(at(p,.52)[0]);im=glow(im,[S,S+(e-S)*max(u,.01)],YB,1,5,1-.6*eo((t-13.2)/.5))
    g=fin(im)
    for q,h in hits:
        if h>0:boom(g,q,h,130)
        if h>.3 and not late:
            pin(g,*q,h-.3,RD)
    return g.out()
def m_flow(t,d):   # 160.1 missiles and drones keep flying along that border
    c=push(t,d,(24.6,50.6,7.4),(24.3,50.7,7.75),1.1);im=ground(c);im=country(im,c,'PL',.85,.55);im=country(im,c,'UA',.85,.40);im=glow(im,c.pts(PUB),(255,255,255),1,4,.9);R=np.random.default_rng(6);Q=[]
    for i in range(16):
        y0=51.9-2.6*R.random();a_=.45*R.random();p=c.pts(sm([(28.2,y0+.3),(25.8,y0),(24.6+a_,y0-.35),(24.35+a_,y0-1.2)]));k=(t*.13+R.random())%1;q,r=at(p,k);b=max(k-.14,0);im=glow(im,[at(p,b+(k-b)*u)[0] for u in np.linspace(0,1,8)],RB,1,4,.8)
        if i%3==0:im=missile(im,q,r,60)
        else:Q.append(q)
    g=fin(im)
    for q in Q:g.c.new_path();g.c.arc(*q,10,0,7);g.c.set_source_rgb(.92,.16,.13);g.c.fill_preserve();g.c.set_source_rgb(1,1,1);g.c.set_line_width(3);g.c.stroke()
    return g.out()
_pts=None
def pts88():
    """dots inside Poland, denser near the big cities"""
    global _pts
    if _pts is None:
        r=np.random.default_rng(16);ring=np.array(max(CT_['PL'],key=len),np.float32);C_=[(21.01,52.23,9),(19.94,50.06,6),(19.0,50.25,10),(17.03,51.11,5),(16.93,52.41,5),(18.6,54.4,6),(19.46,51.77,5),(14.55,53.43,3),(22.57,51.25,3),(22.0,50.04,3),(23.16,53.13,2),(18.0,53.1,3)];w=np.array([c[2] for c in C_],float);w/=w.sum();o=[]
        while len(o)<1500:
            if r.random()<.45:i=r.choice(len(C_),p=w);x,y=C_[i][0]+r.normal(0,.22),C_[i][1]+r.normal(0,.14)
            else:x,y=r.uniform(14,24.2),r.uniform(49,54.9)
            if cv2.pointPolygonTest(ring,(float(x),float(y)),False)>=0:o.append((x,y))
        _pts=np.array(o)
    return _pts
CT_=M.CT
def m_dots(t,d):   # 175.0 88,000 ; 24 million 179 ; half 181.5-183.2
    c=push(t,d,(19.4,51.75,6.3),(19.4,51.75,6.55),1.1);im=ground(c);im=country(im,c,'PL',.8,.35);P_=c.pts(pts88());n=int(1500*eo((t-.3)/2.8));ov=im.copy()
    for x,y in P_[:n]:cv2.circle(ov,(int(x*8),int(y*8)),52,(60,60,235),-1,cv2.LINE_AA,3);cv2.circle(ov,(int(x*8),int(y*8)),52,(255,255,255),1,cv2.LINE_AA,3)
    im=cv2.addWeighted(ov,.9,im,.1,0);g=fin(im);bigL(g,'88,000 PLACES',W/2,H*.87,t-.8,120,t-3.6 if t>3.6 else None);bigL(g,'~24 MILLION PEOPLE',W/2,H*.87,t-3.8,116,None,YL);return g.out()
def m_cities(t,d):   # 187.7 Szczecin
    c=fly(t,d,(18.0,52.3,6.1),(14.75,53.43,8.4),.2,1.8,.10);im=ground(c);im=country(im,c,'PL',.8*(1-eo((t-1.2)/.8)),.5);g=fin(im);dotp(g,c,SZC,t-.3);lab(g,c,SZC,'SZCZECIN',t-.8);return g.out()
_CON=None
def i_shut(t,d):   # 195.2 one entrance filled with concrete ; other one closed 197.8 -199.8
    global _CON
    im=np.ascontiguousarray(base())
    for i in(0,1):fig(im,'door',W/2+(i*2-1)*400,H/2,860,'c',eo((t-.05-i*.1)/.3))
    b=M.sprite('door').shape;w=860*b[1]/b[0];x0,y0,x1,y1=int(W/2-400-w*.41),int(H/2-430+860*.05),int(W/2-400+w*.41),int(H/2+430)
    if _CON is None:
        r=np.random.default_rng(2);n=cv2.resize(r.normal(0,1,(60,44)).astype(np.float32),(x1-x0,y1-y0),interpolation=cv2.INTER_CUBIC)*7+cv2.GaussianBlur(r.normal(0,1,(y1-y0,x1-x0)).astype(np.float32),(0,0),1.2)*11;_CON=np.clip(n[...,None]+np.array([142,146,148]),0,255).astype(np.uint8)
    k=eio((t-.6)/1.1);h=int((y1-y0)*k)
    if h>4:im[y1-h:y1,x0:x1]=_CON[-h:];cv2.rectangle(im,(x0,y1-h),(x1,y1),(70,72,74),3)
    g=G(im);s=t-3.0
    if s>0:
        z=back(s/.3);c=g.c;x,y=W/2+400-30,H/2;c.set_line_width(34);c.set_source_rgba(.88,.12,.10,.95)
        for q in(1,-1):c.move_to(x-190*z,y-190*z*q);c.line_to(x+190*z,y+190*z*q);c.stroke()
    return g.out()
def m_gone(t,d):   # 200.0 city admitted ; take it off the map 203.6 -204.9
    c=push(t,d,(14.57,53.43,8.0),(14.55,53.43,8.7),1.1);im=ground(c);g=fin(im);x,y=c.pt(*SZC);k=eo((t-3.3)/.5);cc=g.c
    lab(g,c,SZC,'SZCZECIN',t+.3)
    if k<1:
        s=back((t-.2)/.4)*(1-k)
        if s>0:cc.new_path();cc.arc(x,y-62*s,40*s,2.4,.74);cc.line_to(x,y);cc.close_path();cc.set_source_rgb(.80,.12,.12);cc.fill_preserve();cc.set_source_rgb(1,1,1);cc.set_line_width(5);cc.stroke();cc.new_path();cc.arc(x,y-62*s,14*s,0,7);cc.set_source_rgb(1,1,1);cc.fill()
    return g.out()
def i_nine(t,d):   # 482.4 nine new sirens -485.3
    im=np.ascontiguousarray(base())
    for i in range(9):fig(im,'siren',W/2+(i-4)*200,H/2+(40 if i%2 else -40),620,'c',eo((t-.15-i*.13)/.25))
    return G(im).out()
def i_six(t,d):   # 657.7 six of the 32 districts ; not a single place 661 -664.4
    g=G(base());c=g.c;bad=(3,9,14,20,25,30)
    for i in range(32):
        x=W/2+(i%8-3.5)*190;y=250+(i//8)*165;a=eo((t-i*.02)/.25);s=66;q=eo((t-1.0-bad.index(i)*.12)/.3) if i in bad else 0
        c.new_path();c.move_to(x-s,y+52);c.line_to(x-s,y-8);c.line_to(x,y-62);c.line_to(x+s,y-8);c.line_to(x+s,y+52);c.close_path();c.set_source_rgba(.42+.46*q,.46-.30*q,.54-.40*q,a);c.fill()
    bigL(g,'0 PLACES',W/2,960,t-3.6,124,None,(1,.42,.36));return g.out()
def m_rze(t,d):   # 205.4 Rzeszow
    c=fly(t,d,(16.5,52.4,6.1),(22.0,50.04,7.9),0,1.6,.10);im=ground(c);im=country(im,c,'PL',.8*(1-eo((t-1.0)/.8)),.5);g=fin(im);dotp(g,c,RZE,t-.6);lab(g,c,RZE,'RZESZÓW',t-1.0);return g.out()
def i_pct(t,d):   # 243.4 ; 1.4 million 249.4 ; 38 million 252.4 ; 3.8 % 254.7 -256.6
    g=G(base());grid(g,3.8*eo((t-6.0)/.7),t);bigL(g,'1.4 MILLION',W/2,955,t-6.0,118,t-8.9 if t>8.9 else None);bigL(g,'OUT OF 38 MILLION',W/2,955,t-9.1,112,t-11.1 if t>11.1 else None);bigL(g,'3.8%',W/2,955,t-11.3,140,None,YL);return g.out()
def i_two3(t,d):   # 257.0 two out of three 258.3 -261.6
    im=np.ascontiguousarray(base())
    for i in range(3):fig(im,'door',W/2+(i-1)*520,H/2-20,690,'c',eo((t-.1-i*.12)/.3))
    g=G(im);c=g.c
    for i in(0,1):
        k=t-1.5-i*.3
        if k>0:
            s=back(k/.3);x,y=W/2+(i-1)*520-20,H/2-20;c.set_line_width(30);c.set_source_rgba(.88,.12,.10,.95)
            for q in(1,-1):c.move_to(x-150*s,y-150*s*q);c.line_to(x+150*s,y+150*s*q);c.stroke()
    return g.out()
def i_house(t,d):   # 276.1 inside the house ; two walls 279.6 ; away from windows 281.9 -285.2
    im=np.ascontiguousarray(base());z=1+.10*eio((t-1.5)/6);w=1220*z;cx,cy=W/2-20*(z-1)*10,H/2+10;im=warp(im,'house',cx,cy,w,eo(t/.35));b=M.sprite('house').shape;h=w*b[0]/b[1];Pq=lambda u,v:(cx-w/2+u*w,cy-h/2+v*h)
    R=[(.434,.53),(.516,.452),(.69,.553),(.69,.655),(.603,.735),(.440,.675)];k=eo((t-3.4)/.6);g=G(im)
    if k>0:
        q=np.array([Pq(*p) for p in R]);m=np.zeros((H,W),np.uint8);cv2.fillPoly(m,[np.int32(q)],255);m=cv2.GaussianBlur(m,(0,0),5);m3=cv2.merge([m]*3);src=im[...,:3];dk=cv2.convertScaleAbs(src,alpha=1-.55*k);im=cv2.add(cv2.multiply(src,m3,scale=1/255),cv2.multiply(dk,255-m3,scale=1/255));g=G(im);border(g,q,eio((t-3.5)/.9),AM,7)
    if t>5.7:
        c=g.c
        for j,(u,v) in enumerate([(.215,.415),(.425,.385)]):
            x,y=Pq(u,v);s=back((t-5.7-j*.2)/.3) if t>5.7+j*.2 else 0
            if s>0:
                c.set_source_rgba(.92,.14,.11,.97);c.set_line_width(15)
                for e in(1,-1):c.move_to(x-40*s,y-40*s*e);c.line_to(x+40*s,y+40*s*e);c.stroke()
    return g.out()
def m_wyr(t,d):   # 290.4 ; Wyryki-Wola 294.4 -297
    c=fly(t,d,(23.75,50.75,8.3),(23.40,51.56,8.55),.6,2.4,.12);im=ground(c);im=glow(im,c.pts(M.border('PL','BY')),(255,255,255),1,3,.7);im=glow(im,c.pts(PUB),(255,255,255),1,3,.7);g=fin(im);lab(g,c,MIR,'MIRCZE',t-.1,YL,60);dotp(g,c,MIR,t+.4);dotp(g,c,WYR,t-2.8);lab(g,c,WYR,'WYRYKI-WOLA',t-3.8,YL,66);return g.out()
def m_across(t,d):   # 389.6 ; cross the whole country 393.6 ; Malbork 397.2 -399
    c=fly(t,d,(20.6,51.9,6.45),(19.2,53.95,8.0),3.4,3.8,.08);im=ground(c);im=country(im,c,'PL',.75*(1-eo((t-6.4)/.7)),.40);p=c.pts(arc(MIR,MAL,h=.10));im=glow(im,p,YB,eio((t-3.0)/4.0),7);g=fin(im);dotp(g,c,MIR,t);lab(g,c,MIR,'MIRCZE',t-.1);dotp(g,c,MAL,t-6.8);lab(g,c,MAL,'MALBORK',t-7.4);return g.out()
SH_=dict(door=(.865,.55),beds=(.20,.60),water=(.66,.58),filt=(.445,.50),gen=(.445,.50))
def i_shelter(t,d):   # 433.9 go down ; door 436.3 ; beds 438.4 ; water 439.4 food 440 ; air 441.8 ; generator 443.4 ; 48 hours 446.3 -450.3
    K_=[(0,(.5,.45),1.0),(.9,(.72,.52),1.7),(2.3,(.80,.52),2.5),(4.2,(.17,.60),2.5),(5.3,(.60,.60),2.3),(7.2,(.45,.52),2.9),(9.3,(.45,.50),3.1),(11.3,(.5,.48),1.12)]
    a=K_[0]
    u,v,z=a[1][0],a[1][1],a[2]
    for q in K_[1:]:
        e=eio((t-q[0])/.95);u+=(q[1][0]-u)*e;v+=(q[1][1]-v)*e;z+=(q[2]-z)*e
    z*=1+.008*t;b=M.sprite('shelter');w=1240*z;h=w*b.shape[0]/b.shape[1];cx=W/2-(u-.5)*w;cy=H/2-(v-.5)*h
    if z<1.3:cy-=30
    im=warp(np.ascontiguousarray(base()),'shelter',cx,cy,w,eo(t/.35));g=G(im);bigL(g,'48 HOURS',W/2,H*.90,t-12.2,120,None,YL);return g.out()
def m_kal(t,d):   # 460.2 ; Kaliningrad 462.9 ; 100 km 467.5 -469.4
    c=fly(t,d,(19.3,54.0,8.0),(19.9,54.42,8.05),1.6,1.6,.10);im=ground(c);im=country(im,c,'KAL',eo((t-2.7)/.5),.82);im=name(im,c,'KALININGRAD',21.15,54.86,74,eo((t-3.2)/.4));A=c.pt(*MAL);B=c.pt(20.35,54.68);im=glow(im,[A,B],YB,eio((t-6.0)/1.1),7);g=fin(im);dotp(g,c,MAL,t+.3);lab(g,c,MAL,'MALBORK',t-.1);bigL(g,'~100 KM',W/2-60,H*.88,t-7.1,120);return g.out()
def i_count(t,d):
    t=t-1.6   # 496.7 ; 498.3 180 ; 501.5 195 ; together 375 504.7 ; 60,000 507.9 -512.4
    im=np.ascontiguousarray(base());g=G(im);c=g.c;k=eio((t-9.0)/1.6);n1=int(180*eo((t-.4)/1.6));n2=int(195*eo((t-3.3)/1.6))
    if t<0:return base()
    for i in range(375):
        s=0 if i<180 else 1;j=i if s==0 else i-180
        if j>=(n1 if s==0 else n2):continue
        q=eio((t-6.0)/.9);x=(200 if s==0 else 1000)+(j%18)*42;y=190+(j//18)*56;xx=520+(i%25)*36;yy=170+(i//25)*42;x+=(xx-x)*q;y+=(yy-y)*q;hh=50-10*q
        x+=(W/2+((i%25)-12)*3.2-x)*k;y+=(430+((i//25)-7)*3.8-y)*k;hh*=1-.86*k;person(c,x,y,hh,GN,1-cl((t-10.0)/.4))
    if k>0:
        if 'B' not in i_count.__dict__:
            m=np.zeros((H,W,3),np.uint8);R=np.random.default_rng(3)
            for a in range(60000//10):
                u=R.random()*6.2832;r=(R.random()**.5);x,y=W/2+r*800*math.cos(u),430+r*385*math.sin(u)
                if abs(x-W/2)<55 and abs(y-430)<48:continue
                cv2.circle(m,(int(x*8),int(y*8)),24,(150,140,128),-1,cv2.LINE_AA,3)
            i_count.B=m
        im2=g.out();im2=cv2.add(im2,cv2.convertScaleAbs(i_count.B,alpha=k));g=G(im2)
        for a in range(37):r=5.2*math.sqrt(a+.5);u=a*2.39996;g.c.new_path();g.c.arc(W/2+r*math.cos(u)*1.25,430+r*math.sin(u)*1.25,3.4,0,7);g.c.set_source_rgba(*GN,cl((t-10.0)/.4));g.c.fill()
        capP(g,'One dot = 10 people')
    bigL(g,'180',520,900,t-.8,130,t-6.0 if t>6.0 else None);bigL(g,'195',1370,900,t-3.6,130,t-6.0 if t>6.0 else None);bigL(g,'375 PLACES',W/2,930,t-6.4,126,t-9.0 if t>9.0 else None);bigL(g,'60,000 PEOPLE',W/2,945,t-9.9,126,None,YL)
    return g.out()
def i_sum(t,d):   # 538.8 ; 11 million 543.8 ; 30,000 546.4 ; 7,000 dollars 549.6 -552.6
    im=np.ascontiguousarray(base());a=eo((t-.2)/.35);k=eio((t-7.0)/.8);z=1+.006*t
    for s in(-1,1):im=warp(im,'shelter',W/2+s*(440-0*k),H/2-120-900*k,800*z,a)
    g=G(im);bigL(g,'11 MILLION ZŁOTY',W/2,H*.80,t-4.4,120,t-6.9 if t>6.9 else None)
    if t>7.0:
        person(g.c,W/2,400,520*back((t-7.1)/.4),GN,fa(t-7.0));bigL(g,'~30,000 ZŁOTY',W/2,H*.80,t-7.6,124,t-10.3 if t>10.3 else None);bigL(g,'~$7,000 PER PERSON',W/2,H*.80,t-10.5,120,None,YL)
    return g.out()
def i_level(t,d):   # 552.8 ; half a million 558.5 ; from 4 at 563.4 to 5 565.8 ; own sum 566.6-569.5
    g=G(base());v=4*eo((t-.2)/.4)+1.4*eio((t-12.3)/1.0);grid(g,v,t+1);bigL(g,'+ ~560,000 PLACES',W/2,955,t-5.8,112,t-10.4 if t>10.4 else None);bigL(g,'4%',W/2,955,t-10.6,136,t-12.6 if t>12.6 else None);bigL(g,'A LITTLE OVER 5%',W/2,955,t-12.8,118,None,YL);return g.out()
def i_half(t,d):   # 573.1 plan ; half 576.4-578
    g=G(base());k=eo((t-2.9)/.8);grid(g,5.4,t+2,ring=int(50*eo((t-2.6)/1.0)),ra=1);bigL(g,'GOAL: HALF',W/2,955,t-3.0,124,None,YL);return g.out()
def i_flats(t,d):   # 588.4 ; underground 591.4 ; hide 593.8 ; car park 595 -600.8
    b=M.sprite('flats');e=eio((t-2.6)/1.4);z=1+.75*e+.004*t;w=1000*z;h=w*b.shape[0]/b.shape[1];cy=H/2+10-(.86-.5)*h*e*.98;im=warp(np.ascontiguousarray(base()),'flats',W/2,cy,w,eo(t/.35));k=eo((t-3.4)/.6)
    y=cy-h/2+h*.765
    if k>0:
        yy=max(int(y),0);xa,xb=max(int(W/2-w/2),0),min(int(W/2+w/2)+1,W);im=np.ascontiguousarray(im);im[:yy,xa:xb]=cv2.convertScaleAbs(im[:yy,xa:xb],alpha=1-.62*k)
    g=G(im)
    if k>0:x0,x1=W/2-w*.495,W/2+w*.495;border(g,np.array([(x0,y),(x1,y),(x1,cy+h*.495),(x0,cy+h*.495)]),eio((t-3.6)/1.0),AM,7)
    if t>5.0:
        for i in range(26):
            a=eo((t-5.0-i*.05)/.3);person(g.c,W/2-w*.44+i*w*.0352,cy+h*.435-(i%2)*16,96*z/1.75,GN,a)
    return g.out()
def m_prz(t,d):   # 605.7 ; Nov 2022 609.3 ; missile 613 ; Przewodow 616.4 -617.4
    c=fly(t,d,(23.9,50.7,9.3),(23.95,50.52,10.2),2.8,1.6,.12);im=ground(c);im=country(im,c,'UA',.8,.40);im=glow(im,c.pts(PUBL),(255,255,255),1,3,.8);p=c.pts(sm([(24.9,50.35),(24.4,50.45),PRZ]));k=eio((t-5.6)/2.6);im=glow(im,p,RB,k,5) if t>5.6 else im;q,r=at(p,k)
    if 5.6<t<8.2:im=missile(im,q,r,80)
    g=fin(im);dotp(g,c,MIR,t+.3);lab(g,c,MIR,'MIRCZE',t-.4,YL,-60);boom(g,q,t-8.2);
    if t>8.4:pin(g,*c.pt(*PRZ),t-8.4,RD)
    bigL(g,'2022',W-330,190,t-3.9,130);lab(g,c,PRZ,'PRZEWODÓW',t-10.6,RUC,68);return g.out()
def m_fin(t,d):   # 668.6 ; Finland 671.4 ; 80-90 percent 673.7 -678
    c=push(t,d,(27,58.9,4.75),(27,59.2,4.92),1.1);im=ground(c);im=country(im,c,'PL',.95*eo((t-1.0)/.4),.85);im=country(im,c,'FI',.95*eo((t-2.7)/.4),.85);g=fin(im);x,y=c.pt(26.2,63.4);bigL(g,'80–90%',x,y+10,t-5.2,112,None,(1,1,1));x,y=c.pt(19.2,52.1);bigL(g,'4%',x,y+10,t-1.4,112,None,YL);return g.out()
def i_hatch(t,d):   # 709.3 steel hatch ; 200 kilos 712 -715.2
    im=warp(np.ascontiguousarray(base()),'hatch',W/2-330,H/2+10,int(900*(1+.008*t)),eo(t/.35));g=G(im);bigL(g,'200 KG',W/2+520,H/2,t-2.4,150,None,YL);return g.out()
def i_filter(t,d):   # 734.9 ; filters the air 737 ; almost 100,000 741 -743.8
    im=warp(np.ascontiguousarray(base()),'filter',W/2-300,H/2,int(980*(1+.006*t)),eo((t-.6)/.4)*1.);g=G(im);bigL(g,'~100,000',W/2+590,H/2-60,t-6.2,130,None,YL);bigL(g,'ZŁOTY',W/2+590,H/2+80,t-6.4,90,None,YL);return g.out()
def m_bel(t,d):   # 781.6 Belgorod ; close to Ukraine 785 -788.6
    c=fly(t,d,(27,50.9,5.7),(36.6,50.45,8.1),.2,2.6,.10);im=ground(c);im=country(im,c,'RU',.8*eo((t-1.6)/.6),.40);im=country(im,c,'UA',.8*eo((t-3.0)/.6),.45);g=fin(im);dotp(g,c,BEL,t-1.6,RUC);lab(g,c,BEL,'BELGOROD',t-2.2,RUC,-62);return g.out()
def m_box(t,d):   # 810.9 ; 803 at 815 ; 1,300 basements 818.4 -821.2
    c=push(t,d,(36.59,50.60,11.2),(36.59,50.590,11.95),1.2);im=ground(c);R=np.random.default_rng(5);ov=im.copy();n=int(803*eo((t-3.4)/2.0));n2=int(1300*eo((t-7.3)/1.8));A=np.stack([36.59+R.normal(0,.046,2103),50.597+R.normal(0,.020,2103)],1);P_=c.pts(A)
    for i in range(803,803+n2):cv2.circle(ov,(int(P_[i][0]*8),int(P_[i][1]*8)),30,(80,190,255),-1,cv2.LINE_AA,3)
    for i in range(n):
        x,y=P_[i];cv2.rectangle(ov,(int(x)-4,int(y)-4),(int(x)+4,int(y)+4),(255,255,255),-1)
    im=cv2.addWeighted(ov,.88,im,.12,0);g=fin(im);bigL(g,'803 SHELTERS',W/2,H*.87,t-4.1,120,t-7.3 if t>7.3 else None);bigL(g,'1,300 BASEMENTS',W/2,H*.87,t-7.5,120,None,YL);return g.out()
def m_seven(t,d):   # 874.0 drone hit 7 km away on the Ukrainian side -879.6
    c=push(t,d,(24.1,50.8,10.0),(24.08,50.80,10.7),1.1);im=ground(c);im=country(im,c,'UA',.8,.40);im=glow(im,c.pts(PUBL),(255,255,255),1,4,.9);X=(24.155,50.815);p=c.pts(sm([(24.9,50.95),(24.5,50.88),X]));k=eio((t-.2)/2.2);im=glow(im,p,RB,k,5);q,_=at(p,k);g=fin(im);blip(g,q,t) if t<2.4 else (boom(g,q,t-2.4),pin(g,*q,t-2.6,RD));lab(g,c,HRU,'HRUBIESZÓW',t-.3);dotp(g,c,HRU,t);bigL(g,'~7 KM',W/2,H*.86,t-2.7,130);return g.out()
def i_note(t,d):   # 1017.1 Artemis ; answered 1019 ; Take your rosary 1021.4 -1023.6
    im=np.ascontiguousarray(base())
    if 'I' not in i_note.__dict__:a=cv2.imread(M.PN+'comment_artemis.png');i_note.I=np.dstack([a,np.full(a.shape[:2],255,np.uint8)])
    b=i_note.I;h,w=b.shape[:2];z=2.15*(.94+.06*eo(t/.4))*(1+.01*t);ww,hh=w*z,h*z;k=eo(t/.35);x,y=W/2,H/2+40*(1-k);pd=34
    g=G(im);c=g.c;c.rectangle(x-ww/2-pd+12,y-hh/2-pd+18,ww+2*pd,hh+2*pd);c.set_source_rgba(0,0,0,.45*k);c.fill();c.rectangle(x-ww/2-pd,y-hh/2-pd,ww+2*pd,hh+2*pd);c.set_source_rgba(1,1,1,k);c.fill();im=np.ascontiguousarray(g.out())
    im=over(im,b,np.float32([[0,0],[w,0],[w,h],[0,h]]),np.float32([[x-ww/2,y-hh/2],[x+ww/2,y-hh/2],[x+ww/2,y+hh/2],[x-ww/2,y+hh/2]]),k);g=G(im);capP(g,'YouTube comment on the last Terrafile video');return g.out()
SCN={k[2:]:v for k,v in list(globals().items()) if k[:2] in('m_','i_') and callable(v)}
DUR=dict(shut=4.7,gone=5.3,nine=3.1,six=6.8,four=12.2,where=8.1,path=13.4,jam=6.0,three=17.0,flow=7.4,dots=8.2,cities=3.4,rze=3.4,pct=13.4,two3=4.9,house=9.2,wyr=6.6,across=9.4,shelter=16.5,kal=9.3,count=15.8,sum=14.0,level=16.7,half=5.3,flats=12.6,prz=11.8,fin=9.5,hatch=6.1,filter=9.0,bel=7.4,box=10.4,seven=5.8,note=6.2)
if __name__=='__main__':
    import time;r=[]
    for k in sys.argv[2].split(','):
        k,*q=k.split('@');d=DUR[k]
        for f in [float(v) for v in q] or [d*.4,d*.92]:
            t0=time.time();im=SCN[k](f,d);print(k,round(f,1),round(time.time()-t0,2));r.append(cv2.resize(im,(640,360),interpolation=cv2.INTER_AREA))
    while len(r)%3:r.append(r[-1]*0)
    cv2.imwrite(sys.argv[1],np.vstack([np.hstack(r[i:i+3]) for i in range(0,len(r),3)]),[1,86])
