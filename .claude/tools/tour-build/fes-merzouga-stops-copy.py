# Fes to Merzouga, where to stop and sleep (NEW post), 2026-12-31. Shell: Casablanca to the Sahara. Run once, never again.
# Usage, from the project root: python .claude/tools/tour-build/fes-merzouga-stops-copy.py --len (lengths only), then without --len (build)
import re,json,os,sys
from PIL import Image
F='blog/fes-to-merzouga-where-to-stop.html';SRC='blog/casablanca-to-sahara-desert.html'
U='https://moroccotourshub.com/';url=U+F;I='assets/images/'
HERO='ziz-valley-road-to-merzouga-hero.webp';HW,HH=1500,1000
HALT='Rocky slopes of the Ziz Valley on the road from Fes to Merzouga'
TITLE='Fes to Merzouga: Best Stops and Where to Sleep on the Way'
H1='Fes to Merzouga: Where to Stop and Where to Sleep'
DESC='Fes to Merzouga is about 470 km, 8 to 9 hours with stops. See the best stops, who should sleep in Midelt, winter timing, and the night bus compared.'
F2='tours/2-day-fes-to-merzouga-desert-tour.html';F3='tours/3-day-fes-to-merzouga-desert-tour.html';MZF='tours/merzouga-to-fes-tour.html';TR='tours/merzouga-transfers.html'
W7='tours/7-days-morocco-tour.html';FH0='desert-tours-from-fes.html';MA='tours/fes-middle-atlas-ifrane-azrou-day-trip.html'
KD='blog/sahara-desert-with-kids.html';FL='blog/flight-after-desert-tour.html';TD='blog/marrakech-to-fes-train-or-desert.html';HC='blog/merzouga-hotel-or-camp.html';PK='blog/what-to-pack-for-morocco.html'
TOC=[]
a=lambda u,t:f'<a href="../{u}">{t}</a>'
def h2(i,t):TOC.append((i,t));return f'<h2 class="article__h2" id="{i}">{t}</h2>'
p=lambda t:f'<p>{t}</p>'
UL=lambda *l:'<ul class="article__ul">'+''.join(f'<li>{z}</li>' for z in l)+'</ul>'
note=lambda b,t:f'<div class="note-callout" role="note"><svg aria-hidden="true" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="9"/><path d="M12 11v5M12 8h.01"/></svg><div><b>{b}</b><p>{t}</p></div></div>'
def T(head,rows):
    return '<div class="dt-acc-wrap"><table class="dt-acc sdh-table mz-months wk-table"><thead><tr>'+''.join(f'<th scope="col">{z}</th>' for z in head)+'</tr></thead><tbody>'+''.join(f'<tr><th scope="row">{r[0]}</th>'+''.join(f'<td>{z}</td>' for z in r[1:])+'</tr>' for r in rows)+'</tbody></table></div>'
