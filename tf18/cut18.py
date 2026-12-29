"""cut18.py [names...] : cuts every shot to 1920x1080 30 fps, crops logos and subtitles away; stills become short clips"""
import subprocess,os,sys,glob,numpy as np,cv2
from concurrent.futures import ProcessPoolExecutor
O='/dev/shm/t/c/';V='/dev/shm/t/raw/';os.makedirs(O,exist_ok=True)
DG=(0,0,1,1);AG=(0,.14,.86,.86);BB=(0,.11,.89,.89);MV=(0,.14,.85,.85);OB=(.20,0,.80,.80);EU=(0,.09,.89,.89);SH_=(.06,.12,.87,.87);HS=(.07,0,.86,.86);GN=(.06,.05,.76,.76);GP=(0,.14,.85,.85);CP1=('p',.34,.06,.305,.64)
L=[
('CLIP1',CP1,'xa1 .85 8.1;cl1 2.75 2.55;cl2 6.3 2.5'),('CLIP2',DG,'xc1 3.1 5.05'),('16b_01',(.10,.04,.80,.80),'xg1 43.55 5.7'),('CLIP3a',(.36,0,.60,.60),'xp1 11.4 4.55'),('CLIP3b',(.42,0,.54,.54),'xq1 4.35 3.95'),
('alt02_01',AG,'na1 .2 4.8;na2 5.2 4.5;na3 10.6 4.4;na4 15.4 4.7;na5 20.5 5;na6 29.5 3.5;na7 33.3 5;na8 38.5 4.5;na9 43.2 4;nb1 55.3 4.8;nb2 60.5 4.4;nb3 65.3 5;nb4 70.5 4.3;nb5 75.1 5;nb6 95 4.8;nb8 104.8 4.6;nb9 110 5;nba 117 5;nbb 122.2 5'),
('01a_01',(0,.12,.86,.86),'cv1 10.4 4.5;cv0 1 5'),('01a_02',('v',.14),'ff1 .1 2.6;ff2 2.8 2.7'),('01alt_01',('v',.055),'er1 .2 5;er2 5.5 5;er3 11 5;xa2 12.5 3.2'),('01alt_02','pb','ec1 3 4.5;ec2 9 5;ec4 21.5 5'),('01alt_03','pb','ed1 30 4.5;ed2 35 5;ed3 20 5;ed4 43 4.5'),
('02_01',BB,'bb2 22.7 3.9;bb3 26.7 3.5;bb4 41.7 4.8;bb5 46.8 4.1;bb6 107.3 1.9;bk1 62.8 4.5'),
('02_02',('v',.25),'vb1 0 2.35;vb2 2.5 2.4;vb3 10.4 1.85;vb4 12.4 1.7;vb5 14.2 2.2;vb6 20.5 2.1;vb7 22.8 1.85;vb8 18.1 2.2'),
('04_01',DG,'ca1 45 5;ca2 352 5;ca3 359 5;ca4 366 5;ca5 373 5;ca6 380 5;ca8 109 5;ca9 116 5;caa 82 5;cab 411 5;cac 279 5'),('04_02',(.08,.10,.90,.90),'cb1 100 5;cb2 106 5;cb3 114 5;cb4 45.5 5'),('alt04_01',DG,'cc1 88 5;cc2 94 5;cc3 45 5;cc4 22 5'),
('06_02',MV,'fa1 .1 2.8;fa3 5.9 3.1;fa4 13.3 4.8;fa5 31.2 3.6;fa7 37.8 2.9;fa8 46.5 3.1;fa9 52.8 2.9;faa 100.8 3;fac 124.3 3.2;fad 127.8 5;faf 166.9 5;faj 208.2 5;fal 274.9 3.3;fam 278.5 4.6;fan 300.5 3.3;fai 214.6 5'),
('06_03',OB,'fb1 30 5;fb2 37.1 3.1;fb3 62.5 4.8;fb7 107.3 4.1;fba 133.6 5;fbc 146.7 2.95;fbd 151.8 4.3;fbf 158.8 4;fbg 166.4 2.6;fbh 171.9 5;fbl 198.5 4.1;fbm 207.3 4.8;fbo 216 3.9;fbq 224.6 2.1'),
('06_04',AG,'fc4 100 5;fc5 108 5;fc9 226 5;fca 254.4 5;fce 418.6 5;fcg 454 5;fch 460 5'),
('08_01',EU,'pa1 .1 4.7;pa2 5 4.3;pa3 17 2.9;pa4 20.1 5;pa5 25.9 5;pa6 41.3 5;pa7 46.4 4.2;pa8 76 4;pa9 97.2 4;paa 110.3 4;pab 114.5 5;pac 119.6 4.6;pad 142.4 5;pae 148 5;paf 166.4 5;pag 180.5 5;pah 200.95 3.4;pai 206 5;paj 211.5 5;pak 219.1 5;pal 224.3 5'),
('08_05',SH_,'pb1 .2 5;pb2 5.5 5;pb3 25 5;pb4 31 5;pb6 59 5;pb7 64 5;pb8 71 4.5;pb9 76 5;pba 92 3.5;pbb 96.5 5;pbc 105 5;pbd 113 4.5'),
('09_01',(0,.04,.96,.96),'ga1 .1 5;ga2 5.2 3.3;ga3 23.2 4.9'),('09_02',('v',.28),'gb1 .2 4'),
('10_01',('p',.316,0,.368,1),'oa1 .2 5;oa2 5.5 5'),('10alt_01',('v',.12),'ob1 .1 2.2;ob2 10.3 5;ob3 35.75 4;ob4 40 5;ob5 45.2 4;ob6 49.4 5'),('10alt_02','pb','oc1 .2 3.8;oc2 5.3 3.4;oc3 8.9 1.6'),('10alt_03',DG,'od1 .1 5;od2 5.3 5;od3 10.4 3.4'),('10alt_04',('v',.22),'oe1 1 5;oe2 9 5'),('10alt_05',DG,'og1 .2 5'),
('11_02',DG,'ta1 .5 5;ta2 9 5'),('11_03',DG,'tb1 3.7 3.4;tb2 7.3 3.1;tb3 17.2 3.1;tb4 20.5 3.2;tb5 37.2 3;tb6 43.8 4.5'),
('12_01',HS,'ra1 121.9 4.2;ra2 148.7 5;ra3 182.4 5;ra4 188.2 2.5;ra5 203.8 2.5;ra6 212.9 5;ra7 219 5;ra8 224.5 5'),
('13_02',DG,'ma1 .5 5;ma2 8 5;ma3 15 5;ma4 154.2 5;ma5 219.1 5;mb1 40 5;mb2 100 5'),('13_01',DG,'mc1 30 5;mc2 110 5'),
('13alt_01',DG,'bo1 .1 4.7;bo2 10.5 4.2;bo3 15 3.3;bo5 37.9 3.4;bo7 47.4 3;bo8 50.7 2.4;boa 61.2 3.3;boc 68.5 3'),
('14_03',DG,'sv1 26 4.7;sv2 40.5 5;sv3 110 5;sv4 135 5;sv5 175.3 5'),('14_02',DG,'sw1 16.2 3.4;sw2 30.5 5'),
('15_01',GN,'mi1 385 5;mi2 455 5;mi3 590 5;mi4 1010 5;mi5 240 5;ge2 800 5'),('16_01',DG,'za1 .1 3.8;za3 28.4 3.3;za4 32 5'),('16_02',DG,'zd1 30 5;zd2 200 5;zd3 330 5;zd5 430 5;ze1 480 5;ze2 510 5'),
('16e_01',GP,'gp1 48.5 3.6;gp2 52.4 3.5;gp4 72.4 3.2;gp7 96.2 5;gpa 129 5;gpc 143.8 5'),
('17_01',DG,'ea1 59.8 4.8;ea2 64.9 5;ea3 74.3 5;ea5 85 5;ea6 100 5;ea9 31 5'),('17_03',(.14,.15,.70,.70),'eu1 46 5;eu2 51.2 5'),
('20_01',DG,'pt1 72.6 4.8;pt2 81.9 4.05;pt3 90.3 5;pt4 140.2 3.5;pt5 144 5'),('20_02',DG,'pu1 .1 2.3;pu2 2.6 3;pu5 70.75 4'),('20_03',(.08,.10,.90,.90),'pw1 .1 5;pw2 15.8 2.8;pw3 18.8 3.4;pw4 25.3 3.4;pwa 99 5;pwb 104.5 5'),
('21_01',DG,'us1 .2 5;us2 37.4 5;us3 143.2 5;us4 152.5 5'),('21_02',DG,'ut1 42 5;ut2 50 5'),
('22_01',DG,'ni1 2 5;ni2 30 5;ni3 60 5;ni4 100 5;ni5 160 5'),('22_02',DG,'sn1 20 5;sn2 140 5;sn3 165 5;sn4 96 5'),('22_03',DG,'se1 36 5;se2 98 5;se3 117 5;se4 160 5'),
('23_01',(.08,0,.838,1),'sa1 14 5;sa3 84 5'),('23_02',(.15,0,.80,.80),'sb1 150 5;sb2 170 5'),('23_02',(.04,0,.80,.80),'sb5 300 5;sb6 318 5;sb7 336 5'),('23_03',DG,'sc1 52 5;sc3 80 5;sc6 28 5'),
('24_01',(0,.14,.86,.86),'da1 .15 .8;da2 1.15 1.35;da3 5.25 .85;da4 6.3 3'),('24_03',DG,'db1 .45 1;db2 1.55 .8;db3 6 1.95'),('24_02',('p',.345,0,.31,1),'dc1 3.1 3.1;dc2 .2 2.6'),
('16d_01',('p',.333,0,.334,1),'sx1 4.5 4;sx2 .3 4.2;sx3 13 5'),
('tf17_21_01',DG,'kr1 24 5;kr2 36 5;kr3 44 5;kr4 56 5;kr5 70 5'),('tf17_21_02',DG,'vp1 40 5;vp2 97 5;vp3 149.6 5'),
]
ST=[('st1','11_01','f'),('st2','16c_01','f'),('st3','16c_02','f'),('al1','19_01','f'),('al2','19_02','f'),('al3','19_03','f')]
def probe(f):return list(map(int,subprocess.run(['ffprobe','-v','error','-select_streams','v:0','-show_entries','stream=width,height','-of','csv=p=0',f],capture_output=True,text=True).stdout.strip().strip(',').split(',')[:2]))
ENC=['-c:v','libx264','-preset','veryfast','-crf','17','-g','30','-pix_fmt','yuv420p','-threads','1','-color_range','tv','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709']
def go(j):
    src,cr,n,s,d=j;f=glob.glob(V+src+'*')[0];w,h=probe(f)
    if cr is None:x,y,cw,ch=0,0,1,1
    elif cr[0]=='v':x,y,cw=0,cr[1],1;ch=w*9/16/h
    elif cr=='pb' or cr[0]=='p':x,y,cw,ch=(0,0,1,1) if cr=='pb' else cr[1:]
    else:x,y,cw,ch=cr
    vf=f'crop={int(w*cw/2)*2}:{int(h*ch/2)*2}:{int(w*x/2)*2}:{int(h*y/2)*2},scale=1920:1080:force_original_aspect_ratio=increase:flags=lanczos,crop=1920:1080,fps=30,setsar=1'+(',eq=gamma=1.3' if n[:2] in('ob','us') else ',eq=gamma=1.7' if n=='cl2' else '')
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
