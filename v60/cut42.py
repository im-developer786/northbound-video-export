"""python3 cut36.py cuts/GROUP.json [names...]   cut shots to 1920x1080 30fps in /dev/shm/n/c/NAME.mp4
   python3 cut36.py sheet out.jpg name name ...   4 frames per cut clip (2%,35%,65%,97%)
   python3 cut36.py src FILEPREFIX out.jpg start end step   labelled frames of a source file
entry: {"name","src" (file-name prefix),"start","dur","crop":[x,y,w,h] fractions or null,"desc","cap"}"""
import sys,json,glob,subprocess,os
import cv2,numpy as np
cv2.setNumThreads(1);R='/dev/shm/n/raw/';C='/dev/shm/n/c/'
def src(p):
    f=[x for x in sorted(glob.glob(R+p+'*')+glob.glob('/dev/shm/n/keep/'+p+'*')) if x.endswith(('.mp4','.mov','.jpg'))];assert f,p;return f[0]
def probe(f):
    w,h=subprocess.run(['ffprobe','-v','error','-select_streams','v:0','-show_entries','stream=width,height','-of','csv=p=0',f],capture_output=True,text=True).stdout.strip().strip(',').split(',')[:2];return int(w),int(h)
def frame(f,t,w=320):
    b=subprocess.run(['ffmpeg','-nostdin','-v','quiet','-ss',f'{t:.3f}','-i',f,'-frames:v','1','-vf',f'scale={w}:-2','-f','image2pipe','-c:v','mjpeg','-'],capture_output=True).stdout
    return cv2.imdecode(np.frombuffer(b,np.uint8),1) if b else None
def tile(r,out,cols):
    h=max(x.shape[0] for x in r);w=max(x.shape[1] for x in r);r=[cv2.copyMakeBorder(x,0,h-x.shape[0],0,w-x.shape[1],cv2.BORDER_CONSTANT) for x in r]
    while len(r)%cols:r.append(r[0]*0)
    cv2.imwrite(out,np.vstack([np.hstack(r[i:i+cols]) for i in range(0,len(r),cols)]),[1,84])
a=sys.argv
if a[1]=='src':
    f=src(a[2]);r=[];t=float(a[4]);w=200 if probe(f)[1]>probe(f)[0] else 320
    while t<=float(a[5]):
        im=frame(f,t,w)
        if im is not None:cv2.putText(im,f'{t:.1f}',(4,20),0,.6,(0,0,0),4);cv2.putText(im,f'{t:.1f}',(4,20),0,.6,(0,255,255),1);r.append(im)
        t+=float(a[6])
    tile(r,a[3],10 if w==200 else 6)
elif a[1]=='sheet':
    r=[]
    for k in a[3:]:
        f=C+k+'.mp4';d=float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f],capture_output=True,text=True).stdout)
        for q in(.02,.35,.65,.97):
            im=frame(f,max(0,d*q-.03),320);im=np.zeros((180,320,3),np.uint8) if im is None else im;cv2.putText(im,f'{k} {d:.1f}s',(4,18),0,.5,(0,0,0),3);cv2.putText(im,f'{k} {d:.1f}s',(4,18),0,.5,(0,255,255),1);r.append(im)
    tile(r,a[2],4)
else:
    for e in json.load(open(a[1])):
        n=e['name']
        if a[2:] and n not in a[2:] or not a[2:] and os.path.exists(C+n+'.mp4'):continue
        f=src(e['src']);w,h=probe(f);x,y,cw,ch=e.get('crop') or (0,0,1,1);x,y,cw,ch=x*w,y*h,cw*w,ch*h
        if cw/ch>16/9:q=ch*16/9;x+=(cw-q)/2;cw=q
        else:q=cw*9/16;y+=(ch-q)/2;ch=q
        i=lambda v:int(v)//2*2
        vf=f"crop={i(cw)}:{i(ch)}:{i(x)}:{i(y)},scale=1920:1080:flags=lanczos,fps=30,setsar=1,format=yuv420p"
        r=subprocess.run(['ffmpeg','-nostdin','-v','error','-y','-ss',str(e['start']),'-t',str(e['dur']),'-i',f,'-an','-vf',vf,'-c:v','libx264','-preset','veryfast','-crf','17','-g','15','-threads','2','-color_range','tv','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709',C+n+'.tmp.mp4'],capture_output=True,text=True)
        if r.returncode:print('FAIL',n,r.stderr[-200:]);continue
        os.replace(C+n+'.tmp.mp4',C+n+'.mp4');print('ok',n,flush=True)
