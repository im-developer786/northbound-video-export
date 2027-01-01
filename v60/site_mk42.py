import re,html,json,os,sys
R='/home/claude/northbound-sources/';T=os.environ.get('TITLE',"Putin Is Trying To Cut This City In Half And Only One Bridge Is Left")
E=lambda s:html.escape(s);EN=lambda s:E(s).replace(' — ','&nbsp;— ')
IP='https://www.inform.zp.ua/uk/'
ZP=('Zaporizhzhia Regional Administration','https://zp.gov.ua/news/414959-mist-preobrazenskogo-timcasovo-perekrito');I1=('Inform.zp.ua',IP+'2026/12/31/413410_mist-preobrazhenskogo-v-zaporizhzhi-perekryly-do-1-sichnya')
KI=('Kyiv Independent','https://kyivindependent.com/us-monitors-new-year-ceasefire-as-2nd-russia-ukraine-holiday-truce-underway/');KP=('Kyiv Post','https://www.kyivpost.com/post/94314')
MZ=('Meduza','https://meduza.io/en/feature/2026/12/22/as-russia-intensifies-attacks-on-zaporizhzhia-knocking-out-bridges-across-the-dnipro-the-city-prepares-to-function-as-two-separate-halves')
EU=('Euronews','https://www.euronews.com/2026/12/23/what-is-happening-in-zaporizhzhia-the-southern-ukrainian-city-russia-wants-to-cut-in-two')
RB=('RBC-Ukraine','https://newsukraine.rbc.ua/news/zelenskyy-reveals-russia-s-plan-to-cut-zaporizhzhia-1797951056.html')
EM=('Euromaidan Press','https://euromaidanpress.com/2026/12/23/russia-attacks-at-least-six-bridges-over-dnipro-river-in-12-days-one-strike-halts-traffic-for-hours-in-central-city-of-kremenchuk/')
AN=('Arab News, Reuters','https://www.arabnews.com/world/russia-says-bridge-span-collapses-after-strikes-near-ukraines-cherkasy-3014779')
C22=('ISW / Critical Threats','https://www.criticalthreats.org/analysis/russian-offensive-campaign-assessment-december-22-2026');C21=('ISW / Critical Threats','https://www.criticalthreats.org/analysis/russian-offensive-campaign-assessment-december-21-2026')
IN=('IntelliNews','https://www.intellinews.com/battle-for-the-bridges-russia-hammers-dnipro-crossings-slows-ukraines-logisitics/');PG=('The Page','https://thepage.ua/ua/news/cherkasy-damba-perekryta-ataka-1-grudnia-2026/amp')
OS=('OSW','https://www.osw.waw.pl/en/publikacje/analyses/2026-12-30/christmas-ceasefire-day-1771-war')
FE=('Inform.zp.ua',IP+'2026/12/20/411988_problema-z-mostamy-u-zaporizhzhi-zagostryuyetsya-fedorov-rozpoviv-shho-bude-z-transportom');NA=('Newsagent, a Russian channel','https://newsagentdata.com/news/a/1566978512-most-preobrazhenskogo-v-zaporozhe-peremirie-soblyudaet')
LB=('LB.ua','https://en.lb.ua/news/2026/12/30/56878_everyone_tries_home_7_8pm_life.html');AJ=('Al Jazeera','https://www.aljazeera.com/news/2026/12/26/russian-missile-attack-hits-kyiv-after-christmas-truce-ends-says-mayor')
KC=('Kyiv Independent','https://kyivindependent.com/russia-reopens-then-closes-crimean-bridge-to-car-traffic-within-hours/')
I3=('Inform.zp.ua',IP+'2026/12/31/413538_pidsumky-31-grudnya-v-zaporizhzhi');I4=('Inform.zp.ua',IP+'2026/10/30/404050_u-zaporizhzhi-mozhut-pobuduvaty-novi-mostovi-perepravy-shho-kazhut-v-uryadi')
AJ2=('Al Jazeera','https://www.aljazeera.com/news/2027/1/1/ukraine-reports-six-civilians-killed-during-new-year-truce-with-russia');WK=('Wikipedia','https://en.wikipedia.org/wiki/Preobrazhensky_Bridge')
N='no';O='ok';C='cl'
ST=[
('closed','0:00','The bridge that closed','All times on this page are Kyiv time.','A table for 30 December: bridge closed at 11:00 PM, truce begins at 11:01 PM',[
 (O,'','The Preobrazhensky Bridge closed at 11 PM on 30 December. It was due to open again at 11 PM on 1 January. The only reason given was “technical”.',[ZP,I1]),
 (O,'','The New Year truce started one minute later, at 11:01 PM, and was set to last 48 hours.',[KI]),
 (N,'','Was the closure planned around the truce? The times match, but nobody in Ukraine has said so.',[I1])]),
('three','0:44','One city, three crossings','A satellite picture from 6 December 2026. The red crosses show what officials said on 22 December.','Winter satellite picture of Zaporizhzhia with crosses on the dam road and the cable-stayed bridge and the Preobrazhensky Bridge in yellow',[
 (C,'Mykhailo Semikin, acting head of the region','Two of the three crossings no longer worked: the road at the dam and the cable-stayed bridge.',[MZ,C22]),
 (O,'','Crossing the river used to take about 20 minutes. The way around through the city of Dnipro takes four to five hours.',[EU]),
 (C,'Mykhailo Semikin','There were 5,243 Russian strikes from 14 to 20 December. That is for the city and the whole region, not only the bridges.',[EU]),
 (C,'Volodymyr Zelensky','Russia wants to turn the city into “two Zaporizhzhias”.',[RB]),
 (C,'Valery Gerasimov, Russia’s top general','His forces had hit seven bridges over the Dnipro since early November.',[EM]),
 (C,"Russia's Defense Ministry",'Ukraine was moving troops and military cargo over the bridge at Cherkasy.',[AN])]),
('crew','2:26','The people who were hit','This is an illustration, not a real scene.','Illustration of an explosion on an arch bridge with a crane and a concrete mixer',[
 (C,'Volodymyr Zelensky','The bridge was hit. People went there to work, and Russia hit it again. Some were wounded and taken to hospital.',[RB]),
 (N,'','Were all of them from the repair crew? Zelensky only said that people had gone there to work.',[RB])]),
('hole','3:12','Damaged, not destroyed','This is an illustration, not a real scene.','Illustration of an arch bridge with a small explosion on its deck',[
 (C,'The Institute for the Study of War','These cheap missiles and jet drones are too weak to bring a bridge down. They can only close it for a while, and every new hit slows the repairs.',[C22])]),
('north','3:56','Up the river','The longer way around Cherkasy. The line is approximate.','Map with a cross on Cherkasy, a yellow detour and the words 154 miles',[
 (O,'','The crossing at Cherkasy has been shut since 1 December. One way around it is 154 miles long (248 km).',[PG,IN]),
 (O,'','Kremenchuk was hit on 22 December. Traffic stopped for hours and came back in the evening.',[EM]),
 (O,'','Kremenchuk was a target again in the last big attack before the truce. That night Russia also hit the power plant at Kaniv, and it used Kinzhal missiles for the first time in six months.',[OS]),
 (C,'Euromaidan Press','Six bridges over the Dnipro were attacked in 12 days. Three of them are in Zaporizhzhia.',[EM])]),
('west','4:44','Why the river matters','The Dnipro is blue. The front line in red is approximate.','Map of Ukraine with the Dnipro in blue, the front line in red and three arrows from the west',[
 (C,'A Russian military blogger','Supplies for Zaporizhzhia now go through Kryvyi Rih, which adds nearly 200 km. Nobody has been able to check this.',[C21]),
 (C,'Tomasz Fit, an analyst quoted by IntelliNews','The supplies still arrive, but later and at a higher cost. Air defense also has to stay at the bridges, far from the front.',[IN]),
 (C,'The Institute for the Study of War','More air defense in Zaporizhzhia can leave other places with less.',[C22])]),
('hours','5:42','The 48 hours','One drone every 20 minutes makes 144 in 48 hours. That is our own math, not an official number.','Rows of small jet drones above the words 144 drones',[
 (C,'Ivan Fedorov, a senior official in the region','It is very hard to repair anything when a jet drone flies over about every 20 minutes.',[FE]),
 (N,'','Did they use the 48 hours for repairs? We think so, and a Russian channel wrote the same. Nobody in the city has confirmed it.',[NA])]),
('last','6:43','After the Christmas truce','The Christmas truce ran from 11:01 PM on 23 December to 11:01 PM on 25 December.','Calendar for December with 24 and 25 marked as truce and 27 marked as no traffic jams',[
 (O,'','The Christmas truce ended at 11:01 PM on 25 December.',[AJ]),
 (C,'Rehina Kharchenko, the acting mayor','Getting across the river had been fine since Sunday, 27 December, with no traffic jams. She said this on 29 December.',[LB]),
 (O,'','Buses and trolleybuses still could not use the dam.',[LB]),
 (N,'','Did the quiet days make the difference? We can’t prove it.',[])]),
('crimea','7:26','Russia did it too','The line is approximate.','Map of the Crimean Bridge in green with the words cars on the railway track, December 25',[
 (O,'','A big part of the road on the Crimean Bridge fell after a strike on 17 November.',[KC]),
 (O,'','Russia let cars back on the bridge on the morning of 25 December, during the truce. A few hours later it closed the bridge again for maintenance.',[KC])]),
('quiet','7:54','How quiet was it?','A satellite picture from 6 December 2026. The mark is approximate.','Winter satellite picture of Zaporizhzhia with a mark on the building of the regional government',[
 (C,'Inform.zp.ua, a local news site','Russian drones tried to hit the building of the regional government during the truce.',[I3]),
 (C,'Both sides','By 1 January Ukraine had counted 5,726 violations by Russia. Russia had counted 4,007 by Ukraine.',[KP,AJ2]),
 (O,'','On 31 December crews were still bringing the power back for 46,000 customers.',[I3]),
 (C,'Rehina Kharchenko','The city has a plan in case things get worse, but she does not want it made public.',[LB]),
 (O,'','The government says that the first new crossings should open early in 2027. It has not said if Zaporizhzhia will get one.',[I4])]),
('old','9:26','74 years old','The destroyed bridge in Zaporizhzhia, July 1946.','Black and white photo of a destroyed railway bridge over the Dnipro',[
 (O,'','The Preobrazhensky Bridge opened on 31 December 1952.',[WK])]),
('watch','9:42','What to watch','Kremenchuk lies down the river from Cherkasy.','Map of the Dnipro with a cross on Cherkasy and a ring on Kremenchuk',[
 (N,'','Did the bridge open again at 11 PM on 1 January? We finished the video before that.',[I1]),
 (O,'','The third truce starts at 00:01 on 6 January in Moscow. In Kyiv that is 11:01 PM on 5 January.',[KI])])]
