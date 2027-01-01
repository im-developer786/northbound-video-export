exec(open('diff.py').read().split("for tile,a,b")[0])
import sys,cv2
from rasterio.windows import Window
def tci(tile,day,x,y,w,h,out):
    f=q(tile,day)
    with rasterio.open(f['assets']['visual']['href']) as d:
        a=d.read(window=Window(x,y,w,h),out_shape=(3,int(out*h/w),out),resampling=Resampling.average);return cv2.cvtColor(np.moveaxis(a,0,2),cv2.COLOR_RGB2BGR)
if __name__=='__main__':
    tile,x,y,w,h=sys.argv[1],*map(int,sys.argv[2:6]);D=sys.argv[7:]
    r=[]
    for d in D:
        i=tci(tile,d,x,y,w,h,900);i=cv2.convertScaleAbs(i,alpha=1.7,beta=5);cv2.putText(i,d,(8,26),0,.8,(0,255,255),2);r.append(i)
    cv2.imwrite(sys.argv[6],np.hstack(r))
