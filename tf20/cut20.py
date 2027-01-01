"""cut18.py [names...] : cuts every shot to 1920x1080 30 fps, crops logos and subtitles away; stills become short clips"""
import subprocess,os,sys,glob,numpy as np,cv2
from concurrent.futures import ProcessPoolExecutor
O='/home/claude/tf20w/t/c/';V='/home/claude/tf20w/t/raw/';os.makedirs(O,exist_ok=True)
DG=(0,0,1,1);SK=(.10,0,.80,.80);AP=(0,.10,.78,.78);NB=(.10,0,.80,.80);NB2=(.18,.055,.74,.74);AC=(.02,.14,.80,.80);IT=(.07,0,.86,.86);GE=(.22,.12,.66,.66);UV=(0,.18,.82,.82);RH=(.06,.06,.88,.88)
L=[
('N_CLIP1_A',(.27,.04,.66,.66),'ka1 21.3 3.2;xa1 15.4 9.9'),('N_CLIP5',(.17,.06,.66,.66),'kb1 1.1 5;xr1 16.7 5.4'),('N_CLIP6',(0,0,.90,.90),'xq1 .0 9.0'),
('N_19_01',('v',.14),'kc1 .5 3.5'),('N_18_01',DG,'kd1 4.1 4;kd2 112 3'),('N_18_02',(.08,.13,.76,.76),'kd3 19.52 2.22;kd4 21.79 1.31'),
('N_23_03',('v',.33),'kf1 24.5 1.32'),('N_23_03',(.12,.73,.66,.209),'kf3 30.43 1.52'),('N_23_03',('v',.17),'kf2 19.48 1.55'),('N_23_02',DG,'kg1 1 4;kg2 16.5 4'),('N_25_04',DG,'kh1 168.82 3;kh2 194.9 3'),
('N_13_01',DG,'ki1 2998 4.5'),('N_13_02',(.12,0,.76,.76),'ki2 445 3'),('N_17_02',(0,.13,.86,.86),'kj1 108 3'),('N_16b_01',(0,.12,.86,.86),'kk1 35.3 4'),('N_24_01',DG,'kl1 8 3;kl2 228 3'),('N_15_01',(0,.12,.86,.86),'km1 16.15 2.75'),
('10_01',(0,.10,.90,.90),'ja1 21.5 4;ja2 26.5 4;ja3 32 5;ja4 57 4.5;ja5 66 4;ja6 76.5 4;ja7 92 3.5;ja8 116.5 4;ja9 136.5 4;jb1 142 5;jb2 151 5;jb3 171 4;jb4 177 5;jb5 186.5 4'),
('10_02',(0,.10,.90,.90),'jc1 14 4;jc2 32 5;jc3 45 5;jc4 57 3;jc5 63 4;jc6 87 3;jc7 92.5 4;jc8 99.2 5;jc9 105 5;jd1 141 4;jd2 147 4;jd3 165 5;jd4 171 4;jd6 135 4'),
('11_01',(0,.10,.90,.90),'je1 6 5;je2 15 5;je3 31 4;je4 47.6 4;je5 36 4'),('11_02',(.20,.02,.72,.72),'xt1 .0 15.2;jt1 .6 4.5'),
('09b_01',DG,'jf1 21 5;jf2 52 4;jf3 72 4;jf4 86.75 5;jf5 92 3;jf6 11 4'),
('07b_02',(.13,.13,.74,.74),'jk1 229.8 5;jk2 269.1 5;jk3 349 4;jk4 309 4'),('07b_03',DG,'jk5 25.65 4;jk6 75 4;jk7 85 4'),('07b_01',DG,'jk8 136 5;jk9 172 4;jl1 147 4;jl2 52 5'),
('04_01',DG,'pa1 34 5;pa2 112 5;pa3 62 5;pa4 154.2 3.3'),('04_02',DG,'pb1 12 5;pb2 29 5;pb3 84 5'),('04_03',DG,'pc1 172 5;pc2 187 5'),('04_04',DG,'pd1 18 5;pd2 42 4.5'),
('04b_02',(0,.09,.86,.86),'pe2 7 4;pe3 13.6 3.4;pe4 17.35 4'),('04b_01',(.11,.12,.77,.77),'pf1 20 5'),
('05_06',(0,.13,.80,.80),'qa1 141 5;qa2 172 5;qa3 187 5'),('05_03',(.06,.14,.80,.80),'qc1 9.3 4;qc2 22 5'),('05_04',(0,.10,.80,.80),'qd1 13.5 4.5;qd2 19.9 5;qd3 34.45 5;qd5 38 4'),
('02_03',(.05,.13,.86,.86),'qe1 606.5 5;qe2 611 4.5;qe3 514 5;qe4 519 4;qe5 598.3 3;qe6 499 3;qe8 615 3;qe9 624 4;qf1 69.45 4;qf2 108.7 2.45;qf3 188 5;qf4 213.3 3.5;qf5 229.15 3;qf6 681.35 3.5;qf7 696.2 3.5;qf8 236 4;qf9 486 5;qg1 336 4;qg3 586 5'),
('01c_04',DG,'ha1 54 5;ha2 98 5;ha3 120 5;ha4 184 5;ha5 208 5;ha6 236 5;ha7 244 5;ha8 254 5;ha9 270 5;hb1 280 5;hb2 289.5 5;hb3 295 5;hb4 304 5;hb5 310 5;hb6 317 5;hb7 324 5;hb8 335 5;hb9 341 5;hc1 384 5;hc2 402 5;hc3 440 5;hc4 452 5;hc5 472 4;hc6 560 5;hc7 640 5'),
('01c_01',DG,'hd1 12 5;hd2 20 5;hd3 104 5;hd4 134 5;hd5 222 5;hd6 252 5;hd7 300 5;hd8 900 5'),('01c_02',DG,'he1 86 5;he2 112 5;he3 136 5;he4 160 5;he5 172 5'),
('01c_03',DG,'hf1 2 5;hf2 18 5;hf3 34 5;hf4 42 5;hf5 82 5;hf6 99 4'),('02_02',(0,.05,.90,.90),'hg1 1.5 3.5;hg2 10.9 4.5;hg3 22.9 3.55;hg4 37 4;hg6 50.8 3.5;hg7 100 4;hg8 128 4.5'),
('03_01_arch',DG,'hh1 20 5;hh2 90 5;hh3 146 5;hh4 216 5'),('03_02_archive2020_narva_castle',DG,'hi1 50 5;hi2 84 5;hi3 42 5'),('03b_02',DG,'hj1 1 5;hj2 21.15 5;hj3 38.2 5;hj4 50.9 4'),('03b_03',DG,'hk1 10 5'),('03b_04',DG,'hk2 .5 4;hk3 5 4;hk4 14.5 4.5'),
('03b_05',DG,'hl1 65.25 4;hl2 76 5;hl3 124 5;hl4 147.5 3;hl5 16 5'),('03b_06',DG,'hm1 22 5;hm2 102 5;hm3 294 5;hm4 230 5;hm5 310 5'),('03b_07',DG,'hn1 2 5;hn2 26 5'),('07_01',DG,'ho1 2 5'),('07_02',DG,'ho2 50 5;ho3 138 5;ho4 196 5;ho5 26 5'),
('07_03',DG,'hp1 9 4;hp2 50.6 2.9;hp3 58 5;hp4 106.4 4.2;hp5 44 5;hp6 94.15 4'),('07_04',DG,'hq1 26 5;hq2 66 5;hq3 90 5;hq4 50 5;hq5 130 5'),
('01_02',DG,'va3 50 5;va6 481 5;va7 505 4.5;va8 517 5;va9 1152 5.3;vb2 1715 5;vb5 1790 5;vb7 2011.6 5.1;vc4 2287.5 5;vc5 2294.5 5;vc8 2360 5;vc9 2376 5;vd2 2441 4.5;vd3 2470 5;ve8 3340 5;ve9 3690 5.5;vf1 1372 5'),
('01_02',(.20,0,.80,.80),'va5 93 5;ve7 3296 5;vb6 1617 5'),
('01_02',(.12,.20,.70,.70),'va1 25 5;va2 36 5;va4 66 5;vb3 1738 5;vb4 1749 5;vb8 2026 5;vb9 2036 5;vc1 2046 5;vc2 2054 5;vc3 2063 5;vc6 2304 5;vd1 2389 5;ve4 3215 5;ve5 3251 5;vd6 2666 5;vd7 2679 5'),
('01_02',(.25,.22,.72,.72),'vb1 1168 5;vc7 2340 5;vd4 2590 5;vd5 2642 5;vd8 3080 4.5;vd9 3118 5;ve1 3127 5;ve2 3142 5;ve3 3153 5'),
('01b_01',SK,'sa1 .1 3.7;sa2 4 2.1;sa3 6.35 2.35;sa4 8.95 3.1;sa5 12.25 2.85;sa6 15.3 2.2;sa7 17.7 2.6;sa8 20.5 1.55;sa9 22.2 4.9;sb1 47.8 2.85;sb2 50.8 2.5;sb3 53.5 2;sb4 55.7 2.1;sb5 58 3.7;sb6 61.9 2.1;sb7 64.2 3.2;sb8 89.6 4.4;sb9 94.2 5.5;sc1 99.9 4.7;sc2 104.8 3.1;sc3 122.3 3.2;sc4 125.7 2.8;sc5 128.7 2.8;sc6 156.9 1.6;sc7 158.7 2.5;sc8 161.4 2.7;sc9 141 9;sd1 84 5;sd2 151 2.2;sd3 153.9 2.8'),
('01b_01',(.16,0,.80,.80),'xh1 107.9 7.2;xh2 109.1 2.9'),
('01b_01',(.06,0,.80,.80),'sdg 73.05 7.0'),
('02_01',AP,'na1 .1 5.8;na2 6.2 5.4;na3 13 2.9;na4 27.2 4.7;na5 32.2 5.7;na6 38.2 4.7;na7 43.2 4.7;na8 48.2 4.7;na9 53.2 4.7;nb1 58.2 4.7;nb2 63.2 4.7;nb3 68.2 4.7;nb4 73.2 4.7;nb5 78.2 4.7'),
('03_02',DG,'wa1 .1 3.3;wa2 3.6 2.9;wa3 10 3.1;wa4 16.5 3;wa5 19.7 3;wa6 22.9 3;wa7 26.1 3;wa8 29.3 3;wa9 32.5 2.8;wb1 35.5 2;wb2 37.7 2.6;wb3 40.5 3;wb4 43.7 2.9;wb5 46.8 3.1;wb6 50.1 1.4;wb7 53.3 3;wb8 56.5 3.1;wb9 66.8 3.8;wc1 70.8 6;wc2 77.2 2.9;wc3 80.3 1.45;wc4 82 6;wc5 88.2 3.1;wc6 91.5 2.6;wc7 116.3 1.6;wc8 118.1 3.5;wc9 131.5 5.2'),
('03b_01',('v',.12),'ca1 .6 4;ca2 11.2 4;ca3 17 3.6;ca4 28 4.4;ca5 40.5 2.35;ca6 60.5 3.8;ca7 67.2 4.2;ca8 74.5 4.4;ca9 6.3 3.6'),
('05_01',AC,'ba1 .3 5;ba2 6 5;ba3 16 5;ba4 28 5;ba5 50.5 5;ba6 60 5;ba7 38.5 4.5'),
('09_02',IT,'da1 .1 2.5;da2 2.8 3.1;da4 8.7 4.6;da5 13.5 5'),
('09_02',DG,'da6 55.6 3.05;db1 58.8 3.2;db2 62.2 2.4;db3 64.8 1.9;db4 66.9 1.8;db5 68.9 2.6;db6 71.7 2.8;db7 74.7 3.5;db8 78.4 5.7;db9 97.3 1.9;dc1 99.4 2.6;dc2 102.2 1.6;dc3 104 3;dc4 107.2 2.5;dc5 109.9 3.9;dc6 117.5 3.5;dc7 124.8 1.9;dc8 126.8 1.7;dc9 149.9 5.9;dd1 156.1 6;dd2 163 5.7;dd3 169 2.8;dd4 172 2.6;dd5 174.8 2.6;dd6 177.6 3.2;dd7 181 1.7;dd8 194.9 3.8;dd9 198.9 3;de1 202.1 2.6;de2 205.9 2.2;de3 208.3 2.5;xb1 82.95 6.3;xs1 114.0 3.3;de4 121.2 3.4'),
('CLIP3a',NB,'ea1 .1 3;ea2 5.9 2.8;eaa 3.35 2.4;eab 8.85 1.7;ea3 10.7 1.6;ea4 12.5 3.7;ea5 16.4 3;ea6 19.6 3.2;ea7 29.4 2.3;ea8 31.9 2.7;ea9 34.8 1.5;eb1 36.4 1.2;eb3 42.6 1.8;eb4 75.4 2.05;ebk 77.6 2.5;ebr 73.1 2.15;eb5 80.3 5;eb6 85.4 5.2;eb7 90.8 3;eb8 94 4.8;eb9 99 2;ec1 101.2 3.5;ec2 104.9 2;ec3 114 2.4;ec4 116.6 2.4;ec5 119.2 1.5;ec6 121 6.7;ec7 127.9 3.2;ec8 131.3 1.15;ec9 23 3.1;ed1 26.3 2.9;xm1 38.2 4.9;ed2 61 5'),
('CLIP3a',NB2,'ee1 51.6 1.75;ee2 53.5 1.65;ee3 55.3 2.7;ee4 58.2 1.8;ee5 69 3.9'),
('CLIP3b_src2',RH,'ra1 .1 4.2;ra2 4.5 3.7;ra3 72.4 2.2;ra4 74.8 2.9;ra5 77.9 1.75;ra6 79.8 2.8;ra7 117.1 3.7;ra8 121 2.6;ra9 123.8 4.7;rb1 128.7 5.3;rb2 12 2.6;rb3 42.4 5.4;rb4 97 4.8'),
('cand16',DG,'la1 4.2 3;la2 7.4 3.2;la3 10.8 2.5;la4 16.2 2.4;la5 18.8 3.9;la6 22.9 1.85;la7 24.9 2.1;la8 27.2 2.8;la9 33.1 2.3;lb1 35.6 2.1;lb2 37.9 3.8;lb3 41.9 2.5;lb4 44.6 2.4;lb5 47.2 2.9;lb6 50.2 3.5;lb7 53.8 4.1;lb8 58.1 2.2'),
('21_01',GE,'ga1 5.75 1.7;ga2 9.9 1.6'),('21_01',(.15,.12,.80,.80),'ga3 4.1 1.5;ga4 13.7 2.7;ga5 16.5 3'),
('22_02',UV,'ta1 34.65 3.4;ta2 38.3 3.2;ta3 41.7 1.5;ta4 43.4 1.6;ta5 45.2 1.5;ta6 46.9 2.9;ta7 16.4 3.6'),
('23_01',('v',.36),'ia1 3.1 2;ia2 5.3 3.8;ia3 9.3 2.3;ia4 11.8 2.8'),
('14_01',(.06,0,.88,.88),'za1 30 5;za2 52 5;za3 86 5;za4 102 5'),('14_02',(.06,0,.88,.88),'zb1 22 5;zb2 43 5;zb3 60 5;zb4 76 5;zb5 93 5'),
]
ST=[]
def probe(f):return list(map(int,subprocess.run(['ffprobe','-v','error','-select_streams','v:0','-show_entries','stream=width,height','-of','csv=p=0',f],capture_output=True,text=True).stdout.strip().strip(',').split(',')[:2]))
ENC=['-c:v','libx264','-preset','veryfast','-crf','17','-g','30','-pix_fmt','yuv420p','-threads','1','-color_range','tv','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709']
def go(j):
    src,cr,n,s,d=j;f=glob.glob(V+src+'*')[0];w,h=probe(f)
    if cr is None:x,y,cw,ch=0,0,1,1
    elif cr[0]=='v':x,y,cw=0,cr[1],1;ch=w*9/16/h
    elif cr=='pb' or cr[0]=='p':x,y,cw,ch=(0,0,1,1) if cr=='pb' else cr[1:]
    else:x,y,cw,ch=cr
    vf=f'crop={int(w*cw/2)*2}:{int(h*ch/2)*2}:{int(w*x/2)*2}:{int(h*y/2)*2},scale=1920:1080:force_original_aspect_ratio=increase:flags=lanczos,crop=1920:1080,fps=30,setsar=1'+(',eq=gamma=1.22:saturation=1.05' if n[0]=='v' else ',eq=gamma=1.4' if n[:2] in('na','nb','ra','rb') or n in('ea2','eaa','eab','ea4','ea5','ea6','ec3','ec4','ec5','sb8','sb9','sd2','da6') else '')
    if cr is not None and (cr=='pb' or cr[0]=='p'):vf=f'crop={int(w*cw/2)*2}:{int(h*ch/2)*2}:{int(w*x/2)*2}:{int(h*y/2)*2},split[a][b];[a]scale=192:108:force_original_aspect_ratio=increase,crop=192:108,gblur=sigma=5,scale=1920:1080:flags=bicubic,eq=brightness=-.12:saturation=.8[c];[b]scale=-2:1080:flags=lanczos[d];[c][d]overlay=(W-w)/2:0,fps=30,setsar=1'+''
    r=subprocess.run(['ffmpeg','-nostdin','-v','error','-y','-ss',str(s),'-t',str(d),'-i',f,'-an','-vf',vf]+ENC+[O+n+'.mp4'],capture_output=True,text=True);return n,r.stderr[-200:]
