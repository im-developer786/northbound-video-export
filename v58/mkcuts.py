import json
L=[]
def c(n,s,a,d,cap,crop=None):L.append(dict(name=n,src=s,start=a,dur=d,crop=crop,cap=cap))
V=lambda y,x=0,w=1:[x,y,w,1-y]   # vertical source: 16:9 window is centred in what is given
def v(n,s,a,d,cap,y,ar,x=0,w=1):   # y = top of the window, ar = source width/height
    c(n,s,a,d,cap,[x,y,w,w*ar*9/16])
A16='Henichesk, archive 2016 · Vladimir S. / genichesk.com.ua';A19='Old railway bridge, Henichesk, archive 2019 · Vladimir S.';A20='Henichesk, archive 2020 · Klassnaya Rybalka';A23='Henichesk, archive, uploaded 2023 · GoFly'
c('he1','o2_02',146,12,A16,[.18,.145,.66,.66]);c('he2','o2_02',177,11,A16,[.05,.145,.66,.66]);c('he3','o2_02',190.5,8,A16,[.15,.145,.66,.66])
c('he4','r3_03',46,10,A19,[.10,.11,.70,.70]);c('he5','r3_03',59.5,9,A19,[.15,.11,.70,.70]);c('he6','r3_03',77,11,A19,[.15,.11,.70,.70]);c('he7','r3_03',95,8,A19,[.15,.11,.70,.70])
c('he8','o2_03',14,14,A20);c('he9','o2_03',62.5,5,A20);c('he11','o2_03',217,10,A20);c('he12','o2_03',236,6,A20)
c('he13','o2_01',0,9,A23);c('he14','o2_01',22,8,A23);c('he15','o2_01',110,10,A23)
SP='Arabat Spit, archive 2021 · Ilya Yakovenko'
for n,a,d in(('ar1',5,6),('ar2',11.4,2.3),('ar7',14.4,5),('ar3',23,5),('ar4',41,5.5),('ar5',52.5,5)):c(n,'o3_02',a,d,SP,[.05,0,.95,.95])
c('ar6','o3_01',88,9,'Arabat Spit, archive 2016 · Dima Fly')
HU='Strike on the Henichesk road bridge, 22 Dec 2026 · Defence Intelligence of Ukraine'
c('st1','z_r15',.2,3.2,HU,[.2,.16,.8,.8]);c('st2','z_r15',3.6,7,HU,[.2,.16,.62,.62]);c('st3','z_r15',11.6,5.4,HU,[.2,.16,.62,.62]);c('st4','z_r15',17.4,6,HU,[.2,.16,.62,.62])
G='Long-range drone crew, video published 14 Dec 2026 · Defence Intelligence of Ukraine';H4='Drone crew, Ukraine, October 2026 · 411 Hawks';AT='Drone crew, Ukraine, April 2026 · Army TV'
c('dc1','o4_01',2.5,2.6,G,[.12,.12,.88,.88]);c('dc2','o4_01',5.3,2.6,G,[.12,.12,.88,.88]);c('dc3','o4_03',72,6,AT,[0,.09,.82,.82]);c('dc4','o4_03',513,8,AT,[0,.12,.88,.88]);c('dc5','o4_03',541,6,AT,[.1,.12,.8,.8])
c('dc6','o4_02',437,6,H4);c('dc7','o4_02',449,5,H4);c('dc9','o4_02',388,8,H4);c('dc10','o4_02',74.9,2.5,H4);c('dc14','o4_02',77.5,1.8,H4);c('dc11','o4_02',400,8,H4)
BA='Launch of a Bars drone, archive 2025 · Ukrinform';c('dc12','o4_04',.8,2.6,BA);c('dc13','o4_04',7.9,1.9,BA)
SU='Crimean Bridge, 27 Dec 2026 · Supernova+';SU5='Crimean Bridge, 25 Dec 2026 · Supernova+';CT='Crimean Bridge, December 2026 · Current Time'
v('br1','r4_11',0,2.6,SU,.36,.5625);v('br2','r4_12',0,3.3,SU,.40,.5625);v('br3','r4_13',0,2.8,'Crimean Bridge, 26 Dec 2026 · Supernova+',.25,1);v('br4','r4_14',0,1.2,SU5,.22,.5625)
v('br5','CLIP2_01',15.9,5.5,CT,.56,.5625);v('br7','CLIP2_01',45.7,3.7,CT,.585,.5625);v('br8','CLIP2_01',118.9,1.8,CT,.18,.5625)
L1='Taman station, posted 29 Dec 2026 · lehabelka';S2='Taman station, December 2026 · Supernova+';KE='Kerch, 21 Dec 2026 · Crimean Wind'
v('tm1','r6_01',.3,3.4,L1,.36,.5625);v('tm2','r6_01',5,3,L1,.42,.5625);v('tm3','r6_01',10.6,3.6,L1,.25,.5625);v('tm4','r6_01',18,11,L1,.32,.5625)
v('tm5','r6_02',0,4.2,S2,.22,.5625);v('tm6','r6_02',10,4,S2,.55,.5625);v('tm7','r6_02',14.3,4.4,S2,.42,.5625);v('tm8','r6_03',2.2,2.3,KE,.2,.5625);v('tm9','r6_03',8,3.9,KE,.36,.5625)
v('tm10','r6_04',6.5,5,'Taman, December 2026 · shoemaker_17',.22,.5625,.08,.8)
FE='Kerch Strait, archive, winter 2017 · Kostya Koshchienko';c('bo1','o7_02',27,14,FE);c('bo2','o7_02',42,12,FE)
KR='Opening of the Crimean Bridge, 15 May 2018 · kremlin.ru, via Nikolay Luchnikov'
c('pu1','o1_01',3,8,KR);c('pu2','o1_01',76.5,11,KR);c('tr1','o1_01',24.5,8,KR);c('tr2','o1_01',56,9,KR);c('tr3','o1_02',38.2,4.2,KR);c('tr4','o1_02',59.5,9,KR);c('tr5','o1_02',10.5,6,KR)
EX='Sevastopol, 30 Dec 2026 · Exilenova+';v('sv1','r7_01',0,4,EX,.30,.563);v('sv2','r7_01',4.2,3.9,EX,.16,.563);v('sv0','r7_03',2.6,2.2,'Sevastopol, 30 Dec 2026 · Crimean Wind',.35,.657,.02,.86)
KS='Sevastopol, archive 2021 · Kara Stepan'
c('sv3','o8_02',53,6,KS,[.2,.05,.8,.8]);c('sv4','o8_02',240,10,KS);c('sv5','o8_02',264,14,KS);c('sv6','o8_02',16,10,KS);c('sv7','o8_02',208,8,KS)
NV='Cape Chersonesus, Sevastopol, published 28 Dec 2026 · Ukrainian Navy'
c('pz1','r8_01',5,6.5,NV,[.12,.13,.87,.87]);c('pz2','r8_01',12.5,7,NV,[.12,.13,.87,.87]);c('pz3','r8_01',20.5,7.5,NV,[.12,.13,.87,.87])
SO='Sofiivka, Crimea, February 2026 · Special Operations Forces of Ukraine';MG='Near Feodosia, Crimea, 4 Apr 2026 · Unmanned Systems Forces of Ukraine';DI='Crimea, August 2026 · Defence Intelligence of Ukraine'
c('ad1','o5_01',3.2,3.2,SO,[.13,.1,.7,.7]);c('ad2','o5_01',7.8,4.5,SO,[.13,.1,.7,.7]);c('ad3','o5_02',2,4.5,MG,[.15,.14,.75,.75]);c('ad4','o5_02',29,5,MG,[.15,.14,.75,.75]);c('ad5','o5_04',15.5,5,DI,[.13,.2,.74,.74]);c('ad6','o5_04',30,5.5,DI,[.13,.18,.72,.60])
SF='Highway to Crimea, October 2026 · 3rd Special Operations Regiment of Ukraine';MR='R-280 highway, July 2026 · Unmanned Systems Forces of Ukraine'
c('rd1','o6_01',.2,4.4,SF,[.05,.05,.70,.70]);c('rd2','o6_01',35.6,2.6,SF,[.08,.08,.72,.72]);c('rd3','o6_01',41.6,3,SF,[0,.08,.70,.70]);c('rd8','o6_01',51.6,3.2,SF,[0,0,.86,.80])
c('rd4','o6_02',25.4,2.6,MR,[0,.05,.88,.88]);c('rd5','o6_02',29,3.6,MR,[.05,.12,.72,.72]);c('rd6','o6_02',49.2,3.2,MR,[.1,.12,.75,.75]);c('rd7','o6_02',73,3.2,MR,[.05,.1,.82,.82])
c('rd9','o6_03',0,7.8,'Crimean Bridge, June 2026 · Divannyy Voin')
BR='Kyiv, 29 Dec 2026 · Robert Brovdi / Unmanned Systems Forces';c('bv1','CLIP3_01',54,12,BR);c('bv2','CLIP3_01',96,14,BR);c('bv4','CLIP3_01',255,12,BR);c('bv3','CLIP3_03',14,14,'Kyiv, 29 Dec 2026 · Army TV',[0,.08,.86,.86])
v('ky1','r9_01',6,8,'Kyiv metro, night of 30 Dec 2026 · dmytro_lisunov / TyKyiv',.18,.5625)
NL='Kyiv, 30 Dec 2026 · Novyny LIVE';c('ky2','r9_04',63,5,NL,[.06,.12,.68,.68]);c('ky3','r9_04',98,9,NL,[.06,.12,.68,.68]);c('ky4','r9_04',29.5,5,NL,[.06,.12,.68,.68]);c('ky5','r9_04',70.5,6,NL,[.06,.12,.68,.68])
KU='Kharkiv without power, 30 Dec 2026 · Suspilne';c('kh2','r9_03',132.5,6,KU,[.12,.08,.66,.66]);c('kh3','r9_03',112.6,5.6,KU,[.14,.08,.66,.66]);c('kh4','r9_03',103,5,KU,[.14,.08,.66,.66]);c('kh5','r9_03',74,9,KU,[.2,.08,.66,.66])
v('od1','r9_11',14.5,8,'Odesa without power, night of 30 Dec 2026 · Khuevaya Odessa',.33,.55)
T9='Tu-95 bombers, archive 2017 · Russian Defence Ministry';I9='Iskander launch, exercise, archive 2019 · Russian Defence Ministry'
c('tu1','o12_01',44,8,T9);c('tu2','o12_01',61,8,T9);c('tu3','o12_01',70,6,T9);c('is1','o12_03',22,4,I9);c('is2','o12_03',34.5,4,I9);c('is3','o12_03',41,5,I9);c('is4','o12_03',2,5,I9)
v('zp1','o13_01',0,3.2,'Zaporizhzhia, 29 Dec 2026 · Regional Military Administration',.16,.5625);v('zp2','o13_01',6.4,3,'Zaporizhzhia, 29 Dec 2026 · Regional Military Administration',.2,.5625)
SZ='Zaporizhzhia, December 2026 · Suspilne';c('zp3','o13_02',0,2.6,SZ,[.1,.12,.82,.82]);c('zp4','o13_02',74.8,3.6,SZ,[.1,.12,.82,.82]);c('zp5','o13_02',62.6,3.4,SZ,[.1,.12,.82,.82])
S22='Henichesk, 24 Feb 2022 · Vladimir S.';c('tw1','s2_02',98,6,S22,[0,0,1,.9]);c('tw2','s2_02',199,8,S22,[0,0,1,.9]);c('tw3','s2_02',238,8,S22,[0,0,1,.9]);c('tw4','s2_02',160,8,S22,[0,0,1,.9])
v('zz1','s2_03',11,10,'Russian vehicles in Henichesk, 24 Feb 2022 · DaxUre',.24,.75)
FQ='Feodosia, December 2026 · Crimean Wind';v('pq1','o9_01',5.2,5.4,FQ,.50,.5626);v('pq2','o9_01',10.8,5,FQ,.40,.5626)
GQ='Petrol station, Crimea, December 2026 · dmitrykuznetsoff';c('pq3','o9_02',13,6,GQ,[.10,.2,.86,.7]);c('pq4','o9_02',74,6,GQ,[.10,.22,.86,.7])
GE='Sevastopol, December 2026 · larisa_in_crimea';v('gn1','o10_01',7.4,2.6,GE,.42,.5625);v('gn2','o10_01',18.6,2.6,GE,.42,.5625)
AU='Simferopol, 27 Dec 2026 · harebina_life';v('mk1','o11_01',3,7,AU,.42,.5625);v('mk3','o11_02',18.5,5,'Market in Simferopol, December 2026 · yuliya.more',.18,.5625);v('mk2','o11_02',6.5,5,'Market in Simferopol, December 2026 · yuliya.more',.2,.5625)
P2='Pontoon bridge exercise, Volga, archive 2020 · Russian Defence Ministry';P5='Pontoon bridge training, archive 2025 · Russian Defence Ministry'
c('pt1','o14_01',8,6,P2,[0,.12,.88,.88]);c('pt2','o14_01',22.5,5.5,P2,[0,.12,.88,.88]);c('pt3','o14_01',47.5,5,P2,[0,.12,.88,.88]);c('pt6','o14_01',60,5,P2,[0,.12,.88,.88]);c('pt4','o14_02',39.4,1.8,P5,[0,.14,.85,.85]);c('pt7','o14_02',41.3,4,P5,[0,.14,.85,.80]);c('pt5','o14_02',31.5,6,P5,[0,.14,.85,.80])
c('pw1','r12_01',26,7,'Gomel, Belarus, 30 Dec 2026 · BelTA',[.02,.16,.80,.80])
v('sh1','z_r2_01',0,8,'GMA Sultan near Romania, 18 Dec 2026 · Maritime.bg',.24,.5625);v('sh2','z_r2_02',2.4,8,'Oris Sofi near Romania, 18 Dec 2026 · Maritime.bg',.34,.5625)
CW='Crimean Bridge, 17 Nov 2026 · Crimean Wind';c('ac1','z_r5_01',4.2,5.4,CW,[.0,.1,1,.8]);c('ac2','z_r4_03',29.5,4.2,'Crimean Bridge, 18 Nov 2026 · Exilenova+',[.12,.05,.86,.86]);c('fl1','z_r5_11',12.6,7,'Crimean Bridge, 20 Dec 2026 · Fire Point')
json.dump(L,open('cuts/A.json','w'),indent=0,ensure_ascii=False);print(len(L),len({x['name'] for x in L}))
