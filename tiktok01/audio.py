import numpy as np,subprocess,os,re,json,glob
from scipy.io import wavfile
SR=48000;END=56.4;n=int(END*SR);LIB='../sfx/lib/';D='/dev/shm/k/tt01/';os.makedirs(D,exist_ok=True);json.dump({'END':END},open(D+'tl.json','w'))
def load(p,ch=2,af=None,ss=0,t=999):return np.frombuffer(subprocess.run(['ffmpeg','-nostdin','-v','error','-ss',str(ss),'-t',str(t),'-i',p]+(['-af',af] if af else[])+['-f','f32le','-ac',str(ch),'-ar',str(SR),'-'],capture_output=True).stdout,np.float32).reshape(-1,ch).copy()
subprocess.run(['ffmpeg','-v','error','-y','-i','vo.mp3','-af',f'apad=whole_dur={END+1}','-f','f32le','-ac','1','-ar','16000',D+'voice.f32'],check=True)
subprocess.run(['python3','../tf16/bgm.py'],env=dict(os.environ,NB_ROOT='/dev/shm/k',EP='tt01'),check=True)
m=load(D+'bgm.m4a')[:n];m=np.pad(m,((0,n-len(m)),(0,0)))
v=load('vo.mp3',1,'highpass=f=70')[:n];vo=np.zeros((n,1),np.float32);vo[:len(v)]=v
rms=lambda x:20*np.log10(np.sqrt((x**2).mean())+1e-9);sp=np.abs(vo[:,0])>.02;V=rms(v);m*=10**((V-19-rms(m[sp]))/20)
fx=np.zeros((n,2),np.float32)
def put(x,t,db,f=0):
    x=x/np.abs(x).max()*10**(db/20);i=int(t*SR);x=x[:n-i]
    if f:k=int(f*SR);x[-k:]*=np.linspace(1,0,k)[:,None];q=int(.08*SR);x[:q]*=np.linspace(0,1,q)[:,None]
    fx[i:i+len(x)]+=x
L=lambda s:load(LIB+s+'.wav')
for s,t,db in[('impact_big',.32,-7),('boom',.32,-9),('hit',1.92,-17),('hit',3.7,-14),('whoosh_short',5.38,-22),('alert',9.42,-17),('marker',10.7,-22),('riser',13.0,-20),('impact_big',15.7,-9),('boom',15.7,-10),('whoosh_short',21.84,-22),('hit',24.82,-16),('whoosh_short',27.36,-22),('tick',30.74,-16),('tick',31.48,-16),('tick',32.26,-16),('hit',33.78,-17),('hit',36.86,-14),('hit',45.62,-13),('whoosh_short',47.0,-22),('type',49.0,-22),('hit',51.0,-14),('alert',51.95,-15),('hit',54.36,-13),('hit',53.3,-14),('tick',53.62,-13),('tick',54.62,-13),('tick',55.62,-13)]:put(L(s),t,db)
si=load(glob.glob('/dev/shm/k/raw/04_01*')[0],2,'highpass=f=250,lowpass=f=3500',21,5.0);put(si,39.85,-15,2.2)
g=np.ones(n,np.float32)
for a,b in((39.8,42),):g[int(a*SR):int(b*SR)]=.45
e=int(.5*SR);g[-e:]*=np.linspace(1,.2,e)
x=vo+m*g[:,None]+fx;wavfile.write(D+'mix.wav',SR,(np.clip(x*.7,-1,1)*32767).astype(np.int16))
o=subprocess.run(['ffmpeg','-nostdin','-i',D+'mix.wav','-af','ebur128','-f','null','-'],capture_output=True,text=True).stderr;I=float(re.findall(r'I:\s+(-?[\d.]+) LUFS',o)[-1])
subprocess.run(['ffmpeg','-nostdin','-v','error','-y','-i',D+'mix.wav','-af',f'volume={-14-I:.2f}dB,alimiter=limit=0.8:attack=3:release=60:level=0','/dev/shm/k/audio.wav'],check=True)
o=subprocess.run(['ffmpeg','-nostdin','-i','/dev/shm/k/audio.wav','-af','ebur128=peak=true','-f','null','-'],capture_output=True,text=True).stderr
print('voice',V,I,re.findall(r'(I:\s+-?[\d.]+ LUFS|Peak:\s+-?[\d.]+ dBFS)',o)[-2:])
