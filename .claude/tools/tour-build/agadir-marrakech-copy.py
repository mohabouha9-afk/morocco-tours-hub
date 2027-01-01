# Agadir to Marrakech (NEW post), 2027-01-01. Shell: Casablanca to Fes. Run once, never again.
# Usage, from the project root: python .claude/tools/tour-build/agadir-marrakech-copy.py --len (lengths only), then without --len (build)
import re,json,os,sys
from PIL import Image
F='blog/agadir-to-marrakech.html';SRC='blog/casablanca-to-fes.html'
U='https://moroccotourshub.com/';url=U+F;I='assets/images/'
HERO='imsouane-bay-agadir-to-marrakech-hero.webp';HW,HH=1500,1000
HALT='Imsouane bay on the coast road from Agadir to Marrakech'
TITLE='Agadir to Marrakech: Motorway, Essaouira or the Desert?'
H1='Agadir to Marrakech: Which Route for the Days You Have'
DESC='Agadir to Marrakech takes 3 hours by motorway and about 3 h 45 by bus. See when to go by Essaouira or the desert instead, and how to time a flight home.'
T6='tours/6-day-morocco-tour-agadir-essaouira-marrakech.html';T4='tours/4-day-desert-tour-agadir-merzouga-marrakech.html';T3='tours/3-day-desert-tour-from-agadir.html'
TR='tours/4-day-marrakech-essaouira-agadir-tour.html'
AG='destinations/agadir.html';ES='destinations/essaouira.html';AS='blog/agadir-to-sahara-desert.html';FL='blog/flight-after-desert-tour.html';GA='blog/how-to-get-around-morocco.html'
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
CTM='https://booking.ctm.ma/';ADM='https://www.adm.co.ma/fr/grille-tarifaire-sur-le-reseau'
LE='https://fr.le360.ma/societe/autoroute-agadir-marrakech-le-calvaire-des-usagers-face-a-des-travaux-interminables-et-des-peages_NZ5ISNBIDZFYXCWAWCMENYWK4A/'
B=[
p('From Agadir to Marrakech, the motorway takes about 3 hours by car and 3 h 45 by bus. With only one day, go that way. With two days, sleep in Essaouira. With three or four, you can cross the Sahara and finish in Marrakech.'),
p('There is no train. And there is one gap to know before you plan your afternoon: in the January 2027 timetable, CTM has no bus between 16:00 and 22:00.'),
h2('by-days','Agadir to Marrakech by Number of Days'),
p('Count the days between your last night in Agadir and your first night in Marrakech. Then choose your line:'),
T(['You have','Route','On the road','What you see'],[
['Half a day','Motorway','3 h','Hills from the window'],
['1 full day','Essaouira, lunch stop','6 h','The port and the medina, quickly'],
['2 days','Night in Essaouira','3 h a day','Imsouane, sunset, a slow morning'],
['3 days','Sahara, 2 nights','7 to 10 h a day','Aït Ben Haddou and the dunes'],
['4 days','Sahara, 3 nights','5 to 7 h a day','The dunes and the gorges']]),
p('Our advice for most people is the second night. Two days by Essaouira cost you one more hotel, and the journey becomes part of the holiday.'),
p('Do you still have to book your flights? Land in Agadir and fly home from Marrakech. You save the road back, and that is half a day.'),
h2('by-car','Agadir to Marrakech by Car on the Motorway'),
p('The distance is about 250 km, almost all motorway. It starts behind Agadir, climbs through dry hills, then runs flat to Marrakech. From Taghazout, add about 20 minutes.'),
p('<strong>The toll</strong> for a car is 79 MAD to the Marrakech Targa exit. To the Palmeraie exit it is 98 MAD. These are the amounts on '+X(ADM,'the motorway company’s price list')+', read on 1 January 2027. Keep cash ready.'),
p('<strong>The slow part</strong> is the climb between Amskroud and Argana, soon after Agadir. Trucks crawl there. In August 2026 the '+X(LE,'Moroccan press')+' also reported long roadworks on this part.'),
p('We found no end date for the works. So add 30 to 60 minutes, and drive this climb in daylight. Leave Agadir by 09:00 and you are in Marrakech for lunch.'),
p('<strong>With a rental car,</strong> ask two things before you sign. What is the fee to leave the car in Marrakech? And where can you park near your riad? Cars cannot enter most lanes of the old town.'),
p('<strong>You do not want to drive?</strong> '+a('contact.html','Ask us for a private car')+', one way from your hotel. Tell us if you want to go direct or stop by the sea, and we give you the price first.'),
p('<strong>By shared taxi,</strong> you start in Inezgane, south of Agadir. The car leaves when all six seats are sold, and your suitcase may cost extra. Agree the price first. With big bags, the bus is easier.'),
note('Want a stop on the way?','Taroudant has long red walls and calm souks. It adds about 1.5 hours of driving. Go in the morning, have lunch there, then join the motorway.'),
h2('by-bus','Bus from Agadir to Marrakech'),
p('CTM is the easiest company to plan with. You get a numbered seat, and big bags go in the hold. These were the departures for the first full week of January 2027:'),
T(['From Agadir','In Marrakech','Good for'],[
['05:15','09:00','An afternoon flight'],
['08:30','12:10','Lunch in Marrakech'],
['09:30','13:10','A calm start'],
['12:00','15:45','Hotel check-in'],
['13:00','16:50','A last beach morning'],
['15:00','18:45','More leg room (Premium)'],
['16:00','19:40','The last one before night']]),
p('There are also night buses at 22:00, 23:00 and 00:15. They arrive between 01:30 and 03:20. We do not advise them, unless your riad has agreed to open the door at that hour.'),
p('<strong>The price</strong> was 135 MAD, and 170 MAD in Premium. Times change with the season, so check your date on '+X(CTM,'the CTM booking site')+'.'),
p('<strong>Your bags:</strong> CTM takes two in the hold, up to 20 kg each. You pay a few dirhams for them at the station, so come 30 minutes early.'),
p('<strong>The stations:</strong> in Agadir, CTM is on Boulevard Abderrahim Bouabid, away from the beach. In Marrakech it is in Gueliz, the new town. You need a small taxi at both ends.'),
p('Supratours also runs this road. Its stop in Marrakech is next to the train station. Choose it if you continue by train to Casablanca or Fes.'),
h2('via-essaouira','Agadir to Marrakech via Essaouira'),
p('This way you drive about 6 hours, not 3, and you see the ocean for half of it. There is no motorway and no toll. These are the stages:'),
T(['Stage','Driving','Why stop'],[
['Agadir to Taghazout','25 min','Coffee above the beach'],
['Taghazout to Imsouane','1 h 25','Surfers and grilled fish'],
['Imsouane to Essaouira','1 h 40','Argan hills, then the port'],
['Essaouira to Marrakech','2.5 to 3 h','Flat road, one coffee stop']]),
p('<strong>In two days,</strong> leave Agadir at about 09:30 and eat in Imsouane. You reach Essaouira by mid-afternoon. Go up on the Skala du Port first, because it closes at about 17:00.'),
p('The next morning is the best part. The day visitors from Marrakech only arrive near 11:00. Before that, the medina belongs to the cats and the bread sellers. Leave after lunch.'),
fig('essaouira-port-agadir-to-marrakech-fig.webp','Blue fishing boats below the Skala du Port in Essaouira, the night stop from Agadir to Marrakech'),
p('<strong>In one day</strong> it works, but it is tight. Leave at 08:00 and take a short coffee in Imsouane. You have about 3 hours in Essaouira, and you reach Marrakech at about 18:30.'),
p('Do not do it in one day with small children or with a flight that evening. Take the motorway, and keep Essaouira for '+a('tours/marrakech-to-essaouira-day-trip.html','a day trip from Marrakech')+'.'),
p('<strong>After heavy rain,</strong> ask before you leave. The coast road was cut near Tamanar in January 2026. It is also being widened in places, so expect some slow kilometres.'),
note('Goats in the argan trees?','By the main road, herders often put them there and ask for a tip. If you do not want that, tell your driver before the first stop.'),
p('By bus, you change in Essaouira and you miss Imsouane. By car, you stop where you like. Our '+a(T6,'6-day tour from Agadir to Marrakech')+' takes this road slowly, with two nights in Taghazout and one in Essaouira.'),
h2('through-the-desert','Agadir to Marrakech Through the Sahara Desert'),
p('On the map, the desert can look like a small detour. It is not. The road by the Merzouga dunes is about 1,350 km, five times the motorway. You need three days at the very least.'),
p('But if you want the Sahara anyway, this is a good way to do it. You never drive back to Agadir, and you end in the city of your flight:'),
T(['','3 days','4 days'],[
['Night 1','Aït Ben Haddou','Ouarzazate'],
['Night 2','Camp in the dunes','Camp in the dunes'],
['Night 3','You are in Marrakech','Dades Valley'],
['Longest day','9 to 10 h','6 to 7 h'],
['Choose it if','Your dates are fixed','You want time for the gorges']]),
p('The last day of the '+a(T3,'3-day tour')+' is long. You see the sunrise in the dunes and reach Marrakech in the evening. If you can find one more day, take the '+a(T4,'4-day tour')+'.'),
p('The first day goes through Taroudant and Taliouine. A flood cut that road in November 2026. Our driver checks it the day before, and there is a second road if it is closed.'),
p('Only two days? Then leave the big dunes for another trip. Our post on '+a(AS,'Agadir to the Sahara desert')+' explains why, and which dunes are closer.'),
h2('flight-from-marrakech','Flying Home from Marrakech the Same Day'),
p('Count 7 hours back from your take-off. That is 3 hours on the road, 3 hours at the airport and 1 hour to spare. The result tells you how to travel:'),
T(['Flight','Leave by car','CTM bus'],[
['Before noon','Sleep in Marrakech','Sleep in Marrakech'],
['15:00','08:00','05:15'],
['18:00','11:00','09:30'],
['21:00','14:00','12:00']]),
p('The bus column is earlier for a reason. The bus is slower, and from the station you still need a taxi to the airport. We count 30 minutes for that.'),
p('<strong>From Essaouira</strong> the same 7 hours are right. The airport is on that side of Marrakech, so you do not cross the city.'),
p('<strong>Is your flight in the morning?</strong> Do not leave Agadir at 03:00. Go the day before, have dinner in Marrakech and sleep there. The airport is about 20 minutes from the medina.'),
p('Flying home after the desert is a different count. See '+a(FL,'how to plan a flight after a desert tour')+'.'),
h2('day-trip','Marrakech as a Day Trip from Agadir'),
p('It is possible, and many hotels in Agadir sell it. You spend 6 hours on the road for about 6 hours in the city. Leave at 07:00 and you are back at about 19:30.'),
p('In that time you can see one palace, the souks and Jemaa el-Fnaa in daylight. You miss the square in the evening, when the food stalls open. That is what most people come for.'),
fig('marrakech-rooftops-from-agadir-fig.webp','Marrakech rooftops with the Koutoubia minaret and the Atlas, three hours from Agadir'),
p('<strong>Skip it</strong> in July and August, with small children, or if long drives tire you. Sleep one night in Marrakech and come back the next afternoon. It is the same road, with twice the city.'),
p('<strong>If you book a group trip,</strong> ask how many shop stops there are, and how long you are free. Two stops for argan oil and spices can eat one of your six hours.'),
p('Staying on the beach after all? Our '+a(AG,'Agadir guide')+' has shorter days out, such as Paradise Valley and Taroudant.'),
]
FAQ=[
('Is there a train from Agadir to Marrakech?','No. The railway stops in Marrakech. A fast line to Agadir has been studied, but it has no opening date. Take the bus, or go by car.'),
('Can I fly from Agadir to Marrakech?','Do not count on it. We found no reliable direct flight. With a change in Casablanca, it takes longer than the road.'),
('Is the Tizi n’Test road a good way to Marrakech?','Not on a travel day. It is a narrow mountain road, 6 hours or more from Taroudant. It was damaged in the 2023 earthquake, and works continued in 2025.'),
('How do I get from Agadir airport to Marrakech?','By car you can go straight to the motorway, about 245 km and 3 hours. For the CTM bus, you first go into Agadir. After a late landing, sleep in Agadir.'),
('Is it the same from Marrakech to Agadir?','Yes, by car. By CTM bus it is a little faster, 3 to 3.5 hours, and there is a departure at 17:30. By the coast, sleep in Essaouira too.'),
]
FH,FI='Agadir to Marrakech FAQ','agadir-marrakech-faq'
LINKS=[
 (AG,'<p>The motorway takes about 3 hours. With four days,','<p>The <a href="../blog/agadir-to-marrakech.html">motorway between Agadir and Marrakech</a> takes about 3 hours. With four days,'),
 (AS,'Sleep there, then drive to Agadir the next day. It takes about 3 hours by motorway.','Sleep there, then drive to Agadir the next day. The <a href="../blog/agadir-to-marrakech.html">road between Agadir and Marrakech</a> takes about 3 hours by motorway.'),
 (T6,'<p>The motorway is about 250 km and takes','<p><a href="../blog/agadir-to-marrakech.html">The motorway</a> is about 250 km and takes'),
 (GA,'so changing from train to bus is easy.</span>','so changing from train to bus is easy. For one road with no train at all, see <a href="../blog/agadir-to-marrakech.html">Agadir to Marrakech</a>.</span>'),
]
if '--len' in sys.argv:
    for z in re.findall(r'<(?:p|li|td)>(.*?)</(?:p|li|td)>',''.join(B)):
        t=re.sub('<[^>]+>','',z)
        if len(t)>185:print(len(t),t[:70])
    for q,z in FAQ:
        if len(z)>165:print('faq',len(z),q)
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
asd=asd.replace(uls[0],rel(uls[0],[(T6,'6-Day Agadir to Marrakech Tour via Essaouira'),(T4,'4-Day Desert Tour from Agadir to Marrakech'),(TR,'4-Day Marrakech, Essaouira and Agadir Tour')]))
asd=asd.replace(uls[1],rel(uls[1],[(AG,'Agadir Travel Guide'),(ES,'Essaouira Travel Guide'),(AS,'Agadir to the Sahara Desert')]))
sub(r'<aside>.*?</aside>',lambda k:asd,re.S)
sub(r'(<div class="page-hero__bg">)<img [^>]*>',lambda k:k[1]+f'<img src="/{I}{HERO}" alt="{HALT}" width="{HW}" height="{HH}" loading="eager" fetchpriority="high">')
sub(r'<h1>.*?</h1>',f'<h1>{H1}</h1>')
sub(r'(<p class="article__meta">.*?</svg> )[^<]*?( · )',lambda k:k[1]+'1 January 2027'+k[2],re.S)
sub(r'(<h2 id="hcta-title">).*?(</h2>)',lambda k:k[1]+'Plan Your Trip from Agadir to Marrakech'+k[2])
sub(r'(<p class="hcta__sub">).*?(</p>)',lambda k:k[1]+'Send us your dates and your flight time. We tell you if the bus is enough, or plan a car by the coast or through the desert.'+k[2],re.S)
i=s.index('</head>');head,body=s[:i],s[i:]
old=json.loads(next(z for z in re.findall(r'<script type="application/ld\+json">(.*?)</script>',head,re.S) if '"BlogPosting"' in z))
ot=re.search(r'<title>(.*?)</title>',head)[1];od=re.search(r'<meta name="description" content="([^"]*)"',head)[1]
head=head.replace(f'<title>{ot}</title>',f'<title>{TITLE}</title>').replace(f'content="{ot}"',f'content="{TITLE}"').replace(f'content="{od}"',f'content="{DESC}"')
head=re.sub(r'(<meta name="keywords" content=")[^"]*',lambda z:z[1]+'agadir to marrakech, how to get from agadir to marrakech, agadir to marrakech bus, agadir to marrakech by car, agadir to marrakech via essaouira, marrakech to agadir',head)
head=re.sub(r'<script type="application/ld\+json">\{"@context":"https://schema.org","@type":"(BlogPosting|BreadcrumbList|FAQPage)".*?</script>\n?','',head,flags=re.S)
old.update(headline=H1,description=DESC,image=U+I+HERO,datePublished='2027-01-01',mainEntityOfPage=url);old.pop('dateModified',None)
bc={"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":k+1,"name":n,"item":z} for k,(n,z) in enumerate([("Home",U),("Blog",U+"blog.html"),(H1,url)])]}
fq={"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":z}} for q,z in FAQ]}
head=head.rstrip()+'\n'+'\n'.join('<script type="application/ld+json">'+json.dumps(d,ensure_ascii=False,separators=(',',':'))+'</script>' for d in(old,bc,fq))+'\n'
head=head.replace(SRC,F).replace(OH,HERO)
head=re.sub(r'(<meta property="og:image" content=")[^"]*',lambda z:z[1]+U+I+HERO,head)
s=head+body
# blog list, sitemap and links in: prepared before anything is written
b=rd('blog.html');nl='\r\n' if '\r\n' in b else '\n';b=b.replace('\r\n','\n')
def r1(o,n):
    global b
    assert b.count(o)==1,(o,b.count(o));b=b.replace(o,n)
