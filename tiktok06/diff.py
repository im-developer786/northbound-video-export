import json,urllib.request,rasterio,numpy as np,cv2,os
from rasterio.enums import Resampling
os.environ['GDAL_DISABLE_READDIR_ON_OPEN']='EMPTY_DIR';ENV=rasterio.Env(GDAL_CURL_CA_BUNDLE='/root/.ccr/ca-bundle.crt');ENV.__enter__()
def q(tile,day):
    b={"collections":["sentinel-2-l2a"],"datetime":f"{day}T00:00:00Z/{day}T23:59:59Z","bbox":[27.5,58.2,30.3,59.9],"limit":100}
    r=urllib.request.Request('https://earth-search.aws.element84.com/v1/search',json.dumps(b).encode(),{'Content-Type':'application/json'})
    F=[f for f in json.load(urllib.request.urlopen(r,timeout=60))['features'] if tile in f['id']]
    F.sort(key=lambda f:(f['properties'].get('s2:nodata_pixel_percentage',0)));return F[0]
def band(f,k,s=2745):
    with rasterio.open(f['assets'][k]['href']) as d:
        return d.read(1,out_shape=(s,s),resampling=Resampling.average).astype(np.float32),d.transform,d.crs
for tile,a,b in(('35VNF','2025-09-07','2026-10-22'),('35VPF','2025-09-07','2026-10-21'),('35VNE','2025-09-07','2026-10-22')):
    o={}
    for n,day in(('a',a),('b',b)):
        f=q(tile,day);print(tile,day,f['id'])
        R,tr,crs=band(f,'red');N,_,_=band(f,'nir');G,_,_=band(f,'green');B,_,_=band(f,'blue');o[n]=(R,N,G,B)
    np.savez_compressed(f'sat/{tile}.npz',**{f'{n}{i}':o[n][i] for n in o for i in range(4)})
    nd=lambda x:(x[1]-x[0])/(x[1]+x[0]+1)
    d=nd(o['a'])-nd(o['b']);print(np.nanpercentile(d,[5,50,95,99]))
    rgb=lambda x:np.clip(np.dstack([x[3],x[2],x[0]])/ (1800 if 1 else 1)*255,0,255).astype(np.uint8)
    cv2.imwrite(f'sat/{tile}_a.jpg',rgb(o['a']));cv2.imwrite(f'sat/{tile}_b.jpg',rgb(o['b']))
    m=np.clip((d-np.nanmedian(d)-.1)/.35*255,0,255).astype(np.uint8);m[nd(o['a'])<.6]=0;cv2.imwrite(f'sat/{tile}_d.png',m);print(tr)
