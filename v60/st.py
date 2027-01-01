import sys,cv2,numpy as np
import scenes42 as S
o=[]
for a in sys.argv[2:]:
    k,t=a.split('@');t,d=(t.split('/')+['8'])[:2]
    im=getattr(S,k)(float(t),float(d));im=cv2.resize(im,(480,270),interpolation=cv2.INTER_AREA);cv2.putText(im,a,(4,16),0,.5,(0,255,255),1);o.append(im)
while len(o)%5:o.append(o[0]*0)
cv2.imwrite(sys.argv[1],np.vstack([np.hstack(o[i:i+5]) for i in range(0,len(o),5)]))
