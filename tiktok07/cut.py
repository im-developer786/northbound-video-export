# TF TikTok 07: (key,start,end,raw file,offset,middle x,y top part,height part,speed,x pan,colour) ; keys i_* are drawn scenes
import glob,subprocess,sys,os
from concurrent.futures import ThreadPoolExecutor
R0='/home/claude/tk7/raw/';O='/home/claude/tk7/c/';END=92.6
# the last value, if there is one, is a colour filter
SH=[('v_a',0,2.35,'moab',16.55,.425,.1,.9,1,0),('v_b',2.35,4.3,'moab',3.97,.50,.06,.94,1,0,'eq=contrast=1.35:brightness=.02:gamma=1.15'),('v_c',4.3,5.25,'moab',2.93,.50,0,1,1,0),('v_d',5.25,7.2,'moab',0,.51,0,1,1,0,'eq=gamma=1.12'),('i_size',7.2,10.35),('v_e',10.35,13.0,'moab',6.03,.29,0,1,.74,0),('v_f',13.0,14.95,'moab',8.0,.53,0,1,1,0,'eq=gamma=1.2'),('v_g',14.95,15.6,'moab',9.97,.34,0,1,1,0,'eq=gamma=1.2'),
('i_afg',15.6,22.05),('i_tgt',22.05,24.05),('i_gulf',24.05,27.4),('i_sat',27.4,30.95),('i_fall',30.95,33.65),('i_farsi',33.65,36.6),('i_base',36.6,40.95),('v_h',40.95,43.3,'moab',10.9,.50,.1,.9,1,0),('v_i',43.3,45.9,'moab',16.50,.425,.1,.9,1,0),
('v_j',45.9,47.4,'tlam',10.47,.50,0,1,1,0),('v_k',47.4,48.65,'ddg2',7.76,.50,0,1,1,0),('v_l',48.65,49.8,'cen',10.40,.45,.04,.96,1,.10),('v_m',49.8,50.95,'cen',22.95,.47,.04,.96,1,0),('i_cities',50.95,54.1),('v_n',54.1,56.1,'str',22.02,.50,.12,.88,.73,0),('i_toll',56.1,58.35),('i_mash',58.35,62.1),('i_who',62.1,65.75),
('i_fire',65.75,73.2),('i_riy',73.2,76.3),('v_o',76.3,80.35,'str',10.27,.49,.26,.74,.79,0),('i_proof',80.35,83.75),('v_p',83.75,87.7,'moab',19.56,.47,.09,.91,.66,0,'eq=contrast=1.5:brightness=-.02'),('i_fin',87.7,END)]
def one(q):
    k,a,b,f,ss,cx,y,hf,sp,pan=q[:10];cf=','+q[10] if len(q)>10 else '';d=b-a+.14;f=R0+f+'.mp4';w,h=map(int,subprocess.run(['ffprobe','-v','error','-select_streams','v:0','-show_entries','stream=width,height','-of','csv=p=0',f],capture_output=True,text=True).stdout.strip().strip(',').split(',')[:2])
    H_=int(h*hf)//2*2;W_=int(H_*9/16)//2*2;src=d*sp;X=f"'min(max({w}*({cx}+{pan}*pow(t/{src:.3f},.72))-{W_/2},0),{w-W_})'"
    sl=f',setpts=PTS/{sp}'+(',minterpolate=fps=30:mi_mode=mci:mc_mode=aobmc:vsbmc=1' if sp<.7 else '') if sp!=1 else ''
    r=subprocess.run(['ffmpeg','-nostdin','-v','error','-y','-ss',str(ss),'-t',f'{src+.1:.3f}','-i',f,'-an','-vf',f'crop={W_}:{H_}:{X}:{int(h*y)},scale=1080:1920:flags=lanczos,unsharp=5:5:.55{cf},setsar=1{sl},fps=30,tpad=stop_mode=clone:stop_duration=0.4','-t',f'{d:.3f}','-c:v','libx264','-preset','veryfast','-crf','13','-pix_fmt','yuv420p',O+k+'.mp4'],capture_output=True,text=True)
    if r.stderr:print(k,r.stderr[-150:])
if __name__=='__main__':
    os.makedirs(O,exist_ok=True)
    for p,q in zip(SH,SH[1:]):assert abs(p[2]-q[1])<1e-6,(p,q)
    with ThreadPoolExecutor(3) as e:list(e.map(one,[q for q in SH if len(q)>3 and (not sys.argv[1:] or q[0] in sys.argv[1:])]))
