# TF TikTok 04: (key,start,end,clip of the episode,offset,middle x of the upright window, height part) ; 'raw:' = straight from the raw file with x,y,w,h ; keys i_* are drawn scenes
import glob,subprocess,sys,os
from concurrent.futures import ThreadPoolExecutor
C0='/home/claude/tf19w/t/c/';R0='/home/claude/tf19w/t/raw/';O='/home/claude/tk4/c/';END=86.2
SH=[('a1',0,1.62,'mu1',.3,.42),('i_tgt',1.62,3.70),('i_dark',3.70,7.32),('b1',7.32,9.20,'ya4',.2,.33),('b2',9.20,11.44,'ya5',.3,.50),('b3',11.44,12.84,'pa1',.4,.42),
('b4',12.84,14.60,'fit:da3',.4,.5),('i_limit',14.60,20.92),('c1',20.92,23.52,'caf',.6,.42),
('d1',23.52,25.68,'lu2',.4,.50),('d2',25.68,27.48,'se8',.4,.31),('d3',27.48,28.86,'la1',0,.52),('d4',28.86,30.62,'se5',.5,.34),('d5',30.62,31.50,'ma3',.2,.40),('i_call',31.50,33.14),
('i_jet',33.14,35.30),('d6',35.30,36.96,'sa1',.4,.38),('d7',36.96,38.50,'lb4',.5,.51),('d8',38.50,40.22,'ma3',2.2,.42),
('e1',40.22,42.10,'sb2',.5,.48),('e2',42.10,43.98,'sea',.5,.17),('i_two',43.98,46.10),('e3',46.10,47.94,'raw:04_01',6.3,(.135,.145,.73,.73)),('i_two2',47.94,50.30),
('f1',50.30,51.82,'raw:10alt_02',1935.4,(.18,.212,.2,.2)),('f2',51.82,53.94,'tp2',.6,.60),('f3',53.94,57.38,'xr1',.2,.53),('f4',57.38,59.74,'kb3',.6,.40),
('g1',59.74,61.26,'zb3',.6,.66),('g2',61.26,62.44,'za3',.6,.53),('i_set',62.44,64.38),('g3',64.38,66.48,'xa6',.5,.50),('i_safe',66.48,68.20),
('h1',68.20,70.60,'pu1',.6,.38),('i_dk2',70.60,72.00),('h2',72.00,73.50,'xp1',.6,.60),('h3',73.50,75.02,'mu6',.5,.44),
('i_now',75.02,76.22),('j1',76.22,78.02,'raw:21_01',27.4,(0,.17,.98,.98)),('i_one',78.02,79.86),('i_vote',79.86,81.22),('i_end',81.22,END)]
def one(q):
    k,a,b,f,ss,c=q[:6];d=b-a+.14
    if f[:4]=='raw:':
        f=glob.glob(R0+f[4:]+'*')[0];w,h=map(int,subprocess.run(['ffprobe','-v','error','-select_streams','v:0','-show_entries','stream=width,height','-of','csv=p=0',f],capture_output=True,text=True).stdout.strip().strip(',').split(',')[:2]);x,y,cw,_=c;W_=int(w*cw);H_=min(int(W_*16/9),int(h*(1-y)));W_=int(H_*9/16);cr=f'crop={W_}:{H_}:{int(w*x)}:{int(h*y)}'
    elif f[:4]=='fit:':
        r=subprocess.run(['ffmpeg','-nostdin','-v','error','-y','-ss',str(ss),'-i',C0+f[4:]+'.mp4','-an','-filter_complex','[0]split[a][b];[a]scale=-2:1920,crop=1080:1920,gblur=sigma=40,eq=brightness=-.08[x];[b]crop=1300:1080,scale=1080:-2:flags=lanczos[y];[x][y]overlay=0:380,setsar=1,fps=30,tpad=stop_mode=clone:stop_duration=0.2','-t',f'{d:.3f}','-c:v','libx264','-preset','veryfast','-crf','13','-pix_fmt','yuv420p',O+k+'.mp4'],capture_output=True,text=True);print(r.stderr);return
    else:f=C0+f+'.mp4';x=min(max(int(1920*c-304),0),1312);cr=f'crop=608:1080:{x}:0'
    eq={'j1':',eq=gamma=1.25'}.get(k,'')
    r=subprocess.run(['ffmpeg','-nostdin','-v','error','-y','-ss',str(ss),'-i',f,'-an','-vf',f'{cr},scale=1080:1920:flags=lanczos,unsharp=5:5:.55,setsar=1{eq},fps=30,tpad=stop_mode=clone:stop_duration=0.2','-t',f'{d:.3f}','-c:v','libx264','-preset','veryfast','-crf','13','-pix_fmt','yuv420p',O+k+'.mp4'],capture_output=True,text=True)
    if r.stderr:print(k,r.stderr[-200:])
if __name__=='__main__':
    os.makedirs(O,exist_ok=True)
    for p,q in zip(SH,SH[1:]):assert abs(p[2]-q[1])<1e-6,(p,q)
    with ThreadPoolExecutor(3) as e:list(e.map(one,[q for q in SH if len(q)>3 and (not sys.argv[1:] or q[0] in sys.argv[1:])]))
