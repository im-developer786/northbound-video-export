import numpy as np,json,subprocess,os,re
from scipy.io import wavfile
import nb40 as N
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
    for q,dt in {'hook':(2.1,),'twice':(1.45,3.75),'thirty':(2.0,),'detour':(.95,),'north':(.55,1.25),'ways':(1.05,1.55,2.05),'same':(5.05,),'chain':(3.85,11.95),'chain2':(5.8,)}.get(nm,()) and [(nm,x) for x in {'hook':(2.1,),'twice':(1.45,3.75),'thirty':(2.0,),'detour':(.95,),'north':(.55,1.25),'ways':(1.05,1.55,2.05),'same':(5.05,),'chain':(3.85,11.95),'chain2':(5.8,)}[nm]]:ev.append(('boom',t+dt,-23))
    if i==0:ev.append(('boom',.05,-22))
from tl40 import SEC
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
for a,b,*_ in [v for k,v in N.VM['clips'].items() if k!='stk']:
    i,j=int((a-.5)*SR),int((b+.5)*SR);w=np.ones(j-i,np.float32)*.4;f=SR//3;w[:f]=np.linspace(1,.4,f);w[-f:]=np.linspace(.4,1,f);mus[i:j]*=w[:,None]
e=int(1.2*SR);mus[-e:]*=np.linspace(1,0,e)[:,None]
mus+=vo;fx*=.55;mus+=fx;del vo,fx;np.clip(mus,-1,1,mus);mus*=32767;tot=mus.astype(np.int16);del mus;wavfile.write('/dev/shm/n/mix.wav',SR,tot);del tot
o1=subprocess.run(['ffmpeg','-nostdin','-i','/dev/shm/n/mix.wav','-af','ebur128','-f','null','-'],capture_output=True,text=True).stderr;I=float(re.findall(r'I:\s+(-?[\d.]+) LUFS',o1)[-1])
subprocess.run(['ffmpeg','-nostdin','-v','error','-y','-i','/dev/shm/n/mix.wav','-af',f'volume={-14.5-I:.2f}dB,alimiter=limit=0.76:attack=3:release=60:level=0','-ar','48000','-sample_fmt','s16','-c:a','flac',W+'audio.flac'],check=True)
o2=subprocess.run(['ffmpeg','-nostdin','-i',W+'audio.flac','-af','ebur128=peak=true','-f','null','-'],capture_output=True,text=True).stderr;print(len(ev),'events',I,re.findall(r'(I:\s+-?[\d.]+ LUFS|Peak:\s+-?[\d.]+ dBFS|LRA:\s+[\d.]+ LU)',o2)[-3:]);os.remove('/dev/shm/n/mix.wav');os.system('rm -rf '+D)
