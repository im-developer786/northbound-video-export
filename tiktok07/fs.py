import json,urllib.request,rasterio,numpy as np,cv2
from rasterio.warp import transform
from rasterio.windows import Window
ENV=rasterio.Env(GDAL_CURL_CA_BUNDLE='/root/.ccr/ca-bundle.crt',GDAL_DISABLE_READDIR_ON_OPEN='EMPTY_DIR');ENV.__enter__()
o=[]
for d in('2026-12-24','2027-01-01'):
    b={"collections":["sentinel-2-l2a"],"bbox":[50.15,27.97,50.19,28.01],"datetime":f"{d}T00:00:00Z/{d}T23:59:59Z","limit":20}
    r=urllib.request.Request('https://earth-search.aws.element84.com/v1/search',json.dumps(b).encode(),{'Content-Type':'application/json'})
    for f in json.load(urllib.request.urlopen(r,timeout=60))['features']:
        with rasterio.open(f['assets']['visual']['href']) as s:
            x,y=transform('EPSG:4326',s.crs,[50.172],[27.994]);R,C=s.index(x[0],y[0]);a=s.read(window=Window(C-60,R-60,120,120),boundless=True);im=cv2.cvtColor(np.moveaxis(a,0,2),cv2.COLOR_RGB2BGR);print(f['id'],im.mean(),R,C)
            if im.mean()>3:cv2.imwrite(f['id']+'.png',im);i=cv2.resize(im,(600,600),interpolation=cv2.INTER_CUBIC);cv2.putText(i,f['id'][4:22],(5,20),0,.6,(0,255,255),1);o.append(i)
cv2.imwrite('v.jpg',np.hstack(o[:3]))
