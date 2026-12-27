# preview: map scenes with the real voice under them
import subprocess,sys,cv2
from scenes37 import *
L=[('hook',0,7.2),('where',13.4,12.7),('every',29.5,6.7),('short',132.5,11.6),('hit',362.4,10),('every2',545.8,18)]
i=int(sys.argv[1]);n,a,d=L[i];o=f'/dev/shm/n/pv{i}.mp4'
p=subprocess.Popen(['ffmpeg','-nostdin','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s','1920x1080','-r','30','-i','-','-ss',str(a),'-t',str(d),'-i','vo.mp3','-vf','scale=1280:720','-c:v','libx264','-preset','veryfast','-crf','21','-pix_fmt','yuv420p','-c:a','aac','-ar','48000','-ac','2','-shortest',o],stdin=subprocess.PIPE)
for f in range(int(d*30)):p.stdin.write(np.ascontiguousarray(scene(n)(f/30,d)).tobytes())
p.stdin.close();p.wait();print(n,flush=True)