fig=lambda n,alt:f'<figure class="article__fig"><img src="/{I}{n}" alt="{alt}" width="900" height="600" loading="lazy"></figure>'
X=lambda u,t:f'<a href="{u}" target="_blank" rel="noopener">{t}</a>'
B=[
p('Fes to Merzouga is about 470 km, or 8 to 9 hours with short stops. One day is fine for most adults. Sleep in Midelt if you travel with small children, get carsick or go in midwinter.'),
p('On our tours we leave Fes at 07:30 and have lunch in Midelt. The best stops are the cedar forest near Azrou and the viewpoint over the Ziz Valley palms.'),
h2('how-long','How Long Is the Drive from Fes to Merzouga?'),
p('Plan the whole day. Fes to Midelt takes 3.5 to 4 hours on the road, and Midelt to Merzouga about 4.5 hours. There is no motorway. You cross the mountains first, then the dry south.'),
T(['Part of the road','Distance','What the road is like'],[
['Fes to Ifrane','65 km','A steady climb to about 1,650 m'],
['Ifrane to Azrou','20 km','Forest and bends'],
['Azrou to Midelt','120 km','High open plateau. Snow is possible in winter'],
['Midelt to Errachidia','140 km','One pass, then the Ziz gorges'],
['Errachidia to Erfoud','75 km','Above the palm groves, then flat'],
['Erfoud to Merzouga','55 km','Flat and easy, by Rissani']]),
p('A map app may show a shorter time. It does not count lunch, slow trucks on the climbs or photo stops. Add at least an hour and a half before you promise anyone a time of arrival.'),
h2('where-to-stop','Where to Stop Between Fes and Merzouga'),
p('Choose three or four stops, not all of them. If you stop everywhere, you miss the sunset in the dunes. Here is what each place gives you:'),
T(['Stop','Why stop','Running late?'],[
['Ifrane','Coffee among steep red roofs, like a small Alpine town','Drop this one first'],
['Cedar forest, near Azrou','Tall cedars and wild Barbary macaques','Keep it, but stay 20 minutes'],
['Midelt','Lunch, about €10 to €15 each. Apples in autumn','Keep it short'],
['Ziz Valley viewpoint','A river of palm trees between dry red cliffs','Never drop it'],
['Erfoud','Workshops that cut and polish fossils','Leave it for the way back'],
['Rissani','The old souk, best on Sunday, Tuesday and Thursday','Leave it for the way back']]),
fig('barbary-macaque-cedar-forest-fig.webp','Barbary macaque on a rock in the cedar forest near Azrou, a stop between Fes and Merzouga'),
p('In the cedar forest, keep your snacks in the car. The macaques are wild, and human food makes them ill. Watch them from a few steps away.'),
p('The Ziz viewpoint comes after Errachidia, on the way to Erfoud. By then you have seen dry land for hours. Suddenly there is a green valley below you.'),
fig('ziz-valley-palms-viewpoint-fig.webp','Palm groves of the Ziz Valley seen from the viewpoint between Errachidia and Erfoud'),
p('Some drivers stop at a shop you did not ask for. On a private trip, agree on the stops before you leave. In a fossil workshop, looking is free and buying is up to you.'),
note('Only want the forest?','You can see Ifrane and the macaques without the long road. Take the '+a(MA,'Middle Atlas day trip from Fes')+'.'),
h2('one-day-or-two','One Day or Two: Who Should Split the Drive'),
p('Do it in one day if you are used to long road trips and you can leave Fes by 07:30. You arrive in the late afternoon and sleep in the dunes the same night.'),
p('Split it over two days if one of these is you:'),
UL('<strong>Small children.</strong> Four hours a day is fine for many of them. Eight is not.',
'<strong>Carsick travellers.</strong> The climbs before and after Midelt have many bends.',
'<strong>You land in Fes that morning.</strong> A late plane takes away your sunset.',
'<strong>You drive yourself.</strong> One person at the wheel for the whole day arrives tired, often in the dark.',
'<strong>You travel in December or January.</strong> The days are short and the mountain road can be slow.'),
p('Two days cost one more hotel night. If you book with us, ask for the night in Midelt early, and we give you the new price before you pay.'),
p('Do you have only two free days in total? Then do not split the road. You would lose the night in the desert, which is the reason to go.'),
note('Travelling with children?','See which desert and how many days fit their age in '+a(KD,'Sahara desert with kids')+'.'),
h2('where-to-stay','Where to Stay Between Fes and Merzouga'),
p('Sleep in Midelt. It is the closest town to the middle of the road, so both days are short. Four of our own tours spend a night there. This is how it compares with the other towns:'),
T(['Town','Road left to Merzouga','Choose it if'],[
['Ifrane','About 400 km','You want a night in the mountains and leave Fes in the evening'],
['Azrou','About 385 km','You want to walk in the cedar forest early in the morning'],
['Midelt','About 270 km','You want two easy days. Best for most people'],
['Errachidia','About 130 km','You left Fes in the morning and cannot go further']]),
p('Ifrane and Azrou are pretty, but they hardly help. The next day still has around seven hours of road.'),
p('Is Midelt boring? It is a quiet apple town under Jebel Ayachi, not a place with big sights. Come for dinner, mountain air and a good bed. One evening is enough.'),
p('Nights in Midelt are close to freezing in winter, because the town sits at about 1,500 m. Ask for a heated room when you book, not when you arrive.'),
h2('winter','Fes to Merzouga in Winter: Snow and Early Sunset'),
p('Winter brings two problems, and both have a solution. The first is snow between Azrou and Midelt, where the road climbs to almost 2,200 m.'),
p('In December 2025 the road was closed there '+X('https://medias24.com/2025/12/16/intemperies-plusieurs-routes-coupees-1596751/','after heavy snow')+', and again in January 2026. Snow ploughs work on it, but nobody can promise the hour it opens.'),
p('On our tours, the driver checks the road that morning. Then we wait for it to open, or we change the route with you. Keep one free day after the desert, before your flight home.'),
fig('azrou-cedar-forest-snow-fig.webp','Snow under the cedar trees near Azrou, on the winter road from Fes to Merzouga'),
p('The second problem is the light. These are the sunset times in Merzouga:'),
T(['Date','Sunset in Merzouga','What it means'],[
['21 December','About 17:15','Little time for stops. Ask for an earlier start'],
['21 March','About 18:30','A normal day with three or four stops works'],
['21 June','About 19:20','Plenty of light, but it is very hot in the afternoon'],
['21 September','About 18:15','A normal day works. Keep lunch short']]),
p('The camel ride to the camp takes 45 minutes to an hour, and it starts before sunset. So in December, be in Merzouga by about 16:00. Skip the coffee in Ifrane and eat a quick lunch.'),
p('Too late for the camels? A 4×4 can still take you to the camp for dinner. Ride the next morning instead, after the sunrise.'),
h2('night-bus','Fes to Merzouga by Night Bus or by Day'),
p('Go by day if you can. The road is half of the experience, and the night bus crosses all of it in the dark. Take the bus if your budget is small and you sleep well in a seat.'),
T(['','Night bus','Private car by day'],[
['Time','9 to 10 hours','8 to 9 hours with stops'],
['Leaves Fes','About 20:30','When you like. We leave at 07:30'],
['Arrives','Between 05:00 and 06:15','Late afternoon'],
['Cost','190 to 290 MAD per person','Part of the tour price'],
['You see','Nothing of the road','Forest, plateau, gorges and palms']]),
p('Supratours runs this bus. The times change, so check them at the station in Fes the day before. Bring a jacket and a neck pillow, because the bus can be cold at night.'),
p('You arrive before sunrise and your room is not ready. Write to your hotel first. Ask if someone can meet the bus, and if you can rest there until check-in.'),
p('The bus gives you no camp and no camels. Book those yourself before you go. Count the bus both ways and the camp, then compare the total with a tour.'),
h2('merzouga-to-fes','Merzouga to Fes: What Changes on the Way Back'),
p('The road is the same, but the day is easier. On the way south you race the sunset. On the way north nothing waits for you except your riad.'),
p('So keep the long stops for this day. We leave Merzouga at about 08:00, walk through the Rissani souk, see a fossil workshop in Erfoud and still reach Fes in the early evening.'),
p('To split this side, sleep in Midelt again. On our '+a(W7,'7-day tour from Marrakech')+', it is about 4.5 hours to Midelt, then 4 hours to Fes. You arrive in the early afternoon.'),
p('Do you want only this direction? The '+a(MZF,'2-day Merzouga to Fes tour')+' starts with a night in the dunes. For the drive alone, there is a '+a(TR,'private transfer')+'.'),
note('Flying home from Fes?','Do not book a flight for the same evening without asking. See '+a(FL,'same day or next day after a desert tour')+'.'),
p('For a round trip, we suggest the '+a(F3,'3-day Fes to Merzouga tour')+', from €340 per person. A full day by the dunes sits between the two long drives. More choices are on '+a(FH0,'desert tours from Fes')+'.'),
]
FAQ=[
('Is there a train or a flight from Fes to Merzouga?','No train goes there, and Merzouga has no airport. There is a direct night bus. Most travellers go by car or with a tour.'),
('Can I drive from Fes to Merzouga in a rental car?','Yes. The road is paved all the way, and a normal car is enough. Leave early, fill the tank in Midelt and stop before dark.'),
('Is it safe to drive to Merzouga after dark?','We advise against it. You may meet animals, people walking and cars with weak lights. If it gets late, sleep in Errachidia.'),
('Can I feed the monkeys near Azrou?','No. Bread and sweets make them ill, and they learn to grab bags. Take your photos and keep the food in the car.'),
('Which day is the Rissani market?','Sunday, Tuesday and Thursday are the big days. The covered part has open stalls on other days too, but it is quieter.'),
]
FH,FI='Fes to Merzouga FAQ','fes-merzouga-faq'
if '--len' in sys.argv:
    for z in re.findall(r'<(?:p|li|td)>(.*?)</(?:p|li|td)>',''.join(B)):
        t=re.sub('<[^>]+>','',z)
        if len(t)>185:print(len(t),t[:70])
    for q,z in FAQ:
        if len(z)>150:print('faq',len(z),q)
    print(len(TITLE),len(DESC));sys.exit()
