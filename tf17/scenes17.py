"""Terrafile 17 maps and object scenes.
MAP TEXT = LOCKED STYLE (owner, 28 Dec 2026):
 - country/place names ONLY with name(): printed on the ground, appear when the voice says them. NEVER a pillL box for a name.
 - no headings on maps, one big number at most; object scenes stand on the wooden table"""
import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from lib17 import *
ISH=(69.4892,56.1120);DON=(37.8050,48.0030);POK=(37.1760,48.2820);MOS=(37.62,55.75);DAG=(47.1,42.6)
RB=(50,50,255);YB=(60,200,255);GN=(.35,.80,.55);GR=(.42,.46,.54);RD_=(.92,.20,.16)
_TB=None
def tb(t=0,z=.006,dim_=1.):
    """the wooden table with the lamp, slow push-in"""
    global _TB
    if _TB is None:_TB=cv2.imread(M.PN+'table.jpg')
    s=1.02+z*t;im=cv2.warpAffine(_TB,np.float64([[s,0,W*.5*(1-s)],[0,s,H*.5*(1-s)]]),(W,H),flags=cv2.INTER_LINEAR)
    return im if dim_==1 else cv2.convertScaleAbs(im,alpha=dim_)
def person(c,x,y,h,col,a=1):
    c.new_path();c.arc(x,y-h*.36,h*.13,0,7);c.set_source_rgba(*col,a);c.fill();w=h*.17;t=y-h*.19;b=y+h*.5;r=h*.10
    c.new_path();c.arc(x-w+r,t+r,r,3.1416,4.7124);c.arc(x+w-r,t+r,r,-1.5708,0);c.line_to(x+w,y+h*.17);c.line_to(x+h*.10,y+h*.17);c.line_to(x+h*.09,b);c.line_to(x-h*.09,b);c.line_to(x-h*.10,y+h*.17);c.line_to(x-w,y+h*.17);c.close_path();c.set_source_rgba(*col,a);c.fill()
def mix(a,b,k):return tuple(p+(q-p)*k for p,q in zip(a,b))
def rr(c,x,y,w,h,r):c.new_path();c.arc(x+w-r,y+r,r,-1.5708,0);c.arc(x+w-r,y+h-r,r,0,1.5708);c.arc(x+r,y+h-r,r,1.5708,3.1416);c.arc(x+r,y+r,r,3.1416,4.7124);c.close_path()
_SL={}
def slip(im,x,y,h,rot,a,txt='',big=False):
    """a paper bank slip; text on it is one short line"""
    if a<=0:return im
    if (txt,big) not in _SL:
        sf=C.ImageSurface(C.FORMAT_ARGB32,620,860);c=C.Context(sf);rr(c,14,14,592,832,10);c.set_source_rgb(.955,.945,.915);c.fill()
        c.set_source_rgb(.62,.62,.60)
        for i,(q,w) in enumerate(((90,330),(132,210),(230,480),(276,480),(322,400),(620,480),(666,300),(712,420))):c.rectangle(70,q,w,13);c.fill()
        c.set_source_rgb(.30,.55,.36);c.rectangle(70,770,150,30);c.fill()
        if txt:
            c.select_font_face('Inter',C.FONT_SLANT_NORMAL,C.FONT_WEIGHT_BOLD);z=118 if big else 84;c.set_font_size(z);e=c.text_extents(txt)
            if e[2]>470:z*=470/e[2];c.set_font_size(z);e=c.text_extents(txt)
            c.set_source_rgb(.10,.11,.13);c.move_to(310-e[2]/2-e[0],505);c.show_text(txt)
        sf.flush();b=np.frombuffer(sf.get_data(),np.uint8).reshape(860,620,4).copy();_SL[(txt,big)]='slip%d'%len(_SL);M.SP[_SL[(txt,big)]]=b
    return obj(im,_SL[(txt,big)],x,y,h,rot,a,(12,16),1.)