cnt={k:sum(c[0]==k for s in ST for c in s[5]) for k in 'ok cl no'.split()};tot=sum(cnt.values());print(cnt,tot)
W3={'ok':'reported','cl':'claimed','no':'not confirmed'};lab=lambda d:', '.join(f'{d[k]} {W3[k]}' for k in W3 if d[k])
def src(L):return ('<div class="src">'+''.join(f'<a href="{E(u)}" target="_blank" rel="noopener">{E(n)}</a>' for n,u in L)+'</div>') if L else ''
t=open(R+'ep41/index.html').read()
TOG=re.search(r'<span class="tog" aria-hidden="true">.*?</span></summary>',t,re.S)[0]
AR=re.search(r'</s>(<svg.*?</svg>)<em>',t,re.S)[1]
mk=lambda d:''.join(f'<i class="m {k}"></i>'*d[k] for k in W3)
def story(i,s):
    a,tm,h,cap,alt,cl=s;d={k:sum(c[0]==k for c in cl) for k in W3}
    li=''.join(f'<li data-k="{k}"><span class="s1 {k}">'+({'ok':'Reported','cl':'Claimed: '+E(w),'no':'Not confirmed'}[k])+f'</span><p>{E(p)}</p>{src(L)}</li>' for k,w,p,L in cl)
    return f'<details class="story" id="{a}"{" open" if i==0 else ""}><summary><img src="{a}.webp" loading="lazy" alt="{E(alt)}"><div class="t"><time>{tm}</time><h2>{E(h)}</h2><div class="marks" role="img" aria-label="{lab(d)}">{mk(d)}</div></div>{TOG}<p class="cap">{E(cap)}</p><ol class="c">{li}</ol></details>'
