# TERRAFILE music bed (original, synthesized: no samples, no third-party music). TF ONLY - never use on Northbound.
# Copy to tfNN/bgm.py. Key, tempo, chords and melody change with the episode number, so two TF videos never share one track.
import numpy as np, subprocess, json, os, re
SR=44100; EP=os.environ.get('EP','tf12'); D=os.path.join(os.environ.get('NB_ROOT','/home/claude/vid'),EP)+'/'
NUM=int((re.findall(r'\d+',EP) or ['12'])[0]); rng=np.random.default_rng(1000+NUM)
END=json.load(open(D+'tl.json'))['END']; N=int(SR*(END+1))
BPM=[66,70,63,72,68][NUM%5]; beat=60/BPM; CH=8*beat           # one chord = two slow bars
KEY=[-2,1,-4,3,0,-5,2][NUM%7]                                    # semitones from D
PROGS=[[(38,[57,62,65,69]),(34,[58,62,65,70]),(41,[57,60,65,72]),(36,[55,60,64,67])],      # Dm Bb F C
       [(38,[57,62,65,69]),(43,[58,62,67,70]),(34,[58,62,65,74]),(33,[57,61,64,69])],      # Dm Gm Bb A
       [(38,[57,62,65,69]),(36,[55,60,64,72]),(34,[58,62,65,70]),(43,[58,62,67,74])],      # Dm C Bb Gm
       [(38,[57,62,65,74]),(41,[57,60,65,69]),(43,[58,62,67,70]),(34,[58,62,65,69])]]      # Dm F Gm Bbmaj7
order=[PROGS[(NUM+i)%4] for i in range(4)]
L=np.zeros(N,np.float32); R=np.zeros(N,np.float32); hz=lambda m:440*2**((m+KEY-69)/12)
C={}
def add(w,t,g,pan=0.0):
    i=int(t*SR)
    if i>=N or i<0: return
    w=w[:N-i]; L[i:i+len(w)]+=w*g*(1-max(0,pan)); R[i:i+len(w)]+=w*g*(1+min(0,pan))
def piano(m,v=1.0):
    k=('p',m)
    if k not in C:
        n=int(5.5*SR);t=np.arange(n)/SR;f=hz(m);x=np.zeros(n)
        for h in range(1,8): x+=np.sin(2*np.pi*f*h*np.sqrt(1+.0004*h*h)*t+h)*np.exp(-t*(.75+.55*h)*(f/260)**.35)/h**1.7
        a=int(.012*SR);x[:a]*=np.sin(np.linspace(0,np.pi/2,a))**2;x[-4000:]*=np.linspace(1,0,4000)
        C[k]=(x*.5).astype(np.float32)
    return C[k]*v
def strings(m,bright=1.0):
    k=('s',m,bright)
    if k not in C:
        n=int((CH+2.4)*SR);t=np.arange(n)/SR;f=hz(m);x=np.zeros(n);vib=.0035*np.sin(2*np.pi*5.1*t+m)*np.clip(t/1.5,0,1)/5.1*f/1
        for dt in(-.0022,.0018):
            for h in range(1,9): x+=np.sin(2*np.pi*f*h*(1+dt)*t+h*vib*6+h*m)/h**(2.0-.45*bright)
        e=np.minimum(1,t/2.2)*np.minimum(1,(n/SR-t)/2.4);C[k]=(x*np.sin(e*np.pi/2)**2*.09).astype(np.float32)
    return C[k]
def cello(m):
    k=('c',m)
    if k not in C:
        n=int((CH+1.0)*SR);t=np.arange(n)/SR;f=hz(m);x=np.zeros(n)
        for h in range(1,7): x+=np.sin(2*np.pi*f*h*t+.25*h*np.sin(2*np.pi*4.6*t))/h**1.5
        e=np.minimum(1,t/.7)*np.minimum(1,(n/SR-t)/1.0);C[k]=(x*e*.16).astype(np.float32)
    return C[k]
def drum():
    if 'd' not in C:
        n=int(1.6*SR);t=np.arange(n)/SR
        C['d']=((np.sin(2*np.pi*(46*t+9*(1-np.exp(-t*14))))*np.exp(-t*4.2))*.8).astype(np.float32)
    return C['d']
