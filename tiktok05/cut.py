# TF TikTok 04: (key,start,end,clip of the episode,offset,middle x of the upright window, height part) ; 'raw:' = straight from the raw file with x,y,w,h ; keys i_* are drawn scenes
import glob,subprocess,sys,os
from concurrent.futures import ThreadPoolExecutor
C0='/home/claude/tf19w/t/c/';R0='/home/claude/tk5/raw/';O='/home/claude/tk5/c/';END=69.6
SH=[('a1',0,2.9,'CLIP3a',19.7,.45,0,.8),('a2',2.9,6.5,'01b_01',91,.55,0,.78),('b1',6.5,8.6,'01b_01',.6,.6,0,.78),('b2',8.6,9.85,'09_01',33,.35,.1,.7),('b3',9.85,12.25,'01b_01',15,.55,0,.78),
('c1',12.25,15.1,'01b_01',105.5,.23,.16,.6),('c2',15.1,18.8,'cand16',55.5,.3,0,.9),('c3',18.8,21.15,'CLIP3a',95.9,.51,0,.8),('c4',21.15,22.85,'CLIP3a',91.1,.5,0,.8),('c5',22.85,26.5,'CLIP3b_src2',124,.6,0,1),('c6',26.5,29.2,'CLIP3a',9,.55,0,.8),
('d1',29.2,34.4,'14_02',51,.5,0,.95),('d2',34.4,38.0,'cand16',15,.5,0,.95),('d3',38.0,40.9,'01b_01',49.5,.4,0,.78),('d4',40.9,42.6,'CLIP3a',81,.53,0,.8),('e1',42.6,45.2,'cand16',24.5,.5,0,.95),('e2',45.2,48.0,'03_02',53.4,.63,0,1),
('f1',48.0,50.0,'09_02',108.5,.6,0,1),('f2',50.0,52.6,'09_02',121,.55,0,1),('g1',52.6,54.7,'CLIP3b_src2',77.5,.5,0,1),('g2',54.7,58.3,'CLIP3a',120.5,.5,0,.8),('g3',58.3,60.1,'01b_01',7.5,.45,0,.78),('g4',60.1,62.7,'cand16',35,.5,0,.95),
('i_vote',62.7,64.55),('i_end',64.55,END)]
def one(q):
    k,a,b,f,ss,cx,y,hf=q;d=b-a+.14;f=glob.glob(R0+f+'*')[0];w,h=map(int,subprocess.run(['ffprobe','-v','error','-select_streams','v:0','-show_entries','stream=width,height','-of','csv=p=0',f],capture_output=True,text=True).stdout.strip().strip(',').split(',')[:2])
    H_=int(h*hf);W_=int(H_*9/16);x=min(max(int(w*cx-W_/2),0),w-W_)
    r=subprocess.run(['ffmpeg','-nostdin','-v','error','-y','-ss',str(ss),'-i',f,'-an','-vf',f'crop={W_}:{H_}:{x}:{int(h*y)},scale=1080:1920:flags=lanczos,unsharp=5:5:.55,setsar=1{",eq=gamma=1.35" if k in("a1","g1","a2","c5") else ""},fps=30,tpad=stop_mode=clone:stop_duration=0.2','-t',f'{d:.3f}','-c:v','libx264','-preset','veryfast','-crf','13','-pix_fmt','yuv420p',O+k+'.mp4'],capture_output=True,text=True)
    if r.stderr:print(k,r.stderr[-150:])
if __name__=='__main__':
    os.makedirs(O,exist_ok=True)
    for p,q in zip(SH,SH[1:]):assert abs(p[2]-q[1])<1e-6,(p,q)
    with ThreadPoolExecutor(3) as e:list(e.map(one,[q for q in SH if len(q)>3 and (not sys.argv[1:] or q[0] in sys.argv[1:])]))
