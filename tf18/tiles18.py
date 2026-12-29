import math,os,urllib.request,shutil,glob,concurrent.futures as cf
T='/dev/shm/tl18/';os.makedirs(T,exist_ok=True)
tx=lambda lo,z:(lo+180)/360*2**z
def ty(la,z):r=math.radians(la);return (1-math.log(math.tan(r)+1/math.cos(r))/math.pi)/2*2**z
for f in glob.glob('/home/claude/work/tl14/w4_*'):shutil.copy(f,T)
S=[('e5',8,70,64,38),('m6',12,46,58,41),('m7',19.5,34.5,48.8,43),('m9',26.2,31.2,46.3,43.6),('g10',27.5,30.4,45.95,44.75),('d12',27.85,28.40,45.58,45.32),('d13',28.68,28.95,45.40,45.24),('s12',29.5,30.35,45.25,44.85),('d14',27.98,28.12,45.47,45.40),('p11',26.8,27.45,45.0,44.65)]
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
