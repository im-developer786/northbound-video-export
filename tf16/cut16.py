"""cut15.py [names...] : cuts every shot to 1920x1080 30 fps, crops logos and subtitles away; stills become short clips"""
import subprocess,os,sys,glob,numpy as np,cv2
from concurrent.futures import ProcessPoolExecutor
O='/dev/shm/f/c/';V='/dev/shm/f/raw/';os.makedirs(O,exist_ok=True)
DG=(0,0,1,1);PO=(0,.12,.88,.88);WP=(0,.18,.82,.82);FA=(.03,.10,.86,.86);PB=(.02,.12,.86,.86);RE=(.17,.115,.595,.595);BE=(.02,.15,.85,.85);PZ=(0,.13,.87,.87);AF=(.12,.02,.70,.70);SU=(.10,.03,.80,.80);BU=(.125,.13,.74,.74);KP=(0,.06,.9,.9)
L=[
('p3_02x_02',(0,.10,.90,.90),'hs1 0 5;hs2 5.6 6'),('p3_02x_03',(.0,.06,.82,.94),'ya1 3.7 5.2'),('p3_01c',RE,'sd1 3.3 3;sd2 6.4 4'),('p3_01d',RE,'st1 0 3.7'),
('p1_02_polsat',PO,'pb1 26.4 3.6;pb2 53.2 3.2;pb3 56.8 2.3;pb4 64.2 2.9;pb5 67.5 3;pb6 76.1 1.7;pb7 86.9 2.2;pb8 91.3 1.8;pb9 101.8 1.7;pba 103.8 2.7;pbb 109 2.9;pbc 140.8 3.6;pbd 144.9 2.1;pbe 147.3 2.8;pbf 170.6 5;pbg 185.2 3.6;pbh 189.2 3.5;pbi 193.1 3.7;pbj 45.9 1.2;pbk 134.6 1.6;pbl 181.4 3.4;pbm 89.5 1.5'),
('p1_02_wp',WP,'wm1 213 5;wm2 226 5;wm3 246 5;wm4 256 5;wm5 262 5;wm6 273 5;wm7 281 5;wm8 292 5;wm9 234 5;wma 201.4 2.6;wk1 94 5;wk2 122 5;wk3 132 5;wk4 141 5;wk5 184 5;wo1 317.6 4.8;wo2 330.6 4;wo3 335 4.2;wo4 344.8 2.5;wo5 347.5 4;wo6 351.8 3.6;wo7 355.7 3.1'),
('p1_08b',FA,'fk1 10.1 4.6;fk2 15.1 4.6;fk3 50.1 5;fk4 61 5;fk5 67 5;fk6 102.1 4.1;fk7 106.6 4.6;fk8 111.6 5;fk9 137.1 4.6;fka 142.1 5;fkb 148.3 4.6;fkc 93.6 5;fkd 28 5;fke 327.8 5;fkf 230.9 5;fkg 236 4;fkh 82.9 5;fki 100.2 1.6'),
('p3_08b',PB,'iw1 23.7 2.3;iw2 37.75 1.8;iw3 39.6 1.5;iw4 41.4 1.9;iw5 43.6 2.2;iw6 51.85 3.5;iw7 55.9 1.6;iw8 59.8 1.9;iw9 61.9 1.9;iwa 64.1 1;iwb 74.2 2.3;iwc 76.7 1.3;iwd 78.3 3.3;iwe 82 3.3;iwf 85.6 4.9;iwg 135 6.4;iwh 141.8 1.5;iwi 143.6 2.8;iwj 146.8 1.8;iwk 149.1 5;iwl 122.8 1.5;iwm 124.6 2.1;iwn 57.9 1.6;iwo 120.7 1.6'),
('p7_08_01',PO,'dw1 .1 4.2;dw2 5 5;dw3 24.6 3.2'),('p7_08_02',PO,'dw4 4.1 5;dw5 .1 3.7'),
('p1_10_',DG,'ap1 5.5 1.9;ap2 9 2.6;ap3 11.8 1.7;ap4 13.7 1.5;ap5 15.5 1.8;ap6 17.6 2.2;ap7 20.1 1.8;ap8 .2 1.2;ap9 4.1 1.3;apa 8.3 2.1'),('p1_10b',('p',.10,.125,.80,.75),'am1 26.2 4;am2 30.6 3;am3 16.2 3'),
('p1_04_02','pb','zs1 10 5.4;zs2 14 5'),('p1_04_01','pb','rs1 1 5;rs2 12 5;rs3 25.4 4'),
('p3_03_01',DG,'mz1 3 4.4;mz2 20.8 5;mz3 30 5;mz4 38 5;mz5 73 3.4;mz6 82 4'),
('p3_05_02',DG,'mc1 95.2 4.5;mc2 133.4 2.6;mc3 139.2 3.1;mc4 129.9 2.9;mc5 168.8 1.3;mc6 171.6 2.3;mc7 176.9 2.7;mc8 118.6 1.6;mc9 120.6 2.8;mca 105.7 1.4;mcb 79 4;mcc 166.6 1.7;mcd 163.9 2.4;mce 116.2 2'),
('p3_06_02',KP,'cb1 8 5;cb2 48 5;cb3 190.5 5;cb4 200 5;cb5 64 4;cb6 216 4'),
('p7_06_01',KP,'cd1 14 5;cd2 62 5;cd3 86 5;cd4 180 5;cd5 218 5;cd6 230 5;cd7 242 5;cd8 296 5;cd9 316 5;cda 344 5;cdb 362 5;cdc 374 5;cdd 386 5;cde 410 5;cdf 272 5;cdg 446 5;cdh 150 5;cdi 40 5'),
('p3_11_01',DG,'pz1 .1 3.6;pz2 4 5;pz3 9.6 5;pz4 15.9 5;pz5 24 5;pz6 47.2 5;pz7 58.2 4'),('p3_11_02',DG,'gy1 1.5 5;gy2 9.2 5;gy3 16 5;gy4 23.2 5;gy5 35 5'),
('p3_12_',BE,'bb1 6 4;bb2 80 4;bb3 99.5 3.9;bb4 104 5;bb5 114.9 5;bb6 45 2.4;bb7 72 4'),('p3_12b_02',('v',.17),'bc1 1 5'),
('p4_13_03',BE,'bp1 38 2.3;bp2 40.8 2;bp3 93.6 4;bp4 66.8 4;bp5 89.9 3;bp6 .1 3'),('p7_13_01',BE,'bg1 11.1 2.7;bg2 19 1.8;bg3 121.6 2.4;bg4 32.4 1.4'),
('p8_13x_01',BE,'bi1 34.9 1.8;bi2 37 2;bi3 39.9 1.08;bi4 47.75 2.7;bi5 50.8 2.8;bi6 53.8 2.7;bi7 56.7 2.7;bi8 62.4 3.1;bi9 22.3 1.5;bia 24 1.3;bib 71.8 2.2;bic 17.8 2.6'),
('p8_13x_02',BE,'bm1 14.9 3;bm2 18.3 1.6;bm3 20.2 2.8;bm4 25.4 1.8;bm5 27.7 2.1;bm6 31.9 1.6;bm7 35.8 2.8;bm8 39.2 2;bm9 45 3;bma 64.2 3;bmb 67.8 2.8;bmc 23.3 1.8;bmd 70.6 4'),('p8_13x_03',BE,'bn1 74 3;bn2 60 4;bn3 84 5'),
('p9_18x_03',PZ,'dl2 14.6 2.2;dl3 36.3 2.3;dl4 43.5 4.4;dl5 48.3 4.6;dl6 53.1 4.5;dl7 57.8 4.5;dl8 62.6 4.7;dl9 72.3 3.3;dla 16.9 2.3;dlb 96.7 2;dlc 28.75 1.74;dld 12.1 2.2;dle 82 5;dlf 19.3 4.6'),
('p4_15_02',('v',.33),'sc1 1 5'),
('p4_17_02',(.10,0,.84,.84),'to1 .2 5;to2 6.6 4;to3 58.6 5;to4 77 4.5;to5 100 4;to6 125 5;to7 32.7 4;to8 15.3 4'),('p8_17_03',DG,'ug1 .5 5;ug2 10.8 5;ug3 36.9 5;ug4 79.0 1.9;ug5 107 5;ug6 116.6 5;ug7 174.8 4.03;ug8 184.4 3;ug9 66.9 4;uga 16.7 3'),
('p4_18_01',AF,'fp1 9 4.4;fp2 103 3.7;fp3 69.4 3.9;fp4 73.9 4.7;fp5 122.7 3.9'),('p4_18_02',(.10,.12,.86,.86),'fd1 96 5;fd2 120 4;fd3 4 3'),
('p9_18x_02',SU,'ft1 27 5;ft2 46.8 4;ft3 63.7 2.6;ft4 126.4 2.9;ft5 69.8 2.2;ft6 75.9 2.7'),
('p9_19a',(.0,.12,.80,.80),'fj1 28.8 2.2;fj2 120.8 3.8;fj3 129.7 5;fj4 81.4 2.7;fj5 109.3 5;fj6 49.9 1.6;fj7 134 3.5'),
('p9_19b',DG,'nj1 10.2 5;nj2 28.7 5;nj3 40.1 5;nj4 46.1 5;nj5 72.4 3.8;nj6 76.5 3.5;nj7 85.3 5;nj8 60.9 5;nj9 95.8 4.6;nja .2 2.4;njb 23.8 4.4'),
('p9_22_01',(.02,.14,.84,.84),'pt1 11.72 2.92;pt2 17.7 3;pt3 51.9 3.4;pt4 27.6 2.4'),('p9_22_02',BU,'rv1 6 5;rv2 14.9 4;rv3 23.8 4.2;rv4 28.4 4.2;rv5 46.2 4.3;rv6 51 5;rv7 64.3 4.1;rv8 86.8 4.2;rv9 100.4 4.2;rva 104.8 4.2;rvb 19.2 4;rvc 77.9 4'),
('p9_CLIP5',(.02,.10,.80,.80),'ki1 .2 5;ki2 5.4 4.6'),('p9_CLIP3',(.08,.12,.72,.72),'pe1 .1 2.6'),
('p8_16',DG,'ce1 7.6 4;ce2 35 5;ce3 40.2 3.4;ce4 64 3.6;ce5 73.5 4;ce6 110 4.4;ce7 119.4 5;ce8 125 4;ce9 133 4;cea 175 4;ceb 185 4;cec 188.8 4;ced 205 5;cee 210.4 4;cef 255 4;ceg 149 4;ceh 218 4;cei 137.5 4'),
('p6a',(0,.14,.86,.86),'in1 60 3;in2 66 4.5;in3 71 3;in4 84 4.5;in5 177 4;in6 152 4.6;in7 160 5;in8 312 5;in9 209 5;ina 248 5;inb 172 3;inc 288 2.6;ind 332 4;ine 32.4 4;inf 36.5 4.5;ing 264 4;inh 186 4;ini 254 4'),('p6b',(0,.14,.86,.86),'mn1 2 5;mn2 31 5'),('p6d',(0,.14,.86,.86),'mn3 26 5;mn4 62 5'),
('p10_07_01',DG,'kz1 1 5;kz2 13 5;kz3 97 5;kz4 145 5;kz5 157 5;kz6 121 5;kz7 25 5;kz8 169 4'),('p10_07_02',DG,'kw1 31 5;kw2 111 5;kw3 121 5;kw4 81 4.5;kw5 61 5;kw6 251 5'),('p10_19c',DG,'pf1 32 4.6;pf2 329 4;pf3 208.6 5;pf4 232 5;pf5 376.6 5;pf6 184 4'),
('p1_02_wp',WP,'xk1 156.8 3.9;xm1 303.35 5.3'),('p1_02_polsat',(.17,.02,.66,.66),'xk2 111.95 7.15'),('p9_CLIP4',(.04,.10,.84,.84),'xt1 4.3 4.5'),('p9_CLIP3',(.165,.03,.835,.835),'xp1 .75 5.55'),('p9_18x_03',(.05,.10,.70,.70),'dl1 .6 1.9'),
]
# stills: file, crop (x,y,w of the picture, 16:9) or 'f' = whole photo on its own blurred background
ST=[('al1','p4_14_03',(0,.115,.76,'c')),('al2','p4_14_02',(0,.02,1,'c')),('al3','p4_14_01',(0,.05,1,'c')),('mv1','p1_03_03',(0,.14,.92)),('ge1','p9_20_01',(0,.22,1)),('ge2','p9_20_02','f'),('ge3','p9_20_03','f'),('rl1','p3_02b_02',(0,.12,1)),('rl2','p3_02b_01',(0,.18,1)),('rl3','p3_02b_03',(0,.14,1)),('rz1','p1_09_rzeszow_locked','f'),('rz2','p1_09_rzeszow_cellar','f'),('mb1','p1_05x_01',(0,.05,1)),('mb2','p1_05x_02',(0,0,.97)),('mb3','p1_05x_03',(0,.02,1)),('nk1','p9_23_01',(.02,.02,.96)),('tn1','p9_23_04',(0,.05,1))]
def probe(f):return list(map(int,subprocess.run(['ffprobe','-v','error','-select_streams','v:0','-show_entries','stream=width,height','-of','csv=p=0',f],capture_output=True,text=True).stdout.strip().strip(',').split(',')[:2]))
ENC=['-c:v','libx264','-preset','veryfast','-crf','17','-g','30','-pix_fmt','yuv420p','-threads','1','-color_range','tv','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709']
def go(j):
    src,cr,n,s,d=j;f=glob.glob(V+src+'*')[0];w,h=probe(f)
    if cr is None:x,y,cw,ch=0,0,1,1
    elif cr[0]=='v':x,y,cw=0,cr[1],1;ch=w*9/16/h
    elif cr=='pb' or cr[0]=='p':x,y,cw,ch=(0,0,1,1) if cr=='pb' else cr[1:]
    else:x,y,cw,ch=cr
    vf=f'crop={int(w*cw/2)*2}:{int(h*ch/2)*2}:{int(w*x/2)*2}:{int(h*y/2)*2},scale=1920:1080:force_original_aspect_ratio=increase:flags=lanczos,crop=1920:1080,fps=30,setsar=1'+(',eq=gamma=1.5' if n in('dl3','dl5','dl6','dlc','dlf','dl8') else ',eq=gamma=1.35' if src=='p1_02_wp' and n[:2] in('wo',) else '')
    if cr is not None and (cr=='pb' or cr[0]=='p'):vf=f'crop={int(w*cw/2)*2}:{int(h*ch/2)*2}:{int(w*x/2)*2}:{int(h*y/2)*2},split[a][b];[a]scale=192:108:force_original_aspect_ratio=increase,crop=192:108,gblur=sigma=5,scale=1920:1080:flags=bicubic,eq=brightness=-.12:saturation=.8[c];[b]scale=-2:1080:flags=lanczos[d];[c][d]overlay=(W-w)/2:0,fps=30,setsar=1'+(',eq=gamma=1.75:contrast=1.1' if n[:2] in('zs','rs') else '')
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
