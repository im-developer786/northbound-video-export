"""cut15.py [names...] : cuts every shot to 1920x1080 30 fps, crops logos and subtitles away; stills become short clips"""
import subprocess,os,sys,glob,numpy as np,cv2
from concurrent.futures import ProcessPoolExecutor
O='/dev/shm/f/c/';V='/dev/shm/f/raw/';os.makedirs(O,exist_ok=True)
D2=(.05,0,.90,.90);CT=(.10,.15,.80,.80);KT=(.12,.13,.86,.86);AP=(.08,.13,.86,.86);A1=(.17,.05,.76,.76);LR=(.05,.14,.80,.80);TW=(0,.13,.86,.86);RT=(.07,.13,.79,.79);EN=(.10,.13,.80,.80);XH=(.08,.06,.76,.76);WM=(0,0,.86,.86);DW=(.10,.14,.74,.74);DG=(0,0,1,1);FP=(.10,.06,.80,.80)
L=[
('01_drone-club',FP,'lb1 3 3.5;lb2 6.6 2;lb3 31 3;lb4 44.6 4'),
('01_drone-club',(.02,0,.98,.98),'lc1 9 5;lc2 14 5;lc3 21.8 2.4;lc4 27 1.6;lc5 28.8 1.6;lc6 51 1.8;lc7 53 1.5;lc8 55 3.4;lc9 67 5;lca 74 5;lcb 82 5'),
('01_fpv',('v',.17),'fh1 6 4;fh5 27 4;fh6 33 3;fh7 36.5 3;fh8 40 2.4'),
('01_fpv',('v',.36),'fh2 17 1.8;fh4 19 3.2;fh3 22.3 1.9'),
('02_',DG,'ka1 5.6 4;ka2 9.6 1.5'),('02_',D2,'kb1 11.3 2.4;kb2 304.5 3;kb3 344 4;kb4 349 4;kb5 557.3 3.6;kb6 561.6 4;kb7 692.6 3;kb8 695.8 3;kb9 1130.4 3;kba 1134 2.4'),
('04_',None,'ky1 6 5;ky2 30 5;ky3 118 5;ky4 134 5;ky5 160 5;ky6 206 5;ky7 252 5;ky8 268 5;ky9 304 5;kya 44 5'),
('05_',('v',.175),'dn1 5.6 2.4;dn2 8.4 4;dn3 16.6 2.6;dn4 34.6 5;dn5 41 5;dn6 46 5;dn7 133.4 2.8;dn8 136.4 3.6;dn9 100.6 2.6;dna 104.6 2.6;dnb 89 2.4;dnc 64.4 3.8'),
('05_',('v',.175),'xd1 123.35 2.7;xe1 0 4.9'),
('06_',(.0,.14,.86,.86),'pl1 .1 2.2;pl2 2.5 2.6;pl3 5.2 2.4;pl4 7.9 2;pl5 10 1.9;pl6 12 2'),
('07_',DG,'tr1 134 3.5;tr2 149 3.4;tr3 156.6 3.6;tr4 204 3;tr5 218 3.4;tr6 240 3.4;tr7 246.4 3;tr8 254 4;tr9 260.6 3.4;tra 274 4;trb 282.6 3.4;trc 288 4;trd 302.4 3.4;tre 316 4;trf 329 3.4;trg 344 4;trh 429 4;tri 436 4;trj 442 4;trk 64.6 3.4;trl 78 4;trm 86 4;trn 100 3.6;tro 296 3.6;trp 366 3;trq 142 3.2;trr 50 3.6;trs 228 3'),
('08_',DG,'fr1 12 5;fr2 36 5;fr3 53 4;fr4 84.5 4;fr5 100 5;fr6 22 5'),
('09_',DG,'cr1 222 5;cr2 158 5;cr3 200 5;cr4 324 5;cr5 26 5;cr6 246 5;cr7 312 5'),
('10_',DG,'ct1 1 5;ct2 7 4.6;ct3 44 5;ct4 52 5;ct5 72 5;ct6 100 5;ct7 114 5;ct8 32 5'),
('11_',KT,'pa1 10 4;pa2 16.4 3.6;pa3 22 3.6;pa4 27.4 3;pa5 47 3;pa6 57 3.8;pa7 66.4 3.6;pa8 77 3.4;pa9 113 3;paa 151 3;pab 161 3.4;pac 241 3;pad 246 3;pae 291 3.6;paf 298 3'),
('12_',DG,'so1 17 4;so2 30 4;so3 37 5;so4 50 5;so5 72 5;so6 79 5;so7 100 5;so8 120 5;so9 134 5;soa 150 5;sob 184.5 4;soc 198.4 4;sod 204.6 4;soe 210 5;sof 58 5'),
('13_',WM,'wn1 20 5;wn2 84 5;wn3 102 5;wn4 164 4;wn5 192 4;wn6 210 5;wn7 228 5;wn8 246 5;wn9 300 5;wna 336 5;wnb 354 4;wnc 362 4;wnd 146 4;wne 372 5;wnf 344 5'),
('14_01',A1,'sh1 .2 3.6;sh2 4.6 1.8'),('14_01',(.10,.12,.86,.86),'sh3 6.6 1.8;sh4 8.4 3.8;sh5 20.4 3.6;sh6 24.6 5;sh7 30.4 3.4;sh8 46.4 3.2;sh9 53.9 2.2'),
('14_02',('v',.215),'cp1 .1 5.2;cp2 5.5 3;cp3 8.6 4.6;cp4 13.4 2;cp5 15.4 3.1'),
('15_a',(.17,.10,.70,.70),'dr1 .2 3.7;dr2 4.2 3.6'),('15_a',(.08,.12,.86,.86),'dr3 8.6 5;dr4 14.4 5;dr5 20.4 5;dr6 26.4 5;dr7 32.4 3.4;dr8 36 3.6;dr9 40.4 5;dra 58 5;drb 52 5'),
('16_01',DG,'ef1 64.2 3.2;ef2 16.6 3;ef3 96.6 3;ef4 81 2.8;ef5 104.6 3.4;ef6 68.6 3'),('16_02',DG,'ef7 76.4 3.6;ef8 89 4;ef9 44 3.4;efa 12 4'),
('17_',DG,'nt1 8 5;nt2 58 5'),
('18_01',DG,'ex1 .2 3.4;ex2 41 3.4;ex3 90 5;ex4 134 3.6;ex5 77 3.6'),
('18_02',LR,'ev1 31 3.4;ev2 36.6 3;ev3 51 3.6;ev4 57 3;ev5 61.4 3;ev6 78 3;ev7 157 3;ev8 192 3;ev9 207 4;eva 237 4;evb 151 3'),
('19_01',DG,'lz1 246 5;lz2 1766 4;lz3 57 3;lz4 1692 3;lz5 1500 4;lz6 95 3'),
('19_02',TW,'lw1 61 3;lw2 71 3.4;lw3 97 3.4;lw4 131 3.4;lw5 152 4;lw6 162 3.4;lw7 201 4;lw8 41 3;lw9 137.4 2.4;lwa 167 3'),
('20_',RT,'vi1 .4 4;vi2 7.6 3;vi3 19.6 4;vi4 38 4;vi5 44 4;vi6 50 4;vi7 62 4;vi8 68 4;vi9 86 4;via 92 4;vib 98 4;vic 134 4;vid 146 3;vie 170 4;vif 206 4;vig 254 4;vih 260 4;vii 272 4;vij 278 4;vik 284 4;vil 302 4;vim 248 4;vin 200 3;vio 242 3;vip 386 4;viq 26 3'),
('21_',EN,'dl1 8.4 4;dl2 26.4 1.4;dl3 28 3;dl4 31.4 3'),
('24_01',DG,'uk1 .3 5;uk2 9.6 4;uk3 43 3'),('24_02',XH,'uk4 63 5;uk5 73 5;uk6 120 5;uk7 133 5;uk8 140 5;uk9 106 4'),('24_03',DG,'uka 74 4;ukb 79 3;ukc 86 5'),
('25_01',DG,'va1 8 5;va2 30 5;va3 44 5;va4 72 5;va5 96 5;va6 104 5;va7 120 5;va8 140 5;va9 160 5;vaa 178 5;vab 196 5;vac 216 5;vad 230 5;vae 2 5;vaf 60 5'),
('25_02',DG,'vn1 102 5;vn2 126 5;vn3 154 5;vn4 164 5;vn5 178 5;vn6 194 5;vn7 206 5;vn8 220 5;vn9 262 5;vna 290 5;vnb 30 5;vnc 88 5;vnd 112 5;vne 390 5'),
('25_03',DG,'vf1 101 3.4;vf2 13 3.4;vf3 62 3.4;vf4 25.4 3.4;vf5 117 3;vf6 38 3.4;vf7 72 3'),
('26_01',DG,'bq1 2 4;bq2 16 4;bq3 30.4 4;bq4 44 4;bq5 50.6 4;bq6 246 4;bq7 254 4;bq8 260 4;bq9 268 4;bqa 36.6 3;bqb 22.6 3'),
('26_02',DG,'bw1 58 4;bw2 65.6 4;bw3 194 4;bw4 234 4;bw5 242 4;bw6 290 4;bw7 10.4 3.4;bw8 74 3'),
('26_03',DW,'bm1 2 4;bm2 16.6 3;bm3 22.4 4;bm4 58 4;bm5 79 4;bm6 86 4;bm7 100 4;bm8 106 3;bm9 176 4;bma 8 3'),
('27_01',DG,'rd1 5 5;rd2 28 5;rd3 44 5;rd4 54 5'),('27_02',DG,'rd5 6.4 2.4;rd6 42.6 2.2'),('27_03',(0,0,.88,.88),'fs1 .2 4;fs2 4.4 4;fs3 8.2 3'),
('30_02',DG,'su1 .3 2.8;su2 6 4;su3 9 3;su4 15 3;su5 21 3.4;su6 38 4;su7 43 2.6;su8 3 2.4'),
('31_01',('v',.12),'ru1 .1 3.1'),('31_01',('v',.02),'ru4 3.4 2.4'),('31_01',('v',.10),'ru2 6 2.6'),('31_01',('v',.42),'ru3 9.6 2.4'),('31_03',('v',.23),'ru5 .1 1.8;ru6 8.4 3.6;ru7 18.4 3.4'),
('28_01',DG,'fe1 69.9 2.6;fe2 138.2 5;fe6 93.4 3;fe7 118.4 1.9'),('28_02',('v',.24),'fe3 7.1 1.7;fe4 8.6 3.4'),('28_02',('v',.32),'fe5 16 2.2'),
('29_01',DG,'vt1 .3 5;vt2 7.6 5;vt3 84 4;vt4 90.4 5;vt5 466.6 5;vt6 422 3.4;vt7 426.6 4'),
('29_02',DG,'la1 .6 5;la2 9 5;la3 100 5;la4 86 5'),
('30_01',DG,'sb1 44.4 4;sb2 49 5;sb3 28.6 3;sb4 80 4'),
('32_01',DG,'hf1 74 5;hf2 90 5;hf3 53 3.4'),('32_02',(.04,.04,.92,.92),'ec1 37.6 4.4;ec2 175.6 3'),
('33_02',DG,'sr1 10 5;sr2 28 5'),('33_03',DG,'fm1 8 2;fm2 12.8 2;fm3 14.9 3;fm4 17.6 2.2;fm5 19.8 1.8'),
('CLIP4',(.02,.02,.64,.64),'pu1 .4 5;pu2 6.2 5'),
('CLIP1_zakharova-kaliningrad-ru',(.05,0,.90,.90),'xz1 11.0 4.35;xz2 5.42 5.65'),
('CLIP5',(.0,.10,.86,.86),'xm1 3.88 7.32'),
('CLIP3',(.50,.095,.47,.47),'xw1 25.0 3.26'),('CLIP3',(.09,.115,.68,.68),'xw2 28.3 4.65'),
]
# stills: file, crop (x,y,w of the picture, 16:9) or 'f' = whole photo on its own blurred background
ST=[('eg1','01_egle-bacinskiene-asta-library','f'),('eg2','01_egle-bacinskiene-asta-mack','f'),('rf1','01_drone-instructor','f'),('fla','22_01','f0'),('flb','22_02',(0,0,1)),('dt1','23_07',(0,.12,1)),('dt2','23_08',(0,0,1)),('dt3','23_04','f'),('dt4','23_06','f')]
def probe(f):return list(map(int,subprocess.run(['ffprobe','-v','error','-select_streams','v:0','-show_entries','stream=width,height','-of','csv=p=0',f],capture_output=True,text=True).stdout.strip().strip(',').split(',')[:2]))
ENC=['-c:v','libx264','-preset','veryfast','-crf','17','-g','30','-pix_fmt','yuv420p','-threads','1','-color_range','tv','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709']
def go(j):
    src,cr,n,s,d=j;f=glob.glob(V+src+'*')[0];w,h=probe(f)
    if cr is None:x,y,cw,ch=0,0,1,1
    elif cr[0]=='v':x,y,cw=0,cr[1],1;ch=w*9/16/h
    else:x,y,cw,ch=cr
    vf=f'crop={int(w*cw/2)*2}:{int(h*ch/2)*2}:{int(w*x/2)*2}:{int(h*y/2)*2},scale=1920:1080:force_original_aspect_ratio=increase:flags=lanczos,crop=1920:1080,fps=30,setsar=1'+(',eq=gamma=2.4:contrast=1.25' if src=='17_' else ',eq=gamma=1.25' if src=='25_02' else '')
    r=subprocess.run(['ffmpeg','-nostdin','-v','error','-y','-ss',str(s),'-t',str(d),'-i',f,'-an','-vf',vf]+ENC+[O+n+'.mp4'],capture_output=True,text=True);return n,r.stderr[-200:]
