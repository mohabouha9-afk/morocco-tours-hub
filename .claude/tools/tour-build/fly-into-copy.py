# Fly into Casablanca or Marrakech (NEW post), 2026-12-29. Shell: Marrakech to Fes, train or desert. Run once, never again.
# Usage: python fly-into-copy.py --len (lengths only) | python fly-into-copy.py (build), then: node .claude/tools/route-map.mjs blog/fly-into-casablanca-or-marrakech.html fly-in
import re,json,os,sys
from PIL import Image
F='blog/fly-into-casablanca-or-marrakech.html';SRC='blog/marrakech-to-fes-train-or-desert.html'
U='https://moroccotourshub.com/';url=U+F;I='assets/images/'
HERO='marrakech-airport-terminal-hero.webp';HW,HH=1500,1000
OH='dades-valley-road-boumalne-hero.webp'
HALT='Marrakech airport terminal, a good start if you must choose to fly into Casablanca or Marrakech'
TITLE='Fly into Casablanca or Marrakech? Choose by Your Route'
H1='Should You Fly into Casablanca or Marrakech?'
DESC='Fly into Marrakech for the south, the coast and 3 to 5 days. Fly into Casablanca for Fes and the north. With a week or more, use both and never backtrack.'
CT='tours/morocco-tours-from-casablanca.html';MT='tours/morocco-tours-from-marrakech.html';TR='tours/casablanca-to-marrakech-transfer.html'
C4='tours/4-day-casablanca-to-merzouga-desert-tour.html';C7='tours/7-day-morocco-tour-from-casablanca.html';M8='tours/8-day-marrakech-to-casablanca-tour.html'
C10='tours/10-day-morocco-tour-casablanca-round.html';M3='tours/3-days-desert-tour-marrakech-to-merzouga.html';ME='tours/3-day-marrakech-essaouira-tour.html'
MF='tours/3-day-marrakech-to-fes-desert-tour.html';FM='tours/3-day-fes-to-marrakech-desert-tour.html';T7='tours/7-day-tangier-to-marrakech-imperial-cities-tour.html'
GA='blog/how-to-get-around-morocco.html';CS='blog/casablanca-to-sahara-desert.html';TD=SRC
TOC=[]
a=lambda u,t:f'<a href="../{u}">{t}</a>'
def h2(i,t):TOC.append((i,t));return f'<h2 class="article__h2" id="{i}">{t}</h2>'
p=lambda t:f'<p>{t}</p>'
UL=lambda *l:'<ul class="article__ul">'+''.join(f'<li>{z}</li>' for z in l)+'</ul>'
def T(head,rows):
    return '<div class="dt-acc-wrap"><table class="dt-acc sdh-table mz-months wk-table"><thead><tr>'+''.join(f'<th scope="col">{z}</th>' for z in head)+'</tr></thead><tbody>'+''.join(f'<tr><th scope="row">{r[0]}</th>'+''.join(f'<td>{z}</td>' for z in r[1:])+'</tr>' for r in rows)+'</tbody></table></div>'
