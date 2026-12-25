# One-off build of blog/marrakech-to-merzouga-route-guide.html (2026-12-25). Do not re-run on the finished page.
import re,json,html
F='blog/marrakech-to-merzouga-route-guide.html'
U='https://moroccotourshub.com/'
s=open(F,encoding='utf8',newline='').read()
nl='\r\n' if '\r\n' in s else '\n'
s=s.replace('\r\n','\n')
TITLE='Marrakech to Merzouga: Drive Time, Best Stops and Bus'
DESC='Marrakech to Merzouga is about 560 km, 9 to 10 hours by car. See the drive time between stops, where to sleep on the way, and the bus and flight options.'
H1='Marrakech to Merzouga: Route, Stops and Drive Time'
ALT='Bends of the Dades Gorge road, a detour on the way from Marrakech to Merzouga'
def mp(*a): return '<p class="m-paras">'+' '.join(f'<span>{x}</span>' for x in a)+'</p>'
def p(x): return f'<p>{x}</p>'
def h2(i,t): TOC.append((i,t)); return f'<h2 class="article__h2" id="{i}">{t}</h2>'
def h3(t): return f'<h3 class="article__h3">{t}</h3>'
def fig(f,a): return f'<figure class="article__fig"><img src="/assets/images/{f}" alt="{a}" width="900" height="600" loading="lazy"></figure>'
def table(c,head,rows):
    return f'<div class="dt-acc-wrap"><table class="dt-acc sdh-table mz-months{c}"><thead><tr>'+''.join(f'<th scope="col">{x}</th>' for x in head)+'</tr></thead><tbody>'+''.join('<tr><th scope="row">'+r[0]+'</th>'+''.join(f'<td>{x}</td>' for x in r[1:])+'</tr>' for r in rows)+'</tbody></table></div>'
