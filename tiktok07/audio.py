import numpy as np,subprocess,os,re,json
from scipy.io import wavfile
from cut import SH,END
SR=48000;n=int(END*SR);LIB='../sfx/lib/';D='/home/claude/tk7/k/tt07/';os.makedirs(D,exist_ok=True);json.dump({'END':END},open(D+'tl.json','w'))
def load(p,ch=2,af=None):return np.frombuffer(subprocess.run(['ffmpeg','-nostdin','-v','error','-i',p]+(['-af',af] if af else[])+['-f','f32le','-ac',str(ch),'-ar',str(SR),'-'],capture_output=True).stdout,np.float32).reshape(-1,ch).copy()
subprocess.run(['ffmpeg','-v','error','-y','-i','vo.mp3','-af',f'apad=whole_dur={END+1}','-f','f32le','-ac','1','-ar','16000',D+'voice.f32'],check=True)
subprocess.run(['python3','../tf17/bgm.py'],env=dict(os.environ,NB_ROOT='/home/claude/tk7/k',EP='tt07'),check=True)
m=load(D+'bgm.m4a')[:n];m=np.pad(m,((0,n-len(m)),(0,0)))
v=load('vo.mp3',1,'highpass=f=70')[:n];vo=np.zeros((n,1),np.float32);vo[:len(v)]=v
rms=lambda x:20*np.log10(np.sqrt((x**2).mean())+1e-9);sp=np.abs(vo[:,0])>.02;V=rms(v);m*=10**((V-19-rms(m[sp]))/20)
fx=np.zeros((n,2),np.float32)
def put(s,t,db):
    x=load(LIB+s+'.wav');x=x/np.abs(x).max()*10**(db/20);i=int(t*SR);x=x[:n-i];fx[i:i+len(x)]+=x
E_=[('impact_big',.02,-7),('boom',.04,-9),('hit',5.92,-11),('hit',7.95,-11),('whoosh_down',13.0,-16),('whoosh_long',16.9,-17),('boom',20.58,-12),('hit',22.9,-12),('whoosh_long',24.3,-18),('blip',27.9,-20),('whoosh_down',31.65,-15),('impact_big',32.35,-7),('boom',32.38,-8),('hit',35.15,-13),('blip',38.1,-20),('riser',41.0,-18),('impact_big',43.3,-7),('boom',43.35,-8),('boom',45.95,-14),('boom',47.42,-11),('jet',48.65,-15),('hit',51.3,-15),('hit',51.75,-16),('hit',52.2,-16),('hit',52.65,-16),('hit',53.1,-17),('impact_big',54.12,-11),('boom',56.65,-14),('hit',60.5,-13),('pulse',62.2,-19),('hit',63.85,-13),('whoosh_long',66.8,-15),('boom',68.15,-11),('boom',68.7,-13),('whoosh_long',69.8,-16),('boom',70.9,-12),('hit',71.7,-13),('boom',75.15,-10),('boom',75.5,-12),('hit',81.1,-11),('impact_big',82.56,-12),('boom',83.8,-13),('hit',87.75,-12),('blip',88.47,-10),('boom',89.2,-18)]
for q in SH[1:]:
    if q[0] not in('zz',):E_.append(('whoosh_short',max(q[1]-.06,0),-25))
for e in E_:put(*e)
g=np.ones(n,np.float32);e=int(.6*SR);g[-e:]*=np.linspace(1,0,e)
x=vo+m*g[:,None]+fx*g[:,None];wavfile.write(D+'mix.wav',SR,(np.clip(x*.7,-1,1)*32767).astype(np.int16))
L=lambda f:subprocess.run(['ffmpeg','-nostdin','-i',f,'-af','ebur128=peak=true','-f','null','-'],capture_output=True,text=True).stderr
I=float(re.findall(r'I:\s+(-?[\d.]+) LUFS',L(D+'mix.wav'))[-1])
subprocess.run(['ffmpeg','-nostdin','-v','error','-y','-i',D+'mix.wav','-af',f'volume={-14-I:.2f}dB,alimiter=limit=0.8:attack=3:release=60:level=0','/home/claude/tk7/audio.wav'],check=True)
print('voice',V,I,re.findall(r'(I:\s+-?[\d.]+ LUFS|Peak:\s+-?[\d.]+ dBFS)',L('/home/claude/tk7/audio.wav'))[-2:])
