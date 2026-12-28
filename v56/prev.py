import sys,cv2,numpy as np
from scenes38 import *
D={'balt':2.5,'port':3.3,'three':6.1,'bill':9.4,'sea':7.9,'arms':8.1,'argA':9,'argB':10.1,'split':7.7,'kal':7.4,'army':11.5,'planes':8.8,'flights':13.4,'shrink':13.6,'shield':4.4,'none':7.4,'suw':13.5,'pab':3.1,'four':9.4,'art5':5.3,'spend':6.7,'words':7.6,'blank':7.1,'ukr':2.5,'end':8.4,'stamp':5.1,'tanks':9.1}
o=[]
for a in sys.argv[2:]:
    n,t=a.split(':');im=scene(n)(float(t),D[n]);im=cv2.resize(im,(640,360),interpolation=cv2.INTER_AREA);cv2.putText(im,a,(6,20),0,.6,(0,255,255),2);o.append(im)
while len(o)%4:o.append(o[0]*0)
cv2.imwrite(sys.argv[1],np.vstack([np.hstack(o[i:i+4]) for i in range(0,len(o),4)]))