faq=f'<section class="card faq" style="margin-top:36px">\n        <h2 class="sec-title" id="{FI}"><span class="bar"></span> {FH}</h2>\n        '+''.join(f'<details><summary>{q}<span class="plus"></span></summary><p>{z}</p></details>' for q,z in FAQ)+'\n      </section>'
TOC.append((FI,FH))
assert not os.path.exists(F),'already built'
rd=lambda f:open(f,encoding='utf8',newline='').read()
s=rd(SRC).replace('\r\n','\n')
OH=re.search(r'<div class="page-hero__bg"><img src="/assets/images/([^"]+)"',s)[1]
def sub(pat,rep,fl=0):
    global s
    s,n=re.subn(pat,rep,s,flags=fl);assert n==1,(pat,n)
art='<article class="detail__main article">\n      '+'\n      '.join(B)+'\n      '+faq+'\n    </article>'
for u in set(re.findall(r'href="\.\./([^"#]+)',art)):assert os.path.exists(u),u
sub(r'<article class="detail__main article">.*?</article>',lambda m:art,re.S)
asd=re.search(r'<aside>.*?</aside>',s,re.S)[0]
asd=re.sub(r'(<nav class="article__toc">).*?(</nav>)',lambda k:k[1]+''.join(f'<a href="#{i}">{t}</a>' for i,t in TOC)+k[2],asd,flags=re.S)
uls=re.findall(r'<ul class="article__related">.*?</ul>',asd,re.S);assert len(uls)==2
def rel(old,items):
    ic=re.search(r'<svg.*?</svg>',old,re.S)[0]
    return '<ul class="article__related">'+''.join(f'<li><a href="../{u}">{ic}<span>{t}</span></a></li>' for u,t in items)+'</ul>'