def drop(k):return eo(k/.35)
def land(im,n,x,y,h,k,rot=0,sh=(14,18),dy=-70):
    """object lands on the table; k = seconds since it starts"""
    if k<=0:return im
    e=drop(k);return obj(im,n,x,y+dy*(1-e),h*(1.10-.10*e),rot,min(e*1.4,1),(sh[0]*(2-e),sh[1]*(2-e)),1.)
def cards(im,L):
    for a in L:im=slip(im,*a)
    return im
def blip(g,q,t,r=20,col=(.92,.16,.13),a=1):
    c=g.c
    for j in range(2):k=((t*.8+j/2)%1);c.new_path();c.arc(*q,r+70*k,0,7);c.set_source_rgba(1,.25,.2,.7*(1-k)*a);c.set_line_width(4);c.stroke()
    c.new_path();c.arc(*q,r,0,7);c.set_source_rgba(*col,a);c.fill_preserve();c.set_source_rgba(1,1,1,a);c.set_line_width(4);c.stroke()
def boom(g,q,h,R=150):
    if h<0:return
    for r_,al,col in((R*eo(h/.6),.55*(1-cl(h/1.0)),(1,.6,.2)),(R*.55*eo(h/.35),1-cl(h/.8),(1,.95,.75))):g.c.new_path();g.c.arc(*q,max(r_,1),0,7);g.c.set_source_rgba(*col,al);g.c.fill()
def at(p,f):
    d=np.r_[0,np.cumsum(np.hypot(*np.diff(p,axis=0).T))];L=d[-1]*min(max(f,0),1);i=max(min(np.searchsorted(d,L),len(p)-1),1);k=(L-d[i-1])/max(d[i]-d[i-1],1e-6);v=p[i]-p[i-1];return p[i-1]+v*k,math.degrees(math.atan2(v[0],-v[1]))
def total(g,v,a):
    """the running total, small, bottom right"""
    if a<=0:return
    T0(g.c,'$%s'%format(int(round(v/100))*100,','),W-64,H-62,78,'OswaldHL700',YL,a,'r',1)
# ------------------------------------------------------------------ slips and total
def i_names(t,d):   # 16.2 ; arrow 20.5 ; bullfinch 21.4 -22.2
    im=tb(t);im=slip(im,690,560-60*(1-drop(t-.05)),800,-5,drop(t-.05),'ARROW' if t>4.15 else '');im=slip(im,1270,570-60*(1-drop(t-.35)),800,4,drop(t-.35),'BULLFINCH' if t>5.0 else '');return fin(im,0).out()
def i_hum(t,d):   # 25.3 ; humanitarian aid 28.0
    im=tb(t);k=1+.012*t;im=slip(im,960,560,900*k,-2.5,drop(t+.1),'80,000 ₽',True) if t<2.6 else slip(im,960,560,900*k,-2.5,1,'Humanitarian aid',True);return fin(im,0).out()
RCP=[(360,560,600,-5),(760,590,600,3),(1160,560,600,-3),(1560,590,600,4)]
def i_zero(t,d):   # 43.8 ; zero 46.9
    im=tb(t)
    for i,(x,y,h,r) in enumerate(RCP):e=drop(t-.05-i*.8);im=slip(im,x+260*(1-e),y-90*(1-e),h,r+10*(1-e),e)
    g=fin(im,0);bigL(g,'$0',W/2,H*.52,t-5.3,300,None,YL);return g.out()
def i_total(t,d):   # 430.3 ; clear number 433.5 ; 22,000 435.4 ; 60 at 440.4 -441.4
    A=['$1,000','$8,600','$8,300','$4,000'];im=tb(t);q=eo((t-6.9)/.5)
    for i,(x,y,h,r) in enumerate(RCP):e=drop(t-.5-i*.75);im=slip(im,x+260*(1-e),y-90*(1-e)-60,h,r+10*(1-e),e,A[i],True)
    im=cv2.convertScaleAbs(im,alpha=1-.45*eo((t-5.0)/.4));g=fin(im,0);bigL(g,'~$22,000',W/2,H*.86,t-5.0,170,t-9.4 if t>9.4 else None);bigL(g,'~$60,000',W/2,H*.86,t-9.8,190,None,YL);return g.out()
