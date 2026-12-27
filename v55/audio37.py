import numpy as np,json,subprocess,os,re
from scipy.io import wavfile
import nb36 as N
SR=48000;W='/dev/shm/n/vo/';LIB='../sfx/lib/'
END=N.END;n=int(END*SR)
def load(p,ch=2):return np.frombuffer(subprocess.run(['ffmpeg','-nostdin','-v','error','-i',p,'-f','f32le','-ac',str(ch),'-ar',str(SR),'-'],capture_output=True).stdout,np.float32).reshape(-1,ch).copy()
# music bed: our own synthesised track
D='/dev/shm/n/bg/';os.makedirs(D,exist_ok=True);json.dump({'END':END},open(D+'tl.json','w'))
subprocess.run(['ffmpeg','-v','error','-y','-i',W+'voice.wav','-af',f'apad=whole_dur={END+1}','-f','f32le','-ac','1','-ar','16000',D+'voice.f32'],check=True)
subprocess.run(['python3','../v51/bgm.py'],env=dict(os.environ,NB_ROOT='/dev/shm/n/',EP='bg'),check=True)
mus=load(D+'bgm.m4a')[:n];mus=np.pad(mus,((0,n-len(mus)),(0,0)))
ev=[];o=N.o
for i,s in enumerate(N.SH):
    t,k,nm=s[0],s[2],s[3] if len(s)>3 else ''
    if nm in('fire',):ev.append(('hit',t+2.45,-22))
    if nm in('fall','two'):ev.append(('hit',t+.5,-28))
from tl36 import SEC
for r_,_ in SEC:ev.append(('whoosh_long',o(r_)-.05,-30))
fx=np.zeros((n,2),np.float32);C={}
for nm,t,db in sorted(ev,key=lambda e:e[1]):
    if nm not in C:x=load(LIB+nm+'.wav');C[nm]=x/np.abs(x).max()
    x=C[nm]*10**((db+12)/20);i=max(int(t*SR),0);L=min(len(x),n-i)
    if L>0:fx[i:i+L]+=x[:L]
vo=np.zeros((n,2),np.float32);v=load(W+'voice.wav',1);vo[:len(v)]=v
rms=lambda x:20*np.log10(np.sqrt((x**2).mean())+1e-9)
sp=np.abs(vo[:,0])>.02;print('voice',rms(vo[:len(v)]),'music',rms(mus),'music under voice',rms(mus[sp]))
g=10**((rms(vo[:len(v)])-23-rms(mus[sp]))/20);print('music gain',20*np.log10(g));mus=mus*g
for a,b,*_ in N.VM['clips'].values():   # quieter bed under the original speakers
    i,j=int((a-.3)*SR),int((b+.3)*SR);w=np.ones(n);w[i:j]=.45;w=np.convolve(w[max(i-9000,0):j+9000],np.hanning(4800)/np.hanning(4800).sum(),'same') if 0 else w[max(i-9000,0):j+9000];mus[max(i-9000,0):j+9000]*=w[:,None]
tot=vo+mus+fx*.55;wavfile.write('/dev/shm/n/mix.wav',SR,(np.clip(tot,-1,1)*32767).astype(np.int16))
o1=subprocess.run(['ffmpeg','-nostdin','-i','/dev/shm/n/mix.wav','-af','ebur128','-f','null','-'],capture_output=True,text=True).stderr;I=float(re.findall(r'I:\s+(-?[\d.]+) LUFS',o1)[-1])
subprocess.run(['ffmpeg','-nostdin','-v','error','-y','-i','/dev/shm/n/mix.wav','-af',f'volume={-14.5-I:.2f}dB,alimiter=limit=0.76:attack=3:release=60:level=0','-ar','48000','-sample_fmt','s16','-c:a','flac',W+'audio.flac'],check=True)
o2=subprocess.run(['ffmpeg','-nostdin','-i',W+'audio.flac','-af','ebur128=peak=true','-f','null','-'],capture_output=True,text=True).stderr;print(len(ev),'events',I,re.findall(r'(I:\s+-?[\d.]+ LUFS|Peak:\s+-?[\d.]+ dBFS|LRA:\s+[\d.]+ LU)',o2)[-3:]);os.remove('/dev/shm/n/mix.wav');os.system('rm -rf '+D)
