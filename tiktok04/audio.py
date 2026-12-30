import numpy as np,subprocess,os,re,json
from scipy.io import wavfile
from cut import SH,END
SR=48000;n=int(END*SR);LIB='../sfx/lib/';D='/home/claude/tk4/k/tt04/';os.makedirs(D,exist_ok=True);json.dump({'END':END},open(D+'tl.json','w'))
def load(p,ch=2,af=None):return np.frombuffer(subprocess.run(['ffmpeg','-nostdin','-v','error','-i',p]+(['-af',af] if af else[])+['-f','f32le','-ac',str(ch),'-ar',str(SR),'-'],capture_output=True).stdout,np.float32).reshape(-1,ch).copy()
subprocess.run(['ffmpeg','-v','error','-y','-i','vo.mp3','-af',f'apad=whole_dur={END+1}','-f','f32le','-ac','1','-ar','16000',D+'voice.f32'],check=True)
subprocess.run(['python3','../tf17/bgm.py'],env=dict(os.environ,NB_ROOT='/home/claude/tk4/k',EP='tt04'),check=True)
m=load(D+'bgm.m4a')[:n];m=np.pad(m,((0,n-len(m)),(0,0)))
v=load('vo.mp3',1,'highpass=f=70')[:n];vo=np.zeros((n,1),np.float32);vo[:len(v)]=v
rms=lambda x:20*np.log10(np.sqrt((x**2).mean())+1e-9);sp=np.abs(vo[:,0])>.02;V=rms(v);m*=10**((V-19-rms(m[sp]))/20)
fx=np.zeros((n,2),np.float32)
def put(s,t,db):
    x=load(LIB+s+'.wav');x=x/np.abs(x).max()*10**(db/20);i=int(t*SR);x=x[:n-i];fx[i:i+len(x)]+=x
E_=[('impact_big',.02,-15),('whoosh_down',2.2,-17),('impact_big',2.66,-7),('blip',5.42,-14),('blip',5.58,-15),('blip',5.74,-15),('blip',5.90,-16),('blip',6.06,-17),('boom',5.45,-12),('hit',11.70,-14),('hit',13.16,-15),('boom',15.26,-13),('riser',17.7,-22),('impact_big',19.88,-8),('boom',27.66,-10),('blip',31.56,-15),('blip',31.86,-15),('hit',32.30,-13),('jet',33.15,-20),('impact_big',34.76,-7),('boom',34.76,-7),('boom',38.54,-17),('hit',41.18,-14),('hit',44.24,-11),('jet',46.1,-26),('impact_big',48.60,-10),('impact_big',50.36,-10),('hit',52.68,-13),('hit',55.84,-15),('hit',61.30,-14),('boom',62.78,-12),('hit',65.04,-16),('hit',67.10,-11),('boom',68.36,-14),('blip',70.75,-16),('blip',71.05,-17),('boom',71.36,-15),('impact_big',73.64,-11),('hit',75.08,-10),('hit',79.92,-11),('hit',80.72,-11),('blip',82.84,-10),('blip',83.82,-10),('hit',84.52,-15)]
for q in SH[1:]:
    if q[0] not in('i_end','i_vote'):E_.append(('whoosh_short',max(q[1]-.06,0),-25))
for e in E_:put(*e)
g=np.ones(n,np.float32);e=int(.6*SR);g[-e:]*=np.linspace(1,0,e)
x=vo+m*g[:,None]+fx*g[:,None];wavfile.write(D+'mix.wav',SR,(np.clip(x*.7,-1,1)*32767).astype(np.int16))
L=lambda f:subprocess.run(['ffmpeg','-nostdin','-i',f,'-af','ebur128=peak=true','-f','null','-'],capture_output=True,text=True).stderr
I=float(re.findall(r'I:\s+(-?[\d.]+) LUFS',L(D+'mix.wav'))[-1])
subprocess.run(['ffmpeg','-nostdin','-v','error','-y','-i',D+'mix.wav','-af',f'volume={-14-I:.2f}dB,alimiter=limit=0.8:attack=3:release=60:level=0','/home/claude/tk4/audio.wav'],check=True)
print('voice',V,I,re.findall(r'(I:\s+-?[\d.]+ LUFS|Peak:\s+-?[\d.]+ dBFS)',L('/home/claude/tk4/audio.wav'))[-2:])