def a(u,t): return f'<a href="../{u}">{t}</a>'
def ext(u,t): return f'<a href="{u}" target="_blank" rel="noopener">{t}</a>'
TOC=[]
T3='tours/3-days-desert-tour-marrakech-to-merzouga.html'; T4='tours/4-day-marrakech-to-merzouga-desert-tour.html'
T2='tours/2-day-marrakech-to-merzouga-desert-tour.html'; TF='tours/3-day-marrakech-to-fes-desert-tour.html'
TG='tours/3-day-marrakech-merzouga-group-tour.html'; TZ='tours/2-day-marrakech-to-zagora-desert-tour.html'; TR='tours/merzouga-transfers.html'
B=[
mp('Marrakech to Merzouga is about 560 km by road, or 9 to 10 hours in the car.','Most people split it over two days and sleep in the Dades Valley. Then they reach the dunes on the second afternoon.'),
mp('We drive this road with our guests all year.','Below you find the time between each stop, the places worth your time, and what changes if you take the bus or a rental car.'),
h2('how-far-is-merzouga','How Far Is Merzouga from Marrakech?'),
mp('Merzouga is about 560 km east of Marrakech, on the other side of the High Atlas.','The drive takes 9 to 10 hours. Lunch and long visits come on top.'),
mp('The distance is not the slow part. The mountains are.','The first 200 km, from Marrakech to Ouarzazate, take almost 4 hours. After Tinghir the land is flat and the road is quicker.'),
h2('route-stop-by-stop','Marrakech to Merzouga Route, Stop by Stop'),
p('The road is paved all the way to Merzouga village. These are the stages, in order:'),
table('',['Stage','Distance','Drive'],[
['Marrakech to Tizi n’Tichka','105 km','1 h 50'],
['Tichka to Ouarzazate','92 km','1 h 55'],
['Ouarzazate to Skoura','40 km','40 min'],
['Skoura to Kelaat M’Gouna','50 km','55 min'],
['Kelaat M’Gouna to Boumalne Dades','22 km','25 min'],
['Boumalne Dades to Tinghir','52 km','1 h'],
['Tinghir to Erfoud','142 km','2 h 35'],
['Erfoud to Merzouga','49 km','50 min']]),
'<p class="dt-acc__note">Driving only, without stops. Rounded from road-map data, December 2026.</p>',
mp('Two famous places are just off this line. Aït Ben Haddou adds about 25 minutes of driving, and the Todra Gorge about 40.','Both are worth it. Count the visits too, and one day is no longer enough.'),
h2('where-to-stop','Where to Stop between Marrakech and Merzouga'),
p('If you only have time for two stops, choose Aït Ben Haddou and the Todra Gorge.'),
h3('Tizi n’Tichka pass'),
mp('This is the top of the road, at 2,260 m. Stop for ten minutes and look back at the bends.','It is often windy and much colder than Marrakech, so keep a jacket in the car and not in the suitcase.'),
h3('Aït Ben Haddou'),
mp('This old village of red earth stands above the Ounila river. Entry is free.','Cross the river and walk up to the old granary for the view. Eat after the walk, not before, because the climb is in full sun.'),
fig('ait-ben-haddou-walk-card.webp','Earth lane leading up to the kasbahs of Aït Ben Haddou'),
h3('Skoura and the Valley of Roses'),
mp('Skoura is a palm grove with old kasbahs between the trees. Kelaat M’Gouna, 50 km further, is the rose town.','The roses bloom in spring, usually from mid-April to mid-May. In other months, buy your rose water and drive on.'),
h3('Dades Valley'),
mp('This is where we sleep on our 3-day and 4-day tours. The red cliffs start soon after Boumalne.','The famous bends are further up the gorge, on a side road. Go in the last hour of daylight or before breakfast.'),
h3('Tinghir and the Todra Gorge'),
mp('In Tinghir, stop at the viewpoint above the palm grove first. Then drive into the gorge and walk beside the water.','The road between the walls is flat, so children and grandparents can walk it too.'),
fig('todra-gorge-walk-card.webp','Visitors walking on the flat road between the walls of the Todra Gorge'),
h3('Rissani'),
mp('Rissani is the last town before the dunes. Its big market is on Sunday, Tuesday and Thursday, and the morning is best.','On another day, keep this time for Merzouga. Arrive two hours before sunset and you will not have to run for your camel.'),
fig('rissani-market-street-card.webp','Shaded market street in Rissani, the last town before Merzouga'),
h2('where-to-stay','Where to Stay between Marrakech and Merzouga'),
mp('The Dades Valley is the best place to break the drive.','You do 6 to 7 hours on the first day. About 5 are left for the second, and you still arrive in time for the sunset camel ride.'),
table('',['Your time','Where you sleep','Longest day'],[
['2 days','Desert camp','10 to 11 h'],
['3 days','Dades, desert camp','9 to 10 h'],
['4 days','Dades, desert camp, Ouarzazate','6 to 7 h']]),
'<p class="dt-acc__note">Round trips from Marrakech, as on our own tours.</p>',
p(f'With 2 days it is possible, but you spend most of them in the car. If you can add one day, add it. Our comparison of {a("blog/3-days-vs-4-days-marrakech-to-merzouga.html","3 days and 4 days")} helps with the next choice.'),
h2('car-bus-flight-or-tour','How to Get from Marrakech to Merzouga: Car, Bus, Flight or Tour'),
p('The bus is the cheapest way, and a tour is the easiest. Only a car or a tour lets you stop on the way.'),
table(' mz-todo',['Way','Time','Stops','Cost'],[
['Rental car','9 to 10 h','Where you like','About 680 to 980 MAD for the drive, plus the rental'],
['Bus','12 to 16 h','None you choose','About 350 to 500 MAD with a change'],
['Flight to Errachidia','About 1 h, then 2 h by road','None','Ryanair about 340 to 1,900 MAD'],
['Private transfer','9 to 10 h','A few, agreed first',a(TR,'€280')+' per car, up to 3 people'],
['Shared tour, 3 days','Round trip','On the plan',a(TG,'From €305')+' per person'],
['Private tour, 2 to 4 days','Round trip','Where you like',a(T2,'From €235')+' per person']]),
f'<p class="dt-acc__note">Car, bus and flight costs are {ext("https://www.rome2rio.com/s/Marrakesh/Merzouga","Rome2Rio")} estimates, one way, December 2026. The others are our own prices.</p>',
h3('Bus from Marrakech to Merzouga'),
mp(f'Check with {ext("https://www.supratours.ma/","Supratours")} before you plan around the bus. Some booking sites list a direct day bus of about 12 hours.','Rome2Rio shows no direct bus, only a trip of about 16 hours with a change in Meknes.'),
mp('Either way, you pass the gorges without stopping and arrive late.','Sleep in Merzouga village that night, and book your camel ride for the next day.'),
h3('Flight from Marrakech to Errachidia'),
mp('Errachidia is the closest airport, about 2 hours by road from Merzouga. Ryanair flies there from Marrakech, but not every day.','Royal Air Maroc flies from Casablanca. Book your car from the airport before you land.'),
h2('self-drive','Driving from Marrakech to Merzouga Yourself'),
p('You can drive it in a normal car. You need patience in the mountains, and two days at least.'),
'<ul class="article__ul"><li><strong>Cross the Tichka in daylight.</strong> The bends are long, and trucks climb slowly. Do not overtake because someone behind you is in a hurry.</li><li><strong>Do not drive at night.</strong> People, donkeys and bikes without lights use the same road.</li><li><strong>Fill the tank in Ouarzazate and Tinghir.</strong> After Tinghir the towns are further apart.</li><li><strong>Keep to the speed limit in every village.</strong> Have your licence and the rental papers close to you for police checks.</li><li><strong>Stay on the tarmac in Merzouga.</strong> Rental cars get stuck in the sand. Ask your camp where to park and who picks you up.</li></ul>',
p(f'Who should not drive? Anyone who lands in the morning and wants to reach the Dades the same evening. Sleep in Marrakech first, or let a driver take the wheel.'),
h2('tichka-in-winter','The Tizi n’Tichka Pass in Winter'),
mp('The pass is open on most winter days. From December to March, snow can close it for a few hours, sometimes for a day or more.',f'It happened in {ext("https://h24info.ma/maroc/societe/marrakech-ouarzazate-route-rouverte-chutes-de-neige/","January 2026")}, and the road opened again after the snow was cleared.'),
mp('We check the road before we leave. If it is closed, we wait or change the plan with you.','On your own, ask your hotel that morning and keep one free night before your flight home.'),
fig('atlas-snow-autumn-card.webp','Snow on the High Atlas mountains south of Marrakech'),
mp('Winter days are short too. In late December the sun sets in Merzouga at about 17:20.','That is why our 2-day tour leaves Marrakech at 05:00 from November to February.'),
h2('way-back','The Way Back: Dades, Draa Valley or Fes'),
p('You do not have to see the same road twice. There are three ways to leave Merzouga:'),
'<ul class="article__ul"><li><strong>The same road, by Tinghir:</strong> good if you skipped a stop on the way.</li><li><strong>The Draa Valley, by Alnif, N’Kob and Agdz:</strong> almost the same distance to Marrakech, with fewer cars and a long line of date palms. We take this road on our round trips.</li><li><strong>North to Fes, by Midelt:</strong> about 470 km and 8 hours with stops. You pass the cedar forest near Ifrane.</li></ul>',
p(f'If Fes is on your list, do not go back to Marrakech. The {a(TF,"3-day desert tour from Marrakech to Fes")} takes the same road to the dunes, then goes north.'),
h2('plan-your-trip','Which Marrakech to Merzouga Trip Fits You?'),
f'<ul class="article__ul"><li><strong>Three days:</strong> our {a(T3,"private 3-day tour to Merzouga")} has all the main stops and a night in the dunes, from €340 per person.</li><li><strong>Long drives are hard for you:</strong> the {a(T4,"4-day tour")} adds a night in Ouarzazate on the way home.</li><li><strong>Only two days, and less road:</strong> {a(TZ,"Zagora")} is about 360 km from Marrakech. The dunes there are low, so read {a("blog/merzouga-or-zagora.html","Merzouga or Zagora")} first.</li></ul>',
p(f'Staying longer at the dunes? See the {a("blog/best-things-to-do-in-merzouga.html","best things to do in Merzouga")}. You can also send us your dates on {ext("https://wa.me/212621460083","WhatsApp")}, and we tell you honestly which plan fits.'),
]
FAQ=[
('Can you go from Marrakech to Merzouga in one day?','Yes, one way. It takes 9 to 10 hours, so leave by 06:00 and keep your stops short. A return trip on the same day is not possible.'),
('Is there a train from Marrakech to Merzouga?','No. The railway does not reach Merzouga or Ouarzazate. You can take a train to Meknes or Fes and continue by bus, but it is a long way around.'),
('Do you need a 4x4 to reach Merzouga?','No, a normal car is enough for the village. You need a 4×4 or a camel for the last part, from the village to a camp in the dunes.'),
('Is there a desert closer to Marrakech than Merzouga?','Yes. Agafay is a stone desert close to the city, good for one evening. Zagora is about 7 hours away and has low dunes. For high dunes, Merzouga is worth the road.'),
('Is the road bad for car sickness?','The bends of the Tichka are the hard part, about the first 4 hours. Sit in front, eat something light and stop for air. After Ouarzazate the road is much straighter.'),
]
FH='Marrakech to Merzouga FAQ'
faq='<section class="card faq" style="margin-top:36px">\n        <h2 class="sec-title" id="route-faq"><span class="bar"></span> '+FH+'</h2>\n        '+''.join(f'<details><summary>{q}<span class="plus"></span></summary><p>{x}</p></details>' for q,x in FAQ)+'\n      </section>'
TOC.append(('route-faq',FH))
art='<article class="detail__main article">\n      '+'\n      '.join(B)+'\n      '+faq+'\n    </article>'
s=re.sub(r'<article class="detail__main article">.*?</article>',lambda m:art,s,count=1,flags=re.S)
# aside, copied from the model layout
m=open('blog/best-things-to-do-in-merzouga.html',encoding='utf8').read().replace('\r\n','\n')
asd=re.search(r'<aside>.*?</aside>',m,re.S).group(0)
asd=re.sub(r'(<nav class="article__toc">).*?(</nav>)',lambda k:k[1]+''.join(f'<a href="#{i}">{t}</a>' for i,t in TOC)+k[2],asd,flags=re.S)
uls=re.findall(r'<ul class="article__related">.*?</ul>',asd,re.S)
def rel(old,items):
    ic=re.search(r'<svg.*?</svg>',old,re.S).group(0)
    return '<ul class="article__related">'+''.join(f'<li><a href="../{u}">{ic}<span>{t}</span></a></li>' for u,t in items)+'</ul>'
