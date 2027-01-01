# Marrakech to Chefchaouen (NEW post), 2027-01-01. Shell: Fes to Chefchaouen, where to stop. Run once, never again.
# Usage, from the project root: python .claude/tools/tour-build/marrakech-chefchaouen-copy.py --len (lengths only), then without --len (build)
import re,json,os,sys
from PIL import Image
F='blog/marrakech-to-chefchaouen.html';SRC='blog/fes-to-chefchaouen-where-to-stop.html'
U='https://moroccotourshub.com/';url=U+F;I='assets/images/'
HERO='marrakech-to-chefchaouen-blue-town-hero.webp';HW,HH=1500,1000
HALT='Blue and white houses of Chefchaouen on the hillside, the end of the road from Marrakech to Chefchaouen'
TITLE='Marrakech to Chefchaouen: Plan It by the Days You Have'
H1='Marrakech to Chefchaouen: How to Get There by the Days You Have'
DESC='Marrakech to Chefchaouen is about 565 km, 8 hours by car, with no direct train or bus. See what works with 3, 5 or 7 days and where to sleep on the way.'
T7='tours/7-day-marrakech-to-tangier-tour.html';T12='tours/12-day-marrakech-to-casablanca-tour.html';T_ES='tours/3-day-marrakech-essaouira-tour.html'
DT='tours/tangier-to-chefchaouen-day-trip.html';OZ='tours/marrakech-to-ouzoud-waterfalls-day-trip.html'
HUB='destinations/chefchaouen.html';SC='blog/sahara-desert-or-chefchaouen.html';FC='blog/fes-to-chefchaouen-where-to-stop.html';BC='blog/best-things-to-do-in-chefchaouen.html'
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
p('Marrakech to Chefchaouen is about 565 km, or 8 hours of driving. No train or bus goes all the way. With 5 days or more, go one way: sleep in Rabat, continue to Chefchaouen, then fly home from Tangier or Fes.'),
p('With 3 or 4 days and a flight from Marrakech, choose another place. You would spend two of those days in a car. Before you plan anything, look at one thing: the city of your flight home.'),
h2('how-far','How Far Is Chefchaouen from Marrakech?'),
p('The normal road goes by Casablanca and Rabat. It is motorway as far as Rabat and a little beyond. Then the road gets slower, and the last hour and a half climbs into the Rif Mountains.'),
T(['Part of the road','Distance','Driving'],[
['Marrakech to Rabat','320 km','3.5 to 4 h'],
['Rabat to Chefchaouen','245 km','4 to 4.5 h'],
['The whole road','565 km','About 8 h']]),
p('These times come from a route planner and our own tours. They are without lunch, fuel or city traffic. With real stops, one day becomes 10 hours.'),
p('So a day trip from Marrakech to Chefchaouen does not work. You would drive 16 hours to walk for one. If someone sells you that day, ask for the hours in writing.'),
h2('by-days','Marrakech to Chefchaouen by Number of Days'),
p('Count only your full days in Morocco, without the flights. Then look at where you fly home from, because it changes the answer:'),
T(['Full days','Our advice','How it looks'],[
['3 or 4','Skip Chefchaouen','Marrakech with '+a(T_ES,'a night in Essaouira')],
['5','One way, by Rabat','1 night in Marrakech, 1 in Rabat, 2 in Chefchaouen, then Tangier'],
['6','One way, by Rabat','The same, with a last night in Fes or Tangier'],
['7','Desert, Fes, Chefchaouen','Our '+a(T7,'7-day tour to Tangier')],
['8 to 12','The same, more slowly','Our '+a(T12,'12-day tour to Casablanca')+' adds the coast']]),
p('With 5 or 6 days you can have the blue town or the big dunes, not both. For a first trip from Marrakech, we choose the dunes. Not sure? Read '+a(SC,'Sahara desert or Chefchaouen')+' before you book.'),
note('Is your return flight from Marrakech?','Then add a day and a half for the way back. First check a new flight home from Tangier or Fes. It can cost less.'),
h2('train-bus-car','Train, Bus, Flight or Private Car'),
p('Every way ends on a road, because Chefchaouen has no station and no airport. This is how the four ways compare:'),
T(['','Time','Changes','Best for'],[
['Train, then car or bus','8 to 10 h','2','Two people who like trains'],
['Bus','11 to 16 h','1','A small budget'],
['Flight to Tangier, then car','5 to 6 h','1','Few days, little luggage'],
['Private car','8 h, plus stops','None','Families, groups, bags']]),
p('<strong>Bus.</strong> You change once, in Rabat, Casablanca, Fes or Tangier. In the timetable we checked for 1 January 2027, the whole trip cost 355 to 385 MAD.'),
p('Look at the arrival time, not only the price. On that timetable, every bus that left Marrakech after 03:00 arrived at 20:00. You then look for your riad in the dark, uphill, with your bags. Check your date on '+X('https://www.ctm.ma/','the CTM website')+'.'),
p('<strong>Flight.</strong> Ryanair flies from Marrakech to Tangier in about 1 hour 15 minutes, but not every day. See the days on '+X('https://www.ryanair.com/gb/en/flights/flights-from-marrakesh-to-tangier','the Ryanair page')+' before you plan around it. From Tangier airport, the drive is a little over 2 hours.'),
p('<strong>Private car.</strong> You leave from your riad and stop where you like, and the bags never move. For two people it costs more than the train. For four or five, compare the full price, not the seat price. You can '+a('contact.html','ask us for a private trip')+'.'),
h2('where-to-sleep','Where to Sleep on the Way: Rabat, Fes or Tangier'),
p('For the direct road, sleep in Rabat. It cuts the drive into two similar halves, and both end in daylight. The other two cities are better for other plans:'),
T(['Night in','Next day','Choose it if'],[
['Rabat','4 to 4.5 h','You come straight from Marrakech by car'],
['Fes','3.5 to 4 h','You have 2 nights for Fes, or come from the desert'],
['Tangier','2 to 2.5 h','You take the train or the plane']]),
p('Do not go by Fes only to break the road. That way is about 720 km, so you add two hours of driving. Fes also needs a full day on foot. One evening there is a waste.'),
p('Why not Casablanca? It is too close to Marrakech. You would still have 5 hours or more for the next day.'),
fig('rabat-udayas-ocean-marrakech-to-chefchaouen-fig.webp','Atlantic Ocean from the Kasbah of the Udayas in Rabat, halfway from Marrakech to Chefchaouen'),
h2('hour-by-hour','The Drive by Rabat, Hour by Hour'),
p('This is the plan we suggest for two calm days. You see Rabat in the first afternoon and reach Chefchaouen in time for the sunset, even in December:'),
T(['Time','Day 1: Marrakech to Rabat'],[
['09:00','Leave Marrakech by the motorway'],
['11:00','Coffee and fuel at a service area'],
['13:15','Lunch in Rabat'],
['15:00','Hassan Tower, then the Kasbah of the Udayas'],
['Evening','Dinner and night in Rabat']]),
T(['Time','Day 2: Rabat to Chefchaouen'],[
['09:00','Leave Rabat, after the morning traffic'],
['12:15','Lunch in Ouazzane, before the bends'],
['14:45','Chefchaouen. Walk from the gate to your riad'],
['16:00','Up to the Spanish Mosque for the sunset']]),
p('The path to the Spanish Mosque takes 20 to 30 minutes uphill. Bring a light for the way down. In December the sun sets at about 17:10, and in June at about 19:35. In summer, rest first and go up later.'),
p('Can you do it in one day? Yes, from April to September. Leave Marrakech at 07:00 and you arrive at about 17:00. In winter the last bends are in the dark, so we do not advise it.'),
note('Travelling with children or a sore back?','Keep the two days, and put the longer stop before Ouazzane. The road is easier until there. On the bends after it, nobody wants to read or look at a phone.'),
p('From November to March, heavy rain can damage the road after Ouazzane. A part of it '+X('https://medias24.com/2026/01/07/au-dela-des-intemperies-les-causes-de-laffaissement-dun-troncon-de-la-rn13-entre-chefchaouen-et-ouezzane-1608159/','sank in January 2026')+'. After wet days, ask your riad about the road and leave an hour earlier.'),
h2('train-then-car','Train to Tangier, Then a Car'),
p('This is the best way without a long car day. The train from Marrakech to Tangier takes about 5 to 6.5 hours, with one change. The second part can be the fast train, Al Boraq.'),
p('Timetables changed in September 2026 because of works on the line. Old blogs may send you to the wrong station for the change. Check your date on '+X('https://www.oncf-voyages.ma/','the ONCF ticket website')+', and follow what your ticket says.'),
fig('marrakech-train-station-to-chefchaouen-fig.webp','Marrakech train station, the start of the trip to Chefchaouen by train'),
p('Then you have two good choices. Sleep in Tangier and go up the next morning. Or take a morning train and book a driver to meet you at the station. From there it is 2 to 2.5 hours.'),
p('There are also buses from Tangier, about 2.5 hours. Ask where your bus leaves from. It may not be next to the train station, so leave time for a taxi.'),
note('Do you only need to see the town once?','Keep your bags in Tangier and take our '+a(DT,'Chefchaouen day trip from Tangier')+'. You have about 5 hours in the lanes, and you sleep near your flight or ferry.'),
h2('through-sahara','Through the Sahara and Fes Instead'),
p('With a week, do not take the motorway at all. The desert road also takes you north, and every day has something to see. These are the hours on our 7-day tour:'),
T(['Day','Route','On the road'],[
['1','Marrakech to Dades','About 7 h'],
['2','Dades to Merzouga','About 6.5 h'],
['3','Merzouga to Fes','About 8 h'],
['4','Fes on foot','None'],
['5','Fes to Chefchaouen','About 5 h'],
['6','Free day in Chefchaouen','None'],
['7','Chefchaouen to Tangier','About 2.5 h']]),
p('That is about 29 hours in the car, against 8 on the direct road. But you get the dunes, Fes and two nights in the blue town. On day 5 we stop at Roman Volubilis. See '+a(FC,'where to stop between Fes and Chefchaouen')+'.'),
h2('fly-home','Go Back to Marrakech or Fly Home from the North?'),
p('Fly home from the north if you can. Tangier airport is a little over 2 hours from Chefchaouen, and Fes is about 3.5 hours. When you search for flights, choose “multi-city”, not “return”.'),
p('Is your Marrakech ticket already paid? Then break the way back too. Drive to Tangier after breakfast, see the kasbah, and sleep there. The next day, take the train to Marrakech. Keep one more night before your flight.'),
h2('when-to-skip','When to Skip Chefchaouen'),
p('Chefchaouen is a lovely small town. But it is small, and one full day is enough. From Marrakech, we would leave it for another trip in these cases:'),
UL('<strong>You have 4 days or less.</strong> Go to Essaouira. It is 2.5 to 3 hours away, with a walled old town by the sea.',
'<strong>You only want blue photos.</strong> The Kasbah of the Udayas in Rabat has blue and white lanes, next to the ocean.',
'<strong>You want green hills and water.</strong> The '+a(OZ,'Ouzoud waterfalls')+' are a day trip from Marrakech.',
'<strong>You get sick on bends.</strong> Stay on the flat coast, between Casablanca, Rabat and Tangier.'),
p('Still dreaming of it? Then go, and sleep there two nights. The lanes are quiet before ten in the morning and after the day visitors leave. Our '+a(HUB,'Chefchaouen guide')+' shows what to see.'),
]
FAQ=[
('Is there a night train from Marrakech to Tangier?','Do not plan on it. The night train is reported as stopped because of works on the line. Ask ONCF before you travel, and keep a day train as your plan.'),
('What is the nearest airport to Chefchaouen?','Tetouan is the nearest, but it has few flights, and some months none. Tangier has many more, so most visitors use it. Fes is the third choice, about 3.5 hours away by car.'),
('How many nights do I need in Chefchaouen?','Two, if you come from Marrakech. With one night you arrive tired and leave after breakfast. With two you have a full day, and time for the Akchour waterfalls.'),
('Is it safe to drive to Chefchaouen at night?','We do not advise it. The last part has bends, little light, and sometimes people or animals on the road. Sleep in Rabat or Ouazzane and continue in the morning.'),
('Can I rent a car in Marrakech and leave it in Tangier?','Many big rental companies allow it, for an extra fee. Ask for that fee before you book. In Chefchaouen you park outside the old town.'),
]
FH,FI='Marrakech to Chefchaouen FAQ','marrakech-chefchaouen-faq'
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
asd=asd.replace(uls[0],rel(uls[0],[(T7,'7-Day Marrakech to Tangier Tour'),(T12,'12-Day Marrakech to Casablanca Tour'),(DT,'Chefchaouen Day Trip from Tangier')]))
asd=asd.replace(uls[1],rel(uls[1],[(HUB,'Chefchaouen Travel Guide'),(SC,'Sahara Desert or Chefchaouen'),(FC,'Fes to Chefchaouen: Where to Stop')]))
sub(r'<aside>.*?</aside>',lambda k:asd,re.S)
sub(r'(<div class="page-hero__bg">)<img [^>]*>',lambda k:k[1]+f'<img src="/{I}{HERO}" alt="{HALT}" width="{HW}" height="{HH}" loading="eager" fetchpriority="high">')
sub(r'<h1>.*?</h1>',f'<h1>{H1}</h1>')
sub(r'(<p class="article__meta">.*?</svg> )[^<]*?( · )',lambda k:k[1]+'1 January 2027'+k[2],re.S)
sub(r'(<h2 id="hcta-title">).*?(</h2>)',lambda k:k[1]+'Plan Your Trip from Marrakech to Chefchaouen'+k[2])
sub(r'(<p class="hcta__sub">).*?(</p>)',lambda k:k[1]+'Send us your days and the city of your flight home. We tell you if Chefchaouen fits, and plan the car and the nights around it.'+k[2],re.S)
i=s.index('</head>');head,body=s[:i],s[i:]
old=json.loads(next(z for z in re.findall(r'<script type="application/ld\+json">(.*?)</script>',head,re.S) if '"BlogPosting"' in z))
ot=re.search(r'<title>(.*?)</title>',head)[1];od=re.search(r'<meta name="description" content="([^"]*)"',head)[1]
head=head.replace(f'<title>{ot}</title>',f'<title>{TITLE}</title>').replace(f'content="{ot}"',f'content="{TITLE}"').replace(f'content="{od}"',f'content="{DESC}"')
head=re.sub(r'(<meta name="keywords" content=")[^"]*',lambda z:z[1]+'marrakech to chefchaouen, how to get from marrakech to chefchaouen, marrakech to chefchaouen by train, marrakech to chefchaouen bus, how far is chefchaouen from marrakech, marrakech to chefchaouen day trip',head)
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
r1('numberOfItems":88','numberOfItems":89');r1('These 88 guides','These 89 guides');r1('All articles</span><b>88</b>','All articles</span><b>89</b>');r1('Planning &amp; Practical</span><b>21</b>','Planning &amp; Practical</span><b>22</b>');r1('Search 88 articles','Search 89 articles')
li=re.search(r'\{[^{}]*"position":88,[^{}]*\}',b)[0]
r1(li,li+','+json.dumps({"@type":"ListItem","position":89,"name":H1,"url":url},ensure_ascii=False,separators=(',',':')))
k=b.index('id="planning-list">');i=b.index('<li>',k);j=b.index('</li>',i)+5
c=b[i:j]
c=re.sub(r'href="[^"]*"',f'href="{F}"',c,count=1)
c=re.sub(r'<img [^>]*>',f'<img src="/{I}{HERO}" alt="{H1}" width="{HW}" height="{HH}" loading="lazy">',c,count=1)
c=re.sub(r'(<h3 class="htour__title">).*?(</h3>)',lambda z:z[1]+H1+z[2],c)
c=re.sub(r'(<p class="htour__desc">).*?(</p>)',lambda z:z[1]+'Train, bus, flight or car compared, where to sleep on the way, and what works with 3, 5 or 7 days.'+z[2],c)
b=b[:i]+c+'\n        '+b[i:]
m=rd('sitemap.xml');o='  <url><loc>https://moroccotourshub.com/'+SRC+'</loc><lastmod>2027-01-01</lastmod><changefreq>weekly</changefreq><priority>0.6</priority></url>'
assert m.count(o)==1;ml='\r\n' if '\r\n' in m else '\n'
m=m.replace(o,o+ml+o.replace(SRC,F))
L='<a href="../'+F+'">';W={}
for f,o,n in [
 (HUB,'From Marrakech it is farther still.','From Marrakech it is about 8 hours: see the best way '+L+'from Marrakech to Chefchaouen</a>.'),
 (SC,'Going back to Marrakech? Drop Chefchaouen. Going home from Tangier? Drop the Sahara.','Going back to Marrakech? Drop Chefchaouen. Going home from Tangier? Drop the Sahara, and see how to go '+L+'from Marrakech to Chefchaouen</a>.'),
 (FC,'with two nights in Chefchaouen.</span>','with two nights in Chefchaouen.</span> <span>Starting further south? Here is the trip '+L+'from Marrakech to Chefchaouen</a>.</span>'),
 (T7,'Here is what travellers can easily add to this week:','Here is what travellers can easily add to this week. No time for the desert? Compare the direct ways '+L+'from Marrakech to Chefchaouen</a>.')]:
    t=rd(f);assert t.count(o)==1,(f,t.count(o));W[f]=t.replace(o,n)
def box(src,dst,b,w,h,q):
    im=Image.open(I+src).convert('RGB').crop(b).resize((w,h),Image.LANCZOS);im.save(I+dst,'WEBP',quality=q,method=6);print(dst,os.path.getsize(I+dst)//1024,'KB')
box('chefchaouen-town-hillside-hero.webp',HERO,(300,200,1500,1000),HW,HH,76) # holding photo, since replaced by Unsplash mGstAwG0opU: do not re-run
box('rabat-udayas-ocean.jpg','rabat-udayas-ocean-marrakech-to-chefchaouen-fig.webp',(0,150,1800,1350),900,600,74)
box('marrakech-train-station-hero.webp','marrakech-train-station-to-chefchaouen-fig.webp',(150,60,1410,900),900,600,74)
w=lambda f,t:open(f,'w',encoding='utf8',newline='').write(t)
w(F,s);w('blog.html',b.replace('\n',nl));w('sitemap.xml',m)
for f,t in W.items():w(f,t)
print('left:',re.findall(r'.{25}(?:fes-to-chefchaouen|Volubilis, Meknes).{25}',s)[:8])
