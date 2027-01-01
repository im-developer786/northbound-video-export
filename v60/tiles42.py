import math,os,urllib.request,concurrent.futures as cf
tx=lambda lo,z:(lo+180)/360*2**z
def ty(la,z):r=math.radians(la);return (1-math.log(math.tan(r)+1/math.cos(r))/math.pi)/2*2**z
R={'a':[(5,-10,108,70,30),(6,22,54,56,41),(7,27,48,53.5,42.3),(8,29,46,52.5,43.5)],
'k':[(8,34,45,48.5,43),(9,37.0,42.5,46.2,43.6),(10,38.8,41.2,45.3,44.1),(11,39.5,40.6,44.95,44.4),(12,39.8,40.28,44.80,44.56),(13,39.92,40.16,44.75,44.61),(14,39.97,40.11,44.72,44.645)],
'c':[(8,33,40,46.5,44),(9,35.2,38,45.9,44.7),(10,35.8,37.4,45.6,44.95),(11,36.2,37.1,45.45,45.08),(12,36.35,36.9,45.38,45.15)],
'z':[(8,27,42,51.5,45),(9,30,38,50.9,46.4),(10,30.8,36.8,50.2,47.2),(11,34.6,35.8,48.1,47.5)]}
J=set()
for k,S in R.items():
    os.makedirs(f'/dev/shm/n/tl/{k}',exist_ok=True)
    for z,a,b,n,s in S:
        for x in range(int(tx(a,z)),int(tx(b,z))+1):
            for y in range(int(ty(n,z)),int(ty(s,z))+1):J.add((k,z,x,y))
print(len(J))
def g(j):
    k,z,x,y=j;p=f'/dev/shm/n/tl/{k}/{z}_{x}_{y}.jpg'
    if os.path.exists(p) and os.path.getsize(p)>200:return 0
    for r in range(4):
        try:
            d=urllib.request.urlopen(urllib.request.Request(f'https://tiles.maps.eox.at/wmts/1.0.0/s2cloudless_3857/default/g/{z}/{y}/{x}.jpg',headers={'User-Agent':'Mozilla/5.0'}),timeout=30).read();open(p,'wb').write(d);return 0
        except Exception as e:er=e
    print('fail',j,er);return 1
with cf.ThreadPoolExecutor(16) as e:print('failed',sum(e.map(g,J)))
