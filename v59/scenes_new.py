# ---------------- NB41: satellite pictures and maps ----------------
RW='/dev/shm/n/raw/';IMS={}
FL_=np.array([(37.62,50.32),(37.55,50.0),(37.75,49.65),(37.95,49.25),(38.05,48.92),(37.82,48.60),(37.45,48.42),(37.10,48.20),(36.75,47.98),(36.25,47.72),(35.80,47.50),(35.30,47.52),(34.60,47.55),(33.95,47.25),(33.40,46.80),(32.65,46.58),(31.95,46.50),(31.45,46.25)]);FLs=smooth(FL_)
KH=(40.035,44.677);MAY=(40.10,44.61);BOR=(42.18,51.365);MAR=(43.79,48.64);ZAP=(35.14,47.84)
AZR=smooth([(36.4,46.75),(37.3,46.35),(38.15,46.0),(38.75,45.62),(39.22,45.30),(39.69,45.22),(39.87,44.85),KH],300,14)
def pic(n):
    if n not in IMS:
        a=cv2.imread(RW+n);IMS[n]=a
        if n=='r2_01_after.jpg':   # the analyst's Ukrainian label in English, same place
            g=np.full((60,360,3),(38,34,46),np.uint8);sf=C.ImageSurface(C.FORMAT_RGB24,720,120);c=C.Context(sf);c.set_source_rgb(.18,.13,.15);c.paint();c.select_font_face('Inter',C.FONT_SLANT_NORMAL,C.FONT_WEIGHT_BOLD);c.set_font_size(58);e=c.text_extents('Su-34 wreck');c.move_to(360-e[4]/2,80);c.set_source_rgb(1,1,1);c.show_text('Su-34 wreck');sf.flush();b=np.frombuffer(sf.get_data(),np.uint8).reshape(120,720,4)[...,:3]
            u=cv2.resize(a,None,fx=4,fy=4,interpolation=cv2.INTER_LANCZOS4);u=cv2.addWeighted(u,1.5,cv2.GaussianBlur(u,(0,0),3),-.5,0);x0,y0,x1,y1=474*4,123*4,650*4,152*4;m=np.zeros(u.shape[:2],np.uint8);cv2.rectangle(m,(x0+16,y0),(x1-16,y1),255,-1);cv2.rectangle(m,(x0,y0+16),(x1,y1-16),255,-1);[cv2.circle(m,q,16,255,-1) for q in((x0+16,y0+16),(x1-16,y0+16),(x0+16,y1-16),(x1-16,y1-16))]
            t=u.copy();t[y0:y1,x0:x1]=cv2.resize(b,(x1-x0,y1-y0),interpolation=cv2.INTER_AREA);u[m>0]=t[m>0];IMS[n]=u
        else:
            k=min(4,max(1,3200/a.shape[1]));u=cv2.resize(a,None,fx=k,fy=k,interpolation=cv2.INTER_LANCZOS4) if k>1 else a
            IMS[n]=cv2.addWeighted(u,1.4,cv2.GaussianBlur(u,(0,0),2.5),-.4,0) if k>1 else u
        IMS[n+'k']=IMS[n].shape[1]/a.shape[1]
    return IMS[n],IMS[n+'k']
def view(n,keys,t,part=None):
    """camera over a still; keys = [(t,(cx,cy,width))] in the original pixels; returns picture and a map to the screen"""
    a,k=pic(n)
    if part:a=a[int(part[0]*a.shape[0]):int(part[1]*a.shape[0])]
    q=keys[-1][1]
    for (t0,p),(t1,r) in zip(keys,keys[1:]):
        if t<t1:e=eio((t-t0)/(t1-t0)) if t>t0 else 0;q=tuple(p[i]+(r[i]-p[i])*e for i in range(3));break
    s=W/q[2]
    if s/k<.6:r_=max(s/k*1.4,.1);a=cv2.resize(a,None,fx=r_,fy=r_,interpolation=cv2.INTER_AREA);k=k*r_
    m=np.float64([[s/k,0,W/2-q[0]*s],[0,s/k,H/2-q[1]*s]]);im=cv2.warpAffine(a,m,(W,H),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REFLECT);return im,lambda x,y:(W/2+(x-q[0])*s,H/2+(y-q[1])*s),s
