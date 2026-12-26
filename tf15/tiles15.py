import math,os,urllib.request,shutil,glob,concurrent.futures as cf
T='/dev/shm/tl15/';os.makedirs(T,exist_ok=True)
tx=lambda lo,z:(lo+180)/360*2**z
def ty(la,z):r=math.radians(la);return (1-math.log(math.tan(r)+1/math.cos(r))/math.pi)/2*2**z
for f in glob.glob('/home/claude/work/tl14/w4_*'):shutil.copy(f,T)
S=[('e5',-44,48,71,38),('e6',2,45,63.5,47),('u7',16,34,61.5,50.5),('c8',18,29.5,57.6,52.8),('d9',19.3,26.6,56.1,53.6),('k10',21.4,26.2,55.25,53.95),('v11',24.55,25.95,54.98,54.38),('d11',22.3,23.4,54.86,54.32),('k12',22.55,22.95,54.73,54.54),('k13',22.66,22.86,54.675,54.60),('s11',21.5,22.3,55.25,54.9),('s13',21.80,21.99,55.125,55.035),('b11',22.55,22.95,54.55,54.36)]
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
