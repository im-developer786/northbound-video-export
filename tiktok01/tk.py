import cv2,numpy as np,json,cairocffi as C,math,sys,subprocess
from cut import SH
W,H=1080,1920;FPS=30;END=56.4;N=int(END*FPS);YL=(1,.824,.235);WH=(1,1,1);RD=(1,.30,.24);D='/dev/shm/k/c/'
cl=lambda x:max(0.,min(1.,x));ez=lambda x:1-(1-cl(x))**3
V=json.load(open('vo.json'))
# captions: merge "7"+",000", fix names, chunk
wd=[]
for w,a,b in V:
    if w.startswith(',') and wd:wd[-1][0]+=w;wd[-1][2]=b
    else:wd.append([w,a,b])
for w in wd:w[0]=w[0].replace('Terrifile','Terrafile').replace('Terrifi','Terrafi')
CH=[];cur=[]
for i,w in enumerate(wd):
    if cur and (w[1]-cur[-1][2]>.35 or len(cur)>=5 or sum(len(x[0])+1 for x in cur)+len(w[0])>19 or cur[-1][0][-1] in'.,?'):CH.append(cur);cur=[]
    cur.append(w)
CH.append(cur)
HID=[(0,5.42),(34.25,36.6),(47.02,51.95),(53.2,60)]
SRC={'fl':'Security camera, Miętkie-Kolonia · TV Republika · 26 Dec 2026','m1':'Wirtualna Polska · 27 Dec 2026','mz':'Mircze · 2017, archive','hs':'Security camera, Tyszowce · 26 Dec 2026','ph':'Government alert, Poland · 26 Dec 2026','ya':'Security camera, eastern Poland · 26 Dec 2026','fd':'Polsat News · 27 Dec 2026','m2':'Wirtualna Polska · 27 Dec 2026','nt':'Rzeszów · RzeszówInfo · 27 Dec 2026','g1':'Source: NIK, Poland’s state auditor','en':'Malbork · TV Malbork · 15 Dec 2026','sr':'Sirens, Rzeszów · RzeszówInfo · 27 Dec 2026','g2':'Source: NIK, Poland’s state auditor','en2':'Zamość · Andrzej Bondyra · 26 Dec 2026'}
for k in('bd','sk','ar','ch','st','dr','yt'):SRC[k]=SRC['en']
def txt(c,s,x,y,sz,col=WH,a=1,al='c',font='OswaldEX700',ol=.13,sc=1):
    if a<=0:return
    c.save();c.translate(x,y);c.scale(sc,sc);c.select_font_face(font,C.FONT_SLANT_NORMAL,C.FONT_WEIGHT_BOLD if font=='Inter' else C.FONT_WEIGHT_NORMAL);c.set_font_size(sz)
    w=c.text_extents(s)[4];c.move_to({'c':-w/2,'l':0,'r':-w}[al],0);c.text_path(s);c.set_line_join(C.LINE_JOIN_ROUND)
    c.set_source_rgba(0,0,0,.9*a);c.set_line_width(sz*ol);c.stroke_preserve();c.set_source_rgba(*col,a);c.fill();c.restore()
def big(c,s,y,t,t0,sz,col=WH,x=W/2,t1=99):
    if t<t0 or t>t1:return
    p=(t-t0)/.16;txt(c,s,x,y,sz,col,cl(p*2),sc=1+.35*(1-ez(p)),ol=.09)
def rr(c,x,y,w,h,r):
    c.new_path();c.arc(x+w-r,y+r,r,-1.5708,0);c.arc(x+w-r,y+h-r,r,0,1.5708);c.arc(x+r,y+h-r,r,1.5708,3.1416);c.arc(x+r,y+r,r,3.1416,4.7124);c.close_path()
