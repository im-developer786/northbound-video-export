import numpy as np,subprocess,os,re,json
from scipy.io import wavfile
from cut import SH,END
SR=48000;n=int(END*SR);LIB='../sfx/lib/';D='/home/claude/tk6/k/tt06/';os.makedirs(D,exist_ok=True);json.dump({'END':END},open(D+'tl.json','w'))
def load(p,ch=2,af=None):return np.frombuffer(subprocess.run(['ffmpeg','-nostdin','-v','error','-i',p]+(['-af',af] if af else[])+['-f','f32le','-ac',str(ch),'-ar',str(SR),'-'],capture_output=True).stdout,np.float32).reshape(-1,ch).copy()
subprocess.run(['ffmpeg','-v','error','-y','-i','vo.mp3','-af',f'apad=whole_dur={END+1}','-f','f32le','-ac','1','-ar','16000',D+'voice.f32'],check=True)
subprocess.run(['python3','../tf17/bgm.py'],env=dict(os.environ,NB_ROOT='/home/claude/tk6/k',EP='tt06'),check=True)
m=load(D+'bgm.m4a')[:n];m=np.pad(m,((0,n-len(m)),(0,0)))
v=load('vo.mp3',1,'highpass=f=70')[:n];vo=np.zeros((n,1),np.float32);vo[:len(v)]=v
rms=lambda x:20*np.log10(np.sqrt((x**2).mean())+1e-9);sp=np.abs(vo[:,0])>.02;V=rms(v);m*=10**((V-19-rms(m[sp]))/20)
fx=np.zeros((n,2),np.float32)
def put(s,t,db):
    x=load(LIB+s+'.wav');x=x/np.abs(x).max()*10**(db/20);i=int(t*SR);x=x[:n-i];fx[i:i+len(x)]+=x
E_=[('impact_big',.02,-8),('boom',.02,-9),('impact_big',2.07,-9),('impact_big',3.70,-7),('boom',3.72,-10),('hit',6.36,-11),('hit',10.92,-12),('boom',11.0,-15),('hit',12.98,-12),('boom',19.9,-15),('hit',30.92,-11),('riser',33.9,-20),('impact_big',37.0,-9),('whoosh_long',40.9,-15),('blip',43.1,-20),('hit',45.18,-11),('riser',49.3,-20),('impact_big',52.0,-8),('impact_big',55.82,-9),('hit',62.9,-13),('impact_big',66.3,-9),('hit',71.22,-11),('boom',73.3,-14),('hit',79.75,-12),('blip',80.27,-10)]
for q in SH[1:]:
    if q[0] not in('zz',):E_.append(('whoosh_short',max(q[1]-.06,0),-25))
for e in E_:put(*e)
g=np.ones(n,np.float32);e=int(.6*SR);g[-e:]*=np.linspace(1,0,e)
x=vo+m*g[:,None]+fx*g[:,None];wavfile.write(D+'mix.wav',SR,(np.clip(x*.7,-1,1)*32767).astype(np.int16))
L=lambda f:subprocess.run(['ffmpeg','-nostdin','-i',f,'-af','ebur128=peak=true','-f','null','-'],capture_output=True,text=True).stderr
I=float(re.findall(r'I:\s+(-?[\d.]+) LUFS',L(D+'mix.wav'))[-1])
subprocess.run(['ffmpeg','-nostdin','-v','error','-y','-i',D+'mix.wav','-af',f'volume={-14-I:.2f}dB,alimiter=limit=0.8:attack=3:release=60:level=0','/home/claude/tk6/audio.wav'],check=True)
print('voice',V,I,re.findall(r'(I:\s+-?[\d.]+ LUFS|Peak:\s+-?[\d.]+ dBFS)',L('/home/claude/tk6/audio.wav'))[-2:])
