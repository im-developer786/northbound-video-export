import numpy as np,json,subprocess,os,re
from scipy.io import wavfile
import tf20 as N
SR=48000;W='/dev/shm/';LIB='../sfx/lib/';END=N.END;n=int(END*SR)
def load(p,ch=2):return np.frombuffer(subprocess.run(['ffmpeg','-nostdin','-v','error','-i',p,'-f','f32le','-ac',str(ch),'-ar',str(SR),'-'],capture_output=True).stdout,np.float32).reshape(-1,ch).copy()
D=W+'tf20/';os.makedirs(D,exist_ok=True);json.dump({'END':END},open(D+'tl.json','w'))
subprocess.run(['ffmpeg','-v','error','-y','-i','/home/claude/tf20w/t/voice.wav','-af',f'apad=whole_dur={END+1}','-f','f32le','-ac','1','-ar','16000',D+'voice.f32'],check=True)
subprocess.run(['python3','bgm.py'],env=dict(os.environ,NB_ROOT=W[:-1],EP='tf20'),check=True)
mus=load(D+'bgm.m4a')[:n];mus=np.pad(mus,((0,n-len(mus)),(0,0)))
ev=[];o=N.o
BM={'hit':[4.6],'launch':[3.9+.28*i for i in range(0,8,2)],'domino':[.9,3.9,6.0,7.6],'early':[1.73,1.95,10.2]};GL={'dark':[5.2,6.5,7.3],'link':[3.3,8.7],'limit':[8.75],'switch':[3.2],'num':[2.2],'rusoff':[3.4,4.6]}
for s in N.SH:
    t,k,nm=s[0],s[2],s[3]
    if k=='H':ev+=[('hit',t+.75,-25),('marker',t+.87,-28)]
    if k=='M':ev+=[('boom',t+x,-27) for x in BM.get(nm,[])]+[('glitch',t+x,-31) for x in GL.get(nm,[])]
    if k=='M' and nm in('hook','dark','lutsk','night','rusoff','launch','occ','early','korio','brov','rom'):ev.append(('whoosh_short',t+.1,-33))
for a,b,v0,v1,j in N.TOT:ev.append(('marker',o(j)+.05,-30))
for a,_ in N.SEC:ev.append(('whoosh_long',o(a)-.05,-30))
fx=np.zeros((n,2),np.float32);C={}
for nm,t,db in sorted(ev,key=lambda e:e[1]):
    if nm not in C:x=load(LIB+nm+'.wav');C[nm]=x/np.abs(x).max()
    x=C[nm]*10**((db+12)/20);i=max(int(t*SR),0);L=min(len(x),n-i)
    if L>0:fx[i:i+L]+=x[:L]
vo=np.zeros((n,2),np.float32);v=load('/home/claude/tf20w/t/voice.wav',1)[:n];vo[:len(v)]=v
rms=lambda x:20*np.log10(np.sqrt((x**2).mean())+1e-9);sp=np.abs(vo[:,0])>.02
g=10**((rms(vo[:len(v)])-23-rms(mus[sp]))/20);mus*=g;print('voice',rms(vo[:len(v)]),'music gain',20*np.log10(g))
for a,b,_ in N.VM['clips'].values():
    i,j=int((a-.5)*SR),int((b+.5)*SR);w=np.ones(j-i,np.float32)*.4;f=SR//3;w[:f]=np.linspace(1,.4,f);w[-f:]=np.linspace(.4,1,f);mus[i:j]*=w[:,None]
e=int(1.2*SR);mus[-e:]*=np.linspace(1,0,e)[:,None]
mus+=vo;fx*=.55;mus+=fx;del vo,fx;np.clip(mus,-1,1,mus);mus*=32767;tot=mus.astype(np.int16);del mus;wavfile.write(W+'mix.wav',SR,tot);del tot
o1=subprocess.run(['ffmpeg','-nostdin','-i',W+'mix.wav','-af','ebur128','-f','null','-'],capture_output=True,text=True).stderr;I=float(re.findall(r'I:\s+(-?[\d.]+) LUFS',o1)[-1])
subprocess.run(['ffmpeg','-nostdin','-v','error','-y','-i',W+'mix.wav','-af',f'volume={-14.5-I:.2f}dB,alimiter=limit=0.76:attack=3:release=60:level=0','-c:a','flac','-sample_fmt','s16','/home/claude/tf20w/t/audio.flac'],check=True)
o2=subprocess.run(['ffmpeg','-nostdin','-i','/home/claude/tf20w/t/audio.flac','-af','ebur128=peak=true','-f','null','-'],capture_output=True,text=True).stderr;print(len(ev),'events',I,re.findall(r'(I:\s+-?[\d.]+ LUFS|Peak:\s+-?[\d.]+ dBFS|LRA:\s+[\d.]+ LU)',o2)[-3:]);os.remove(W+'mix.wav');subprocess.run(['rm','-rf',D])
