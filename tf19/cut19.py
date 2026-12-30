"""cut18.py [names...] : cuts every shot to 1920x1080 30 fps, crops logos and subtitles away; stills become short clips"""
import subprocess,os,sys,glob,numpy as np,cv2
from concurrent.futures import ProcessPoolExecutor
O='/dev/shm/t/c/';V='/dev/shm/t/raw/';os.makedirs(O,exist_ok=True)
DG=(0,0,1,1);PB=(.05,0,.90,.90);DS=(.10,.20,.80,.80);RD_=(.13,.14,.86,.86);DA=(.16,.18,.82,.82);JC=(.14,.20,.80,.80);DV=(.15,.06,.70,.70);KP=(.16,0,.82,.82);CP=(0,0,.90,.90);GR=(.05,0,.90,.90)
L=[
('01_01',DS,'la1 .05 1.4;la2 1.6 1.4;la3 3.25 .9;la4 4.3 1.9;la5 6.35 1.2;la6 7.7 2.4;la7 10.3 2;la8 12.5 1.55;la9 14.2 2.6'),
('01alt_03',DS,'lb1 .1 1.6;lb2 1.9 2.2;lb3 5.62 1.85;lb4 7.6 3.2'),('01alt_02',('v',.33),'lc1 7.6 3.9'),('01alt_02',('v',.22),'lc3 18 2.2'),
('02_01',PB,'sa1 .1 3.7;sa2 4 3.65;sa3 11.45 2.8;sa4 14.4 3.1;sa5 20.05 3.65;sa6 23.9 3.65;sa7 27.75 2.9;sa8 30.85 3.1'),
('02_05',PB,'sb1 .1 5.2;sb2 6.45 3.95;sb3 10.6 3.5;sb4 14.25 3.1;sb5 17.5 2.2;sb6 19.9 2.1'),
('02_02',PB,'ma1 .05 1.95;ma2 2.2 5.2;ma3 7.65 5.2'),('02_03',PB,'se1 1.2 2.75;se2 4.15 2.9;se3 7.25 2.8;se4 10.25 1.75'),('02_04',PB,'se5 .1 4.4;se6 4.7 3.8;se7 8.65 2.4'),
('CLIP1',(0,.10,.66,.66),'se8 .9 5'),('CLIP1',PB,'se9 11.5 2.9;sea 19.45 4.9;seb 24.6 1.9;xs1 16.0 .85;xs2 16.98 2.25;xs3 19.4 1.2'),
('03_01',DG,'lu1 5.3 1.9;lu2 7.6 4.1;lu3 14 4.2;lu4 18.4 4.1;lu5 22.7 4.1;lu6 27.1 4.1;lu7 31.4 4.2;lu8 38 5;lua 59.9 2.1;luc 73 1.9;lud 77.2 2.1;lue 83.7 2.1;luf 88.2 2;lug 90.4 1.9;luh 108 5;lui 114.6 5;luj 64.2 2;bgR 90.35 4'),
('04_01',('v',.36),'ba2 5.3 6.1'),('04_01',('v',.30),'ba1 2.2 2.3'),('04_02',('v',.13),'bb1 .1 4.6'),('04_03',DG,'bc1 .68 2.5;bc2 7.5 2.7'),('04alt_03',('v',.25),'bd1 .2 5.2;bd2 6 5'),
('05alt_01',RD_,'ca1 2.7 2.5;ca2 8.6 3.3;ca5 15.7 5;ca6 22.1 4.8;ca7 28.1 5;cac 46.2 3.1;cae 71.1 2.3;caf 73.6 5;cah 83.9 2.5;cai 86.7 3.4;can 102.8 5.2'),
('05alt_02',DA,'da2 22.5 2.4;da3 26.7 3.1;da4 29.9 2.6;da5 37.8 4.8;da7 46.4 3.3;daa 54.9 3.3;dac 61.8 3.3;dad 65.3 1.7'),
('05alt_03',DG,'ea2 39.3 5;ea3 52 4.9;ea4 62.9 3.3;ea5 75 5;ea6 87 5;ea7 28 5;ea8 91.9 3.6'),
('06alt_01',DG,'ga7 476 5'),('07_01',('v',.2),'ha1 15 5;ha2 19 5'),
('08_01',(.12,.05,.80,.80),'fo1 29.2 5.2'),('08_01',(0,0,.88,.88),'fo3 102.2 4'),
('08_02',DG,'ja1 197.6 5;ja2 238.1 5;ja3 361.7 3;ja4 160 5'),
('08_04',JC,'jc1 28 5;jc2 36.8 3.4;jc3 40.3 5;jc4 45.4 3.8;jc5 49.5 5;jc6 58 5'),
('09_01',(.06,.04,.82,.82),'ka1 10.3 5;ka2 15 3.6;ka4 5 4.5;ka5 109 5;ka6 112.5 4.4'),('09_02',(0,0,.82,.82),'kb1 2 5;kb2 23 5;kb3 28.5 5;kb4 34 5;kb5 39 5;kb6 12 5'),
('10_01',DV,'mu1 466 5;mu2 538 5;mu3 610 5;mu4 754 5;mu5 897 5;mu6 969 5;mu7 1113 5;mu8 1256 5;mu9 1328 5;mua 472 5;mub 1615 5;muc 1684 5;mue 1903 5;muf 1974 5'),('10_01',DG,'muz 2115 5'),
('10_02',(.2,.1,.72,.72),'mc1 3.6 2.6'),('10_02',(.1,.13,.78,.78),'mc2 9.2 5;mc3 13 4;mc4 17.6 5'),
('10_03',(.06,.02,.84,.84),'md1 3.8 4.5;md2 56.5 3;md3 28 5;md4 36 5;md5 48 5;md6 66 4;md7 9 5'),
('10alt_02',(.03,.22,.455,.455),'me1 300 5;me2 560 5;me3 936 5;me4 1310 5;me5 1935 5;me6 2310 5;me7 2934 5'),
('12_01',KP,'pa1 60 5;pa2 110 5'),('12_02',KP,'pb1 50 5;pb2 120 5'),
('12alt_01',DG,'va1 .2 5;va4 42 5;va5 48 5;va7 82 5;va8 108 5.3;va9 131 5'),('12alt_02',(.1,.06,.86,.86),'vb1 8 5;vb2 90 5'),
('13_01',DG,'na1 100 5'),('13_01',(.20,.20,.48,.48),'nb1 300 5;nb2 750 5;nb3 1300 5;nb4 1700 5'),
('13_02',(.1,0,.78,.78),'oa7 112 5'),('13_02',DG,'oa2 140 5;oa3 160 5;oa4 180 5'),
('15_01',DG,'qa1 18 5;qa2 24 5;qa3 30 4.5'),('15_02',(.26,.10,.66,.66),'qb1 78 5;qb2 84 5;qb3 90 5.2'),('15_02',(.25,0,.61,.61),'qb4 50 5;qb5 60 5'),
('16_01',CP,'ra1 3 5;ra2 13.2 3;ra3 16.5 4.5'),('17_01',(.1,.04,.66,.66),'sc1 100 5;sc2 240 5'),
('17_02',CP,'sd1 1.05 3.95;sd2 8.9 3.7;sd3 46.5 3.6;sd4 54 4;sd5 12.8 3.5'),('17_03',CP,'sf1 1 5;sf2 7.2 3.6;sf3 14 3.5;sf4 40.8 3.7'),
('18_03','pb','ta1 20 5.2;ta2 60 5'),('18alt_01',DG,'ua1 .3 5;ua2 5.5 5;ua3 57 4.8;ua6 62 3.9'),('18alt_02',(.14,.17,.8,.8),'wa1 18.3 3;wa2 61 3.1'),
('19_02',DG,'xa1 .5 5;xa2 10 5;xa3 16 5;xa4 22 5;xa5 40 5;xa6 46 5;xa8 34 5'),
('19alt_01',GR,'ya1 80 5;ya2 125.5 5;ya3 150 5;ya4 160 5.3;ya5 176 5;ya7 138 5'),
('19alt_01',(0,0,.80,.80),'ya6 60 5'),('19alt_02',DG,'za1 24 5;za3 59 5;za4 9 5;za5 32 4.6'),('19alt_03',DG,'zb1 104.1 5;zb2 108 5;zb3 112.5 5;zb4 117.4 4.1;zb5 60 5;zb6 65 5;zb7 69 4'),
('20_01',('v',.1),'tr1 .1 4.8'),('20_02',('v',.10),'tr3 6.6 5'),('21_01',('v',.35),'od1 26.9 3.4'),('23_01','pb','rf1 4.3 4;rf2 9.5 5'),
('25_01',(.1,.08,.88,.88),'wz1 40 5;wz2 46 5;wz3 52 5;wz4 28 5;bgB 38 8'),('25_02',(.1,.08,.88,.88),'wy1 12 5;wy2 17 5;wy3 21 5;bgA 14 11;bgC 14 11'),('25_03',(.1,.1,.88,.88),'wx1 13.5 3;wx3 20 5'),
('CLIP6',DG,'tp1 1.5 5;tp2 4.9 4.9;xt1 8.42 1.4;xt2 9.95 2.95'),('CLIP3',(.18,0,.80,.80),'xr1 8.1 4.5'),
('CLIP4',(.61,.13,.38,.38),'xp1 9.3 4.6'),('CLIP4',(.12,.22,.62,.62),'pu1 31 5;pu2 39 5'),('CLIP5b',(0,0,.84,.84),'xz1 5.4 7'),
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
    vf=f'crop={int(w*cw/2)*2}:{int(h*ch/2)*2}:{int(w*x/2)*2}:{int(h*y/2)*2},scale=1920:1080:force_original_aspect_ratio=increase:flags=lanczos,crop=1920:1080,fps=30,setsar=1'+(',eq=gamma=1.35' if n[:2] in('ua','sb','se','bc','od') else ',eq=gamma=1.55:contrast=1.08' if n[:2] in('wz','wy','wx','qa','ea') else ',eq=gamma=1.7' if n in('ca5','ca6','ca7','cac') else '')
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
