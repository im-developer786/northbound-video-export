import sys,cv2,numpy as np
from scenes40 import *
D=dict(twice=4.9,hook=4.5,day=5.6,thirty=4.2,detour=7.2,arab=6.5,north=4.5,front=7.6,shut=4.8,walk=5.5,train=10.2,jan=4.9,ways=5.6,claims=9.4,rom=5.2,sev=7,same=7.7,quiet=4,pont=4.4,chain=13.6,chain2=6.8,left=5,stop=7.5,post1=9,post2=6.4,post3=6.2,shut_=8,open=3.3,night2=5.3);D['55']=8.9;D['22']=5.1;D['2301']=6;D['i_shut']=8
o=[]
for a in sys.argv[2:]:
    n,t=a.split(':');f=globals()[n] if n.startswith('i_') else scene(n);im=f(float(t),D.get(n,D.get(n[2:],6)));im=cv2.resize(im,(640,360),interpolation=cv2.INTER_AREA);cv2.putText(im,a,(6,20),0,.6,(0,255,255),2);o.append(im)
while len(o)%4:o.append(o[0]*0)
cv2.imwrite(sys.argv[1],np.vstack([np.hstack(o[i:i+4]) for i in range(0,len(o),4)]),[1,84])