def still(n,k,m):
    a=cv2.imread(glob.glob(V+k+'*')[0]);a=a[:,:int(a.shape[1]*.865)] if n=='rf1' else a;h,w=a.shape[:2]
    if m in('f','f0'):
        s=max(1920/w,1080/h);b=cv2.resize(a,None,fx=s,fy=s);y=(b.shape[0]-1080)//2;x=(b.shape[1]-1920)//2;b=b[y:y+1080,x:x+1920];b=cv2.resize(cv2.GaussianBlur(cv2.resize(b,(192,108),interpolation=cv2.INTER_AREA),(0,0),7),(1920,1080),interpolation=cv2.INTER_CUBIC);b=cv2.convertScaleAbs(b,alpha=.42)
        H_=900 if m=='f' else 980;s=H_/h;q=cv2.resize(a,None,fx=s,fy=s,interpolation=cv2.INTER_LANCZOS4);q=cv2.addWeighted(q,1.4,cv2.GaussianBlur(q,(0,0),2),-.4,0);W_=q.shape[1];x,y=(1920-W_)//2,(1080-H_)//2-10
        cv2.rectangle(b,(x-5,y-5),(x+W_+4,y+H_+4),(235,235,235),-1);b[y:y+H_,x:x+W_]=q
    else:
        x,y,cw=m;W_=int(w*cw);H_=W_*9//16;q=a[int(y*h):int(y*h)+H_,int(x*w):int(x*w)+W_];b=cv2.resize(q,(1920,1080),interpolation=cv2.INTER_LANCZOS4);b=cv2.addWeighted(b,1.3,cv2.GaussianBlur(b,(0,0),2),-.3,0)
    cv2.imwrite(O+n+'.png',b);subprocess.run(['ffmpeg','-nostdin','-v','error','-y','-loop','1','-r','30','-t','6','-i',O+n+'.png']+ENC+[O+n+'.mp4']);os.remove(O+n+'.png')
if __name__=='__main__':
    J=[];ns=set(sys.argv[1:])
    for src,cr,q in L:
        for v in q.split(';'):
            n,s,d=v.split()
            if (ns and n not in ns) or (not ns and os.path.exists(O+n+'.mp4')):continue
            if glob.glob(V+src+'*'):J.append((src,cr,n,float(s),float(d)))
    for n,k,m in ST:
        if (not ns or n in ns) and glob.glob(V+k+'*'):still(n,k,m)
    print(len(J),len({j[2] for j in J}))
    with ProcessPoolExecutor(int(os.environ.get("P","2"))) as e:
        for n,er in e.map(go,J):
            if er:print(n,er,flush=True)
