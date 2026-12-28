import numpy as np,subprocess,os,re,json
from scipy.io import wavfile
from cut import SH,END
SR=48000;n=int(END*SR);LIB='../sfx/lib/';D='/dev/shm/k/tt02/';os.makedirs(D,exist_ok=True);json.dump({'END':END},open(D+'tl.json','w'))
def load(p,ch=2,af=None):return np.frombuffer(subprocess.run(['ffmpeg','-nostdin','-v','error','-i',p]+(['-af',af] if af else[])+['-f','f32le','-ac',str(ch),'-ar',str(SR),'-'],capture_output=True).stdout,np.float32).reshape(-1,ch).copy()
subprocess.run(['ffmpeg','-v','error','-y','-i','vo.mp3','-af',f'apad=whole_dur={END+1}','-f','f32le','-ac','1','-ar','16000',D+'voice.f32'],check=True)
subprocess.run(['python3','../tf17/bgm.py'],env=dict(os.environ,NB_ROOT='/dev/shm/k',EP='tt02'),check=True)
m=load(D+'bgm.m4a')[:n];m=np.pad(m,((0,n-len(m)),(0,0)))
v=load('vo.mp3',1,'highpass=f=70')[:n];vo=np.zeros((n,1),np.float32);vo[:len(v)]=v
rms=lambda x:20*np.log10(np.sqrt((x**2).mean())+1e-9);sp=np.abs(vo[:,0])>.02;V=rms(v);m*=10**((V-19-rms(m[sp]))/20)
fx=np.zeros((n,2),np.float32)
def put(s,t,db):
    x=load(LIB+s+'.wav');x=x/np.abs(x).max()*10**(db/20);i=int(t*SR);x=x[:n-i];fx[i:i+len(x)]+=x
E_=[('impact_big',1.1,-8),('boom',1.1,-11),('hit',2.6,-14),('hit',8.58,-16),('impact_big',9.0,-13),('whoosh_long',14.95,-20),('marker',15.75,-18),('paper',17.02,-15),('marker',18.2,-18),('impact_big',21.42,-9),('whoosh_down',24.85,-20),('hit',29.54,-14),('marker',30.1,-21),('hit',31.02,-14),('marker',33.4,-19),('tag',34.55,-15),('hit',40.8,-17),('hit',41.05,-17),('hit',41.82,-12),('hit',45.0,-13),('blip',50.75,-13),('riser',51.4,-21),('boom',52.1,-13),('radio_beep',55.62,-15),('radio_beep',58.35,-13),('impact_big',59.05,-12),('whoosh_down',73.6,-17),('boom',73.75,-13),('marker',75.5,-18),('boom',77.0,-14),('jet',77.42,-26),('impact_big',78.08,-5),('boom',78.08,-6),('whoosh_short',80.05,-18),('hit',80.75,-15),('whoosh_down',83.75,-20),('whoosh_down',84.35,-20),('hit',94.36,-11),('blip',95.8,-15),('radio_beep',97.5,-11),('impact_big',97.55,-12),('hit',99.12,-11),('whoosh_long',100.3,-19),('hit',100.5,-14),('blip',102.52,-10),('blip',103.35,-10),('hit',104.88,-16)]
for i in range(12):E_.append(('tick',46.55+i*.12,-20))
for q in SH[1:]:
    if q[0] not in('a2','i_aid','i_month','i_hit','i_end'):E_.append(('whoosh_short',max(q[1]-.06,0),-25))
for e in E_:put(*e)
g=np.ones(n,np.float32);e=int(.6*SR);g[-e:]*=np.linspace(1,0,e)
x=vo+m*g[:,None]+fx*g[:,None];wavfile.write(D+'mix.wav',SR,(np.clip(x*.7,-1,1)*32767).astype(np.int16))
L=lambda f:subprocess.run(['ffmpeg','-nostdin','-i',f,'-af','ebur128=peak=true','-f','null','-'],capture_output=True,text=True).stderr
I=float(re.findall(r'I:\s+(-?[\d.]+) LUFS',L(D+'mix.wav'))[-1])
subprocess.run(['ffmpeg','-nostdin','-v','error','-y','-i',D+'mix.wav','-af',f'volume={-14-I:.2f}dB,alimiter=limit=0.8:attack=3:release=60:level=0','/dev/shm/k/audio.wav'],check=True)
print('voice',V,I,re.findall(r'(I:\s+-?[\d.]+ LUFS|Peak:\s+-?[\d.]+ dBFS)',L('/dev/shm/k/audio.wav'))[-2:])