# arrangement: a new section every 4 chords (about 28-30 s), never two alike in a row
k=0;t0=0.0;sec=-1;mel=[]
KINDS=['sparse','strings','tension','warm','walk']
while t0<END+1:
    if k%4==0:
        sec+=1; prog=order[sec%4]; kind=KINDS[(sec+NUM)%5] if sec else 'sparse'
        mel=[int(x) for x in rng.permutation(4)]
    root,ch=prog[k%4]
    add(cello(root),t0,.8 if kind!='sparse' else .55)
    if kind in('strings','warm','tension'):
        for i,m in enumerate(ch[:3] if kind!='warm' else ch): add(strings(m,1.0 if kind!='warm' else .4),t0,.62,(-.4,.3,-.1,.45)[i])
    else: add(strings(ch[0],.2),t0,.45,-.2);add(strings(ch[2],.2),t0,.4,.3)
    if kind=='sparse':
        for b,i in((0,mel[0]),(3,mel[1]),(5.5,mel[2])): add(piano(ch[i]+12,.8),t0+b*beat,.75,.25*(i-1.5))
    elif kind=='strings':
        for b,i in((0,3),(1.5,mel[0]),(4,mel[1]),(6,2)): add(piano(ch[i]+12,.7),t0+b*beat,.6,.2*(1.5-i))
    elif kind=='walk':
        for b in range(8): add(piano(ch[(mel[b%4]+b//4)%4]+(12 if b%2 else 0),.62),t0+b*beat,.6,.3 if b%2 else -.3)
    elif kind=='tension':
        for b in(0,2.5,4,6.5): add(drum(),t0+b*beat,.5 if b in(0,4) else .28)
        add(piano(ch[3]+12,.8),t0+4*beat,.55,.2)
    if kind=='warm': add(piano(ch[mel[k%4]]+12,.7),t0+2*beat,.5)
    t0+=CH;k+=1
def verb(x,dls):
    y=x.copy()
    for dl,g in dls:
        d=int(dl*SR);y[d:]+=x[:-d]*g
    return y
L=verb(L,((.043,.34),(.097,.28),(.173,.22),(.291,.16),(.437,.1)));R=verb(R,((.051,.34),(.109,.28),(.191,.22),(.313,.16),(.461,.1)))
fi=int(1.5*SR);L[:fi]*=np.linspace(0,1,fi,dtype=np.float32);R[:fi]*=np.linspace(0,1,fi,dtype=np.float32)
fo=int(4*SR);L[N-fo:]*=np.linspace(1,0,fo,dtype=np.float32);R[N-fo:]*=np.linspace(1,0,fo,dtype=np.float32)
rms=float(np.sqrt((L[::7].astype(np.float64)**2+R[::7].astype(np.float64)**2).mean()/2)); G=TARGET=.175/rms
L=np.tanh(L*G).astype(np.float32);R=np.tanh(R*G).astype(np.float32)
# ---- ducking from the voice-over ----
vo=np.fromfile(D+'voice.f32',dtype=np.float32);hop=160
fr=np.sqrt(np.convolve(vo**2,np.ones(hop*4)/(hop*4),'same')[::hop]);sp=(fr>.02).astype(float);idx=np.where(sp>0)[0]
for a,b in zip(idx[:-1],idx[1:]):
    if 1<b-a<=45: sp[a:b]=1
lo,hi=10**(-16/20),10**(-9/20);tg=np.where(sp>0,lo,hi);g=np.zeros_like(tg);cur=hi
for i,v in enumerate(tg): cur+=(v-cur)*(.067 if v<cur else .017);g[i]=cur
gt=np.interp(np.arange(N)/SR,np.arange(len(g))/100,g,right=hi).astype(np.float32);L*=gt;R*=gt
# piped straight into ffmpeg: the raw file would need 360 MB of disk
p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(SR),'-ac','2','-i','-','-c:a','aac','-b:a','192k',D+'bgm.m4a'],stdin=subprocess.PIPE)
for i in range(0,N,SR*10):p.stdin.write(np.stack([L[i:i+SR*10],R[i:i+SR*10]],1).astype(np.float32).tobytes())
p.stdin.close();p.wait()
print('TF bgm ok',END,'bpm',BPM,'key',KEY)
