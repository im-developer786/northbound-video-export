"""cut17.py [names...] : cuts every shot to 1920x1080 30 fps, crops logos and subtitles away; stills become short clips"""
import subprocess,os,sys,glob,numpy as np,cv2
from concurrent.futures import ProcessPoolExecutor
O='/dev/shm/f/c/';V='/dev/shm/f/raw/';os.makedirs(O,exist_ok=True)
DG=(0,0,1,1);CB=(0,.07,.855,.855);KM=(0,.18,.82,.82);GI=(0,.15,.82,.82);OT=(.15,.12,.85,.85);TA=(0,.10,.74,.74);RS=(.12,.14,.70,.70);KD=(0,.17,.83,.83);LZ=(.04,.20,.80,.80);MD=(0,.12,.86,.86)
FC=(.10,0,.80,.80);MO=(.20,.06,.62,.62);MQ=(.03,.16,.78,.78);PH=('p',.345,0,.31,1)
L=[
('CLIP1',FC,'mk1 2.03 2.1;mk5 10.55 1.9;xm1 2.02 2.15;xm5 10.5 1.95'),('CLIP1',('p',.275,.10,.445,.70),'mk2 4.2 2.95;xm2 4.17 3.03'),('CLIP1',('p',.405,.07,.215,.72),'mk3 7.25 .9;mk4 8.23 2.2;xm3 7.2 1;xm4 8.2 2.3'),('CLIP1',(.05,.05,.86,.86),'ki1 .05 1.9'),
('01_01',(.02,.05,.92,.92),'rw1 0 1.48'),('01_02',(.25,.0,.70,.70),'bk1 .7 2.9'),('01_03',(.05,.12,.80,.80),'bk2 .05 .85;bk3 .95 .8'),('01_04',(.52,.30,.46,.46),'bk4 .05 2.9'),
('02_02',DG,'ia1 2.5 5;ia2 8 4.5;ia3 12.8 4;ia4 20.5 4.5;ia5 30.5 5;ia6 39 4.5;ia7 47 3.5;ia8 53.5 5'),
('02_01',DG,'ib1 1 5;ib2 21 5;ib3 42 5;ib4 63 5;ib5 77 5;ib6 105 5;ib7 128 5;ib8 138 5'),('02_03',DG,'ic1 47 5;ic2 72 5;ic3 84 5;ic4 108 5;ic5 131 5;ic6 156 5;ic7 192 5;ic8 204 5;ic9 214 5'),
('03_03',DG,'dr1 29.2 3;dr2 43.1 2.2;dr3 58.6 2.6;dr4 61.5 3.8;dr5 79.4 2.9;dr6 107.4 3.5;dr7 118.9 2.9;dr8 191.7 4.3;dr9 207.6 3;dra 215.6 5;drb 240.5 5;drc 245 4.2'),('03_02',DG,'ds1 73.9 2;ds2 163.3 4.6'),('03_01',DG,'dt1 78.6 5;dt2 119 5'),
('04b',DG,'ra1 28.7 2.8;ra2 31.65 2;ra3 53 3;ra4 56.2 2.4;ra5 58.8 2.8;ra6 65.6 2.5;ra7 68.3 2.7;ra8 73.7 2.9;ra9 81.6 2.8;rab 84.5 2.5;rac 93.7 3.4;rad 97.3 2.6;rae 100.1 3.5;raf 103.8 3;rag 107 3.4;rah 114 2.8;rai 117 3.1;raj 120.3 3.1'),
('04c',GI,'rb1 .1 4.5;rb2 4.8 3.7;rb3 8.7 3.1;rb4 12 2.9;rb5 15 2.5;rb6 33.9 2.7;rb7 36.7 3;rb8 39.9 4.6;rb9 69 5'),('04d',OT,'rc1 28.5 3;rc2 31.7 3.8;rc3 35.6 2.6;rc4 58.1 3.4;rc5 61.7 2.4;rc6 64.3 2.7;rc7 70.5 2.8;rc8 104.5 4.4;rc9 109.1 4.2;rcb 113.5 3.7;rcc 117.35 2.8'),
('16_01',TA,'ta1 4.05 4;ta2 8.25 1.3;ta3 54.2 2.3;ta4 15.9 2.8;ta5 .1 3.8'),('16_02',DG,'tb1 1.2 .95;tb2 2.2 .95;tb3 3.25 1.75;tb4 6.8 3.3;tb5 10.3 2.65;tb6 13.1 2.4;tb7 15.7 3.2;tb8 23.1 1.75;tb9 26.2 1.4;tba 27.7 2.2'),
('16_03',DG,'tc1 115.9 2.4;tc2 124.6 4.2;tc3 129 2.5;tc4 137.5 3.3;tc5 159.2 5;tc6 171.9 5;tc7 177 2.7;tc8 184.4 2.7;tc9 187.2 3.3;tca 190.7 4.6;tcb 195.5 3.7;tcc 199.4 2.7'),
('09_frolov_cbc',CB,'fs1 .1 3.1;ff1 3.4 5;ff2 112 5;fm1 9.5 5;fc1 17.5 3;fc2 20.6 4.4;fz1 27.5 5;fz2 35.8 3.7;fr1 39.7 5;fr2 46 5;fr3 53.3 5;fr4 59.7 4;fr5 84.5 5;fr6 90 5;fr7 98 5;fr8 103.5 5;fh1 64 5'),
('11_02',DG,'sv1 50 3.65;sv2 79.3 5;sv3 208.2 5;sv4 296.2 5;sv5 226 2.3;xg1 487.95 2.6;xg2 140 4.9;sb1 74 3.9;sb2 145.65 4.3;sb3 228.45 2.6;sb4 204.5 3.2;sb5 293.2 2.6'),('11_01',DG,'sw1 93.2 3.2'),
('21_02',DG,'md1 6.3 5;md2 20.1 5;md3 26.6 5;md4 33 5;md5 79 5;md6 164.9 5;md7 172.4 5'),('21_03',DG,'mb1 14 5;mb2 25.5 5;mb3 31 5;mb4 4 5'),
('21_01',DG,'kr1 .3 5;kr2 13 5;kr3 24 5;kr4 36 5;kr5 48 5;kr6 60 5;kr7 72 5;kr8 84 5;kr9 96 5;kra 109 5'),
('20_02',KD,'ga1 73.1 4.2;ga2 77.6 3.2;ga3 81.1 4.8;ga4 86.2 4.4;ga5 127.5 3;ga6 130.7 3.4'),('20_03',LZ,'gb1 4.1 4.7;gb2 26 3.3;gb3 50.7 3.3;gb4 59.7 3.6;gb5 63.5 2.9;gb6 68.7 3.7'),('20_01',KD,'gc1 48.3 2.4;gc2 101.8 4;gc3 32.5 3.3'),
('14_01',MD,'da1 4.95 2.7;da2 7.9 2;da3 10.1 3.7;da4 14 5;da5 29.7 2.7'),('14_02',MD,'db1 4.8 2.2;db2 8.5 5;db3 20.7 2;db4 25.1 4.4'),
('12_01',RS,'pa1 .1 4.6;pa2 4.9 2.8;pa3 13.4 2.35'),('12_03',DG,'pb1 1 5;pb2 7.1 4.1;pb3 11.4 3.7;pb4 15.4 5;pb5 32.8 2.6;pb6 35.6 2.6;pb7 38.5 2.9'),
('13_02b',('v',.33),'ba1 14.5 4.5;ba2 20 4.5;ba3 25 3;ba4 47 4;ba5 62 4.5;ba6 68 4;ba7 75 4;ba8 80 3.5;ba9 86 4;baa 95 3.1;bab 104 4;bac 109 4;bad 120 3;bae 124 3;baf 135 4'),
('13_03',KM,'bb1 8 4;bb2 12 3.4;bb3 21.2 4.4;bb4 25.6 4;bb5 30 2.5;bb6 34.5 3;bb7 85 4.6;bb8 151 5;bb9 157 4;bba 396 5;bbb 403 5;bbc 410 5;bbd 417 5;bbe 424 5'),
('05_donetsk_mayak_market',DG,'ma1 78 5;ma2 118 5;ma3 160 5;ma4 280 5;ma5 318 5;ma6 351 5;ma7 398 5;ma8 555 5;ma9 588 5;maa 620 5;mab 655 5;mac 680 5;mad 688 5;mae 719 5;maf 760 5;mag 838 5;mah 878 5;mai 48 5'),
('05_donetsk_mayak_flea',DG,'mc1 202 5;mc2 242 5;mc3 265 5;mc4 305 5;mc5 349 5;mc6 391 5;mc7 432 5;mc8 454 5;mc9 474 4;mca 495 5;mcb 517 5;mcc 538 5'),
('17_01',DG,'aa1 0 2.4;aa2 2.2 5;aa3 7.3 5;aa4 14 2.2'),('17_02',DG,'ab1 .2 5;ab2 5.4 4;ab3 10.2 2.2;ab4 12.4 3.3'),('17_03',('v',.40),'ac1 0 2.4;ac2 2.5 5;ac3 11.2 2.5'),
('22_01',('v',.36),'ha1 0 1.83;ha2 2.5 2.2'),('22_02',DG,'hb1 0 4;hb2 4 3.9'),('22_03',('v',.25),'hc1 0 2.35'),
('w18a',DG,'ca1 120 5;ca2 310 5;ca3 354 5;ca4 1 5'),('w18b',DG,'cb1 105 4;cb2 74 4;cb3 350 5'),('w18c',DG,'cc1 209 5;cc2 324 5;cc3 439 5;cc4 900 5;cc5 554 5'),
('19_01',DG,'po1 15 4.2;po2 70 5;po3 5 3.5;po4 75 4;po5 30 4'),('19_02',DG,'pp1 47 5;pp2 56 4;pp3 128 5;pp4 180 5;pp5 100 4'),('19_03',DG,'pq1 36 4;pq2 234 4'),
('TF17_CLIP3',PH,'sp1 2.3 5;sp2 8.6 3.4;sp3 18.5 5;sp4 30 4;xs1 26.4 3.5;xs2 34.5 2.85'),('TF17_CLIP4b',('p',.205,0,.57,1),'sf1 .1 3.5'),('TF17_CLIP4b',('p',.35,0,.315,1),'sf2 3.85 5;sf3 18.75 1.7'),
('TF17_CLIP4_',MO,'xl1 4.05 5.3'),('TF17_CLIP4b',MO,'le1 11.1 5'),('TF17_CLIP4c',MO,'le2 .2 5;le3 11 5;le4 15.5 4.2'),
('08_verstka',(.07,.13,.84,.84),'ve1 91.4 5;ve2 104 5;ve3 112.2 5'),
('CLIP5',DG,'xv1 19.55 3.2;sv6 17 2.4'),('CLIP5',('p',.50,0,.50,1),'xv2 22.8 2.25'),
]
ST=[('pr1','10_main_military_prosecutor_office_moscow_kholzunova14','f'),('pr2','10_main_military_prosecutor_office_moscow_kholzunova16','f'),('by1','07_','f')]
def probe(f):return list(map(int,subprocess.run(['ffprobe','-v','error','-select_streams','v:0','-show_entries','stream=width,height','-of','csv=p=0',f],capture_output=True,text=True).stdout.strip().strip(',').split(',')[:2]))
ENC=['-c:v','libx264','-preset','veryfast','-crf','17','-g','30','-pix_fmt','yuv420p','-threads','1','-color_range','tv','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709']
def go(j):
    src,cr,n,s,d=j;f=glob.glob(V+src+'*')[0];w,h=probe(f)
    if cr is None:x,y,cw,ch=0,0,1,1
    elif cr[0]=='v':x,y,cw=0,cr[1],1;ch=w*9/16/h
    elif cr=='pb' or cr[0]=='p':x,y,cw,ch=(0,0,1,1) if cr=='pb' else cr[1:]
    else:x,y,cw,ch=cr
    vf=f'crop={int(w*cw/2)*2}:{int(h*ch/2)*2}:{int(w*x/2)*2}:{int(h*y/2)*2},scale=1920:1080:force_original_aspect_ratio=increase:flags=lanczos,crop=1920:1080,fps=30,setsar=1'+(',eq=gamma=1.5:contrast=1.05' if n[:2]=='ba' or n=='sf2' else ',eq=gamma=1.4' if n[:2]=='tc' else ',eq=gamma=1.25' if n[:2]=='bb' else '')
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
