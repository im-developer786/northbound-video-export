import json,subprocess,os
N,P=json.load(open('/tmp/patch2.json'));D='/dev/shm/p/'
for part,A,B,o in(('a',0,10083,1),('b',10083,20225,2)):
    seg=[]
    for p,s,e in P:
        if p[0]!=part:continue
        c=s
        for q,x,y in N:
            if q!=p:continue
            if x>c:seg.append((p,s,c,x))
            seg.append((f'x_{p}_{x}',x,x,y));c=y
        if c<e:seg.append((p,s,c,e))
    ts=f'/dev/shm/{part}.ts';out=open(ts,'wb');pos=0
    for f,s,x,y in seg:
        a=['ffmpeg','-nostdin','-v','error']+(['-ss',f'{(x-s)/30+.005:.4f}'] if x>s else [])+['-i',D+f+'.mp4','-frames:v',str(y-x),'-c','copy','-an','-muxdelay','0','-muxpreload','0','-output_ts_offset',f'{10+pos/30+(.005 if x>s else 0):.5f}','-f','mpegts','-mpegts_flags','+resend_headers','-']
        out.write(subprocess.run(a,capture_output=True,check=True).stdout);pos+=y-x
    out.close();n=B-A
    subprocess.run(['ffmpeg','-nostdin','-v','error','-y','-fflags','+genpts','-i',ts,'-ss',f'{A/30:.5f}','-t',f'{n/30:.5f}','-i','/dev/shm/n/vo/audio.flac','-map','0:v','-map','1:a','-c:v','copy','-c:a','aac','-b:a','192k','-movflags','+faststart',f'/dev/shm/out/NB37_part{o}.mp4'],check=True);os.remove(ts);print(seg)
