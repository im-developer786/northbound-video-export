import numpy as np,json,subprocess,os,re
SR=48000;D=908/30;n=int(D*SR);X='/dev/shm/x/'
def lufs(f):return float(re.findall(r'I:\s+(-?[\d.]+) LUFS',subprocess.run(['ffmpeg','-nostdin','-i',f,'-af','ebur128','-f','null','-'],capture_output=True,text=True).stderr)[-1])
src='/dev/shm/n/vo/ins.mp3';g=-22.3-lufs(src);subprocess.run(['ffmpeg','-nostdin','-v','error','-y','-i',src,'-af',f'volume={g}dB,afade=t=in:d=0.02,apad=whole_dur={D+30}','-ar','48000','-ac','1',X+'voice.wav'],check=True)
os.makedirs(X+'bg',exist_ok=True);json.dump({'END':D+30},open(X+'bg/tl.json','w'));subprocess.run(['ffmpeg','-v','error','-y','-i',X+'voice.wav','-f','f32le','-ac','1','-ar','16000',X+'bg/voice.f32'],check=True)
subprocess.run(['python3','../v51/bgm.py'],env=dict(os.environ,NB_ROOT=X,EP='bg'),check=True)
def load(p,c):return np.frombuffer(subprocess.run(['ffmpeg','-nostdin','-v','error','-i',p,'-f','f32le','-ac',str(c),'-ar',str(SR),'-'],capture_output=True).stdout,np.float32).reshape(-1,c).copy()
v=load(X+'voice.wav',1)[:n];m=load(X+'bg/bgm.m4a',2)[int(8*SR):int(8*SR)+n]
rms=lambda x:20*np.log10(np.sqrt((x**2).mean())+1e-9);sp=np.abs(v[:,0])>.02;print('voice gain',g,'music',rms(m[sp]));m=m*10**((rms(v)-23-rms(m[sp]))/20)
f=np.ones(n);k=int(.12*SR);f[:k]=np.linspace(0,1,k);f[-k:]=np.linspace(1,0,k)
from scipy.io import wavfile
t=(v+m*f[:,None])*10**(4.8/20);wavfile.write(X+'mix.wav',SR,(np.clip(t,-1.4,1.4)/1.5*32767).astype(np.int16))
subprocess.run(['ffmpeg','-nostdin','-v','error','-y','-i',X+'mix.wav','-af','volume=1.5,alimiter=limit=0.76:attack=3:release=60:level=0','-ar','48000','-sample_fmt','s16','-c:a','flac',X+'a.flac'],check=True);print(lufs(X+'a.flac'))
