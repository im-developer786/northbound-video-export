import numpy as np,subprocess,os,re,json
from scipy.io import wavfile
from cut import SH,END
SR=48000;n=int(END*SR);LIB='../sfx/lib/';D='/dev/shm/k/tt03/';os.makedirs(D,exist_ok=True);json.dump({'END':END},open(D+'tl.json','w'))
def load(p,ch=2,af=None):return np.frombuffer(subprocess.run(['ffmpeg','-nostdin','-v','error','-i',p]+(['-af',af] if af else[])+['-f','f32le','-ac',str(ch),'-ar',str(SR),'-'],capture_output=True).stdout,np.float32).reshape(-1,ch).copy()
subprocess.run(['ffmpeg','-v','error','-y','-i','vo.mp3','-af',f'apad=whole_dur={END+1}','-f','f32le','-ac','1','-ar','16000',D+'voice.f32'],check=True)
subprocess.run(['python3','../tf17/bgm.py'],env=dict(os.environ,NB_ROOT='/dev/shm/k',EP='tt03'),check=True)
m=load(D+'bgm.m4a')[:n];m=np.pad(m,((0,n-len(m)),(0,0)))
v=load('vo.mp3',1,'highpass=f=70')[:n];vo=np.zeros((n,1),np.float32);vo[:len(v)]=v
rms=lambda x:20*np.log10(np.sqrt((x**2).mean())+1e-9);sp=np.abs(vo[:,0])>.02;V=rms(v);m*=10**((V-19-rms(m[sp]))/20)
fx=np.zeros((n,2),np.float32)
def put(s,t,db):
    x=load(LIB+s+'.wav');x=x/np.abs(x).max()*10**(db/20);i=int(t*SR);x=x[:n-i];fx[i:i+len(x)]+=x
E_=[('riser',.3,-20),('boom',2.35,-9),('whoosh_down',2.3,-17),('jet',6.0,-24),('impact_big',7.6,-5),('boom',7.6,-6),('hit',9.55,-12),('hit',10.46,-13),('hit',11.5,-15),('whoosh_long',14.9,-15),('hit',16.18,-15),('jet',21.7,-23),('impact_big',28.06,-10),('jet',32.2,-24),('impact_big',34.1,-11),('boom',37.4,-20),('hit',42.6,-14),('blip',44.7,-16),('blip',45.3,-16),('boom',48.05,-13),('riser',50.9,-21),('impact_big',52.3,-8),('hit',53.78,-13),('hit',55.04,-13),('impact_big',58.42,-10),('whoosh_short',60.6,-18),('hit',61.5,-15),('boom',66.3,-16),('hit',71.56,-11),('blip',74.7,-14),('boom',76.5,-11),('hit',78.92,-11),('hit',79.68,-11),('hit',80.75,-15),('blip',82.36,-10),('blip',83.12,-10),('hit',84.64,-16)]
for q in SH[1:]:
    if q[0] not in('i_hit','i_end','i_vote'):E_.append(('whoosh_short',max(q[1]-.06,0),-25))
for e in E_:put(*e)
g=np.ones(n,np.float32);e=int(.6*SR);g[-e:]*=np.linspace(1,0,e)
x=vo+m*g[:,None]+fx*g[:,None];wavfile.write(D+'mix.wav',SR,(np.clip(x*.7,-1,1)*32767).astype(np.int16))
L=lambda f:subprocess.run(['ffmpeg','-nostdin','-i',f,'-af','ebur128=peak=true','-f','null','-'],capture_output=True,text=True).stderr
I=float(re.findall(r'I:\s+(-?[\d.]+) LUFS',L(D+'mix.wav'))[-1])
subprocess.run(['ffmpeg','-nostdin','-v','error','-y','-i',D+'mix.wav','-af',f'volume={-14-I:.2f}dB,alimiter=limit=0.8:attack=3:release=60:level=0','/dev/shm/k/audio.wav'],check=True)
print('voice',V,I,re.findall(r'(I:\s+-?[\d.]+ LUFS|Peak:\s+-?[\d.]+ dBFS)',L('/dev/shm/k/audio.wav'))[-2:])