fig=lambda n,alt:f'<figure class="article__fig"><img src="/{I}{n}" alt="{alt}" width="900" height="600" loading="lazy"></figure>'
X=lambda u,t:f'<a href="{u}" target="_blank" rel="noopener">{t}</a>'
B=[
p('Fly into the city where your route starts. For the south, the coast or a trip of 3 to 5 days, that is Marrakech. For Fes and the north, it is Casablanca.'),
p('With a week or more, use both. Our 7-day tour starts at Casablanca airport and ends in Marrakech, so you never drive back over the same road.'),
h2('best-airport','Best Airport for Your Morocco Route'),
p('Decide what you want to see first, then buy the flight. Find the line closest to your trip:'),
T(['Your trip','Land in','Fly home from','A tour that fits'],[
['3 days, desert','Marrakech','Marrakech',a(M3,'Merzouga and back')+', from €340'],
['3 days, coast','Marrakech','Marrakech',a(ME,'Essaouira')+', from €340'],
['3 days, desert and Fes','Marrakech','Fes',a(MF,'Marrakech to Fes')+', from €340'],
['4 days, desert','Casablanca','Marrakech',a(C4,'By Fes and Merzouga')+', from €485'],
['7 days, the big sights','Casablanca','Marrakech',a(C7,'North, Fes and desert')+', from €920'],
['8 days, the big sights','Marrakech','Casablanca',a(M8,'Desert first, then north')+', from €1,065'],
['10 days, return ticket','Casablanca','Casablanca',a(C10,'Round trip')+', from €1,355']]),
p('Prices are per person, without flights. Did you already buy a ticket to the other city? Do not cancel it. Many of our routes can run in the other direction.'),
h2('one-way','Land in Casablanca, Fly Home from Marrakech'),
p('Morocco’s best-known places lie on a big curve. Rabat and Fes are in the north, the Merzouga dunes in the south-east, and Marrakech in the south-west.'),
p('The dark line shows this one-way trip. The dashed line is the extra road you add when your ticket goes home from Casablanca.'),
'<div class="dt-map"></div>',
p('That extra road takes about 3 hours by car or train. In practice it costs half a day, and often one more hotel night before the flight.'),
p('Booking sites call this ticket “multi-city” or “open-jaw”. Put both flights in one search: home to Casablanca, then Marrakech to home.'),
p('The other direction works just as well. Start in Marrakech if you want the desert early. Start in Casablanca if you want a quiet first night before the road.'),
h2('direct-flights','Direct Flights to Casablanca and Marrakech'),
p('Casablanca has more long flights. Marrakech has more flights from Britain. We checked these in December 2026:'),
T(['You fly from','Direct to Casablanca','Direct to Marrakech'],[
['USA','New York, Washington, Miami, Los Angeles','Newark and Atlanta, not all year'],
['Canada','Montreal and Toronto','Check Montreal for your dates'],
['UK','London and Manchester','More than a dozen airports'],
['Europe','Many big cities','Many big cities']]),
p('United flies from Newark to Marrakech '+X('https://www.aeroroutes.com/eng/261013-uans27rak','until 25 May 2027')+', three times a week in spring. Delta flies from Atlanta in the cooler months.'),
p('So for a summer trip from the USA, look at Casablanca first. Airlines change these routes every season, so search your own dates before you plan the rest.'),
h2('airport-to-marrakech','How to Get from Casablanca Airport to Marrakech'),
p('Take a car if you are two or more, or if you land late. Take the train if you land in the morning with light bags.'),
T(['Way','Time','Price','Best for'],[
['Private car','About 2 h 45','€130 per car, up to 3 people','Families, late flights'],
['Train','4.5 to 5 h, with the wait','About 140 to 210 MAD each','Morning landings'],
['Second flight','About 1 h in the air, plus the wait','Changes with the date','One ticket from home']]),
p('<strong>By car.</strong> The road is a toll motorway. With our '+a(TR,'private transfer to Marrakech')+', the driver follows your flight and waits in arrivals.'),
p('<strong>By train.</strong> No direct train runs from the airport. You go to Casa Voyageurs station, about 40 minutes, and change there for Marrakech.'),
p('Track works can cancel trains. In December 2026 the last airport train '+X('https://lematin.ma/regions/oncf-deux-trains-supprimes-entre-casablanca-et-laeroport-mohammed-v/379948','did not run on two nights')+'. Look at the '+X('https://www.oncf.ma/fr/Voyageurs/Nouveautes/Info-travaux','ONCF works page')+' the day before.'),
p('<strong>By plane.</strong> Buy both flights on one ticket. With two separate tickets, a late first flight can cost you the second one, and you pay again.'),
fig('marrakech-train-station-front-fig.webp','Front of Marrakech train station, where the train from Casablanca arrives'),
h2('late-landing','If You Land Late in Casablanca'),
p('Look at the landing time before you buy the flight. Allow about one hour for passports and bags, then follow this plan:'),
UL('<strong>Before 14:00.</strong> Go on the same day. By car or by train, you are in Marrakech for dinner.',
'<strong>From 14:00 to 20:00.</strong> Go by car, or sleep in Casablanca. By train you could arrive close to midnight.',
'<strong>After 20:00.</strong> Sleep in Casablanca. The last airport train leaves at about 22:50, and a slow bag can make you miss it.'),
p('A night in Casablanca is not a lost day. See the Hassan II Mosque the next morning, leave after lunch, and you are in Marrakech in the evening.'),
fig('casablanca-mosque-ocean-night-fig.webp','Hassan II Mosque in Casablanca above the ocean at night'),
p('Going home from Casablanca, plan the road too. We leave Marrakech about 6 hours before the flight: 3 for the road and a stop, 3 for the airport.'),
h2('cheaper','Is It Cheaper to Fly into Casablanca or Marrakech?'),
p('Neither city is always cheaper. We found no honest average, because the fare changes with your home airport and your week. Compare three prices for the same dates:'),
UL('A return ticket to Casablanca.','A return ticket to Marrakech.','Into one city and home from the other.'),
p('Then add the way back. If your trip ends in Marrakech and your flight leaves from Casablanca, add €130 for the car, or a train ticket for each person.'),
p('Our rule: compare the totals for your whole group, with that road included. If the two-city ticket is close, take it. It also saves you half a day.'),
p('Check the bags as well. The cheapest fares often include only a small bag, so add the price of a suitcase before you compare.'),
h2('other-airports','When Fes, Tangier or Errachidia Is Better'),
p('Morocco has other airports. Look at them if you live in Europe, or if your trip is short and in one region:'),
UL('<strong>Fes.</strong> Good for the desert in a few days. Our '+a(FM,'3-day Fes to Marrakech tour')+' starts there, from €340.',
'<strong>Tangier.</strong> Good for the north, and for the ferry from Spain. See the '+a(T7,'7-day Tangier to Marrakech tour')+', from €920.',
'<strong>Rabat.</strong> About one hour from Casablanca by train, and a calmer first night.',
'<strong>Errachidia.</strong> The closest to the dunes, 2 hours by car. The flight from Casablanca is late in the evening. Read '+a(CS,'Casablanca to the Sahara')+' first.'),
]
FAQ=[
('Will my bags go through to Marrakech?','On one ticket, usually yes. Read the tag at check-in: RAK means Marrakech. With two tickets, plan to collect your bags in Casablanca.'),
('Can we fly home from Casablanca in the morning?','Yes, but sleep in Casablanca the night before. For a 09:00 flight, you would leave Marrakech at 03:00.'),
('Which airport has the shorter passport queue?','Do not choose by this. The averages for early 2026 were 5 to 7 minutes at both, but busy hours take much longer.'),
('How far is each airport from the city?','Marrakech airport is 15 to 25 minutes from the medina. Casablanca airport is 45 to 60 minutes from the centre by car.'),
('Should I book the flight or the tour first?','Choose the route first, then the flight. Send us your flight times before you pay, and we check the first and last days.'),
]
FH,FI='Casablanca or Marrakech Airport FAQ','casablanca-marrakech-airport-faq'
if '--len' in sys.argv:
    for z in re.findall(r'<(?:p|li)>(.*?)</(?:p|li)>',''.join(B)):
        t=re.sub('<[^>]+>','',z)
        if len(t)>185:print(len(t),t[:70])
    print(len(TITLE),len(DESC));sys.exit()