def gridb(im,n,t,x0=330,y0=200,dx=114,dy=150,h=50,dark=60,al=1):
    for i in range(n):im=obj(im,'rub',x0+(i%12)*dx,y0+(i//12)*dy,h,0,al*eo((t-i*.018)/.25),(6,8),1.)
    return im
def i_sixty(t,d):   # 906.8 ; 60,000 908.4 ; different job 913.4 ; 6,000 916.8 ; a tenth 918.9 -921.3
    im=tb(t,.004);im=gridb(im,60,t-.6);k=t-9.3
    if k>0:
        im=cv2.convertScaleAbs(im,alpha=1-.55*eo(k/.4))
        for i in range(6):im=land(im,'rub',330+(i+3)*114,200+5*150+10,50,k-.1-i*.06,0,(6,8),-40)
    g=fin(im,0);bigL(g,'~$60,000',W/2,H*.47,t-1.6,190,t-9.0 if t>9.0 else None);bigL(g,'$6,000',W/2,H*.47,t-9.8,200,None,YL);return g.out()
# ------------------------------------------------------------------ people
def row(g,n,x0,dx,y,h,t,col=(.80,.84,.90),st=.06):
    for i in range(n):person(g.c,x0+i*dx,y,h,col,eo((t-i*st)/.25))
def i_fifteen(t,d):   # 94.3 ; 2,500 at 98.2 -100.5
    g=G(base());row(g,15,W/2-7*112,112,430,250,t,GN);bigL(g,'~$2,500',W/2,820,t-3.6,190,None,YL);return g.out()
def front(im,x,t):
    y=np.linspace(-20,H+20,60);return glow(im,np.stack([x+26*np.sin(y/90)+14*np.sin(y/37),y],1),RB,eio(t/.6),9)
def i_job(t,d):   # 117.1 a different job ; drone unit 119.9 ; further back 121.4 ; away from the infantry 122.4 -124
    im=front(base(),300,t);g=G(im);k=eio((t-2.0)/1.5);
    for i in range(12):person(g.c,470+(i%3)*105,230+(i//3)*200,150,(.80,.84,.90),eo((t-i*.03)/.25)) if i!=7 else None
    x=575+k*760;y=630-k*20;person(g.c,x,y,150+90*k,YL,eo(t/.25));im=g.out();im=obj(im,'mavic',1660,560,330*(1+.02*math.sin(t*2)),0,eo((t-2.6)/.4),(20,30),1.);return im
def i_three(t,d):   # 728.3 ; three kilometres 729.4 ; savings gone 732 -733.5
    im=front(base(),420,t);g=G(im);c=g.c;x=1240;person(c,x,520,300,YL,eo((t-.2)/.3));k=eio((t-.6)/.7);y=760
    if k>0:
        a=510;b=510+(x-90-510)*k;c.new_path();c.move_to(a,y);c.line_to(b,y);c.set_source_rgba(1,1,1,.9);c.set_line_width(6);c.stroke()
        for q in(a,b):c.new_path();c.move_to(q,y-24);c.line_to(q,y+24);c.stroke()
    bigL(g,'~3 KM',830,880,t-1.0,170,None,YL);return g.out()
def i_collect(t,d):   # 279.3 ; ordered to take 281 ; 1,150,000 281.9-285 ; from the other men 285.4 -288.5
    g=G(base());P=[(360+(i%5)*300-(0 if i<5 else 0),250 if i<5 else 800) for i in range(10)];c=g.c
    for i,(x,y) in enumerate(P):person(c,x,y,190,(.80,.84,.90),eo((t-i*.04)/.25))
    person(c,W/2,525,270,YL,eo(t/.3));im=g.out()
    for i,(x,y) in enumerate(P):
        k=eio((t-1.4-i*.32)/1.0);a=cl((t-1.0-i*.32)/.2)*(1-cl((k-.86)/.14))
        if a>0:im=obj(im,'rub',x+(W/2-x)*k,y+(525-y)*k,58*(1-.3*k),0,a,(6,8),1.)
    g=G(im);bigL(g,'1,150,000 ₽',W/2,985,t-2.6,130,None,YL);return g.out()
def i_choice(t,d):   # 703.6 ; collect 705.5 refuse 706.2 pay 706.9 ; each one ends 708.8 -710.4
    g=G(base());c=g.c
    for i,(s,a,b) in enumerate((('COLLECT',1.9,5.1),('REFUSE',2.6,5.5),('PAY',3.3,5.9))):
        x=W/2+(i-1)*480;k=eo((t-b)/.5);person(c,x,430,400,mix(YL if t>a else (.80,.84,.90),(.25,.28,.34),k),eo((t-i*.1)/.3));bigL(g,s,x,770,t-a,100,None,mix((1,1,1),(.45,.48,.54),k))
    return g.out()
def i_helped(t,d):   # 779.2 ; 4,000 781.1 ; 150 every day 784.2 -787.2
    g=G(base())
    for i in range(100):x=300+(i%20)*69.5;y=175+(i//20)*145;person(g.c,x,y,112,GN if i<100*eo((t-1.6)/1.0) else GR,eo((t-i*.006)/.25)*.95)
    bigL(g,'~4,000 SOLDIERS',W/2,955,t-1.9,124,t-4.8 if t>4.8 else None);bigL(g,'150 MESSAGES A DAY',W/2,955,t-5.1,120,None,YL);return g.out()
def i_rec(t,d):   # 837.4 ; 327,000 838.7 ; 12 percent fewer 845.2 -850.3
    g=G(base());k=eo((t-7.7)/.8)
    for i in range(100):x=300+(i%20)*69.5;y=175+(i//20)*145;person(g.c,x,y,112,mix(GN,GR,k) if i>=88 else GN,eo((t-i*.006)/.25)*(.95-.45*k*(i>=88)))
    bigL(g,'~327,000 CONTRACTS',W/2,955,t-1.2,120,t-7.4 if t>7.4 else None);bigL(g,'−12%',W/2,955,t-7.8,140,None,YL);return g.out()
# ------------------------------------------------------------------ money and objects on the table
def i_rear(t,d):   # 150.3 ; one million 152.2 ; 12,000 dollars 154.4 ; 100,000 157.6 ; every month 160.2 -161.5
    im=tb(t);o_=eo((t-5.7)/.4)
    if o_<1:
        for i in range(2):im=land(im,'rub',W/2-300+i*600,H*.42,250,(t-.9-i*.3)*(1),-4+8*i) if o_==0 else obj(im,'rub',W/2-300+i*600,H*.42,250,-4+8*i,1-o_,(14,18),1.)
    if t>5.9:
        for i in range(12):im=land(im,'rub',420+(i%6)*216,320+(i//6)*210,86,t-6.6-(0 if i==0 else 1.9+i*.12),0,(8,10))
    g=fin(im,0);bigL(g,'1,000,000 ₽',W/2,H*.79,t-1.8,170,t-3.7 if t>3.7 else None);bigL(g,'~$12,000',W/2,H*.79,t-3.9,170,t-5.6 if t>5.6 else None);bigL(g,'100,000 ₽ A MONTH' if t>9.5 else '100,000 ₽',W/2,H*.79,t-6.9,160,None,YL);return g.out()
def i_salary(t,d):   # 167.4 ; 196,000 168.3 ; 100,000 170.9 ; card 174 -175.3
    im=tb(t);im=land(im,'phone',1500,540,760,t-2.8,4)
    for i in range(20):
        x,y=300+(i%5)*170,230+(i//5)*150;k=eio((t-4.2-(i-10)*.12)/1.0) if i>=10 else 0;a=1-cl((k-.85)/.15)
        if a>0:im=obj(im,'rub',x+(1500-x)*k,y+(520-y)*k-60*math.sin(3.14*k),64,0,a*eo((t-i*.025)/.25),(7,9),1.)
    g=fin(im,0);bigL(g,'196,000 ₽',640,H*.87,t-.9,140,t-3.5 if t>3.5 else None);bigL(g,'100,000 ₽',640,H*.87,t-3.7,140,None,YL);return g.out()
def i_cont(t,d):   # 392.0 ; 8,600 395.6 -397.5
    im=tb(t);im=land(im,'container',W/2-60,H*.45,740*(1+.008*t),t-.05);g=fin(im,0);bigL(g,'$8,600',W/2-60,H*.90,t-3.0,150,None,(1,1,1));return g.out()
def i_gen(t,d):   # 397.6 -399.7
    im=tb(t);im=land(im,'gen',W/2,H*.50,860*(1+.008*t),t-.05);return fin(im,0).out()
def i_wife(t,d):   # 402.8 ; 8,300 404.8 -406.6
    im=tb(t);im=land(im,'phone',1420,540,860,t+.2,5)
    for i in range(3):
        k=eio((t-.8-i*.35)/1.0);a=1-cl((k-.85)/.15)
        if a>0:im=obj(im,'rub',520+(1420-520)*k,330+i*200+(520-330-i*200)*k,170*(1-.35*k),-3+3*i,a,(12,16),1.)
    g=fin(im,0);bigL(g,'$8,300',700,H*.52,t-1.9,200,None,(1,1,1));return g.out()
B5=[(W/2-460,H*.30),(W/2,H*.30),(W/2+460,H*.30),(W/2-230,H*.56),(W/2+230,H*.56)]
def i_bonus(t,d):   # 459.9 ; two and a half million 461.8 ; 30,000 465.2 -466.3
    im=tb(t)
    for i,(x,y) in enumerate(B5):im=land(im,'rub',x,y,190,t-.4-i*.22,(-3,2,-2,3,-1)[i])
    g=fin(im,0);bigL(g,'2,500,000 ₽',W/2,H*.86,t-2.0,160,t-4.5 if t>4.5 else None);bigL(g,'~$30,000',W/2,H*.86,t-4.8,170,None,YL);return g.out()
def i_twelve(t,d):   # 487.0 ; almost a million 488.8 ; twelve days 491.3 -492.9
    im=tb(t)
    for i,(x,y) in enumerate(B5):
        k=eio((t-1.5-(i-3)*.25)/.9) if i>=3 else 0
        if k<1:im=obj(im,'rub',x+k*1500,y+60*k,190,(-3,2,-2,3,-1)[i],1,(14,18),1.)
    g=fin(im,0);bigL(g,'12 DAYS',W/2,H*.82,t-4.1,190,None,YL);return g.out()
def i_pocket(t,d):   # 508.4 ; never left the army 512.6 ; pocket to pocket 514.2 -516.5
    im=tb(t)
    for i in range(5):
        x,y=470+(i%2)*300,290+(i//2)*220 if i<4 else 0;x,y=(470+(i%2)*300,290+(i//2)*220) if i<4 else (620,730);k=eio((t-4.4-(i-2)*.35)/1.1) if i>=2 else 0;im=obj(im,'rub',x+k*780,y-60*math.sin(3.14*k)-(110 if i>=2 else 0)*k,128,(-3,2,-2,3,-1)[i],1,(12,16),1.)
    g=fin(im,0);bigL(g,'~1,500,000 ₽',1240,H*.86,t-5.4,140,None,YL);return g.out()
def i_wound(t,d):   # 564.5 ; 3 million 566.8 -568.7
    im=tb(t)
    for i in range(6):im=land(im,'rub',W/2+((i%3)-1)*460,H*.28+(i//3)*250,190,t-.2-i*.16,(-3,2,-2,3,-1,2)[i])
    g=fin(im,0);bigL(g,'3,000,000 ₽',W/2,H*.86,t-1.9,170,None,YL);return g.out()
def i_compl(t,d):   # 601.6 ; 12,000 603.8 ; -608.9
    im=tb(t);R=np.random.default_rng(4)
    for i in range(46):x,y,r=R.uniform(120,1800),R.uniform(150,950),R.uniform(-28,28);e=drop(t-.1-i*.07);im=slip(im,x,y-90*(1-e),430,r,e)
    im=cv2.convertScaleAbs(im,alpha=1-.5*eo((t-2.0)/.5));g=fin(im,0);bigL(g,'12,000+',W/2,H*.50,t-2.1,240,None,YL);return g.out()
def i_camry(t,d):   # 630.6 car ; -634.4
    im=tb(t);k=eo(t/1.0);im=obj(im,'sedan',W/2+900*(1-k),H*.52,470*(1+.006*t),0,1,(16,26),1.);return fin(im,0).out()
def i_twomil(t,d):   # 692.6 200,000 693.9 ; around two million 698.0 -699.4
    im=tb(t);im=land(im,'rub',W/2,H*.40,120,t-.1) if t<3.0 else im
    if t>=3.0:
        for i in range(4):im=land(im,'rub',W/2+((i%2)*2-1)*300,H*.28+(i//2)*270,220,t-3.0-i*.2,(-3,2,-2,3)[i])
    g=fin(im,0);bigL(g,'200,000 ₽',W/2,H*.70,t-1.4,160,t-2.9 if t>2.9 else None);bigL(g,'~2,000,000 ₽',W/2,H*.86,t-5.0,170,None,YL);return g.out()
def i_car(t,d):   # 733.5 sold his car 734.6 ; -737.2
    im=tb(t);k=eio((t-1.6)/1.0)
    if k<1:im=obj(im,'car',W/2-1700*k,H*.52,470,0,1,(16,26),1.)
    im=land(im,'rub',W/2,H*.52,330,t-2.3,-3);return fin(im,0).out()
def i_empty(t,d):   # 739.0 nothing left to sell ; savings 742.2 ; car 743.4 ; no reason 744.4 -746.9
    im=tb(t,.010);a=1-eo((t-3.3)/.4);b=1-eo((t-4.5)/.4);im=obj(im,'rub',560,H*.52,230,-3,a,(14,18),1.);im=obj(im,'car',1300,H*.54,290,0,b,(14,22),1.);return fin(im,0).out()
def i_gloves(t,d):   # 795.4 ; gloves 797.8 ; army gloves 799 -801.6
    im=tb(t,.012);im=land(im,'gloves',W/2,H*.52,800*(1+.012*t),t-.1,-4);return fin(im,0).out()
def i_mavics(t,d):   # 367.3 mavics 368.2 ; small ones 369.4 -371.4
    im=tb(t);im=land(im,'mavic',600,H*.52,700,t-.5,-6);im=land(im,'fpv',1330,H*.52,700,t-1.9,5);return fin(im,0).out()
def i_half(t,d):   # 371.4 sold them for half 372 ; -376.3
    im=tb(t);im=land(im,'mavic',560,H*.45,560,t+.4,-6);im=land(im,'rub',1300,H*.33,230,t-.2,-3);im=land(im,'rub',1300,H*.62,230,t-.4,2) if t<.9 else obj(im,'rub',1300,H*.62,230,2,1-eo((t-.9)/.4),(14,18),1.);g=fin(im,0);bigL(g,'50%',1300,H*.66,t-1.1,190,None,YL);return g.out()
def phone(t,L,z0=1.0):
    """L = [(t0,text lines)] message bubbles on the phone; the phone is seen from above on the table"""
    im=tb(t);z=z0*(1+.008*t);h=1720*z;w=h*532/1121;cx,cy=W/2,H*.86;im=obj(im,'phone',cx,cy,h,0,eo(t/.3+.3),(26,34),1.);g=G(vig(im));c=g.c;y=cy-h*.40
    for t0,ln in L:
        a=fa(t-t0)
        c.select_font_face('Inter',C.FONT_SLANT_NORMAL,C.FONT_WEIGHT_BOLD);c.set_font_size(52*z);bw=max(c.text_extents(q)[4] for q in ln)+76*z;bh=(len(ln)*70+52)*z;x=cx-w*.43
        if a>0:
            c.save();s=.92+.08*back((t-t0)/.35);c.translate(x,y+bh);c.scale(s,s);c.translate(-x,-y-bh);rr(c,x,y,bw,bh,34*z);c.set_source_rgba(.17,.47,.86,a);c.fill();c.set_source_rgba(1,1,1,a)
            for i,q in enumerate(ln):c.move_to(x+38*z,y+(76+70*i)*z);c.show_text(q)
            c.restore()
        y+=bh+34*z
    return g
def i_mum(t,d):   # 197.4 ; 201.5 ; 202.8 ; -206.3
    g=phone(t,[(4.0,['What do I do, Mum?']),(5.4,['If I don’t pay by','tomorrow, they’ll','zero me out.'])]);capP(g,'A soldier’s message to his mother, quoted by Verstka');return g.out()
def i_msg(t,d):   # 934.6 ; message is on your phone 936.5 ; pay by tomorrow 938.9 -942.7
    return phone(t,[(4.2,['Pay by tomorrow.'])]).out()
# ------------------------------------------------------------------ maps
def m_ishim(t,d):   # 48.7 ; Ishim 49.9 ; western Siberia 51 -52.6
    c=fly(t,d,(58,57,4.9),(69.49,56.112,9.2),.0,1.9,.16);im=ground(c);im=name(im,c,'SIBERIA',69.35,56.53,70,eo((t-2.3)/.3));im=name(im,c,'ISHIM',69.49,56.245,36,eo((t-1.3)/.3));g=fin(im);pin(g,*c.pt(*ISH),t-1.1,RD);return g.out()
def m_don(t,d):   # 82.6 ; occupied part of Donetsk 84.4 ; -87.5
    c=fly(t,d,(33.5,48.6,5.9),(37.75,48.05,8.5),.3,2.0,.10);im=ground(c);im=country(im,c,'UA',eo(t/.3)*(1-eo((t-1.6)/.6)),.6);im=name(im,c,'UKRAINE',31.6,49.1,520,eo(t/.3)*(1-eo((t-1.4)/.5)));im=name(im,c,'DONETSK',37.80,48.17,58,eo((t-2.0)/.3));g=fin(im);pin(g,*c.pt(*DON),t-1.8,RD);return g.out()
def m_dag(t,d):   # 237.2 ; Dagestan 238.6 ; Moscow 243.9 -247.9
    c=fly(t,d,(46.6,43.0,6.7),(37.62,55.72,8.3),4.9,2.4,.10) if t>2.2 else Cam(*[a+(b-a)*eo(t/2.2) for a,b in zip((44.5,46.5,5.3),(46.6,43.0,6.7+.10*2.2/d))]);im=ground(c);im=name(im,c,'DAGESTAN',47.1,42.95,330,eo((t-1.3)/.3)*(1-eo((t-5.6)/.5)));im=name(im,c,'MOSCOW',37.62,56.02,88,eo((t-6.6)/.3));g=fin(im)
    if t<5.6:pin(g,*c.pt(47.1,42.30),t-1.3,RD)
    else:pin(g,*c.pt(*MOS),t-6.4,RD)
    return g.out()
def m_mayak(t,d):   # 359.4 ; Donetsk 360.5 ; Mayak 362 -363.2
    c=push(t,d,(37.80,48.01,9.6),(37.80,48.015,11.2),1.6);im=ground(c);im=name(im,c,'DONETSK',37.80,48.058,13,eo((t-.8)/.3));g=fin(im);pin(g,*c.pt(37.798,48.018),t-2.2,RD);return g.out()
def m_loop(t,d):   # 382.6 to the front ; back in the city 384.8 ; half the price 387.5 -388.7
    c=push(t,d,(37.55,48.10,9.2),(37.52,48.12,9.55),1.1);im=ground(c);F=np.array([(37.02,48.44),(37.10,48.36),(37.13,48.27),(37.09,48.18),(37.13,48.08),(37.08,47.96),(37.10,47.86)]);p=c.pts(F);im=glow(im,p,RB,1,8);im=name(im,c,'DONETSK',37.80,47.83,36,eo((t+.1)/.3));A=np.array(c.pt(37.80,48.02));B=np.array(c.pt(37.20,48.18));k=eio(t/1.8) if t<2.3 else 1-eio((t-2.3)/2.0);q=A+(B-A)*k+np.array([0,-20-110*math.sin(3.14*k)*(1 if t<2.3 else -.5)]);im=obj(im,'mavic',q[0],q[1],210,0,1,(16,30),1.)
    g=fin(im);capP(g,'Front line: approximate');bigL(g,'HALF PRICE',W*.5,H*.86,t-4.8,130,None,YL);return g.out()
def m_pok(t,d):   # 714.9 ; Pokrovsk 718.4 ; drone hit 719.9 ; hand 721.6 -723
    c=fly(t,d,(37.55,48.13,9.0),(37.24,48.25,10.6),.2,2.6,.12);im=ground(c);im=name(im,c,'POKROVSK',37.175,48.335,17,eo((t-3.2)/.3));R=np.array([(37.62,48.10),(37.50,48.155),(37.40,48.17),(37.33,48.205),(37.27,48.225)]);p=c.pts(R);k=eio(t/4.9);im=glow(im,p,(235,235,235),k,5);q,_=at(p,k);h=t-4.95
    if h<0:
        e=eio((t-3.6)/1.3)
        if t>3.4:s=np.array([q[0]+520,q[1]-430]);z=s+(q-s)*e;im=obj(im,'fpv',z[0],z[1],250,215,fa(t-3.4),(26,44),1.)
    g=fin(im);blip(g,q,t,18,(1,.80,.22)) if h<0 else (boom(g,q,h,190),pin(g,*q,h-.15,RD));return g.out()
def m_out(t,d):   # 927.2 outside Russia -930.7
    c=push(t,d,(60,57.5,4.75),(62,58,4.55),1.6);im=ground(c);im=country(im,c,'RU',eo((t-.3)/.4),.6);im=country(im,c,'KAL',eo((t-.3)/.4),.6);im=name(im,c,'RUSSIA',62,59.0,1300,eo((t-.7)/.3));return fin(im).out()
SCN={k[2:]:v for k,v in list(globals().items()) if k[:2] in('m_','i_') and callable(v)}
DUR=dict(names=6.0,hum=3.9,zero=7.1,total=11.0,sixty=14.5,fifteen=6.2,job=6.9,three=5.2,collect=9.2,choice=6.8,helped=8.0,rec=12.9,rear=11.2,salary=7.9,cont=5.5,gen=2.1,wife=3.8,bonus=6.4,twelve=5.9,pocket=8.1,wound=4.2,compl=7.3,camry=3.8,twomil=6.8,car=3.7,empty=7.9,gloves=6.2,mavics=4.1,half=4.9,mum=8.9,msg=8.1,ishim=3.9,don=4.9,dag=10.7,mayak=3.8,loop=6.1,pok=8.1,out=3.5)
if __name__=='__main__':
    import time;r=[]
    for k in sys.argv[2].split(','):
        k,*q=k.split('@');d=DUR[k]
        for f in [float(v) for v in q] or [d*.45,d*.94]:
            t0=time.time();im=SCN[k](f,d);print(k,round(f,1),round(time.time()-t0,2));r.append(cv2.resize(im,(640,360),interpolation=cv2.INTER_AREA))
    while len(r)%3:r.append(r[-1]*0)
    cv2.imwrite(sys.argv[1],np.vstack([np.hstack(r[i:i+3]) for i in range(0,len(r),3)]),[1,86])
