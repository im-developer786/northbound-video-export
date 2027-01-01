import sys,cv2,numpy as np
import scenes42 as S
from hlib import G
r=[]
for q in sys.argv[2:]:
    n,t,d=q.split(':');f=getattr(S,n);x=f(float(t),float(d));x=x.out() if isinstance(x,G) else x
    x=cv2.resize(x,(640,360),interpolation=cv2.INTER_AREA);cv2.putText(x,q,(5,16),0,.5,(0,255,255),1);r.append(x)
while len(r)%3:r.append(r[0]*0)
cv2.imwrite(sys.argv[1],np.vstack([np.hstack(r[i:i+3]) for i in range(0,len(r),3)]),[1,84])