faq=f'<section class="card faq" style="margin-top:36px">\n        <h2 class="sec-title" id="{FI}"><span class="bar"></span> {FH}</h2>\n        '+''.join(f'<details><summary>{q}<span class="plus"></span></summary><p>{z}</p></details>' for q,z in FAQ)+'\n      </section>'
TOC.append((FI,FH))
assert not os.path.exists(F),'already built'
rd=lambda f:open(f,encoding='utf8',newline='').read()
s=rd(SRC).replace('\r\n','\n')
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
asd=asd.replace(uls[0],rel(uls[0],[(CT,'All Tours from Casablanca'),(MT,'All Tours from Marrakech'),(TR,'Casablanca to Marrakech Transfer')]))
asd=asd.replace(uls[1],rel(uls[1],[(GA,'How to Get Around Morocco'),(CS,'Casablanca to the Sahara Desert'),(TD,'Marrakech to Fes: Train or Desert')]))
sub(r'<aside>.*?</aside>',lambda k:asd,re.S)
sub(r'(<div class="page-hero__bg">)<img [^>]*>',lambda k:k[1]+f'<img src="/{I}{HERO}" alt="{HALT}" width="{HW}" height="{HH}" loading="eager" fetchpriority="high">')
sub(r'<h1>.*?</h1>',f'<h1>{H1}</h1>')
sub(r'(<h2 id="hcta-title">).*?(</h2>)',lambda k:k[1]+'Plan Your Route Before You Book Flights'+k[2])
sub(r'(<p class="hcta__sub">).*?(</p>)',lambda k:k[1]+'Send us your home airport, your dates and the places you want to see. We tell you where to land and where to fly home from.'+k[2],re.S)
i=s.index('</head>');head,body=s[:i],s[i:]
old=json.loads(next(z for z in re.findall(r'<script type="application/ld\+json">(.*?)</script>',head,re.S) if '"BlogPosting"' in z))
ot=re.search(r'<title>(.*?)</title>',head)[1];od=re.search(r'<meta name="description" content="([^"]*)"',head)[1]
head=head.replace(f'<title>{ot}</title>',f'<title>{TITLE}</title>').replace(f'content="{ot}"',f'content="{TITLE}"').replace(f'content="{od}"',f'content="{DESC}"')
head=re.sub(r'(<meta name="keywords" content=")[^"]*',lambda z:z[1]+'fly into casablanca or marrakech, best airport to fly into morocco, which airport to fly into for morocco, casablanca airport to marrakech, direct flights to morocco',head)
head=re.sub(r'<script type="application/ld\+json">\{"@context":"https://schema.org","@type":"(BlogPosting|BreadcrumbList|FAQPage)".*?</script>\n?','',head,flags=re.S)
old.update(headline=H1,description=DESC,image=U+I+HERO,datePublished='2026-12-29',mainEntityOfPage=url);old.pop('dateModified',None)
bc={"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":k+1,"name":n,"item":z} for k,(n,z) in enumerate([("Home",U),("Blog",U+"blog.html"),(H1,url)])]}
fq={"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":z}} for q,z in FAQ]}
head=head.rstrip()+'\n'+'\n'.join('<script type="application/ld+json">'+json.dumps(d,ensure_ascii=False,separators=(',',':'))+'</script>' for d in(old,bc,fq))+'\n'
head=head.replace(SRC,F).replace(OH,HERO)
s=head+body
# blog list and sitemap: prepared before anything is written
b=rd('blog.html');nl='\r\n' if '\r\n' in b else '\n';b=b.replace('\r\n','\n')
def r1(o,n):
    global b
    assert b.count(o)==1,(o,b.count(o));b=b.replace(o,n)