asd=asd.replace(uls[0],rel(uls[0],[(T3,'3-Day Marrakech to Merzouga Desert Tour'),(T4,'4-Day Marrakech to Merzouga Desert Tour'),(TF,'3-Day Marrakech to Fes Desert Tour'),(TG,'3-Day Shared Desert Tour'),(TR,'Private Merzouga Transfers')]))
asd=asd.replace(uls[1],rel(uls[1],[('blog/3-days-vs-4-days-marrakech-to-merzouga.html','3 Days or 4 Days to Merzouga'),('blog/merzouga-or-zagora.html','Merzouga or Zagora'),('blog/best-things-to-do-in-merzouga.html','Best Things to Do in Merzouga')]))
s=re.sub(r'<aside>.*?</aside>',lambda k:asd,s,count=1,flags=re.S)
# hero
s=re.sub(r'(<div class="page-hero__bg"><img src="/assets/images/dades-road.jpg") alt="[^"]*"',lambda k:f'{k[1]} alt="{ALT}" width="1080" height="1349"',s)
s=re.sub(r'<h1>.*?</h1>',f'<h1>{H1}</h1>',s)
s=re.sub(r'(<p class="article__meta">.*?</svg>).*?</p>',lambda k:k[1]+' 12 August 2026 · Updated 25 December 2026 · Morocco Tours Hub team</p>',s,flags=re.S)
s=re.sub(r'(<h2 id="hcta-title">).*?(</h2>)',r'\1Plan Your Marrakech to Merzouga Trip\2',s)
s=re.sub(r'(<p class="hcta__sub">).*?(</p>)',r'\1Send us your dates and how many days you have. We reply with a route, the stops and a clear price.\2',s,flags=re.S)
# head
s=re.sub(r'<title>.*?</title>',f'<title>{TITLE}</title>',s)
for k in ('name="description"','property="og:description"','name="twitter:description"'): s=re.sub(rf'(<meta {k} content=")[^"]*',lambda z:z[1]+DESC,s)
for k in ('property="og:title"','name="twitter:title"'): s=re.sub(rf'(<meta {k} content=")[^"]*',lambda z:z[1]+TITLE,s)
s=s.replace('<meta property="og:type" content="website">','<meta property="og:type" content="article">')
s=re.sub(r'(<meta name="keywords" content=")[^"]*',r'\1marrakech to merzouga, marrakech to merzouga by car, marrakech to merzouga bus, how far is merzouga from marrakech, where to stop between marrakech and merzouga',s)
ld=lambda d:'<script type="application/ld+json">'+json.dumps(d,ensure_ascii=False,separators=(',',':'))+'</script>'
mb=json.loads(next(x for x in re.findall(r'<script type="application/ld\+json">(.*?)</script>',m,re.S) if '"BlogPosting"' in x))
url=U+F
mb.update(headline=H1,description=DESC,image=U+'assets/images/dades-road.jpg',datePublished='2026-08-12',dateModified='2026-12-25',mainEntityOfPage=url if isinstance(mb.get('mainEntityOfPage'),str) else {**mb['mainEntityOfPage'],'@id':url})
bc={"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":i+1,"name":n,"item":x} for i,(n,x) in enumerate([("Home",U),("Blog",U+"blog.html"),("Marrakech to Merzouga",url)])]}
fq={"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":x}} for q,x in FAQ]}
head,rest=s.split('</head>',1)
head=re.sub(r'<script type="application/ld\+json">(?:(?!</script>).)*"@type":"(?:Article|BreadcrumbList|FAQPage|BlogPosting)"(?:(?!</script>).)*</script>\n?',lambda z:'' if '"TravelAgency"' not in z[0] else z[0],head,flags=re.S)
s=head.rstrip()+'\n'+ld(mb)+'\n'+ld(bc)+'\n'+ld(fq)+'\n</head>'+rest
open(F,'w',encoding='utf8',newline='').write(s.replace('\n',nl))
# index card and sitemap
b=open('blog.html',encoding='utf8',newline='').read()
b=b.replace('alt="Marrakech to Merzouga: The Complete Route Guide"',f'alt="{ALT}"').replace('<h3 class="htour__title">Marrakech to Merzouga: The Complete Route Guide</h3>',f'<h3 class="htour__title">{H1}</h3>').replace('How far is Marrakech to Merzouga, what are the stops, and how long does it take? A complete guide to the classic desert route — by car or on a tour.','The drive time between each stop, where to sleep on the way, and how the car, bus, flight and tour compare.')
open('blog.html','w',encoding='utf8',newline='').write(b)
x=open('sitemap.xml',encoding='utf8',newline='').read()
x=x.replace(url+'</loc><lastmod>2026-11-09',url+'</loc><lastmod>2026-12-25'); open('sitemap.xml','w',encoding='utf8',newline='').write(x)
