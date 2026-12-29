import sys,cv2,numpy as np
from scenes39 import *
D={'in':2.6,'hook':4.1,'tik':10.5,'clock':17.9,'try':6.3,'two':7.7,'d200':7.9,'sum':13.9,'f35':4.5,'four':8.9,'dates':9.7,'azer':10.2,'time':10.2,'kh':3.8,'smol':6,'parts':8.8,'kar':4.6,'pol':7.8,'d135':9.2,'both':8.2,'an':5.8,'an2':4.4,'tgt':9.7,'iamd':4.8,'cal':5.8,'first':7.8,'70':14,'end28':3.7,'com1':5,'com2':7,'memo':3}
o=[]
for a in sys.argv[2:]:
    n,t=a.split(':');im=scene(n)(float(t),D[n]);im=cv2.resize(im,(640,360),interpolation=cv2.INTER_AREA);cv2.putText(im,a,(6,20),0,.6,(0,255,255),2);o.append(im)
while len(o)%4:o.append(o[0]*0)
cv2.imwrite(sys.argv[1],np.vstack([np.hstack(o[i:i+4]) for i in range(0,len(o),4)]),[1,84])