r1('numberOfItems":73','numberOfItems":74');r1('These 73 guides','These 74 guides');r1('All articles</span><b>73</b>','All articles</span><b>74</b>');r1('Planning &amp; Practical</span><b>14</b>','Planning &amp; Practical</span><b>15</b>');r1('Search 73 articles','Search 74 articles')
li=re.search(r'\{[^{}]*"position":73,[^{}]*\}',b)[0]
nw=re.sub(r'"name":"[^"]*"',f'"name":"{H1}"',li.replace('"position":73','"position":74')).replace('blog/casablanca-to-sahara-desert.html',F);assert nw.count(F)==1
r1(li,li+','+nw)
k=b.index('id="planning-list">');i=b.index('<li>',k);j=b.index('</li>',i)+5
c=b[i:j]
c=re.sub(r'href="[^"]*"',f'href="{F}"',c,count=1)
c=re.sub(r'<img [^>]*>',f'<img src="/{I}{HERO}" alt="{H1}" width="{HW}" height="{HH}" loading="lazy">',c,count=1)
c=re.sub(r'(<h3 class="htour__title">).*?(</h3>)',lambda z:z[1]+H1+z[2],c)
c=re.sub(r'(<p class="htour__desc">).*?(</p>)',lambda z:z[1]+'Pick the airport by your route, with a map, direct flights and a plan for a late landing.'+z[2],c)
b=b[:i]+c+'\n        '+b[i:]
m=rd('sitemap.xml');o='  <url><loc>https://moroccotourshub.com/blog/casablanca-to-sahara-desert.html</loc><lastmod>2026-12-29</lastmod><changefreq>weekly</changefreq><priority>0.6</priority></url>'
assert m.count(o)==1;ml='\r\n' if '\r\n' in m else '\n'
m=m.replace(o,o+ml+o.replace('blog/casablanca-to-sahara-desert.html',F))
def crop(src,dst,top,w,h,q):
    im=Image.open(src).convert('RGB');W,H=im.size;nh=int(W/1.5);t=min(int(H*top),H-nh)
    im.crop((0,t,W,t+nh)).resize((w,h),Image.LANCZOS).save(I+dst,'WEBP',quality=q,method=6);print(dst,os.path.getsize(I+dst)//1024,'KB')
# hero: Unsplash 12cZv8oxk8k (Michael Getreu), centre crop 3:2, already in assets/images
crop(I+'casablanca-mosque-night.jpg','casablanca-mosque-ocean-night-fig.webp',.1,900,600,74)
w=lambda f,t:open(f,'w',encoding='utf8',newline='').write(t)
w(F,s);w('blog.html',b.replace('\n',nl));w('sitemap.xml',m)
print(len(TITLE),len(DESC),'left:',re.findall(r'.{30}(?:[Tt]rain or [Dd]esert|train-or-desert).{20}',s)[:12])
