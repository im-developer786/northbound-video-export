# TF TikTok 03: (key,start,end,file,ss,crop x,y,w,h as fractions,slow-down) ; keys i_* are drawn scenes
import glob,subprocess,sys
R='/dev/shm/k/raw/';END=87.0
def g(p):return sorted(glob.glob(R+p+'*'))[0]
def f9(x,y=.0,h=1.,ar=16/9):return(x,y,h*(9/16)/ar,h)
SH=[('i_door',0,5.95),('i_hit',5.95,9.02),('a1',9.02,10.34,'01a_01',11.25,'fit'),('i_nato',10.34,12.78),
('a2',12.78,14.36,'01alt_03',36,None),('i_fire',14.36,16.10),('a3',16.10,17.0,'02_01',42.4,f9(.36,.11,.86)),
('a4',17.0,18.74,'alt02_01',11.2,f9(.40,.14,.84)),('a5',18.74,20.06,'01a_02',.1,(.24,.05,.51,.84)),
('b1',20.06,21.62,'alt02_01',2.0,f9(.40,.14,.84)),('b2',21.62,23.0,'06_02',14.75,f9(.24,.14,.84),2.6),('b3',23.0,24.6,'06_04',455.5,f9(.40,.14,.84)),
('b4',24.6,26.2,'06_02',31.6,f9(.34,.14,.84)),('b5',26.2,27.76,'06_04',200.85,f9(.62,.14,.84)),
('i_four',27.76,30.70),('i_law',30.70,37.0),('b6',37.0,39.86,'alt02_01',.15,f9(.12,.14,.84),1.6),
('c1',39.86,42.24,'12_01',224.2,f9(.115,.0,.92)),('i_put',42.24,44.04),('i_see',44.04,46.82),
('d1',46.82,48.0,'tf17_21_01',36.4,f9(.35)),('d2',48.0,51.42,'14_03',40.6,f9(.355)),('i_targ',51.42,55.90),
('e1',55.90,57.14,'13_02',1.0,f9(.20)),('e2',57.14,58.36,'13_02',41,f9(.33)),('i_money',58.36,62.66),
('e3',62.66,64.26,'13_02',101,f9(.33)),('e4',64.26,66.24,'13alt',61.4,f9(.36)),
('i_boy',66.24,67.28),('f1',67.28,68.96,'02_02',2.55,None),('f2',68.96,71.5,'04_01',361,f9(.36)),
('i_near',71.5,78.86),('i_vote',78.86,80.62),('i_end',80.62,END)]
if __name__=='__main__':
    for q in SH:
        if len(q)<4 or (sys.argv[1:] and q[0] not in sys.argv[1:]):continue
        k,a,b,f,ss,c=q[:6];sl=q[6] if len(q)>6 else 1;f=g(f)
        if c is None:
            w,h=map(int,subprocess.run(['ffprobe','-v','error','-select_streams','v:0','-show_entries','stream=width,height','-of','csv=p=0:s=x',f],capture_output=True,text=True).stdout.strip().split('x')[:2]);r=9/16
            c=((1-r*h/w)/2,0,r*h/w,1) if w/h>r else (0,(1-w/h/r)/2,1,w/h/r)
        if c=='fit':
            subprocess.run(['ffmpeg','-nostdin','-v','error','-y','-ss',str(ss),'-i',f,'-an','-filter_complex','[0]crop=iw*.84:ih*.86:iw*.08:ih*.12,split[a][b];[a]scale=-2:1920,crop=1080:1920,gblur=sigma=40,eq=brightness=-.12[x];[b]scale=-2:900:flags=lanczos,crop=1080:900,unsharp=5:5:.6[y];[x][y]overlay=0:380,setsar=1,fps=30,tpad=stop_mode=clone:stop_duration=0.2','-t',str(b-a+.12),'-c:v','libx264','-preset','veryfast','-crf','13','-pix_fmt','yuv420p',f'/dev/shm/k/c/{k}.mp4'],check=True);continue
        x,y,cw,ch=c;eq={'a3':',eq=gamma=1.35','a6':',eq=gamma=1.35'}.get(k,'')
        subprocess.run(['ffmpeg','-nostdin','-v','error','-y','-ss',str(ss),'-i',f,'-an','-vf',f'setpts={sl}*PTS,crop=iw*{cw}:ih*{ch}:iw*{x}:ih*{y},scale=1080:1920:flags=lanczos,unsharp=5:5:.5,setsar=1{eq},fps=30,tpad=stop_mode=clone:stop_duration=0.2','-t',str(b-a+.12),'-c:v','libx264','-preset','veryfast','-crf','13','-pix_fmt','yuv420p',f'/dev/shm/k/c/{k}.mp4'],check=True)
