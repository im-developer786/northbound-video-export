import math,os,urllib.request,concurrent.futures as cf
tx=lambda lo,z:(lo+180)/360*2**z
def ty(la,z):r=math.radians(la);return (1-math.log(math.tan(r)+1/math.cos(r))/math.pi)/2*2**z
R={'w':[(3,-179,179,82,-60),(4,-140,100,79,-20),(5,-20,62,72,30)],
'b':[(5,-14,64,70,38),(6,4,48,67,46),(7,13,42,65,47.5),(8,18.5,36.5,60.5,49.5),(9,20,28,55.6,49.5)],
'f':[(5,-4,60,73,50),(6,12,48,69,53),(7,18,42,66,55.5),(8,22,37.5,65,58),(9,25.5,36,63,58.9)],
'c':[(5,20,75,56,28),(6,34,64,51,34),(7,40,57,48,37),(8,43,53.5,46.5,38.8)]}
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