r1('numberOfItems":90','numberOfItems":91');r1('These 90 guides','These 91 guides');r1('All articles</span><b>90</b>','All articles</span><b>91</b>');r1('Planning &amp; Practical</span><b>23</b>','Planning &amp; Practical</span><b>24</b>');r1('Search 90 articles','Search 91 articles')
li=re.search(r'\{[^{}]*"position":90,[^{}]*\}',b)[0]
r1(li,li+','+json.dumps({"@type":"ListItem","position":91,"name":H1,"url":url},ensure_ascii=False,separators=(',',':')))
k=b.index('id="planning-list">');i=b.index('<li>',k);j=b.index('</li>',i)+5
c=b[i:j]
c=re.sub(r'href="[^"]*"',f'href="{F}"',c,count=1)
c=re.sub(r'<img [^>]*>',f'<img src="/{I}{HERO}" alt="{H1}" width="{HW}" height="{HH}" loading="lazy">',c,count=1)
c=re.sub(r'(<h3 class="htour__title">).*?(</h3>)',lambda z:z[1]+H1+z[2],c)
c=re.sub(r'(<p class="htour__desc">).*?(</p>)',lambda z:z[1]+'Three hours by motorway, two days by Essaouira, or three to four days through the Sahara.'+z[2],c)
b=b[:i]+c+'\n        '+b[i:]
m=rd('sitemap.xml');o='  <url><loc>https://moroccotourshub.com/'+SRC+'</loc><lastmod>2027-01-01</lastmod><changefreq>weekly</changefreq><priority>0.6</priority></url>'
assert m.count(o)==1;ml='\r\n' if '\r\n' in m else '\n'
m=m.replace(o,o+ml+o.replace(SRC,F))
L='<a href="../'+F+'">';W={}
for f,o,n in LINKS:
    t=rd(f);assert t.count(o)==1,(f,t.count(o));W[f]=t.replace(o,n)
def box(src,dst,b,w,h,q):
    im=Image.open(I+src).convert('RGB').crop(b).resize((w,h),Image.LANCZOS);im.save(I+dst,'WEBP',quality=q,method=6);print(dst,os.path.getsize(I+dst)//1024,'KB')
box('imsouane-surf-waves.jpg',HERO,(0,900,1600,1967),HW,HH,72)
box('essaouira-port-blue-boats.jpg','essaouira-port-agadir-to-marrakech-fig.webp',(0,200,855,770),900,600,72)
box('marrakech-koutoubia-atlas-rooftops.webp','marrakech-rooftops-from-agadir-fig.webp',(300,0,1920,1080),900,600,70)
w=lambda f,t:open(f,'w',encoding='utf8',newline='').write(t)
w(F,s);w('blog.html',b.replace('\n',nl));w('sitemap.xml',m)
for f,t in W.items():w(f,t)
print('left:',re.findall(r'.{25}(?:casablanca-to-fes|Casablanca to Fes|Volubilis).{25}',s)[:8])