CL='<div class="w st0" id="claims">'+''.join(story(i,s) for i,s in enumerate(ST))+'</div>'
OLD="Ukraine Hits Putin's Bomber Base A 6th Time — Satellites Expose What Russia Hid"
t=t.replace(EN(OLD),EN(T)).replace(E(OLD),E(T)).replace('/ep41/','/ep42/').replace('EPISODE 41','EPISODE 42').replace('Checked on 31 December 2026','Checked on 1 January 2027')
V=os.environ.get('VID','');o='<a class="btn" href="https://www.youtube.com/watch?v=zj_Uy_hMz-I">Watch the episode</a>';assert o in t
t=t.replace(o,f'<a class="btn" href="https://www.youtube.com/watch?v={V}">Watch the episode</a>' if V else '<a class="btn" href="https://www.youtube.com/@NorthBound-e4i">Watch on YouTube</a>')
HA='Winter satellite picture of Zaporizhzhia and the Dnipro, with the Preobrazhensky Bridge marked in yellow'
t=re.sub(r'(<img src="hero.webp"[^>]*alt=")[^"]*',lambda m:m[1]+HA,t);t=re.sub(r'<p class="cred">.*?</p>','<p class="cred">Zaporizhzhia on 6 December 2026, Copernicus Sentinel-2. The Preobrazhensky Bridge is marked in yellow.</p>',t,count=1)
nums=[('48','hours without the bridge','The time that the region announced'),('2 of 3','crossings out of use','According to Mykhailo Semikin, 22 December'),('6','bridges attacked in 12 days','Counted by Euromaidan Press'),('20','minutes between two drones','According to Ivan Fedorov')]
i=t.index('<div class="nums">');j=t.index('<main>');t=t[:i]+'<div class="nums">'+''.join(f'<div><b>{a}</b><strong>{b}</strong><small>{E(c)}</small></div>' for a,b,c in nums)+'</div></div>'+t[j:]
t=t.replace('33 claims, checked',f'{tot} claims, checked')
for k,o in (('ok',11),('cl',16),('no',6)):
    a=f'<i class="{k}" style="flex:{o}">';assert a in t;t=t.replace(a,f'<i class="{k}" style="flex:{cnt[k]}">');a=f'data-f="{k}"><b>{o}</b>';assert a in t;t=t.replace(a,f'data-f="{k}"><b>{cnt[k]}</b>')
