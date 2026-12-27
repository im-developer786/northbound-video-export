import subprocess,numpy as np,json
def dec(f):
    b=subprocess.run(['ffmpeg','-nostdin','-v','error','-i',f,'-an','-fps_mode','passthrough','-vf','scale=64:36:flags=area,format=gray','-f','rawvideo','-'],capture_output=True).stdout;return np.frombuffer(b,np.uint8).reshape(-1,36,64).astype(np.int16)
N,P=json.load(open('/tmp/patch2.json'));D='/dev/shm/p/'
for part,A,B,o in(('a',0,10083,1),('b',10083,20225,2)):
    e=[]
    for p,s,x in P:
        if p[0]!=part:continue
        q=dec(D+p+'.mp4').copy()
        for r,a,b in N:
            if r==p:q[a-s:b-s]=dec(f'{D}x_{p}_{a}.mp4')
        e.append(q)
    e=np.concatenate(e);g=dec(f'/dev/shm/out/NB37_part{o}.mp4');n=min(len(e),len(g));d=np.abs(e[:n]-g[:n]).mean((1,2));bad=np.where(d>1)[0];print(o,len(e),len(g),'max diff',d.max(),'bad',len(bad),bad[:10])
    f=np.abs(np.diff(g,axis=0)).mean((1,2))