asd=asd.replace(uls[0],rel(uls[0],[(F3,'3-Day Fes to Merzouga Tour'),(F2,'2-Day Fes to Merzouga Tour'),(MZF,'2-Day Merzouga to Fes Tour')]))
asd=asd.replace(uls[1],rel(uls[1],[(TD,'Marrakech to Fes: Train or Desert'),(HC,'Merzouga Hotel or Camp'),(PK,'What to Pack for Morocco')]))
sub(r'<aside>.*?</aside>',lambda k:asd,re.S)
sub(r'(<div class="page-hero__bg">)<img [^>]*>',lambda k:k[1]+f'<img src="/{I}{HERO}" alt="{HALT}" width="{HW}" height="{HH}" loading="eager" fetchpriority="high">')
sub(r'<h1>.*?</h1>',f'<h1>{H1}</h1>')
sub(r'(<h2 id="hcta-title">).*?(</h2>)',lambda k:k[1]+'Plan Your Trip from Fes to Merzouga'+k[2])
sub(r'(<p class="hcta__sub">).*?(</p>)',lambda k:k[1]+'Send us your dates and who is travelling. We tell you if one day on the road is fine, or if a night in Midelt is better.'+k[2],re.S)
s=s.replace('29 December 2026','31 December 2026')
i=s.index('</head>');head,body=s[:i],s[i:]
old=json.loads(next(z for z in re.findall(r'<script type="application/ld\+json">(.*?)</script>',head,re.S) if '"BlogPosting"' in z))
ot=re.search(r'<title>(.*?)</title>',head)[1];od=re.search(r'<meta name="description" content="([^"]*)"',head)[1]
head=head.replace(f'<title>{ot}</title>',f'<title>{TITLE}</title>').replace(f'content="{ot}"',f'content="{TITLE}"').replace(f'content="{od}"',f'content="{DESC}"')
head=re.sub(r'(<meta name="keywords" content=")[^"]*',lambda z:z[1]+'fes to merzouga, where to stop between fes and merzouga, where to stay between fes and merzouga, fes to merzouga drive, fes to merzouga bus, merzouga to fes',head)
head=re.sub(r'<script type="application/ld\+json">\{"@context":"https://schema.org","@type":"(BlogPosting|BreadcrumbList|FAQPage)".*?</script>\n?','',head,flags=re.S)
old.update(headline=H1,description=DESC,image=U+I+HERO,datePublished='2026-12-31',mainEntityOfPage=url);old.pop('dateModified',None)
bc={"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":k+1,"name":n,"item":z} for k,(n,z) in enumerate([("Home",U),("Blog",U+"blog.html"),(H1,url)])]}
fq={"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":z}} for q,z in FAQ]}
head=head.rstrip()+'\n'+'\n'.join('<script type="application/ld+json">'+json.dumps(d,ensure_ascii=False,separators=(',',':'))+'</script>' for d in(old,bc,fq))+'\n'
head=head.replace(SRC,F).replace(OH,HERO)
head=re.sub(r'(<meta property="og:image" content=")[^"]*',lambda z:z[1]+U+I+HERO,head)
s=head+body
# blog list and sitemap: prepared before anything is written
b=rd('blog.html');nl='\r\n' if '\r\n' in b else '\n';b=b.replace('\r\n','\n')
def r1(o,n):
    global b
    assert b.count(o)==1,(o,b.count(o));b=b.replace(o,n)
