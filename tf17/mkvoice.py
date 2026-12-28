import subprocess,json,re,glob,os
D='/dev/shm/f/';R=D+'voice_raw.wav'
V=[glob.glob('/mnt/user-data/uploads/d48faef3*')[0]]+[f for f in ['vo_end.mp3'] if os.path.exists(f)]
subprocess.run(['ffmpeg','-nostdin','-v','error','-y',*sum([['-i',f] for f in V],[]),'-filter_complex',''.join(f'[{i}]aresample=48000[a{i}];' for i in range(len(V)))+''.join(f'[a{i}]' for i in range(len(V)))+f'concat=n={len(V)}:v=0:a=1','-ac','1',R],check=True)
RAW=lambda k:glob.glob(D+'raw/'+k+'*')[0];G=.22
K=json.load(open('pieces.json'))
def lufs(fn,a,d):
    o=subprocess.run(['ffmpeg','-nostdin','-ss',str(a),'-t',str(d),'-i',fn,'-vn','-af','ebur128','-f','null','-'],capture_output=True,text=True).stderr;return float(re.findall(r'I:\s+(-?[\d.]+) LUFS',o)[-1])
base=lufs(R,0,900);P=[];out=0;seg=[];clips={}
def run(*a):subprocess.run(['ffmpeg','-nostdin','-v','error','-y',*a],check=True)
for n,k in enumerate(K):
    if not isinstance(k[0],str):
        a,b=k;w=f'{D}v_{n}.wav';run('-ss',str(a),'-to',str(b),'-i',R,'-af',f'afade=t=in:d=0.02,afade=t=out:st={b-a-.03}:d=0.03','-ar','48000','-ac','1',w);seg.append((a,b,round(out,3)));out+=b-a;P.append(w)
    else:
        nm,ps=k;s0=out+G;run('-f','lavfi','-i','anullsrc=r=48000:cl=mono','-t',str(G),f'{D}sil.wav');P.append(f'{D}sil.wav');out+=G
        for j,(f,a,d) in enumerate(ps):
            w=f'{D}v_{n}_{j}.wav';g=base-lufs(RAW(f),a,d);run('-ss',str(a),'-t',str(d),'-i',RAW(f),'-vn','-af',f'highpass=f=80,volume={g:.2f}dB,alimiter=limit=0.9:level=0,afade=t=in:d=0.05,afade=t=out:st={d-.12}:d=0.12','-ar','48000','-ac','1',w);P.append(w);out+=d
        clips[nm]=(round(s0,3),round(out,3),0);P.append(f'{D}sil.wav');out+=G
open(D+'vl.txt','w').write(''.join(f"file '{p}'\n" for p in P));run('-f','concat','-safe','0','-i',D+'vl.txt','-c:a','pcm_s16le',D+'voice.wav')
for p in set(P):
    if os.path.exists(p):os.remove(p)
json.dump({'seg':seg,'clips':clips,'end':out},open('voice_map.json','w'));print(base,clips,out)
