# TF TikTok 06: (key,start,end,raw file,offset,middle x,y top part,height part,speed,x pan) ; keys i_* are drawn scenes
import glob,subprocess,sys,os
from concurrent.futures import ThreadPoolExecutor
R0='/home/claude/tk6/raw/';O='/home/claude/tk6/c/';END=84.0
SH=[('i_dead',0,3.35),('i_back',3.35,5.0),('i_hour',5.0,8.15),('i_loc',8.15,12.4),('i_bord',12.4,15.55),('i_sat',15.55,17.5),('i_wipe',17.5,23.75),('v_m',23.75,27.5,'her',17.6,.5,0,.92,1,0),('i_band',27.5,34.3),('i_strip',34.3,36.95),
('v_l',36.95,40.6,'ger',3.95,.33,.06,.94,.43,.29),('v_g',40.6,42.1,'ger',7.0,.27,.14,.82,1,.13),('i_base',42.1,46.9),('i_line',46.9,54.3),('v_f',54.3,57.1,'ger',17.3,.70,.0,.80,.74,-.24),
('v_d',57.1,59.5,'itv',4.2,.62,.07,.93,1,.08),('v_b',59.5,61.3,'itv',17.35,.33,.07,.93,1,0),('v_t',61.3,62.85,'itv',12.25,.62,.07,.93,1,0),('v_c',62.85,65.95,'itv',14.15,.45,.07,.93,.82,0),('v_e',65.95,68.2,'str',33.6,.72,.1,.9,1,0),('v_h',68.2,70.3,'bun',98.4,.40,0,1,1,0),
('i_q',70.3,75.95),('v_x',75.95,79.7,'tal',379.2,.45,0,1,1,0),('i_fin',79.7,END)]
def one(q):
    k,a,b,f,ss,cx,y,hf,sp,pan=q;d=b-a+.14;f=R0+f+'.mp4';w,h=map(int,subprocess.run(['ffprobe','-v','error','-select_streams','v:0','-show_entries','stream=width,height','-of','csv=p=0',f],capture_output=True,text=True).stdout.strip().strip(',').split(',')[:2])
    H_=int(h*hf)//2*2;W_=int(H_*9/16)//2*2;src=d*sp;X=f"'min(max({w}*({cx}+{pan}*pow(t/{src:.3f},.72))-{W_/2},0),{w-W_})'"
    sl=f',setpts=PTS/{sp}'+(',minterpolate=fps=30:mi_mode=mci:mc_mode=aobmc:vsbmc=1' if sp<.7 else '') if sp!=1 else ''
    r=subprocess.run(['ffmpeg','-nostdin','-v','error','-y','-ss',str(ss),'-t',f'{src+.1:.3f}','-i',f,'-an','-vf',f'crop={W_}:{H_}:{X}:{int(h*y)},scale=1080:1920:flags=lanczos,unsharp=5:5:.55,setsar=1{sl},fps=30,tpad=stop_mode=clone:stop_duration=0.4','-t',f'{d:.3f}','-c:v','libx264','-preset','veryfast','-crf','13','-pix_fmt','yuv420p',O+k+'.mp4'],capture_output=True,text=True)
    if r.stderr:print(k,r.stderr[-150:])
if __name__=='__main__':
    os.makedirs(O,exist_ok=True)
    for p,q in zip(SH,SH[1:]):assert abs(p[2]-q[1])<1e-6,(p,q)
    with ThreadPoolExecutor(3) as e:list(e.map(one,[q for q in SH if len(q)>3 and (not sys.argv[1:] or q[0] in sys.argv[1:])]))
