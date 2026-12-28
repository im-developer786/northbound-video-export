import math,os,urllib.request,shutil,glob,concurrent.futures as cf
T='/dev/shm/tl17/';os.makedirs(T,exist_ok=True)
tx=lambda lo,z:(lo+180)/360*2**z
def ty(la,z):r=math.radians(la);return (1-math.log(math.tan(r)+1/math.cos(r))/math.pi)/2*2**z
for f in glob.glob('/home/claude/work/tl14/w4_*'):shutil.copy(f,T)
S=[('e5',10,82,66,36),('m6',30,52,58,40),('u7',32,41.5,51,45.5),('g7',43,50,46,40.5),('m7',34.5,40.5,57.2,54.3),('s8',67.3,71.6,57.2,55.0),('d9',35.9,39.2,49.0,47.3),('d11',36.95,38.0,48.42,47.9),('s11',69.2,69.75,56.22,56.0),('m10',37.0,38.3,56.0,55.5)]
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
