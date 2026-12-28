# TF TikTok 02: (key,start,end,file,ss,crop x,y,w,h as fractions,slow-down)
import glob,subprocess,sys
R='/dev/shm/k/raw/';END=107.8
def g(p):return sorted(glob.glob(R+p+'*'))[0]
def f9(x,y=.0,h=1.,ar=16/9):return(x,y,h*(9/16)/ar,h)
SH=[('a1',0,2.0,'CLIP1',2.05,(.265,0,.47,.80)),('a2',2.0,3.92,'CLIP1',10.5,(.265,0,.47,.80)),
('a3',3.92,5.0,'09_frolov',60,f9(.30)),('a4',5.0,6.22,'09_frolov',40.2,f9(.42)),('i_boss',6.22,8.52),
('b1',8.52,10.32,'01_01',0,f9(.36,.07,.86),1.32),('b2',10.32,12.12,'CLIP1',8.3,(.405,.10,.215,.68)),
('b3',12.12,13.45,'04b',53.1,f9(.36)),('b4',13.45,15.0,'02_02',9.5,f9(.34)),('i_don',15.0,17.0),
('i_bill',17.0,19.56),('b5',19.56,21.32,'01_04',.6,(.525,0,.40,1)),('i_aid',21.32,23.2),
('c1',23.2,24.42,'14_02',20.75,f9(.30,0,.76)),('i_back',24.42,27.42),('c2',27.42,29.52,'17_01',.05,f9(.66),1.5),
('i_cont',29.52,31.0),('i_gen',31.0,32.18),('i_wife',32.18,36.14),
('c3',36.14,37.88,'16_02',15.8,f9(.22)),('c4',37.88,40.62,'13_03',397,f9(.41)),
('i_rear',40.62,44.2),('i_month',44.2,49.1),('i_sub',49.1,52.06),
('d1',52.06,53.92,'13_03',26,f9(.42)),('d2',53.92,55.5,'22_03',.1,None),('i_mum',55.5,60.24),
('d3',60.24,61.75,'09_frolov',54,f9(.34)),('d4',61.75,63.54,'13_03',8.3,f9(.30)),
('e1',63.54,65.14,'TF17_CLIP4b',.2,f9(.33)),('e2',65.14,67.2,'TF17_CLIP3',2.4,f9(.344,.01,.98)),('e3',67.2,68.88,'TF17_CLIP3',18.6,f9(.36,.05,.88)),
('e4',68.88,70.62,'TF17_CLIP3',26.5,f9(.344,.01,.98)),('e5',70.62,72.26,'TF17_CLIP4c',12,f9(.36,.12,.80)),('e6',72.26,75.34,'TF17_CLIP4b',4.0,f9(.35)),
('i_out',75.34,77.42),('i_hit',77.42,79.28),('i_car',79.28,82.64),('i_empty',82.64,86.06),
('f1',86.06,88.32,'16_03',195.6,f9(.42)),('f2',88.32,90.3,'12_03',12.2,f9(.34)),
('f3',90.3,92.14,'CLIP1',4.3,f9(.285,.10,.70)),('f4',92.14,94.32,'01_01',0,f9(.30,.22,.50),1.6),
('f5',94.32,95.44,'22_01',2.55,None),('i_vote',95.44,100.36),('i_end',100.36,END)]
if __name__=='__main__':
    for q in SH:
        if len(q)<4 or (sys.argv[1:] and q[0] not in sys.argv[1:]):continue
        k,a,b,f,ss,c=q[:6];sl=q[6] if len(q)>6 else 1;f=g(f)
        if c is None:
            w,h=map(int,subprocess.run(['ffprobe','-v','error','-select_streams','v:0','-show_entries','stream=width,height','-of','csv=p=0:s=x',f],capture_output=True,text=True).stdout.strip().split('x')[:2]);r=9/16
            c=((1-r*h/w)/2,0,r*h/w,1) if w/h>r else (0,(1-w/h/r)/2,1,w/h/r)
        x,y,cw,ch=c;eq={'e6':',eq=gamma=1.5','f1':',eq=gamma=1.35','d1':',eq=gamma=1.15','d4':',eq=gamma=1.25'}.get(k,'')
        sz='scale=1080:1034:flags=lanczos' if k in('a1','a2') else 'scale=1080:-2:flags=lanczos,pad=1080:1920:0:330:color=0x16161d' if k=='b5' else 'scale=1080:1920:flags=lanczos'
        subprocess.run(['ffmpeg','-nostdin','-v','error','-y','-ss',str(ss),'-i',f,'-an','-vf',f'setpts={sl}*PTS,crop=iw*{cw}:ih*{ch}:iw*{x}:ih*{y},{sz},unsharp=5:5:.5,setsar=1{eq},fps=30,tpad=stop_mode=clone:stop_duration=0.2','-t',str(b-a+.12),'-c:v','libx264','-preset','veryfast','-crf','13','-pix_fmt','yuv420p',f'/dev/shm/k/c/{k}.mp4'],check=True)
