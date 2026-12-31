import json
L=[]
def c(n,s,a,d,cap,crop=None):L.append(dict(name=n,src=s,start=a,dur=d,crop=crop,cap=cap))
def v(n,s,a,d,cap,y,ar,x=0,w=1):c(n,s,a,d,cap,[x,y,w,w*ar*9/16])
TR=[0,.13,.87,.87];TL=[.13,.13,.87,.87];MD=' · Russian Defence Ministry'
v('fl1','r1_01',1.2,5.6,'Near Maykop, night of 30 Dec 2026 · Exilenova+ / Supernova+',.10,.5625);v('fl2','r1_01',2.2,5.2,'Near Maykop, night of 30 Dec 2026 · Exilenova+',.22,.5625)
v('bo1','r3_01',3.2,4.6,'Borisoglebsk, night of 15 Oct 2026 · Supernova+',.20,.548,.05,.9)
c('ma1','r4_01',0,3.2,'Near Marinovka, 29 Oct 2026 · Exilenova+',[.05,.1,.85,.85]);v('dr1','r5_01',0,3.6,'Drone near Maykop, 4 Oct 2026 · Exilenova+',.08,.5625)
c('so1','r7_01',.3,6.4,'Near Sochi, night of 28 Dec 2026 · Exilenova+',[.03,.3,.85,.64]);c('so2','r7_01',13,7,'Near Sochi, night of 28 Dec 2026 · Exilenova+',[.03,.3,.85,.64])
LG='Lgov, Russia, 30 Dec 2026 · Supernova+'
v('lg1','r8_01',0,5.8,LG,.22,.5625);v('lg2','r8_01',8.2,4.6,LG,.18,.5625);v('lg3','r8_02',0,7.2,LG,.25,.5625);v('lg4','r8_03',0,5.2,LG,.20,.75);v('lg5','r8_03',5.2,5.2,LG,.20,.75)
ZP='Zaporizhzhia, December 2026 · State Emergency Service of Ukraine'
for n,s,a,d in(('za1','r9_01',0,3),('za2','r9_01',7.6,3.6),('za3','r9_01',11.4,2.8),('za4','r9_01',17.2,2.8),('zb1','r9_03',0,4),('zb2','r9_03',5,4),('zb3','r9_03',27,5),('zb4','r9_03',40.5,5),('zc1','r9_04',0,3.4),('zc2','r9_04',14.6,4),('zc3','r9_04',18.6,4),('zd1','r9_06',3.4,3.6),('zd2','r9_06',7.2,3.4),('zd3','r9_06',11,3),('zd4','r9_06',28,4)):c(n,s,a,d,ZP,[.12,.12,.86,.86])
v('ze1','r9_02',0,4.6,'Zaporizhzhia, December 2026 · City Council',.40,.5625);v('ze2','r9_02',5,5,'Zaporizhzhia, December 2026 · City Council',.30,.5625)
CC='An explosion in Zaporizhzhia, 15 Dec 2026 · CCTV · weapon not confirmed';c('cc1','r9_05',9.8,8.9,CC,[.04,.10,.90,.82]);c('cc2','r9_05',18.9,9.8,CC,[.04,.10,.90,.82])
KY='Kyiv, 31 Dec 2026 · AP';c('ky1','r10_01',30,14,KY,[.02,.14,.80,.80]);c('ky2','r10_01',44,12,KY,[.10,.16,.76,.76])
v('ky3','r10_03',2.9,4.2,'Kyiv, 31 Dec 2026 · na.stiusha1146',.25,.5625);v('ky4','r10_03',0,2.6,'Kyiv, 31 Dec 2026 · na.stiusha1146',.42,.5625)
B23='New Year at the front, 31 Dec 2026 · 23rd Mechanized Brigade';c('fr1','r10_02',62,6,B23,[0,.05,.86,.86]);c('fr2','r10_02',93,6,B23,[0,.03,.86,.86])
v('me1','o11_01',0,6,'Kyiv metro, night of 30 Dec 2026 · Serhii Shupishov',.3,.804);v('me2','o11_02',8,6,'Kyiv metro, 29 Dec 2026 · Oleksandra Matviichuk',.42,.562)
S19='Su-34, archive 2019'+MD;S20='Su-34, archive 2020'+MD;S21='Su-34, archive 2021'+MD;S24='Su-34, archive 2024'+MD
for n,a,d in(('a1',45.5,6),('a2',31,5),('a3',57.5,4),('a4',62.6,4),('a5',83.5,4),('a6',20.5,5),('a7',72.5,4.5)):c(n,'o1_01',a,d,S19)
for n,a,d in(('b1',0,5),('b2',14,5),('b3',21,5),('b4',28,5),('b5',36,4),('b6',105.5,5),('b7',119,6),('b8',91,5.4)):c(n,'o1_02',a,d,S19)
for n,a,d in(('c1',0,4.4),('c2',18,5),('c3',23.5,4.4),('c4',28.5,3.4),('c5',75,5),('c6',80.4,4.8),('c7',14,4)):c(n,'o1_03',a,d,S21)
for n,a,d in(('d1',4,4),('d2',8.4,4),('d3',12.6,4),('d4',16.8,4.6),('d5',54.6,4.6),('d6',59.4,4.8),('d7',64,5),('d8',70.5,5.4),('d9',21.4,4)):c(n,'o1_04',a,d,S20)
for n,a,d in(('e1',22.8,4),('e2',26.6,3.6),('e3',29.4,3.4),('e4',33,3.6),('e5',45.6,3),('e6',0,3.6)):c(n,'o1_06',a,d,S24,TR)
for n,a,d in(('f1',0,3.2),('f2',3.4,3.4),('f3',15.6,3.4),('f4',34.6,3.6),('f5',39.8,4.4),('f6',22,5)):c(n,'o1_08',a,d,S24,TR)
G24='Glide bomb, archive 2024'+MD
for n,a,d in(('g1',0,3.8),('g2',11.8,3),('g3',15,4),('g4',23.6,3.4),('g5',27.4,3.4),('g6',31.4,9),('g7',41,10)):c(n,'o2_01',a,d,G24,TR)
for n,s,a,d in(('h1','o2_02',11.6,3),('h2','o2_02',23.2,3.2),('h3','o2_02',27,3.4),('h4','o2_02',0,3),('i1','o2_04',0,2.6),('i2','o2_04',5,3),('j1','o2_06',8,3),('j2','o2_06',26.8,3),('j3','o2_06',11.8,3),('k1','o2_07',0,2.8),('k2','o2_07',17,6),('k3','o2_07',37.6,3),('k4','o2_07',5.8,2.8)):c(n,s,a,d,G24 if n in('h1','h2','h3','i1','j1','j2','k2') else S24,TR)
N0='Neptune test, archive 2020 · Ukrainian Navy';NA='Neptune test, archive 2020 · Army TV';N1='Neptune, archive 2021 · Ukrainian Navy'
c('n1','o3_01',12.6,5.4,N0,TL);c('n2','o3_01',137,5.6,N0,TL);c('n3','o3_02',4.6,5.4,N0,TL)
CR=[0,0,.87,.87]
for n,a,d in(('n4',0,3.2),('n5',20.8,2.8),('n6',30.9,2.8),('n7',44.8,3),('n8',52,2.6),('n9',55.3,3),('n0',24,2.6)):c(n,'o3_03',a,d,NA,CR)
for n,a,d in(('p1',28.4,6),('p2',56.6,6),('p3',20,5),('p4',140,6),('p5',131,5)):c(n,'o3_04',a,d,N1,TL)
for n,a,d in(('q1',163.5,8),('q2',47.4,5.4),('q3',120.6,6),('q4',2.5,6)):c(n,'o3_06',a,d,N1,TL)
MO='Cruiser Moskva, archive 2021'+MD;MB='Cruiser Moskva, Bosphorus, archive 2021 · Istanbul Maritime & Aviation';MS='Aboard the Moskva, archive 2015 · RussiaTV'
c('m1','m1_01',46.4,6,MO);c('m2','m1_02',4,11,MB,[.05,.05,.9,.9]);c('m3','m1_03',0,5,MS);c('m4','m1_03',40.4,5,MS);c('m5','m1_03',53.6,7,MS);c('m6','m1_03',20.4,5,MS)
c('ct','m4_01',0,5.1,'2nd Western District Military Court, Moscow · archive')
U6='New Su-34 jets, December 2026 · United Aircraft Corporation'
for n,a,d in(('u1',4.4,4.6),('u2',14.4,4.4),('u3',29,4.6),('u4',34.4,4),('u5',24,4.4)):c(n,'o6_01',a,d,U6,TR)
FA='Aircraft plant, Novosibirsk, archive 2021 · Profi';c('w1','o7_01',30.4,3.6,FA,[.06,.14,.88,.74]);c('w2','o7_01',52,3.6,FA,[.06,.14,.88,.74]);c('w3','o7_02',4,12,'Su-34 on the assembly line, archive 2023 · Russian Defence Ministry')
c('ad1','o8_02',25,7.4,'Crimea, July 2026 · Defence Intelligence of Ukraine',[0,.05,.9,.75]);c('ad2','o8_03',13.6,4.4,'Crimea, August 2026 · Defence Intelligence of Ukraine',[.13,.16,.72,.72]);c('ad3','o8_04',46.6,4.4,'Strikes in 2026, video of 28 Dec 2026 · Security Service of Ukraine',[.1,.16,.78,.78]);c('ad4','o8_04',14.4,3.4,'Strikes in 2026, video of 28 Dec 2026 · Security Service of Ukraine',[.1,.16,.78,.78])
c('ya1','o9_01',94.4,6,'Yak-130 trainer, archive 2025'+MD,[.03,.03,.94,.94]);c('ya2','o9_01',124.4,5,'Yak-130 trainer, archive 2025'+MD,[.03,.03,.94,.94])
c('ya3','o9_02',15.8,4,'Krasnodar flight school, archive 2017 · Telekanal Krasnodar',[.135,.18,.73,.66]);c('ya4','o9_02',21.4,4,'Krasnodar flight school, archive 2017 · Telekanal Krasnodar',[.135,.18,.73,.66])
MW='Maykop, archive, winter';MK='Maykop, archive'
c('mk1','o10_02',46,8,MW);c('mk2','o10_02',122,8,MW);c('mk3','o10_02',158,9,MW);c('mk4','o10_02',308,8,MW);c('mk5','o10_01',138,9,MW);c('mk6','o10_03',127,8,MK);c('mk7','o10_03',204,8,MK);c('mk8','o10_03',281,8,MK)
c('sea1','o12_02',36,9,'Sea of Azov, winter · archive');c('sea2','o12_02',66,9,'Sea of Azov, winter · archive')
json.dump(L,open('cuts/A.json','w'),indent=0,ensure_ascii=False);print(len(L),len({x['name'] for x in L}))
