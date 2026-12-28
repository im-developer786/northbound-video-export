import math,os,urllib.request,concurrent.futures as cf
tx=lambda lo,z:(lo+180)/360*2**z
def ty(la,z):r=math.radians(la);return (1-math.log(math.tan(r)+1/math.cos(r))/math.pi)/2*2**z
R={'w':[(3,-179,179,82,-60),(4,-140,100,79,-20),(5,-105,62,72,8)],
'b':[(5,-14,64,68,38),(6,6,48,66,46),(7,13,36,62,51.5),(8,17.5,31,60.3,52.8),(9,19,28,57.5,53.2),(10,21.6,26.6,55.6,53.4)],
'h':[(5,-104,-58,38,10),(6,-93,-70,32,16),(7,-88,-76,28.5,19.5),(8,-85,-79,26,21.6),(9,-83.6,-81,24.2,22.4),(10,-82.95,-81.75,23.55,22.75),(11,-82.66,-82.05,23.33,22.97),(12,-82.5,-82.2,23.23,23.05),(13,-82.42,-82.27,23.18,23.09),(14,-82.375,-82.305,23.165,23.115)]}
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
