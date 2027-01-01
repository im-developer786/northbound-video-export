import sys,os;sys.path.insert(0,'/home/claude/northbound-video-export/v60');os.chdir('/home/claude/northbound-video-export/v60')
import numpy as np,cv2,json
import scenes42 as S
from PIL import Image
O='/home/claude/northbound-sources/ep42/'
def pil(im):
    im=im if isinstance(im,np.ndarray) else im.out()
    return Image.fromarray(np.ascontiguousarray(np.asarray(im)[:,:,2::-1]))
def sv(f,t,d,out,size=(1400,788),q=82):
    a=pil(getattr(S,f)(t,d));a.resize(size,Image.LANCZOS).save(O+out+'.webp',quality=q);return a
for x in [('i_tm',6.5,7.9,'closed'),('s_three',7.4,12.5,'three'),('i_crew',8.6,9.1,'crew'),('i_loop',3.4,4,'hole'),('m_det2',7.6,8.4,'north'),('m_west',12.5,13.9,'west'),('i_144',7.2,9.7,'hours'),('i_cal',5,5.6,'last'),('m_crim',8.5,9.1,'crimea'),('s_adm',5.2,6.1,'quiet'),('s_old',3,5.2,'old'),('m_w3',9.5,11,'watch')]:sv(*x)
def he(cx,cy,w):
    im,f,s=S.sat([(0,(cx,cy,w)),(1,(cx,cy,w))],0);return pil(S.vig(S.glow(im,S.on(f,S.PREp),S.YB,1,12,1)))
h=he(650,690,1250);h.resize((1600,900),Image.LANCZOS).save(O+'hero.webp',quality=84);h.save('/home/claude/nb42w/hero42.png');h=he(650,640,1150)
h.crop((380,0,1460,1080)).resize((900,900),Image.LANCZOS).save(O+'hero-s.webp',quality=82)
h.crop((380,0,1460,1080)).resize((1000,1000),Image.LANCZOS).save('/home/claude/northbound-sources/assets/lens42.webp',quality=84)
S.region('a');c=S.Cam(33.6,47.9,6.75)
im=S.ground(c);im=S.glow(im,c.pts(S.RIV),(235,170,70),1,8,.85);im=S.glow(im,c.pts(S.FLs),S.RB,1,6,.8)
pil(im).resize((1600,900),Image.LANCZOS).save(O+'map.webp',quality=82)
P=dict(ZA=S.ZAP,CH=(32.06,49.55),KR=(33.42,49.065),KA=(31.47,49.76),KE=(36.53,45.28))
json.dump({k:[round(float(v)*100/n,2) for v,n in zip(c.pt(*p),(1920,1080))] for k,p in P.items()},open('/home/claude/nb42w/pins.json','w'));print(open('/home/claude/nb42w/pins.json').read())
