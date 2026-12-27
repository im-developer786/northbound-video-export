import json,subprocess
R,P=json.load(open('/tmp/patch.json'));K={}
for p in{r[0] for r in R}:
    s=[x for x in P if x[0]==p][0]
    t=subprocess.run(['ffprobe','-v','error','-select_streams','v','-show_entries','packet=pts_time,flags','-of','csv=p=0',f'/dev/shm/p/{p}.mp4'],capture_output=True,text=True).stdout.split()
    K[p]=[s[1]+round(float(l.split(',')[0])*30) for l in t if 'K' in l]+[s[2]]
N=[]
for p,a,b in R:
    # a/b here were widened to a 60 grid; keep that and widen to true key frames
    x=max(k for k in K[p] if k<=a);y=min(k for k in K[p] if k>=b)
    if N and N[-1][0]==p and x<=N[-1][2]:N[-1][2]=max(y,N[-1][2])
    else:N.append([p,x,y])
print(N,sum(n[2]-n[1] for n in N));json.dump([N,P],open('/tmp/patch2.json','w'))
open('/dev/shm/jobs.txt','w').write(''.join(f'{x} {y} /dev/shm/p/x_{p}_{x}\n' for p,x,y in N))
