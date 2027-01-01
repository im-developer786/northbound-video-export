import math,os,urllib.request,shutil,glob,concurrent.futures as cf
T='/home/claude/tf20w/tl/';os.makedirs(T,exist_ok=True)
tx=lambda lo,z:(lo+180)/360*2**z
def ty(la,z):r=math.radians(la);return (1-math.log(math.tan(r)+1/math.cos(r))/math.pi)/2*2**z
S=[('w4',-179.9,179.9,84,-84),('e5',0,70,66,34),('b7',19,40,62.3,54.5),('l8',22,34,60.9,56.2),('n10',27.2,29.2,59.75,58.95),('n13',28.05,28.36,59.42,59.33),('n14',28.15,28.25,59.395,59.36),('f14',28.02,28.10,59.325,59.285)]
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
