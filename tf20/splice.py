"""splice.py part a b : render frames a..b again and put them into the finished pieces of that part (cut at key frames)"""
import sys,subprocess,glob,os,json
P='/home/claude/tf20w/rp/';pt,a,b=sys.argv[1],int(sys.argv[2]),int(sys.argv[3])
def nf(f):return int(subprocess.run(['ffprobe','-v','error','-count_packets','-select_streams','v','-show_entries','stream=nb_read_packets','-of','csv=p=0',f],capture_output=True,text=True).stdout.strip().strip(','))
F=sorted(glob.glob(P+pt+'_??.mp4'));S0=0 if pt=='1' else 15387;s=S0;out=[]
for f in F:
    n=nf(f)
    if s<=a and b<=s+n:
        k=[int(round(float(x.split(',')[0])*30)) for x in subprocess.run(['ffprobe','-v','error','-skip_frame','nokey','-select_streams','v','-show_entries','frame=pts_time','-of','csv=p=0',f],capture_output=True,text=True).stdout.split()]
        k0=k[0];k=[x-k0 for x in k]+[n];x=max(v for v in k if v<=a-s);y=min(v for v in k if v>=b-s)
        subprocess.run([sys.executable,'tf20.py','r',str(s+x),str(s+y),P+'new.mp4'],check=True)
        L=[]
        if x>0:subprocess.run(['ffmpeg','-nostdin','-v','error','-y','-i',f,'-c','copy','-frames:v',str(x),P+'h.mp4'],check=True);L.append('h.mp4')
        L.append('new.mp4')
        if y<n:subprocess.run(['ffmpeg','-nostdin','-v','error','-y','-ss',str((y+k0)/30+.001),'-i',f,'-c','copy',P+'t.mp4'],check=True);L.append('t.mp4')
        c=[nf(P+q) for q in L];print(L,c,sum(c),n);assert sum(c)==n
        os.remove(f)
        for i,q in enumerate(L):os.rename(P+q,f'{P}{pt}x{len(out):02d}.mp4');out.append(1)
    else:os.rename(f,f'{P}{pt}x{len(out):02d}.mp4');out.append(1)
    s+=n
for f in sorted(glob.glob(P+pt+'x??.mp4')):os.rename(f,f.replace(pt+'x',pt+'_'))
