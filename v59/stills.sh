python3 - "$@" <<'P'
import sys,glob,json,subprocess
d={}
for f in glob.glob('/dev/shm/n/c/*.mp4'):
    if '.tmp' in f:continue
    n=f.split('/')[-1][:-4];x=float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f],capture_output=True,text=True).stdout or 0);d[n]=[.03,round(x-.05,2)]
json.dump(d,open('dur.json','w'));print(len(d))
P