i=t.index('<section class="w upd"');j=t.index('<section class="w where">')
G=lambda h,a,b,p,L:f'<div class="ur"><h3>{h}</h3><div class="chg"><s>{a}</s>{AR}<em>{b}</em></div><p>{p}</p>'+src(L).replace('class="src"','class="src" style="margin-top:14px"')+'</div>'
UPD='<section class="w upd" id="updates"><h2>What we got wrong</h2><p class="s">We found these after the video was finished.</p><div class="ut">'+G('End of the Christmas truce','Dec 26','Dec 25','We said that it ended on 26 December. That is the date in Moscow. In Kyiv it ended at 11:01 PM on the 25th. So Sunday the 27th was the second day after the truce, not the first. The calendar in the video has the same mistake.',[AJ])+G('Who broke the New Year truce','Hundreds','Thousands','Russia had counted 420 violations by Ukraine when we wrote the script. By 1 January it said 4,007. Ukraine counted 5,726 by Russia.',[AJ2,KP])+G('The blogger’s supply route','Dnipro','Kryvyi Rih','Our map takes the supplies through the city of Dnipro. The blogger named Kryvyi Rih.',[C21])+'</div></section>'
def sub(a,b):
    global t
    assert a in t,a;t=t.replace(a,b)
sub('<p>Every main claim in this video, who said it, and how sure we can be. Checked on 1 January 2027.</p>','<p>Here is where we got our facts for this video, and what nobody can confirm yet. Last checked on 1 January 2027.</p>')
sub(f'{tot} claims, checked one by one',f'{tot} facts and claims, and who says so');sub('Tap a colour to see only those claims.','Tap a color to see only those.')
t=re.sub(r'<p class="key">.*?</p>','<p class="key">Reported: news outlets say it as a fact. Claimed: one side says it, and we tell you who. Not confirmed: nobody has shown proof yet.</p>',t)
t=re.sub(r'(<h2>Found an error\?</h2>)<p>.*?</p>',r'\1<p>If something looks wrong to you, tell us in the comments under the video and add a link if you have one.</p>',t)
i=t.index('<section class="w upd"');j=t.index('<section class="w where">')
t=t[:i]+CL+t[j:]
assert '<a class="n" href="#updates">Differences</a>' in t;t=t.replace('<a class="n" href="#updates">Differences</a>','')
P=json.load(open('/home/claude/nb42w/pins.json'))
PIN=''.join(f'<a class="pin {d}" href="#{h}" style="left:{P[k][0]}%;top:{P[k][1]}%"><i></i><b>{n}</b></a>' for k,h,n,d in (('ZA','three','Zaporizhzhia','rt'),('CH','north','Cherkasy','lf'),('KR','watch','Kremenchuk','rt'),('KE','crimea','Crimean Bridge','rt')))
t=re.sub(r'<div class="map">.*?</div>',lambda m:'<div class="map"><img src="map.webp" width="1600" height="900" loading="lazy" alt="Satellite map of Ukraine with the Dnipro in blue and the front line in red">'+PIN+'</div>',t,flags=re.S)
t=re.sub(r'<p class="mc">.*?</p>','<p class="mc">Satellite map from 2016. The Dnipro is blue. The front line in red is approximate.</p>',t)
t=re.sub(r'<p>The video thumbnail is an illustration.*?</p>','<p>The thumbnail is an illustration. The bridges, cranes, trucks and drones in the illustrations explain the story. They show no real scene and are not to scale. We could not find any video of the closed bridge from the nights of the truce.</p>',t)
sys.path.insert(0,'/home/claude/northbound-video-export/v60');import tl42
used=set(re.findall(r'\bC (\w+)',tl42.TXT));caps={e['cap'] for e in json.load(open('/home/claude/northbound-video-export/v60/cuts/A.json')) if e['name'] in used}
caps|={'Volodymyr Zelensky, 22 Dec 2026 · President of Ukraine','Mykhailo Semikin, 22 Dec 2026 · Suspilne Zaporizhzhia','Ivan Fedorov, 20 Dec 2026 · Zaporizhzhia region','Preobrazhensky Bridge, Zaporizhzhia, posted 31 Dec 2026'};caps-={'Volodymyr Zelensky, 22 Dec 2026','Preobrazhensky Bridge, Zaporizhzhia · posted 31 Dec 2026'};caps=sorted(caps)
SAT=['Zaporizhzhia, 6 Dec 2026 · Copernicus Sentinel-2','Preobrazhensky Bridge · Inform.zp.ua','The destroyed bridge in Zaporizhzhia, July 1946 · archive photo','Notice of the closure, 30 Dec 2026 · Zaporizhzhia Regional Administration']
def li(c):
    p=c.replace(' (archive)','').split(' · ');return '<li>'+E(p[0])+('. Source: '+E(', '.join(p[1:])) if len(p)>1 else '')+'</li>'
