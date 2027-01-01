import sys
from scenes20 import *
o=[]
for a in sys.argv[2:]:
    n,t=a.split('@');f=cv2.resize(SCN[n](float(t),DUR[n]),(640,360),interpolation=cv2.INTER_AREA)
    for w_,c_ in((4,(0,0,0)),(1,(0,255,255))):cv2.putText(f,a,(5,17),0,.5,c_,w_)
    o.append(f)
while len(o)%3:o.append(o[0]*0)
cv2.imwrite(sys.argv[1],np.vstack([np.hstack(o[i:i+3]) for i in range(0,len(o),3)]),[1,85])