def still(n,k,m):
    a=cv2.imread(glob.glob(V+k+'*')[0]);h,w=a.shape[:2]
    if m[-1]=='c':a=a[int(h*m[1]):int(h*.93),:int(w*m[2])];h,w=a.shape[:2];m='f'
    if m in('f','f0'):
        s=max(1920/w,1080/h);b=cv2.resize(a,None,fx=s,fy=s);y=(b.shape[0]-1080)//2;x=(b.shape[1]-1920)//2;b=b[y:y+1080,x:x+1920];b=cv2.resize(cv2.GaussianBlur(cv2.resize(b,(192,108),interpolation=cv2.INTER_AREA),(0,0),7),(1920,1080),interpolation=cv2.INTER_CUBIC);b=cv2.convertScaleAbs(b,alpha=.42)
        H_=min(900,int(1640*h/w));s=H_/h;q=cv2.resize(a,None,fx=s,fy=s,interpolation=cv2.INTER_LANCZOS4);q=cv2.addWeighted(q,1.4,cv2.GaussianBlur(q,(0,0),2),-.4,0);W_=q.shape[1];x,y=(1920-W_)//2,(1080-H_)//2-10
        cv2.rectangle(b,(x-5,y-5),(x+W_+4,y+H_+4),(235,235,235),-1);b[y:y+H_,x:x+W_]=q
    else:
        x,y,cw=m;W_=int(w*cw);H_=W_*9//16;q=a[int(y*h):int(y*h)+H_,int(x*w):int(x*w)+W_];b=cv2.resize(q,(1920,1080),interpolation=cv2.INTER_LANCZOS4);b=cv2.addWeighted(b,1.3,cv2.GaussianBlur(b,(0,0),2),-.3,0)
    cv2.imwrite(O+n+'.png',b);subprocess.run(['ffmpeg','-nostdin','-v','error','-y','-loop','1','-r','30','-t','6','-i',O+n+'.png']+ENC+[O+n+'.mp4']);os.remove(O+n+'.png')
if __name__=='__main__':
    J=[];ns=set(sys.argv[1:])
    for src,cr,q in L:
        for v in q.split(';'):
            if not v.strip():continue
            n,s,d=v.split()
            if (ns and n not in ns) or (not ns and os.path.exists(O+n+'.mp4')):continue
            if glob.glob(V+src+'*'):J.append((src,cr,n,float(s),float(d)))
    for n,k,m in ST:
        if (n in ns or (not ns and not os.path.exists(O+n+'.mp4'))) and glob.glob(V+k+'*'):still(n,k,m)
    print(len(J),len({j[2] for j in J}))
    with ProcessPoolExecutor(int(os.environ.get("P","2"))) as e:
        for n,er in e.map(go,J):
            if er:print(n,er,flush=True)