r1('numberOfItems":78','numberOfItems":79');r1('These 78 guides','These 79 guides');r1('All articles</span><b>78</b>','All articles</span><b>79</b>');r1('Sahara Desert</span><b>13</b>','Sahara Desert</span><b>14</b>');r1('Search 78 articles','Search 79 articles')
li=re.search(r'\{[^{}]*"position":78,[^{}]*\}',b)[0]
r1(li,li+','+json.dumps({"@type":"ListItem","position":79,"name":H1,"url":url},ensure_ascii=False,separators=(',',':')))
k=b.index('id="sahara-desert-list">');i=b.index('<li>',k);j=b.index('</li>',i)+5
c=b[i:j]
c=re.sub(r'href="[^"]*"',f'href="{F}"',c,count=1)
c=re.sub(r'<img [^>]*>',f'<img src="/{I}{HERO}" alt="{H1}" width="{HW}" height="{HH}" loading="lazy">',c,count=1)
c=re.sub(r'(<h3 class="htour__title">).*?(</h3>)',lambda z:z[1]+H1+z[2],c)
c=re.sub(r'(<p class="htour__desc">).*?(</p>)',lambda z:z[1]+'The best stops on the road, who should sleep in Midelt, winter light and the night bus.'+z[2],c)
b=b[:i]+c+'\n        '+b[i:]
m=rd('sitemap.xml');o='  <url><loc>https://moroccotourshub.com/'+SRC+'</loc><lastmod>2026-12-29</lastmod><changefreq>weekly</changefreq><priority>0.6</priority></url>'
assert m.count(o)==1;ml='\r\n' if '\r\n' in m else '\n'
m=m.replace(o,o+ml+o.replace(SRC,F).replace('2026-12-29','2026-12-31'))
def crop(src,dst,top,w,h,q):
    im=Image.open(src).convert('RGB');W,H=im.size;nh=int(W/1.5);t=min(int(H*top),H-nh)
    im.crop((0,t,W,t+nh)).resize((w,h),Image.LANCZOS).save(I+dst,'WEBP',quality=q,method=6);print(dst,os.path.getsize(I+dst)//1024,'KB')
# temporary hero, until the owner approves unsplash.com/photos/uzM1XBFqa60 (Alexander Schimmeck, Valley of the Ziz)
im=Image.open(I+'ziz-valley-plateau.jpg').convert('RGB').crop((0,0,975,650)).resize((HW,HH),Image.LANCZOS);im.save(I+HERO,'WEBP',quality=74,method=6)
crop(I+'ziz-valley-palm-grove-hero.webp','ziz-valley-palms-viewpoint-fig.webp',0,900,600,74)
w=lambda f,t:open(f,'w',encoding='utf8',newline='').write(t)
w(F,s);w('blog.html',b.replace('\n',nl));w('sitemap.xml',m)
print(len(TITLE),len(DESC),'left:',re.findall(r'.{30}(?:Casablanca|Rabat).{30}',s[s.index('<h1>'):s.index('</article>')])[:12],re.findall(r'.{20}casablanca-to-sahara.{20}',s)[:5])