def caps(c,t):
    if any(a<=t<b for a,b in HID):return
    for i,q in enumerate(CH):
        e=min(q[-1][2]+.5,CH[i+1][0][1] if i+1<len(CH) else 99)
        if q[0][1]-.04<=t<e-.04:
            sz=92;c.select_font_face('OswaldEX700');c.set_font_size(sz);ws=[w[0].upper().rstrip('.,') if w[0][-1] in'.,' else w[0].upper() for w in q];wi=[c.text_extents(s)[4] for s in ws];sp=26;T=sum(wi)+sp*(len(wi)-1)
            k=min(1,860/T);x=W/2-30-T*k/2;p=cl((t-q[0][1]+.04)/.1)
            for s,z,w in zip(ws,wi,q):
                on=w[1]-.04<=t;last=on and all(not(v[1]-.04<=t) for v in q[q.index(w)+1:])
                txt(c,s,x,1400,sz*k,YL if last else WH,p,'l',ol=.17);x+=(z+sp)*k
            return
PH=cv2.imread('/dev/shm/k/raw/14_01_rcb-phone-screenshot-2126-26dec_horyniec-group-fb_20261226.jpg')
def rmask(w,h,r):
    m=np.zeros((h,w),np.uint8);cv2.rectangle(m,(r,0),(w-r,h),255,-1);cv2.rectangle(m,(0,r),(w,h-r),255,-1)
    for x in(r,w-r-1):
        for y in(r,h-r-1):cv2.circle(m,(x,y),r,255,-1,cv2.LINE_AA)
    return m