def dimx(im,polys,k):
    if k<=0:return im
    m=np.zeros((H//4,W//4),np.uint8)
    for p in polys:cv2.fillPoly(m,[np.int32(np.array(p)/4)],255)
    m=cv2.resize(cv2.GaussianBlur(m,(0,0),2),(W,H));q=cv2.convertScaleAbs(m,alpha=.58*k,beta=255*(1-.58*k));return cv2.multiply(im,cv2.merge([q]*3),scale=1/255)
circ=lambda f,x,y,r,s,ry=None:[(f(x,y)[0]+r*s*math.cos(a),f(x,y)[1]+(ry or r)*s*math.sin(a)) for a in np.linspace(-1.6,4.68,60)]
box=lambda f,x0,y0,x1,y1:[f(x0,y0),f(x1,y0),f(x1,y1),f(x0,y1)]
AVC='Khanskaya air base, satellite picture published 31 Dec 2026 · Vantor / AviVector';A1='r2_01_after.jpg'
def endS(im,cred):g=G(vig(im));capP(g,cred);return g
def s_sat1(t,d):   # 2.2 = 0 : bomber bases 5.4 ; a jet 6.8
    im,f,s=view(A1,[(0,(400,225,800)),(5.6,(410,224,560)),(8.6,(405,224,330))],t);R=circ(f,402,222,62,s);im=dimx(im,[R],eo((t-6.2)/.6));g=endS(im,AVC);border(g,R,eio((t-6.3)/.7),RD,6);return g
def s_sat2(t,d):   # 78.1 = 0 : one jet 8.0
    im,f,s=view(A1,[(0,(610,215,330)),(6.4,(425,222,360)),(10.4,(404,223,230))],t);R=circ(f,402,222,58,s);im=dimx(im,[R],eo((t-7.4)/.5));g=endS(im,AVC);border(g,R,eio((t-7.4)/.6),RD,6);bot(g,'PROBABLY DESTROYED',t-8.0);return g
WL=[345,476,520,567,660,706,746]
def s_wall(t,d):   # 88.5 = 0 : walls .9 ; gone 2.3 ; another 3.2
    im,f,s=view(A1,[(0,(520,215,400)),(5,(480,215,370))],t);B=[box(f,x-3,180,x+7,236) for x in WL];gap=box(f,374,176,440,238);im=dimx(im,B+[gap],eo((t-.4)/.5));g=endS(im,AVC)
    for i,b in enumerate(B):border(g,b,eio((t-.5-.10*i)/.4),YL,4)
    border(g,gap,eio((t-2.2)/.5),RD,6);bot(g,'PROTECTIVE WALLS',t-.8,t-2.2 if t>2.2 else None);bot(g,'WALL GONE',t-2.5);return g
def s_clean(t,d):  # 97 = 0 ; cleaning up what 3.8
    im,f,s=view(A1,[(0,(420,228,300)),(d,(404,226,170))],t);g=endS(im,AVC);bigL(g,'CLEANING UP WHAT?',W/2,H*.83,t-3.8,120);return g
def s_fair(t,d):im,f,s=view(A1,[(0,(404,226,200)),(d,(430,226,330))],t);return endS(im,AVC)
def s_slot(t,d):   # 561.3 = 0 : parking spots 3.2
    im,f,s=view(A1,[(0,(560,215,560)),(d,(620,212,360))],t);B=[box(f,a+9,184,b-4,230) for a,b in((476,520),(520,567),(567,612),(614,660),(660,706),(706,746))];im=dimx(im,B,eo((t-2.8)/.5));g=endS(im,AVC)
    for i,b in enumerate(B):border(g,b,eio((t-2.9-.12*i)/.4),YL,4)
    bot(g,'THE PARKING SPOTS',t-3.2);return g
B1='Borisoglebsk air base, 11 Oct 2026 · Pléiades © CNES, Airbus DS, via Reuters';B2='Borisoglebsk air base, 15 Oct 2026 · published by Volodymyr Zelensky'
def s_bor1(t,d):   # 205.4 = 0 : wingtip 4.1
    im,f,s=view('r3_03.jpg',[(0,(560,270,1040)),(3.4,(610,268,330)),(d,(604,265,170))],t);R=box(f,546,248,646,286);im=dimx(im,[R],eo((t-3.2)/.5));g=endS(im,B1);border(g,R,eio((t-3.2)/.7),YL,5);bot(g,'SU-34 JETS IN THE OPEN',t-3.6);return g
def s_bor2(t,d):im,f,s=view('r3_04.jpg',[(0,(540,350,900)),(d,(520,330,640))],t);return endS(im,B2)
MC='Marinovka air base after the strike, October 2026 · CyberBoroshno'
def s_mar(t,d):
    im,f,s=view('r4_03.jpg',[(0,(400,230,760)),(d,(410,225,560))],t);R=[circ(f,268,268,70,s),circ(f,548,185,62,s)];im=dimx(im,R,eo(t/.4));g=endS(im,MC)
    for i,r in enumerate(R):border(g,r,eio((t-.2-.4*i)/.5),RD,6)
    return g
def s_mar2(t,d):   # 399.4 = 0 : hit anyway 4.8
    im,f,s=view('r4_03.jpg',[(0,(330,330,620)),(3.0,(400,300,700)),(d,(410,230,600))],t);P=[[(2,372),(52,335),(68,378),(98,440),(50,460),(18,450)],[(85,345),(118,315),(150,345),(182,425),(130,442),(105,400)],[(164,320),(195,298),(232,340),(270,400),(222,420),(185,390)],[(604,210),(640,184),(682,235),(710,288),(660,302),(625,260)],[(536,355),(570,330),(605,365),(640,430),(582,452),(555,410)]];P=[[f(*q) for q in p] for p in P];R=[circ(f,268,268,70,s),circ(f,548,185,62,s)];k=eo((t-4.4)/.4);im=dimx(im,P if t<4.4 else P+R,eo((t-.2)/.5));g=endS(im,MC)
    for i,p in enumerate(P):border(g,p,eio((t-.4-.12*i)/.5),YL,5)
    for i,r in enumerate(R):border(g,r,eio((t-4.5-.2*i)/.4),RD,7)
    bot(g,'NEW SHELTERS',t-.9,t-4.4 if t>4.4 else None);return g
def s_kh4(t,d):    # 310.1 = 0 : one of them Su-34 2.6
    im,f,s=view('r2_02_before.jpg',[(0,(400,232,800)),(2.3,(400,235,740)),(d,(640,232,340))],t);R=[circ(f,137,238,56,s),circ(f,655,232,56,s)];im=dimx(im,R if t<2.4 else R[1:],eo((t-.2)/.4));g=endS(im,'Khanskaya air base, 4 Oct 2026 · Airbus DS / AviVector')
    for i,r in enumerate(R):border(g,r,eio((t-.3-.4*i)/.5),RD,6)
    return g
def s_ship(t,d):im,f,s=view('m2_01_photo.jpg',[(0,(450,300,860)),(d,(600,350,520))],t);return endS(im,'The cruiser Moskva, April 2022 · photo from social media')
def s_ship2(t,d):im,f,s=view('m2_01_photo.jpg',[(0,(560,330,560)),(d,(480,300,800))],t);return endS(im,'The cruiser Moskva, April 2022 · photo from social media')
def s_tire(t,d):im,f,s=view('o4_01.jpg',[(0,(360,240,640)),(d,(350,225,330))],t);g=endS(im,'Engels air base, 28 Aug 2023 · Maxar');bot(g,'CAR TIRES',t-.4);return g
def s_paint(t,d):  # 369 = 0 : painted 1.0
    im,f,s=view('o4_02.jpg',[(0,(600,400,1140)),(d,(560,390,820))],t);R=box(f,545,300,690,470);im=dimx(im,[R],eo((t-1.0)/.4)*(1-eo((t-4.6)/.5)));g=endS(im,'Engels air base, 29 Sep 2023 · Planet Labs, via The War Zone');border(g,R,eio((t-1.0)/.6),YL,5)
    if t>1.2:x,y=f(617,490);pillL(g,'PAINTED',x,y+20,YL,fa(t-1.2))
    if t>3.4:x,y=f(311,490);pillL(g,'REAL',x,y+20,(1,1,1),fa(t-3.4))
    return g
def s_paint2(t,d):im,f,s=view('o4_05.png',[(0,(480,380,760)),(d,(520,430,430))],t);R=box(f,415,335,605,510);im=dimx(im,[R],eo(t/.4));g=endS(im,'Belaya air base, 20 May 2025 · Maxar');border(g,R,eio(t/.5),YL,5);return g
def wipe(n,cred,t,d,h,k0,y1):
    w=view(n,[(0,(h[0],h[1],h[2])),(d,(h[0],h[1],h[2]*.88))],t,(0,.5))[0];b=view(n,[(0,(h[0],h[1],h[2])),(d,(h[0],h[1],h[2]*.88))],t,(.5,1))[0];x=int(W*eio((t-k0)/.7));w=w.copy();w[:,:x]=b[:,:x]
    if 0<x<W:w[:,max(x-3,0):x+3]=255
    g=endS(w,cred);bot(g,y1[0],t+.3,t-k0-.2 if t>k0+.2 else None);bot(g,y1[1],t-k0-.5);return g
def s_mil(t,d):return wipe('o5_03.jpg','Millerovo air base · Google Earth, Planet Labs, via RFE/RL',t,d,(560,400,1080),.5,('2021','2026'))
def s_bel(t,d):return wipe('o5_01.jpg','Belbek air base, Crimea · Google Earth, Planet Labs, via RFE/RL',t,d,(1100,480,1700),.8,('2021','2026'))
# ---- cards (real screenshots) ----
def card(n,rc,t,d,w=1300,cy=.46,zz=.05):
    """crop of a real screenshot as a clean card on the dark ground"""
    im=dark();a,k=pic(n);x0,y0,x1,y1=[int(v*k) for v in rc];a=a[y0:y1,x0:x1];z=w/a.shape[1]*(1+zz*t/d);p=eo(t/.4);hh=a.shape[0]*z;x=W/2-w*(1+zz*t/d)/2;y=H*cy-hh/2+(1-p)*50;o=cv2.warpAffine(a,np.float64([[z,0,x],[0,z,y]]),(W,H),flags=cv2.INTER_AREA if z<1 else cv2.INTER_CUBIC);m=np.zeros((H,W),np.uint8);cv2.rectangle(m,(int(x)+2,int(y)+2),(int(x+a.shape[1]*z)-2,int(y+hh)-2),255,-1);m3=cv2.merge([cv2.convertScaleAbs(m,alpha=p)]*3);im=cv2.add(cv2.multiply(o,m3,scale=1/255),cv2.multiply(im,255-m3,scale=1/255));return im,(x,y,z*k,rc)
def s_kump(t,d):im,_=card('CLIP1_01_kumpilov_screenshot.png',(690,70,1710,560),t,d,1500,.42);g=G(im);capP(g,'Murat Kumpilov, head of Adygea, 30 Dec 2026 · Telegram');return g
def s_navy(t,d):im,_=card('r6_01_navy_screenshot.png',(406,16,1778,1488),t,d,860,.42);g=G(im);capP(g,'Ukrainian Navy, 30 Dec 2026 · Telegram');return g
def s_court(t,d):   # 266.5 = 0
    im,_=card('m3_01_mediazona_screenshot.png',(0,0,2560,1436),t,d,1500,.46,.16);g=G(im);capP(g,'Statement on the court website, 22 Jan 2026 · saved by Mediazona');return g
def s_gone(t,d):    # 272.3 = 0 : gone 1.4
    im,_=card('m3_01_mediazona_screenshot.png',(0,0,2560,1436),t+5,d+5,1500,.46,.16);k=eio((t-1.0)/.8);im=cv2.addWeighted(im,1-k,dark(),k,0);g=G(im);bigL(g,'DELETED',W/2,H*.47,t-1.5,190);return g
def i_com1(t,d):return _com('comment_edrogers.png',t,d)
def i_com2(t,d):return _com('comment_charlesparks.png',t,d)
# ---- maps ----
def six(im,c,h=46,a=1):return im
def m_six(t,d):    # 10.7 = 0 : sixth 1.2
    region('k');c=Cam(*lerp((40.035,44.679,13.1),(40.035,44.678,13.7),t/d));im=night(ground(c),.35);x,y=c.pt(*KH)
    for i in range(6):a=i*1.047+.4;X,Y=x+math.cos(a)*230*(.5+.5*(i%2)),y+math.sin(a)*120;im=hit(im,X,Y,t-.5-.16*i,.9)
    g=fin(im);bigL(g,'6TH STRIKE',W/2,H*.84,t-1.2,150);return g.out()
def m_az(t,d):     # 29.8 = 0 : 00:30 .3 ; Sea of Azov 6.0 ; twenty minutes 7.7 ; Maykop 10.0
    region('a');c=Cam(*lerp((37.6,46.0,6.9),(38.9,45.35,7.6),eio((t-1)/9)));im=night(ground(c),.62);u=.02+.92*cl((t-2.6)/8.4);im=glow(im,c.pts(AZR),RB,u,6,.9) if t>2.6 else im
    im=name(im,c,'SEA OF AZOV',36.75,46.15,150,eo((t-5.9)/.4));im=name(im,c,'MAYKOP',40.15,44.36,70,eo((t-9.9)/.35))
    if t>2.6:im=ride(im,c,AZR,u,'n_neptune',130,1,(12,20))
    x,y=c.pt(*KH);im=boom(im,x,y,t-10.9,1.3);g=fin(im);bigL(g,'00:30',W*.80,H*.24,t-.3,150,t-7.6 if t>7.6 else None);bigL(g,'00:50',W*.80,H*.24,t-7.9,150);return g.out()
def m_sight(t,d):  # 46.5 = 0 : points 2.7 ; Khanskaya 4.2
    region('k');c=Cam(*lerp((40.055,44.655,11.8),(40.045,44.670,12.6),eio(t/5)));im=night(ground(c),.45);V=[(40.125,44.628),(40.09,44.647),KH];im=glow(im,c.pts(V),YB,eio((t-1.2)/1.8),6);im=name(im,c,'MAYKOP',40.115,44.60,4.2,eo((t-.2)/.3));im=name(im,c,'KHANSKAYA',40.03,44.700,5.2,eo((t-4.1)/.35));x,y=c.pt(*KH);im=glowdot(im,x,y,.5+.3*math.sin(t*5)) if t>2.8 else im;g=fin(im)
    if t>2.8:ring(g,x,y,t-2.8,RUC,40)
    return g.out()
def glowdot(im,x,y,a):
    g_=np.zeros((H//4,W//4,3),np.uint8);cv2.circle(g_,(int(x/4),int(y/4)),12,(40,130,255),-1);return cv2.add(im,cv2.convertScaleAbs(cv2.resize(cv2.GaussianBlur(g_,(0,0),9),(W,H)),alpha=a*1.6))
FP=(36.15,47.68)
def m_dist(t,d):   # 52.4 = 0 : 270 1.2
    region('a');c=Cam(*lerp((38.2,46.2,6.9),(38.1,46.2,7.05),t/d));im=ground(c);im=glow(im,c.pts(FLs),RB,1,7,.9);im=name(im,c,'KHANSKAYA',40.2,44.36,110,1);im=glow(im,c.pts([KH,FP]),YB,eio((t-.5)/1.2),6);x,y=c.pt(*KH);im=obj(im,'n_su34',x,y,120,20);g=fin(im);bigL(g,'270 MILES',W*.70,H*.34,t-1.2,150);return g.out()
def m_far(t,d):    # 473.6 = 0 : moved so far back ; 270 miles 6.3
    region('a');c=Cam(*lerp((38.3,46.3,6.75),(38.1,46.2,7.0),t/d));im=ground(c);im=glow(im,c.pts(FLs),RB,1,7,.9);im=name(im,c,'KHANSKAYA',40.2,44.36,110,1)
    for i,(a,b) in enumerate((((38.0,47.3),(39.8,44.95)),((38.6,47.5),(40.2,45.0)),((37.6,47.0),(39.5,44.75)))):
        P=smooth([a,((a[0]+b[0])/2+.35,(a[1]+b[1])/2),b]);im=ride(im,c,P,.02+.96*eio((t-.3*i)/3.2),'n_su34',120)
    im=glow(im,c.pts([KH,FP]),YB,eio((t-4.4)/1.0),6);g=fin(im);bigL(g,'270 MILES',W*.70,H*.32,t-5.2,150);return g.out()
def m_pan(t,d):    # 110.2 = 0 : air defense system 1.6 ; damaged 3.0 ; supposed to stop the missile 5.8
    region('k');c=Cam(*lerp((40.045,44.682,13.5),(40.043,44.681,13.9),t/d));im=night(ground(c),.4);x,y=c.pt(40.047,44.6845);im=obj(im,'n_pantsir',x,y,240,20,1,(16,24));P=np.array([(W*1.02,-60.),(W*.80,H*.16),(x+20,y-10)]);h=t-3.0
    if h<0:q,r=at(P,cl(t/3.0));im=obj(im,'n_neptune',q[0],q[1],190,r,1,(26,44))
    else:im=hit(im,x,y,h,1.7)
    g=fin(im);R=300*(1-.0*t)
    if h<0:
        for i in range(3):u=(t*.7+i/3)%1;c_=g.c;c_.new_path();c_.arc(x,y,80+420*u,0,7);c_.set_source_rgba(.4,.9,.55,.55*(1-u));c_.set_line_width(4);c_.stroke()
    bot(g,'DAMAGE TO THE AIR DEFENSE: AN ESTIMATE BY ASTRA',t-3.4);return g.out()
def m_glide(t,d):  # 146.8 = 0 : let it go .8 ; turn home 2.7
    region('z');c=Cam(*lerp((36.0,47.50,8.55),(35.9,47.55,8.7),t/d));im=ground(c);im=glow(im,c.pts(FLs),RB,1,7,.9);J=c.pts(smooth([(37.7,46.75),(37.0,47.05),(36.72,47.18),(36.62,47.02),(36.95,46.80),(37.7,46.55)],300,16));B=c.pts([(36.70,47.19),(35.9,47.55),ZAP]);k=cl((t-1.3)/3.6)
    if t>1.3:
        im=glow(im,B,YB,k,5,.8);q,r=at(B,k)
        if k<1:im=obj(im,'n_glidebomb',q[0],q[1],110,r,1,(18,34))
        else:im=hit(im,*B[-1],t-4.9,1.5)
    q,r=at(J,.02+.96*cl(t/5.4));im=obj(im,'n_su34',q[0],q[1],230,r,1,(26,48));return fin(im).out()
_rb=np.random.default_rng(3);BMB=[(_rb.uniform(.03,.97),_rb.uniform(0,1),_rb.uniform(.8,1.25)) for _ in range(90)]
def bombs(im,t,n,sp=520,sz=96):
    for x,p,v in BMB[:n]:
        y=((p*1.6+t*sp*v/H)%1.6)-.3;im=obj(im,'n_glidebomb',x*W,y*H,sz*v,180,.95,(8,14))
    return im
def m_count(t,d):  # 152.7 = 0 : 8,016 3.6
    region('z');c=Cam(*lerp((35.6,47.7,8.3),(35.6,47.7,8.5),t/d));im=night(ground(c),.55);im=bombs(im,t,int(6+66*cl(t/3.4)));g=fin(im);n=8016*eio((t-.8)/2.9);bigL(g,f'{int(n):,}',W/2,H*.47,t-.5,300);return g.out()
def m_zap(t,d):    # 165.6 = 0 : Zaporizhzhia .5 ; 12 miles 3.9
    region('z');c=Cam(*lerp((35.25,47.78,8.6),(35.22,47.72,9.3),eio(t/4)));im=ground(c);im=glow(im,c.pts(FLs),RB,1,8,.95);im=name(im,c,'ZAPORIZHZHIA',35.12,47.92,40,eo((t-.5)/.35));A=(35.20,47.70);Bq=(35.22,47.535);im=glow(im,c.pts([A,Bq]),YB,eio((t-3.2)/.7),7);g=fin(im);bigL(g,'12 MILES',W*.74,H*.60,t-3.7,140);return g.out()
def sea(t):
    im=dark();y,x=np.mgrid[0:H//8,0:W//8].astype(np.float32);w=(np.sin(x*.22+t*1.4+np.sin(y*.3+t))*np.sin(y*.55-t*1.1+x*.05)*9+np.sin(x*.07-y*.11+t*.6)*8);b=np.stack([74+w*1.2,46+w,18+w*.6],-1);return cv2.resize(np.clip(b,0,255).astype(np.uint8),(W,H),interpolation=cv2.INTER_CUBIC)
def m_nep(t,d):    # 238.1 = 0 : fly low over the sea
    im=sea(t*2.2);q=(W*(.18+.13*t),H*.52+8*math.sin(t*3));im=obj(im,'n_neptune',q[0],q[1],430,90,1,(10,18));x=W*(1.35-.16*t);im=obj(im,'n_cruiser',x,H*.50,900,-90 if 0 else 4,1,(10,14)) if x<W*1.2 else im;g=G(vig(im));return g.out()
def m_mos(t,d):    # 241.8 = 0 : two of them 1.7 ; Moskva 3.2 ; sank 6.6
    im=sea(t);x,y=W*.60,H*.50;k=eo((t-5.6)/2);im=obj(im,'n_cruiser',x,y,960,64,1-.25*k,(12,18))
    for i,(px,py,h0) in enumerate(((-90,34,3.4),(110,-46,3.8))):
        a=np.array([-160.,H*(.95-.28*i)]);b=np.array([x+px,y+py]);u=cl((t-.4-.25*i)/(h0-.4-.25*i));v=b-a
        if u<1:p=a+v*u;im=obj(im,'n_neptune',p[0],p[1],170,math.degrees(math.atan2(v[1],v[0]))+90,1,(10,18))
        else:im=hit(im,b[0],b[1],t-h0,2.0)
    g=G(vig(im));bot(g,'THE MOSKVA',t-3.2);return g.out()
def base(im,c,p,nm,t,n,w=190,off=.62,hits=0):
    if t<0:return im
    x,y=c.pt(*p);im=name(im,c,nm,p[0],p[1]+off,w,eo(t/.35));return im
def jets(im,c,p,n,burn,t,h=120,t0=0):
    """row of n jets at a base; they burn one after the other"""
    x,y=c.pt(*p);w=h*.86
    for i in range(n):
        X=x+(i-(n-1)/2)*w
        im=obj(im,'n_su34burnt' if i<burn and t>t0+.16*i+.12 else 'n_su34',X,y,h,0,1,(8,12))
    for i in range(min(n,burn)):im=hit(im,x+(i-(n-1)/2)*w,y,t-t0-.16*i,.8)
    return im
def m_bor(t,d):    # 293 = 0 : Borisoglebsk 1.8 ; destroyed four 3.6
    region('a');c=Cam(*lerp((40.6,50.0,6.4),(41.9,51.0,7.3),eio(t/3)));im=ground(c);im=glow(im,c.pts(FLs),RB,1,7,.9);P=smooth([(36.6,49.4),(39.4,50.8),BOR]);im=jets(im,c,BOR,6,4,t,120,3.7);im=name(im,c,'BORISOGLEBSK',42.18,51.93,165,eo((t-1.7)/.35))
    if t<3.7:im=glow(im,c.pts(P),RB,cl(t/3.7),5,.8);im=ride(im,c,P,cl(t/3.7),'n_neptune',150)
    return fin(im).out()
def m_mar(t,d):    # 301 = 0 : Marinovka 1.2 ; two more 2.0
    region('a');c=Cam(*lerp((42.8,49.3,6.9),(43.4,48.8,7.3),eio(t/2)));im=ground(c);im=jets(im,c,MAR,4,2,t,130,2.0);im=name(im,c,'MARINOVKA',43.79,49.18,130,eo((t-1.1)/.3))
    P=smooth([(37.9,48.2),(41,48.9),MAR])
    if t<2.0:im=ride(im,c,P,cl(t/2.0),'n_neptune',150)
    return fin(im).out()
def m_same(t,d):   # 315.4 = 0
    region('a');c=Cam(*lerp((40.0,44.9,8.2),(40.03,44.75,8.75),t/d));im=ground(c);im=name(im,c,'KHANSKAYA',40.05,44.50,46,1);im=jets(im,c,KH,4,2,9,130);g=fin(im);ring(g,*c.pt(*KH),t-.2,RUC,150);return g.out()
def m_seven(t,d):  # 317.7 = 0 : seven 3.4
    region('a');c=Cam(*lerp((41.4,48.0,6.1),(41.4,48.0,6.2),t/d));im=ground(c);im=glow(im,c.pts(FLs),RB,1,6,.8)
    for i,(p,n,nm,dx) in enumerate(((KH,1,'KHANSKAYA',0),(BOR,4,'BORISOGLEBSK',0),(MAR,2,'MARINOVKA',0))):
        if t>.3+.6*i:im=jets(im,c,p,n,n,9 if t>.7+.6*i else (t-.3-.6*i),92,.05);im=name(im,c,nm,p[0],p[1]-.75,190,eo((t-.3-.6*i)/.3))
    g=fin(im);bigL(g,'7',W*.17,H*.40,t-3.0,420);return g.out()
def grid(im,n,cols,sz,burn=0,t=9,x0=None,y0=None,dx=None,dy=None,step=.012,alpha=1):
    dx=dx or sz*.9;dy=dy or sz*1.12;rows=math.ceil(n/cols);x0=W/2-(cols-1)*dx/2 if x0 is None else x0;y0=H/2-(rows-1)*dy/2 if y0 is None else y0
    for i in range(n):
        k=eo((t-step*i)/.25)
        if k>0:im=obj(im,'n_su34burnt' if i<burn else 'n_su34',x0+(i%cols)*dx,y0+(i//cols)*dy,sz*(.8+.2*k),0,k,(5,8))
    return im
_GC={}
def cached(k,f):
    if k not in _GC:
        if len(_GC)>6:_GC.pop(next(iter(_GC)))
        _GC[k]=f()
    return _GC[k].copy()
def m_fleet(t,d):  # 322.8 = 0 : 140 at 4.8 ; one in twenty 6.0
    n=min(140,int(140*cl(t/2.2)));A=lambda b:np.ascontiguousarray(grid(dark(),140,20,96,b,9,None,H*.13,91,122))
    if t<2.2:im=np.ascontiguousarray(grid(dark(),n,20,96,0,9,None,H*.13,91,122,0))
    else:
        im=cached('f0',lambda:A(0));k=eo((t-5.2)/.4)
        if k>0:im=cv2.addWeighted(im,1-k,cached('f7',lambda:A(7)),k,0)
    g=G(vig(im));t>5.4 and [ring(g,W/2-9.5*91+i*91,H*.13,t-5.4-.05*i,RUC,46) for i in range(7)];bigL(g,'ABOUT 140',W/2,H*.52,t-1.6,200,t-5.4 if t>5.4 else None);bigL(g,'1 IN 20',W/2,H*.52,t-5.8,230);return g.out()
def m_new(t,d):    # 340.6 = 0 : about eight 2.6
    im=dark();im=np.ascontiguousarray(grid(im,8,4,250,0,t-2.2,None,H*.27,290,320,.09));g=G(vig(im));bigL(g,'2026: ABOUT 8 NEW JETS',W/2,H*.88,t-2.8,110);return g.out()
def m_year(t,d):   # 352.3 = 0 : one bad October 2.0 ; almost a year 4.0
    im=np.ascontiguousarray(grid(dark(),7,7,210,7,t-.8,W*.5-3*215,H*.29,215,1,.08));im=np.ascontiguousarray(grid(im,8,8,190,0,t-3.4,W*.5-3.5*190,H*.68,190,1,.06));g=G(vig(im));T0(g.c,'LOST IN OCTOBER',W/2,H*.10,54,'OswaldHL700',(1,.45,.40),fa(t-1.0),'c',2);T0(g.c,'NEW IN A YEAR',W/2,H*.92,54,'OswaldHL700',YL,fa(t-3.6),'c',2);return g.out()
def m_hole(t,d):   # 418.5 = 0 : leaves a hole 1.4 ; flies low 3.6
    region('k');c=Cam(*lerp((39.6,44.9,8.9),(39.7,44.85,9.05),t/d));im=night(ground(c),.35);P=[(39.05,45.25),(39.75,45.12),(39.2,44.62),(40.3,44.45)];x,y=c.pt(*P[1]);g0=np.zeros((H,W,3),np.uint8);h=t-.9
    for i,p in enumerate(P):
        X,Y=c.pt(*p);a=1 if i!=1 else 1-eo(h/.5)
        if a>0:cv2.circle(g0,(int(X),int(Y)),250,tuple(int(v*a) for v in(90,190,80)),-1);cv2.circle(g0,(int(X),int(Y)),250,tuple(int(v*a) for v in(190,255,170)),5)
    im=cv2.addWeighted(im,1,g0,.34,0)
    for i,p in enumerate(P):X,Y=c.pt(*p);im=obj(im,'n_pantsir',X,Y,110,20*i)
    im=hit(im,x,y,h,1.2);Q=c.pts(smooth([(39.6,45.75),(39.82,45.35),(39.72,45.05),(39.85,44.82),KH]));u=cl((t-3.0)/2.9)
    if t>3.0:im=glow(im,Q,YB,u,5,.8);q,r=at(Q,u);im=obj(im,'n_neptune',q[0],q[1],170,r,1,(10,16))
    return fin(im).out()
FV=[(2.6,'21','n_drone',(40.17,44.615)),(5.2,'23','n_neptune',(40.02,44.585)),(7.5,'26','n_drone',(40.16,44.655)),(10.3,'27','n_drone',(39.97,44.62)),(12.9,'30','n_neptune',KH)]
def m_five(t,d):   # 433.9 = 0 : 21st .1 ; 23rd 5.4 ; 26th 7.6 ; 27th 10.4 ; 30th 13.0 ; five in ten days 15.0
    region('k');c=Cam(*lerp((40.09,44.635,11.75),(40.07,44.645,12.1),t/d));im=night(ground(c),.4);im=name(im,c,'MAYKOP',40.10,44.605,5.4,eo((t-4.0)/.3))
    for i,(q,dd,sp,p) in enumerate(FV):
        x,y=c.pt(*p);T=t-q;a=np.array([x+900*math.cos(-2.3+.45*i),y+900*math.sin(-2.3+.45*i)]);b=np.array([x,y])
        if -1.6<T<.25:v=b-a;p_=a+v*cl((T+1.6)/1.85);im=obj(im,sp,p_[0],p_[1],110,math.degrees(math.atan2(v[1],v[0]))+90,1,(12,22))
        elif T>=.25:im=boom(im,x,y,T-.25,1.1)
    g=fin(im);n=sum(t>=q[0]-2.4 for q in FV)
    for i,(q,dd,sp,p) in enumerate(FV):
        a=fa(t-(q-2.5 if i==0 else q));X=W*.5+(i-2)*230
        if a>0:T0(g.c,'DEC',X,H*.79,34,'OswaldHL700',YL,a,'c',3);T0(g.c,dd,X,H*.79+104,110,'OswaldHL700',(1,1,1),a,'c',0)
    bigL(g,'5 ATTACKS IN 10 DAYS',W/2,H*.16,t-15.0,130);return g.out()
def m_drop(t,d):   # 487.3 = 0 : 11% 3.6
    region('z');c=Cam(*lerp((35.6,47.7,8.5),(35.6,47.7,8.35),t/d));im=night(ground(c),.5);im=bombs(im,t,int(66-8*eio((t-2.4)/2)),430);g=fin(im);bigL(g,'−11%',W/2,H*.47,t-2.6,300);return g.out()
def m_weeks(t,d):  # 504.2 = 0 : 1,600 2.6 ; 1,500 6.0 ; almost 1,000 8.0 ; truce 10.6
    im=dark();g=G(im);q=g.c
    for i,(n,s,lb,t0) in enumerate(((1600,'1,600','WEEK 1',2.4),(1500,'1,500','WEEK 2',5.8),(1000,'~1,000','CHRISTMAS WEEK',7.8))):
        k=eo((t-t0)/.8);X=W*.5+(i-1)*480;h=620*n/1600*k;y1=H*.80;T0(q,lb,X,y1+58,38,'OswaldHL700',(.8,.84,.9),fa(t-t0),'c',2)
        if k>0:q.rectangle(X-130,y1-h,260,h);q.set_source_rgba(*(RUC if i<2 else (1,.62,.12)),.92);q.fill();T0(q,s,X,y1-h-24,84,'OswaldHL700',(1,1,1),k,'c')
    if t>10.4:T0(q,'2 DAYS OF TRUCE',W*.5+480,H*.80-300,32,'OswaldHL700',(.08,.05,.02),fa(t-10.4),'c',1,False,0)
    im=vig(g.out())
    for i,(n,t0) in enumerate(((16,2.4),(15,5.8),(10,7.8))):
        k=eo((t-t0-.3)/.6)
    g=G(im);T0(g.c,'Glide bombs per week, December 2026 · numbers from Volodymyr Zelensky',60,H-38,17,'Inter SemiBold',(.92,.94,.97),.82,'l',1);return g.out()
LGV=(35.26,51.66)
def m_lgov(t,d):   # 524.1 = 0 : border ; Lgov 7.4
    region('a');c=Cam(*lerp((35.4,51.3,6.9),(35.35,51.55,7.9),eio(t/6)));im=ground(c);im=edges(im,c,['UA'],.9)
    for i in range(3):
        P=c.pts(smooth([(34.2+.4*i,50.2),(34.7+.3*i,51.0),LGV]));u=cl((t-1.2-.35*i)/5.2)
        if u<1:q,r=at(P,u);im=obj(im,'n_drone',q[0],q[1],110,r,1,(14,26))
        else:im=hit(im,*c.pt(*LGV),t-6.4-.35*i,.9)
    im=name(im,c,'LGOV',35.26,51.86,44,eo((t-7.2)/.35));return fin(im).out()
def m_move(t,d):   # 550.4 = 0 : move planes 2.0 ; what would you do 4.9
    region('a');c=Cam(*lerp((41.6,45.6,7.0),(42.4,46.2,6.4),eio(t/d)));im=night(ground(c),.6);im=name(im,c,'KHANSKAYA',40.0,44.28,100,1);E=[(47.5,47.8),(46.5,49.6),(48.2,46.0),(44.8,50.2)]
    for i,e in enumerate(E):
        m=((KH[0]+e[0])/2+.4*(i-1.5),(KH[1]+e[1])/2+.3);P=smooth([KH,m,e]);u=cl((t-1.4-.6*i)/6.5);im=glow(im,c.pts(P),YB,u,4,.6);im=ride(im,c,P,max(u,.015*i+.01),'n_su34',150,1,(12,22))
    g=fin(im);return g.out()
def m_three(t,d):  # 590 = 0 : reached three 3.6
    region('a');c=Cam(*lerp((41.0,47.9,6.0),(41.2,47.9,6.15),t/d));im=ground(c);im=glow(im,c.pts(FLs),RB,1,6,.8)
    for i,(p,s,nm) in enumerate(((BOR,(37.0,49.6),'BORISOGLEBSK'),(MAR,(37.6,48.4),'MARINOVKA'),(KH,(36.4,46.9),'KHANSKAYA'))):
        P=smooth([s,((s[0]+p[0])/2,(s[1]+p[1])/2+.35),p]);u=eio((t-1.4-.7*i)/1.7);im=glow(im,c.pts(P),RB,u,6,.95)
        if 0<u<1:im=ride(im,c,P,u,'n_neptune',130)
        x,y=c.pt(*p);im=hit(im,x,y,t-3.1-.7*i,1.0);im=name(im,c,nm,p[0],p[1]-.62,190,eo((t-2.9-.7*i)/.3))
    return fin(im).out()
def m_big(t,d):    # 596.9 = 0 : has to land somewhere 3.2
    region('a');c=Cam(*lerp((43,48.5,5.9),(46,51,4.75),eio(t/d)));im=ground(c);im=country(im,c,'RU',.9,.30);im=name(im,c,'RUSSIA',52,55,900,eo((t-.2)/.35));P=c.pts(smooth([(41,46.5),(46,50),(50,52.5),(46,55),(40,53.5),(41,50)],300,20));q,r=at(P,.05+.9*t/d);im=obj(im,'n_su34',q[0],q[1],210,r,1,(26,46));return fin(im).out()
def m_cri(t,d):
    region('a');c=Cam(*lerp((34.6,45.4,7.4),(34.5,45.35,7.6),t/d));im=ground(c);im=tint(im,c,['CRI'],(70,190,240),1,.30,.9);im=name(im,c,'CRIMEA',34.3,45.3,150,eo((t-1.5)/.35));return fin(im).out()
