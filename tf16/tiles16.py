import math,os,urllib.request,shutil,glob,concurrent.futures as cf
T='/dev/shm/tl16/';os.makedirs(T,exist_ok=True)
tx=lambda lo,z:(lo+180)/360*2**z
def ty(la,z):r=math.radians(la);return (1-math.log(math.tan(r)+1/math.cos(r))/math.pi)/2*2**z
for f in glob.glob('/home/claude/work/tl14/w4_*'):shutil.copy(f,T)
S=[('e5',-20,48,71,38),('e6',5,45,63.5,46),('u7',12.5,39,57,48),('c8',21.8,25.6,52.1,49.8),('v9',17.6,22.2,55.3,53.5),('b9',35,38,51.3,49.9),('k10',23.0,24.7,51.05,50.3),('v11',18.7,19.4,54.2,53.88),('d12',23.72,24.12,50.80,50.56),('b12',36.2,37.0,50.76,50.43),('v13',18.98,19.09,54.065,54.005),('d14',23.76,23.89,50.69,50.63)]
J=[]
for k,a,b,n,s in S:
    z=int(k[1:])
    for x in range(int(tx(a,z)),int(tx(b,z))+1):
        for y in range(int(ty(n,z)),int(ty(s,z))+1):J.append((k,z,x,y))
print(len(J))
def g(j):
    k,z,x,y=j;p=f'{T}{k}_{x}_{y}.jpg'
    if os.path.exists(p) and os.path.getsize(p)>200:return 0
    for r in range(4):
        try:
            d=urllib.request.urlopen(urllib.request.Request(f'https://tiles.maps.eox.at/wmts/1.0.0/s2cloudless_3857/default/g/{z}/{y}/{x}.jpg',headers={'User-Agent':'Mozilla/5.0'}),timeout=30).read();open(p,'wb').write(d);return 0
        except Exception as e:er=e
    print('fail',j,er);return 1
with cf.ThreadPoolExecutor(16) as e:print('failed',sum(e.map(g,J)))