def paste(im,a,cx,cy,r=60,rot=0):
    h,w=a.shape[:2];m=rmask(w,h,r)
    M=cv2.getRotationMatrix2D((w/2,h/2),rot,1);M[0,2]+=cx-w/2;M[1,2]+=cy-h/2
    f=cv2.warpAffine(a,M,(W,H),flags=cv2.INTER_LINEAR);mm=cv2.warpAffine(m,M,(W,H));sh=cv2.GaussianBlur(cv2.resize(mm,(W//4,H//4)),(0,0),9);sh=cv2.resize(sh,(W,H))
    im=cv2.multiply(im,cv2.merge([255-(sh*.65).astype(np.uint8)]*3),scale=1/255);m3=cv2.merge([mm]*3)
    return cv2.add(cv2.multiply(im,255-m3,scale=1/255),cv2.multiply(f,m3,scale=1/255))
BG=np.zeros((H,W,3),np.uint8)
yy=np.linspace(0,1,H)[:,None];BG[:]=(np.stack([34-16*yy,22-12*yy,14-8*yy],2)).astype(np.uint8)
def person(c,x,y,s,col,a):
    c.set_source_rgba(*col,a);c.new_path();c.arc(x,y-.62*s,.24*s,0,6.2832);c.fill();rr(c,x-.34*s,y-.30*s,.68*s,.80*s,.24*s);c.fill()
def grid(c,t,mode):
    x0,y0,dx,dy=171,610,82,72
    for i in range(100):
        x=x0+(i%10)*dx;y=y0+(i//10)*dy;four=i in(44,45,54,55)
        if mode==1:
            a=cl((t-21.95-i*.012)/.2);lit=four and t>24.82+.08*(44,45,54,55).index(i) if four else False
            dim=.30 if t>24.82 else .85
            person(c,x,y,49*(1.16 if lit else 1),YL if lit else WH,a*(1 if lit else dim))
        else:
            p=ez((t-44.9)/.5)
            if four:person(c,x,y,49,YL,.9*(1-p))
            else:person(c,x,y,49,WH,.30+.65*ez((t-45.6)/.25))
FADE=np.zeros((1250,1),np.float32);FADE[:,0]=np.clip(np.minimum(np.arange(1250)/230,(1249-np.arange(1250))/330),0,1);FADE=cv2.merge([(np.repeat(FADE,W,1)*255).astype(np.uint8)]*3)
yg=np.arange(H)/H;SHD=np.clip(1-.62*np.clip((.17-yg)/.12,0,1)-.42*np.clip((yg-.60)/.4,0,1),0,1);SHD=cv2.merge([np.repeat((SHD*255).astype(np.uint8)[:,None],W,1)]*3)
ZM={'m1':(1,1.06),'m2':(1.04,1.10),'mz':(1,1.05),'fd':(1.0,1.06),'st':(1,1.05),'ch':(1.04,1.0)}
class Vid:
    def __init__(s):s.k=None
    def get(s,k,n):
        if s.k!=k:s.k=k;s.c=cv2.VideoCapture(D+k+'.mp4');s.i=-1;s.f=None
        while s.i<n:
            ok,f=s.c.read();s.i+=1
            if ok:s.f=f
            else:print('SHORT',k,n)
        return s.f
VD=Vid()
def frame(n):
    t=n/FPS
    for k,a,b,*_ in SH:
        if a<=t+1e-6<b:break
    u=t-a;m=int(round(u*FPS))
    if k in('g1','g2'):im=BG.copy()
    elif k=='ph':
        im=VD.get('hs',min(50,40)) if VD.k=='hs' else PHB();im=cv2.convertScaleAbs(cv2.resize(cv2.GaussianBlur(cv2.resize(im,(135,240)),(0,0),4),(W,H)),alpha=.45)
    else:
        im=VD.get(k,m)
        if k=='fl':
            q=np.zeros((H,W,3),np.uint8);q[420:1670]=cv2.multiply(im,FADE,scale=1/255);im=q
        elif k=='yt':im=cv2.convertScaleAbs(cv2.resize(cv2.GaussianBlur(cv2.resize(im,(270,480)),(0,0),4),(W,H)),alpha=.42)
        elif k=='en2':im=cv2.convertScaleAbs(im,alpha=1.5 if t<53.2 else 1.0)
        else:im=cv2.multiply(im,SHD,scale=1/255)
        z0,z1=ZM.get(k,(1,1));z=z0+(z1-z0)*u/(b-a);sx=sy=0
        for tb in(.36,15.72):
            if tb<=t<tb+.55:q=(1-(t-tb)/.55);z+=.03*q;sx=14*q*math.sin(t*95);sy=11*q*math.cos(t*81)
        if z!=1 or sx:im=cv2.warpAffine(im,np.float32([[z,0,W/2*(1-z)+sx],[0,z,H/2*(1-z)+sy]]),(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT)
    if k=='ph':
        p=ez(u/.35);w=900;s=w/440;cr=PH[600:1000,20:460];z=1+.05*u/3.1;cr=cv2.resize(cr,(int(w*z),int(400*s*z)),interpolation=cv2.INTER_CUBIC)
        # soft yellow marker on "Znajdz bezpieczne miejsce."
        q=ez((t-10.7)/.5);q2=ez((t-11.1)/.35);sc=s*z
        for(x0,x1,y0,y1,qq)in((24,292,190,226,q),(24,132,232,268,q2)):
            if qq>0:r=cr[int(y0*sc):int(y1*sc),int(x0*sc):int((x0+(x1-x0)*qq)*sc)];r[:]=cv2.min(r,np.full_like(r,(90,215,255)))
        shk=5*math.sin(t*70) if u<.9 and int(u*6)%2==0 else 0
        im=paste(im,cr,W/2+shk,800+(1-p)*500,46)
    if k=='en2' and 51.95<=t<53.35:
        p=ez((t-51.95)/.3);cr=cv2.resize(PH[352:1000],(640,864),interpolation=cv2.INTER_CUBIC);cr=cv2.copyMakeBorder(cr,16,16,16,16,cv2.BORDER_CONSTANT,value=(18,18,18))
        rot=2.2*math.sin(t*75)*(1 if (t-51.95)%.62<.38 else 0);q=ez((t-53.1)/.25)
        im=paste(im,cr,W/2,790+(1-p)*900+q*1500,56,rot)
    fr=np.empty((H,W,4),np.uint8);fr[:,:,:3]=im;fr[:,:,3]=255
    sf=C.ImageSurface.create_for_data(memoryview(fr.reshape(-1)),C.FORMAT_ARGB32,W,H,W*4);c=C.Context(sf)
    if t<5.42:
        if t<2.74:
            big(c,'3 MINUTES',430,t,0,176,YL)
            big(c,'TO HIDE',1335,t,1.50,92);big(c,'7,000 PEOPLE',1505,t,1.92,150)
        else:
            if t<3.62:big(c,'7,000 PEOPLE',1400,t,1.92,150)
            big(c,'NOT ONE SHELTER',1400,t,3.70,126,YL)
    if k in('m1','m2'):txt(c,'Marta Małyszek',W/2-30,1130 if k=='m1' else 1250,42,WH,cl(u/.2),font='Inter',ol=.12);
    if k=='m1':pass
    if k=='g1':
        grid(c,t,1);big(c,'4 OUT OF 100',480,t,24.82,150,YL)
    if k=='g2':
        grid(c,t,2);big(c,'96',500,t,45.62,230,WH)
    if k in('ch',):big(c,'375 PEOPLE',480,t,33.78,170,YL)
    if k=='st':big(c,'60,000',480,t,36.86,230,YL)
    if k=='en':txt(c,'MALBORK, POLAND',W/2,470,64,WH,cl((t-28.3)/.2),ol=.12)
    if k=='yt':
        a=ez((t-47.1)/.35);y=760
        txt(c,'FULL STORY ON YOUTUBE',W/2,y-130,82,WH,a)
        rr(c,90,y-64,900,136,68);c.set_source_rgba(1,1,1,a);c.fill()
        s='Terrafile'[:int(cl((t-49.0)/.75)*9+.01)]
        c.set_source_rgba(.1,.1,.12,a);c.select_font_face('Inter',C.FONT_SLANT_NORMAL,C.FONT_WEIGHT_BOLD);c.set_font_size(66);c.move_to(150,y+27);c.show_text(s);xx=150+c.text_extents(s)[4]
        if int(t*2.6)%2==0:c.rectangle(xx+6,y-32,5,70);c.fill()
        c.set_line_width(9);c.new_path();c.arc(910,y-2,22,0,6.2832);c.stroke();c.move_to(927,y+15);c.line_to(948,y+36);c.stroke()
    if k=='en2':
        big(c,'NOW YOU',560,t,51.0,200,YL,t1=51.95)
        if t>=53.3:
            r=180-max(0,t-53.6);big(c,f'{int(r)//60}:{int(r)%60:02d}' if r<180 else '3:00',760,t,53.3,330,WH)
            big(c,'WHERE DO',1010,t,54.36,170,YL);big(c,'YOU GO?',1200,t,54.78,190,YL)
    caps(c,t)
    s=SRC.get(k)
    if s:txt(c,s,48,190,27,(.95,.96,.98),.95,'l','Inter',.2)
    if t<.0:pass
    sf.flush();return cv2.cvtColor(fr,cv2.COLOR_BGRA2RGB)
_P=[None]
def PHB():
    if _P[0] is None:c=cv2.VideoCapture(D+'hs.mp4');c.set(1,40);_P[0]=c.read()[1]
    return _P[0].copy()
if __name__=='__main__':
    if sys.argv[1]=='s':
        r=[]
        for t in map(float,sys.argv[3:]):
            f=cv2.cvtColor(frame(int(t*30)),cv2.COLOR_RGB2BGR);r.append(cv2.resize(f,(324,576),interpolation=cv2.INTER_AREA))
        n=6
        while len(r)%n:r.append(r[0]*0)
        cv2.imwrite(sys.argv[2],np.vstack([np.hstack(r[i:i+n]) for i in range(0,len(r),n)]))
    else:
        a,b,o=int(sys.argv[2]),min(int(sys.argv[3]),N),sys.argv[4]
        p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r','30','-i','-','-c:v','libx264','-preset','medium','-crf','17','-pix_fmt','yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-color_range','tv','-vf','scale=out_color_matrix=bt709:out_range=tv',o],stdin=subprocess.PIPE)
        for n in range(a,b):p.stdin.write(frame(n).tobytes())
        p.stdin.close();p.wait()
