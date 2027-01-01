import subprocess,json,re,os
W='/dev/shm/n/vo/';V='/dev/shm/n/src/'
K=[(0,105.62),(V+'zel.mp4',0.0,8.45,'zel'),(109.72,123.82),(V+'ger.mp4',3.68,10.95,'ger'),(123.82,150.62),(V+'zel.mp4',54.82,62.55,'zl2'),(150.62,333.12),(V+'fed.mp4',0.0,10.1,'fed'),(340.38,486.28),(V+'sem.mp4',18.2,25.45,'sem'),(486.28,612.2)]
def lufs(fn,a,d):
    o=subprocess.run(['ffmpeg','-nostdin','-ss',str(a),'-t',str(d),'-i',fn,'-vn','-af','ebur128','-f','null','-'],capture_output=True,text=True).stderr
    return float(re.findall(r'I:\s+(-?[\d.]+) LUFS',o)[-1])
base=lufs(W+'voice_raw.mp3',0,719);parts=[];out=0;seg=[];clips={}
os.makedirs('/dev/shm/n/vo/t',exist_ok=True)
for n,k in enumerate(K):
    w=f'/dev/shm/n/vo/t/v_{n}.wav'
    if len(k)==2:
        a,b=k;subprocess.run(['ffmpeg','-nostdin','-v','error','-y','-i',W+'voice_raw.mp3','-ss',str(a),'-to',str(b),'-af',f'afade=t=in:st={a}:d=0.02,afade=t=out:st={b-.03}:d=0.03','-ar','48000','-ac','1',w],check=True);seg.append((a,b,round(out,3)));out+=b-a
    else:
        f,a,b,nm=k;g=base-lufs(f,a,b-a)-.5;d=b-a;p=.18
        subprocess.run(['ffmpeg','-nostdin','-v','error','-y','-ss',str(a),'-t',str(d),'-i',f,'-vn','-af',f'volume={g:.2f}dB,alimiter=limit=0.9:level=0,afade=t=in:d=0.06,afade=t=out:st={d-.2}:d=0.2,adelay={int(p*1000)}:all=1,apad=pad_dur={p}','-ar','48000','-ac','1',w],check=True)
        clips[nm]=(round(out+p,3),round(out+p+d,3),round(g,1),a);out+=d+2*p
    parts.append(w)
open('/dev/shm/n/vo/t/l.txt','w').write(''.join(f"file '{p}'\n" for p in parts))
subprocess.run(['ffmpeg','-nostdin','-v','error','-y','-f','concat','-safe','0','-i','/dev/shm/n/vo/t/l.txt','-c:a','pcm_s16le',W+'voice.wav'],check=True)
json.dump({'seg':seg,'clips':clips,'end':out},open('voice_map.json','w'));print(base,seg,clips,out)
