import math,os,urllib.request,concurrent.futures as cf
T='/dev/shm/n/tl/';os.makedirs(T,exist_ok=True)
tx=lambda lo,z:(lo+180)/360*2**z
def ty(la,z):r=math.radians(la);return (1-math.log(math.tan(r)+1/math.cos(r))/math.pi)/2*2**z
S=[(5,-24,84,74,33),(6,12,50,69,46),(7,16,45,67,58),(7,17,30,54,48.5),(8,20,34.5,65.8,59),(9,22.5,32.8,64.9,59.4),(10,24,31.3,64.4,61),(11,24.7,26.6,64.05,63.2)]
J=set()
for z,a,b,n,s in S:
    for x in range(int(tx(a,z)),int(tx(b,z))+1):
        for y in range(int(ty(n,z)),int(ty(s,z))+1):J.add((z,x,y))
print(len(J))
def g(j):
    z,x,y=j;p=f'{T}{z}_{x}_{y}.jpg'
    if os.path.exists(p) and os.path.getsize(p)>200:return 0
    for r in range(4):
        try:
            d=urllib.request.urlopen(urllib.request.Request(f'https://tiles.maps.eox.at/wmts/1.0.0/s2cloudless_3857/default/g/{z}/{y}/{x}.jpg',headers={'User-Agent':'Mozilla/5.0'}),timeout=30).read();open(p,'wb').write(d);return 0
        except Exception as e:er=e
    print('fail',j,er);return 1
with cf.ThreadPoolExecutor(16) as e:print('failed',sum(e.map(g,J)))
