import math,os,urllib.request,concurrent.futures as cf
tx=lambda lo,z:(lo+180)/360*2**z
def ty(la,z):r=math.radians(la);return (1-math.log(math.tan(r)+1/math.cos(r))/math.pi)/2*2**z
R={'k':[(5,12,58,56,36),(6,22,48,52.5,40),(7,25,44,50.5,42.3),(8,27.5,41.5,48.6,43.2),(9,30.5,39.5,47.6,44),(10,32.2,37.8,46.8,44.3),(11,33.2,37.2,46.35,44.4)],
'h':[(9,33.5,36.2,46.7,45.4),(10,34,35.7,46.5,45.7),(11,34.4,35.3,46.4,45.95),(12,34.55,35.05,46.28,46.05),(13,34.68,34.93,46.22,46.10),(14,34.74,34.88,46.20,46.13)],
'e':[(9,35.8,37.4,45.7,45.0),(10,36,37.2,45.6,45.05),(11,36.2,37.0,45.5,45.1),(12,36.35,36.75,45.40,45.20),(13,36.42,36.62,45.35,45.26)],
's':[(10,32.9,34.2,45,44.2),(11,33.1,33.9,44.8,44.4),(12,33.25,33.7,44.70,44.50),(13,33.33,33.60,44.65,44.54)],
'u':[(5,14,60,60,38),(6,20,45,54,43),(7,22,41,52.8,44)]}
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