ar=[c for c in caps if 'archive' in c];rc=[c for c in caps if 'archive' not in c]
CR=f'<details class="crd"><summary>All footage credits ({len(caps)+len(SAT)})</summary><h3>Recent footage</h3><ul>'+''.join(map(li,rc))+'</ul><h3>Satellite pictures and photos</h3><ul>'+''.join(map(li,SAT))+'</ul><h3>Archive footage</h3><ul>'+''.join(map(li,ar))+'</ul></details>'
t=re.sub(r'<details class="crd">.*?</details>',lambda m:CR,t,flags=re.S)
t=t.replace('Borders: Natural Earth.</p>','Borders: Natural Earth. Zaporizhzhia, 6 December 2026: contains modified Copernicus Sentinel data 2026.</p>')
open(R+'ep42/index.html','w').write(t)
for x in ('Bomber','Khanskaya','ep41','EPISODE 41','zj_Uy','AviVector','Su-34','Maykop'):print(x,t.count(x))
# ---- sources page + lens + match
p=R+'sources/index.html';s=open(p).read()
import subprocess
if 1:
    s=subprocess.run(['git','-C',R,'show','44b196b:sources/index.html'],capture_output=True,text=True).stdout
    cur=re.search(r'<div class="w lt">.*?</div></div>',s,re.S);h=re.search(r'<h2>(.*?)</h2>',cur[0])[1];m=re.search(r'<div class="marks".*?</div>',cur[0],re.S)[0];alt=re.search(r'lens41\.webp"[^>]*alt="([^"]*)"',s)[1]
    old=f'<a class="old" href="../ep41/"><img src="../ep41/hero.webp" width="1600" height="900" alt="{alt}"><div><span class="ep">EPISODE 41</span><h3>{h}</h3><p>31 December 2026, 33 claims</p>{m}</div></a>'
    a='<h2>Earlier episodes</h2>';assert s.count(a)==1;s=s.replace(a,a+old)
    new=f'<div class="w lt"><a href="../ep42/"><span class="ep">EPISODE 42</span><h2>{EN(T)}</h2></a><div class="ltu"><p>1 January 2027. {tot} claims checked: {lab(cnt)}.</p><div class="marks" role="img" aria-label="{lab(cnt)}">{mk(cnt)}</div><a class="btn" href="../ep42/">Open the sources</a></div></div>'
    assert s.count(cur[0])==1;s=s.replace(cur[0],new)
    s=s.replace('<a class="lens" href="../ep41/" aria-label="Episode 41 sources"><img src="../assets/lens41.webp"','<a class="lens" href="../ep42/" aria-label="Episode 42 sources"><img src="../assets/lens42.webp"').replace(f'lens42.webp" width="1000" height="1000" alt="{alt}"',f'lens42.webp" width="1000" height="1000" alt="{HA}"').replace('northboundsources.org/ep41/share.jpg','northboundsources.org/ep42/share.jpg')
    a='When a figure in a video turns out to be wrong or out of date, we list it here and on the episode page.';assert a in s;s=s.replace(a,'Figures from our videos that turned out to be wrong or out of date.')
    open(p,'w').write(s)
    q=R+'index.html';x=subprocess.run(['git','-C',R,'show','44b196b:index.html'],capture_output=True,text=True).stdout;print('lens on index',re.findall(r'lens4\d\.webp"[^>]*>',x),x.count('ep41/share.jpg'))
    x=re.sub(r'assets/lens4[01]\.webp"([^>]*)alt="[^"]*"',lambda m:f'assets/lens42.webp"{m[1]}alt="{HA}"',x).replace('northboundsources.org/ep41/share.jpg','northboundsources.org/ep42/share.jpg');open(q,'w').write(x)
    J=json.load(open(R+'videos.json'));J['match'].update({'Cutting A City In Half':'ep42','Cut This City In Half':'ep42','Only One Bridge Is Left':'ep42','Shuts Its Own Bridge':'ep42','Hits 6 Bridges':'ep42','Shuts Its Own For 48 Hours':'ep42'});open(R+'videos.json','w').write(json.dumps(J,ensure_ascii=False,indent=1))
