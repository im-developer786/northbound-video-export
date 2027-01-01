import json
L=[]
def c(n,s,a,d,cap,crop=None):L.append(dict(name=n,src=s,start=a,dur=d,crop=crop,cap=cap))
def v(n,s,a,d,cap,y,ar=.5625,x=0,w=1):c(n,s,a,d,cap,[x,y,w,w*ar*9/16])   # vertical: full width band from y
P='Preobrazhensky Bridge, Zaporizhzhia'
AR=' (archive)'
v('pa1','r2_02',0,5,P+', 29 Dec 2026 · Kakha Mogeladze',.20);v('pa2','r2_02',5.4,5,P+', 29 Dec 2026 · Kakha Mogeladze',.16);v('pa3','r2_02',22,4.6,P+', 29 Dec 2026 · Kakha Mogeladze',.18);v('pa4','r2_02',30.5,5,P+', 29 Dec 2026 · Kakha Mogeladze',.15)
v('pb1','r2_01',.2,4,P+', 29 Dec 2026 · 1newszp',.16);v('pb2','r2_01',4.2,3.6,P+', 29 Dec 2026 · 1newszp',.22)
v('pc1','r4_02',0,5,'Repair work, '+P+' · Telegraf',.16,.5625,.05,.9);v('pc2','r4_02',10.5,5,'Repair work, '+P+' · Telegraf',.20,.5625,.05,.9);v('pc3','r4_02',16.5,5,'Repair work, '+P+' · Telegraf',.16,.5625,.05,.9);v('pc4','r4_02',23,4.6,'Repair work, '+P+' · Telegraf',.16)
v('pd1','r4_04',.2,4.6,P+' · posted 31 Dec 2026',.20);v('pd2','r4_04',5,4.4,P+' · posted 31 Dec 2026',.30)
c('pe1','r1_15',5,5,P+', 15 Dec 2026 · dashcam',[.22,0,.56,.56]);c('pe2','r1_15',15.5,5,P+', 15 Dec 2026 · dashcam',[.22,0,.56,.56]);c('pe3','r1_15',22.5,5,P+', 15 Dec 2026 · dashcam',[.22,0,.56,.56])
v('pf1','r2_03',.5,4,P+', 26 Dec 2026 · via Telegram',.30);v('pf2','r2_03',12.5,4,P+', 26 Dec 2026 · via Telegram',.44)
c('pg1','r2_05',0,3.2,'Strike on a bridge in Zaporizhzhia, December 2026 · Russian Defence Ministry');c('pg2','r2_05',5,3,'Strike on a bridge in Zaporizhzhia, December 2026 · Russian Defence Ministry');c('pg3','r2_05',9,3.4,'Over Zaporizhzhia, December 2026 · Russian Defence Ministry')
c('ph1','r1_14',27.3,5,'Zaporizhzhia, December 2026 · dashcam',[.04,.13,.84,.84]);c('ph2','r1_14',33,5,'Zaporizhzhia, December 2026 · dashcam',[.04,.13,.84,.84])
VT='Cable-stayed bridge, Zaporizhzhia'
c('ca1','r6_11',.5,4,VT+', 17 Dec 2026 · via Telegram',[.10,0,.72,.72]);c('ca2','r6_11',10.5,5,VT+', 17 Dec 2026 · via Telegram',[0,0,.74,.74]);c('ca3','r6_11',16.5,5,VT+', 17 Dec 2026 · via Telegram',[.20,0,.78,.78]);c('ca4','r6_11',22,5,VT+', 17 Dec 2026 · via Telegram',[.05,0,.74,.74])
c('cb1','r6_12',.8,4.4,'Zaporizhzhia, 21 Dec 2026 · via Telegram');c('cb2','r6_12',5.2,4.4,'Zaporizhzhia, 21 Dec 2026 · via Telegram')
v('cc1','r2_13',1,3.6,'Zaporizhzhia, 18 Dec 2026 · narineryzhak',.22);v('cc2','r2_13',6,4.6,'Zaporizhzhia, 18 Dec 2026 · narineryzhak',.24);v('cc3','r2_13',16,4.4,'Zaporizhzhia, 18 Dec 2026 · narineryzhak',.26)
v('cd1','r2_14',0,4.4,'Zaporizhzhia, 12 Dec 2026 · mitroxa.kam',.30);v('cd2','r2_14',7,4.2,'Zaporizhzhia, 12 Dec 2026 · mitroxa.kam',.34);v('cd3','r2_14',12,4.6,'Zaporizhzhia, 12 Dec 2026 · mitroxa.kam',.26)
v('ce1','r5_01',0,3.6,'Zaporizhzhia, December 2026 · eyewitness video',.40);v('ce2','r5_01',4,3.6,'Zaporizhzhia, December 2026 · eyewitness video',.36)
v('cf1','r5_02',3.6,5,'Dam road, Zaporizhzhia, 15 Dec 2026 · eyewitness video',.30);v('cf2','r5_02',9.5,5,'Dam road, Zaporizhzhia, 15 Dec 2026 · eyewitness video',.34)
v('cg1','r6_01',4.5,5,VT+', December 2026 · dashcam',.30);v('cg2','r6_01',14.5,5,VT+', December 2026 · dashcam',.34)
v('ch1','r4_01',0,5,VT+', 17 Dec 2026 · via Telegram',.20);v('ch2','r4_01',29,5,VT+', 17 Dec 2026 · via Telegram',.14);v('ch3','r4_01',37,5,VT+', 17 Dec 2026 · via Telegram',.18);v('ch4','r4_01',9,5,VT+', 17 Dec 2026 · via Telegram',.20)
c('ci1','r4_03',7.5,5,'Zaporizhzhia, 13 Dec 2026 · via Telegram',[0,.10,.86,.5]);c('ci2','r4_03',19,5,'Zaporizhzhia, 13 Dec 2026 · via Telegram',[0,.10,.86,.5])
DM='Dam crossing, Zaporizhzhia, 21 Dec 2026'
v('da1','r5_11',2.5,5,DM+' · Dmytro Gordon',.34);v('da2','r5_11',19,5,DM+' · Dmytro Gordon',.28);v('da3','r5_11',47,5,DM+' · Dmytro Gordon',.36)
v('db1','r5_12',1,4.6,DM+' · via Telegram',.40);v('db2','r5_12',16,4,DM+' · via Telegram',.42)
v('dc1','r7_02',38.5,5,'Zaporizhzhia, 21 Dec 2026 · eyewitness video',.38);v('dc2','r7_02',65,5,'Zaporizhzhia, 21 Dec 2026 · eyewitness video',.38);v('dc3','r7_02',74.5,5,'Zaporizhzhia, 21 Dec 2026 · eyewitness video',.34)
c('dd1','r1_16',10.5,4.5,'Near the dam, Zaporizhzhia, December 2026 · dashcam',[.08,.14,.84,.84]);c('dd2','r1_16',25,5,'Near the dam, Zaporizhzhia, December 2026 · dashcam',[.06,.14,.62,.62])
v('ta1','r2_15',1.5,5,'Traffic in Zaporizhzhia, December 2026 · agroraymoto.zp',.30,.50);v('ta2','r2_15',16,5,'Traffic in Zaporizhzhia, December 2026 · agroraymoto.zp',.32,.50)
SU='Zaporizhzhia, December 2026 · Suspilne Zaporizhzhia'
c('sa1','r7_12',4,3.6,SU,[.06,.12,.74,.66]);c('sa2','r7_12',29.2,4,SU,[.06,.12,.74,.66]);c('sa3','r7_12',77.6,4,SU,[0,.10,.78,.70]);c('sa4','r7_03',111,3.5,SU,[.14,.02,.74,.74]);c('sa5','r7_03',210.5,4.5,SU,[.14,.02,.74,.74])
c('sa6','CLIP2_01',18.6,3.2,SU,[.16,.10,.68,.68])
UW='Zaporizhzhia, December 2026 · Ukrainian Witness'
c('ua1','r1_11',808,5,UW,[0,.14,.86,.86]);c('ua2','r1_11',1708,5,UW,[0,.14,.86,.86]);c('ua3','r1_11',2188,5,UW,[0,.14,.86,.86]);c('ua4','r1_11',988,5,UW,[0,.14,.86,.86]);c('ua5','r1_11',1348,5,UW,[0,.14,.86,.86])
v('na1','r10_01',0,5,'Zaporizhzhia, 31 Dec 2026 · eyewitness video',.44);v('na2','r10_01',5,4,'Zaporizhzhia, 31 Dec 2026 · eyewitness video',.40);v('na3','r10_03',11.3,4,'Zaporizhzhia, December 2026 · eyewitness video',.40)
c('fe1','r10_04',8,7,'Ivan Fedorov, 31 Dec 2026 · Zaporizhzhia region',[.06,0,.84,.80])
v('ze1','CLIP1_01',9.5,5,'Volodymyr Zelensky, 22 Dec 2026',.10)
c('ge1','CLIP4_01',8,8,'Valery Gerasimov, 9 Dec 2026 · Kremlin');c('ge2','CLIP4_01',41.9,6,'Gerasimov and Putin, 9 Dec 2026 · Kremlin')
v('sb1','c2_01',0,1,'x',0);L.pop()
c('sb1','c2_01',1,5,'Crimean Bridge, November 2026 · Security Service of Ukraine',[0,.16,.84,.84]);c('sb2','c2_01',10,5,'Crimean Bridge, November 2026 · Security Service of Ukraine',[.05,.14,.84,.84])
CR='Crimean Bridge, 27 Dec 2026 · dashcam'
v('cr1','c1_03',14,5,CR,.28);v('cr2','c1_03',28,5,CR,.26);v('cr3','c1_03',40,5,CR,.28);v('cr4','c1_03',2,5,CR,.30)
CK='Cherkasy, 1 Dec 2026 · via Telegram'
c('ck1','r8_01',.5,5,CK,[.04,.28,.82,.46]);c('ck2','r8_01',8,5,CK,[.04,.28,.82,.46]);v('ck3','r8_03',3,5,'Cherkasy, December 2026 · via Telegram',.52)
KR='Kremenchuk, 22 Dec 2026 · via Telegram'
v('kr1','r9_02',26,5,KR,.28);v('kr2','r9_02',42,5,KR,.24);v('kr3','r9_03',8.5,4.6,'Kremenchuk, 22 Dec 2026 · Zmist',.30);v('kr4','r9_03',22.4,3.6,'Kremenchuk, 22 Dec 2026 · Zmist',.16)
c('ka1','r9b_02',12,5,'Kaniv power plant, 2020'+AR)
c('ki1','b3_02',8.1,4.3,'MiG-31 with a Kinzhal, 2018 · Russian Defence Ministry'+AR);c('ki2','b3_01',33.6,5,'Kinzhal launch, 2018 · Russian Defence Ministry'+AR);c('ki3','b3_01',26,4,'MiG-31 with a Kinzhal, 2018 · Russian Defence Ministry'+AR)
c('ja1','r11_04',3,5,'Jet drone over Ukraine, September 2025'+AR);c('ja2','r11_04',43,5,'Jet drone over Ukraine, September 2025'+AR)
BA='Preobrazhensky Bridge, Zaporizhzhia'+AR
c('ba1','b1_16',37,5,BA);c('ba2','b1_16',53,5,BA);c('ba3','b1_16',69,5,BA);c('ba4','b1_11',73,5,BA,[0,.02,1,.96]);c('ba5','b1_11',223,5,BA,[0,.02,1,.96])
c('bb1','b6_13',3,5,'Zaporizhzhia, 2022'+AR);c('bb2','b6_13',64,5,'Zaporizhzhia, 2022'+AR);c('bb3','b6_13',90,5,'Zaporizhzhia, 2022'+AR);c('bb4','b6_13',74,5,'Zaporizhzhia, 2022'+AR)
c('bc1','b1_14',18,5,'The dam in Zaporizhzhia, 2019'+AR);c('bc2','b1_14',57,5,'The dam in Zaporizhzhia, 2019'+AR);c('bc3','b1_12',100,5,'Zaporizhzhia'+AR);c('bc4','b1_13',44,5,'New bridge under construction, Zaporizhzhia'+AR)
c('bd1','b6_14',12.5,4,'New bridge under construction, Zaporizhzhia, 2021'+AR,[0,.12,.84,.84]);c('bd2','b6_14',48,4,'Zaporizhzhia, 2021'+AR,[0,.12,.84,.84])
c('mi1','b6_01',75,4,'Army crossing on the Dnipro, 2017'+AR,[.10,.06,.86,.86]);c('mi2','b6_01',41,4,'Army crossing on the Dnipro, 2017'+AR,[.10,.06,.86,.86]);c('mi3','b6_02',132,5,'Army crossing on the Dnipro, 2016'+AR,[.10,.06,.86,.86]);c('mi4','b6_02',160,5,'Army crossing on the Dnipro, 2016'+AR,[.10,.06,.86,.86])
c('tr1','b6_03',20,5,'Railway bridge over the Dnipro, Kyiv, 2020'+AR);c('tr2','b6_12',93,4,'Freight train, Ukraine'+AR);c('tr3','b6_12',155,4,'Freight train, Ukraine'+AR)
BG='Air defense team · State Border Guard Service of Ukraine'
c('ad1','b5_01',35,4,BG);c('ad2','b5_01',130,4,BG);c('ad3','b5_02',14,4,'Air defense near Kyiv, March 2026 · 96th Brigade'+AR,[.34,.1,.32,.32])
c('bo1','b4_02',47.5,5,'Rescue boat on the Dnipro, 2025 · State Emergency Service'+AR,[.1,.12,.86,.86]);c('bo2','b4_02',3,5,'Rescue boat on the Dnipro, 2025 · State Emergency Service'+AR,[.1,.12,.86,.86])
c('su1','su34_d8',0,5.4,'Su-34, 2020 · Russian Defence Ministry'+AR);c('ic1','b8_01',8,5,'The Dnipro in winter, Kyiv, 2023'+AR);c('ic2','b8_02',28,5,'The Dnipro in winter, Kyiv, 2021'+AR)
v('zs1','r7_11',41.5,5,'Zaporizhzhia, 22 Dec 2026 · eyewitness video',.24,.548)
c('bo3','b2_15',51,5,'Zaporizhzhia, 24 Dec 2026 · National Police of Ukraine',[0,.05,.86,.86])
BAD=('pf1','pf2','dc1','kr3','ck3','zs1','ad3');L=[e for e in L if e['name'] not in BAD]
json.dump(L,open('cuts/A.json','w'),indent=0,ensure_ascii=False);print(len(L))
