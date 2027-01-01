# Casablanca to Fes (NEW post), 2027-01-01. Shell: Marrakech to Chefchaouen. Run once, never again.
# Usage, from the project root: python .claude/tools/tour-build/casablanca-fes-copy.py --len (lengths only), then without --len (build)
import re,json,os,sys
from PIL import Image
F='blog/casablanca-to-fes.html';SRC='blog/marrakech-to-chefchaouen.html'
U='https://moroccotourshub.com/';url=U+F;I='assets/images/'
HERO='volubilis-columns-casablanca-to-fes-hero.webp';HW,HH=1500,1000
HALT='Roman ruins of Volubilis, the best stop by car from Casablanca to Fes'
TITLE='Casablanca to Fes by Train, or by Car with Three Stops'
H1='Casablanca to Fes: Train, or a Day with Stops'
DESC='Casablanca to Fes takes about 4 hours by train, 3.5 by car. See the landing times that work and the time Rabat, Meknes and Volubilis each add.'
T8='tours/8-day-morocco-imperial-cities-sahara-tour.html';T9='tours/9-day-morocco-private-tour-from-casablanca.html';T4='tours/4-day-casablanca-to-merzouga-desert-tour.html'
RB='tours/rabat-private-city-tour.html';VM='tours/fes-volubilis-meknes-day-trip.html';HM='tours/hassan-ii-mosque-casablanca-city-tour.html'
HUB='destinations/fes.html';CS='blog/casablanca-to-sahara-desert.html';FM='blog/fes-to-merzouga-where-to-stop.html'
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
ON='https://www.oncf-voyages.ma/'
B=[
p('From Casablanca to Fes, take the train if you only want to arrive. It takes about 4 hours and leaves every hour. Take a car if you want to see Volubilis on the way, because no train goes there.'),
p('Coming straight from the airport? Then count almost 6 hours by train, not 4. The airport train reaches Casablanca ten minutes after the Fes train has left, so you wait 50 minutes.'),
h2('train-or-car','Casablanca to Fes: Train or Car?'),
p('The road is about 300 km, nearly all motorway. So the car is not much faster than the train. Choose by what you want from the day:'),
T(['','Train','Private car'],[
['City to city','About 4 h','About 3.5 h'],
['From the airport','About 5 h 40','About 3 h 45'],
['On the way','Rabat or Meknes','Rabat, Meknes, Volubilis'],
['Your bags','You lift them','They stay in the car'],
['Best for','1 or 2 people, light bags','Families, groups, late flights']]),
p('The car times are driving only. Add 20 minutes for a coffee, and more if you leave Casablanca in the morning traffic.'),
p('Thinking of a rental car? The motorway is easy. But cars cannot enter the old town of Fes, so you would pay for parking while you walk. Rent later, or not at all.'),
h2('by-train','Train from Casablanca to Fes'),
p('Go to Casa Voyageurs station, not Casa Port. From there the trains are direct. They leave at 28 minutes past each hour, from 07:28 to 20:28. Two more leave early, at 06:10 and 06:40.'),
p('The 07:28 train does not run on Sundays and public holidays. These times come from the ONCF timetable that started on 14 September 2026. Works on the line can change them, so check your date on '+X(ON,'the ONCF ticket website')+'.'),
p('<strong>Book early, because the price moves.</strong> On 1 January 2027 we looked at second class. A seat for the same evening cost 165 MAD. Three weeks ahead, many seats cost 105 to 115 MAD.'),
p('<strong>Big bags.</strong> ONCF accepts bags up to 120 x 60 x 40 cm, and you lift them up the steps yourself. Be at the door early and keep the bag where you can see it.'),
p('In Fes, get off at the last big stop, simply called Fès. A small taxi takes you to the edge of the old town. Ask your riad for the name of the nearest gate before you leave Casablanca.'),
h2('from-airport','Casablanca Airport to Fes by Landing Time'),
p('The airport train leaves once an hour, at five minutes to the hour. You change at Casa Voyageurs. We allow one hour for passports and bags, so this is the real plan:'),
T(['You land by','Airport train','Fes train','In Fes'],[
['08:00','08:55','10:28','14:33'],
['11:00','11:55','13:28','17:33'],
['14:00','14:55','16:28','20:33'],
['15:00','15:55','17:28','21:33'],
['18:00','18:55','20:28','00:27']]),
p('Our limit is a landing at 15:00. After that you reach Fes late at night, and a riad in the lanes is hard to find in the dark.'),
p('<strong>Landing after 15:00?</strong> You have two better choices. Take a private car and you are in Fes about 4 hours after you leave the airport. Or sleep in Casablanca and see '+a(HM,'the Hassan II Mosque')+' in the morning.'),
p('There are night trains too, at 21:07 and 22:10. They reach Fes between 01:00 and 03:00. We do not advise them, unless your hotel is next to the station and knows your hour.'),
p('Could a taxi help you catch the earlier train? Not often. It has to cross the city traffic to save you one hour. Use the wait for a coffee instead.'),
h2('where-to-stop','Where to Stop Between Casablanca and Fes'),
p('Three places are worth it. Two of them cost you almost no extra road. Only Volubilis is a real detour:'),
T(['Stop','Extra driving','Time there','Choose it if'],[
['Rabat','10 min','1.5 to 2 h','You like the sea and calm streets'],
['Meknes','15 min','1 to 1.5 h','You need lunch on the way'],
['Volubilis','1 h 25','1.5 to 2 h','You like history and open views']]),
p('With all three, you drive about 5 hours in place of 3.5. We measured these times with a route planner, and they match our own tours.'),
p('<strong>Only one stop? Take Volubilis.</strong> Rabat and Meknes are easy by train on another day. Volubilis is not. You walk on a Roman street, between floors with dolphins and gods in small stones. The ticket is 100 MAD.'),
fig('volubilis-mosaic-casablanca-to-fes-fig.webp','Roman mosaic floor with dolphins at Volubilis, a stop between Casablanca and Fes'),
p('Change that choice in winter if you leave late. Volubilis closes around sunset, and in December that is about 17:15. Leave Casablanca after 11:00 and it is better to stop in Rabat only.'),
p('<strong>Two nights or more in Fes?</strong> Then drive direct and see the ruins later, with our '+a(VM,'Volubilis and Meknes day trip')+'. You have a guide, and you also see the holy town of Moulay Idriss.'),
h2('one-day-by-car','Casablanca to Fes by Car in One Day'),
p('This is the plan we suggest for all three stops. It works in every season, because you leave Volubilis before it closes:'),
T(['Time','What you do'],[
['08:00','Leave Casablanca'],
['09:15','Rabat: Hassan Tower and the mausoleum'],
['10:45','Back on the motorway'],
['12:30','Meknes: lunch near the Bab Mansour gate'],
['14:00','Leave for Volubilis'],
['14:45','Walk in the Roman city'],
['16:30','Last road, through olive trees and farmland'],
['18:00','Fes, at the gate nearest your riad']]),
p('In summer, change the afternoon. Volubilis has almost no shade, and it can pass 35°C. Take a long lunch in Meknes, reach the ruins at 16:30, and arrive in Fes at about 19:45.'),
fig('meknes-tiled-gate-casablanca-to-fes-fig.webp','Gateway with carved plaster and coloured tiles in Meknes, between Casablanca and Fes'),
p('The usual mistake on this road is one stop too many. People add the mosque in Casablanca, or a long visit in Rabat. Then they reach Volubilis when the guard is closing the gate.'),
p('So decide before you leave which stop you would drop. We drop Meknes first if the day is running late, and eat something quick in Rabat.'),
note('Just off a long flight?','Do not do this day when you land. Sleep in Casablanca or Rabat first. You will enjoy the ruins more, and nobody falls asleep in front of lunch.'),
p('Want this day without planning it? '+a('contact.html','Ask us for a car')+' and tell us your stops. It is also day 1 and 2 of our '+a(T8,'8-day tour from Casablanca')+', with a night in Rabat in the middle.'),
h2('rabat-by-train','Stop in Rabat by Train'),
p('You can also stop without a car. Every hourly train to Fes calls at Rabat Ville, right in the centre. Here is a day that works:'),
T(['Time','What you do'],[
['08:28','Train from Casa Voyageurs'],
['09:33','Arrive at Rabat Ville'],
['5 hours','See Rabat and have lunch'],
['14:33','Train from Rabat Ville'],
['17:33','Arrive in Fes']]),
p('Buy two tickets, Casablanca to Rabat and Rabat to Fes. An ONCF ticket is only good for the train, date and hour printed on it. You cannot get off and continue later with the same one.'),
p('<strong>The problem is your luggage.</strong> We found no confirmed left luggage at the stations of Rabat or Meknes. With a small backpack it is fine. With suitcases, go by car.'),
note('Arriving in Rabat by train?','We can meet you at the station. On our '+a(RB,'Rabat city tour')+', your bags stay in the car while you walk. The half day takes about 4.5 hours, so it fits between the two trains.'),
p('Meknes also has hourly trains, 40 minutes before Fes. But from there you still need a taxi to Volubilis, and one that waits for you. Agree the price for both ways before you get in.'),
h2('after-fes','From Fes to the Sahara or Chefchaouen'),
p('Fes is rarely the end of the trip. Look at your number of days before you choose the train or the car:'),
T(['Days from Casablanca','What fits'],[
['2 or 3','Train both ways, and 2 nights in Fes'],
['4','Our '+a(T4,'4-day tour to Merzouga')+': Rabat, Fes, the dunes, then Marrakech'],
['8','Rabat, Meknes, Volubilis, Fes and the Sahara'],
['9 or more','Our '+a(T9,'9-day tour')+' adds Chefchaouen before Fes']]),
p('<strong>The Sahara.</strong> Merzouga is about 470 km from Fes, or 8 hours with stops. Do not plan it for the morning after a late train. See '+a(FM,'where to stop between Fes and Merzouga')+'.'),
p('<strong>Chefchaouen.</strong> It looks close on the map, but it is not on this road. Casablanca to Fes through Chefchaouen is about 530 km and 9 hours of driving. Sleep there at least one night.'),
]
FAQ=[
('Can I visit Fes from Casablanca in one day?','We do not advise it. The train takes 8 hours there and back, so you get one short walk in the medina. With one free day, visit Rabat. It is one hour by train.'),
('Is there a flight from Casablanca to Fes?','Yes, with Royal Air Maroc. It can make sense when you change planes in Casablanca. Check the landing time first. With the airport wait, you save little against the train.'),
('Should I book first or second class?','First class gives you more space and costs a little more. On a Friday, a Sunday or a holiday it is worth it. On a quiet weekday, second class is fine.'),
('Is there a bus from Casablanca to Fes?','Yes, CTM runs one, in about 5 hours. We prefer the train. It leaves every hour and does not sit in traffic. Keep the bus for a day when the trains are full.'),
('How do I get from Fes to Casablanca airport?','Take the train at 35 minutes past the hour and change at Casa Voyageurs. This way the change is only 14 minutes. Count about 5 hours, and be at the airport 3 hours before your flight.'),
]
FH,FI='Casablanca to Fes FAQ','casablanca-fes-faq'
LINKS=[
 ('destinations/casablanca.html','For Rabat and Fes, ask us for a car.</span>','For Rabat and Fes, ask us for a car.</span> <span>See also the trains and stops <a href="../blog/casablanca-to-fes.html">from Casablanca to Fes</a>.</span>'),
 (CS,'<span>The simplest way is a train to Fes, about 4 hours.','<span>The simplest way is a <a href="../blog/casablanca-to-fes.html">train from Casablanca to Fes</a>, about 4 hours.'),
 (HUB,'The station is in the new town, outside the medina walls.','The station is in the new town, outside the medina walls. Coming from the coast? See the trains <a href="../blog/casablanca-to-fes.html">from Casablanca to Fes</a>.'),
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
asd=asd.replace(uls[0],rel(uls[0],[(T8,'8-Day Morocco Tour from Casablanca'),(T4,'4-Day Casablanca to Merzouga Tour'),(RB,'Rabat City Tour')]))
asd=asd.replace(uls[1],rel(uls[1],[(HUB,'Fes Travel Guide'),(CS,'Casablanca to the Sahara Desert'),(FM,'Fes to Merzouga: Where to Stop')]))
sub(r'<aside>.*?</aside>',lambda k:asd,re.S)
sub(r'(<div class="page-hero__bg">)<img [^>]*>',lambda k:k[1]+f'<img src="/{I}{HERO}" alt="{HALT}" width="{HW}" height="{HH}" loading="eager" fetchpriority="high">')
sub(r'<h1>.*?</h1>',f'<h1>{H1}</h1>')
sub(r'(<p class="article__meta">.*?</svg> )[^<]*?( · )',lambda k:k[1]+'1 January 2027'+k[2],re.S)
sub(r'(<h2 id="hcta-title">).*?(</h2>)',lambda k:k[1]+'Plan Your Day from Casablanca to Fes'+k[2])
sub(r'(<p class="hcta__sub">).*?(</p>)',lambda k:k[1]+'Send us your landing time and the stops you like. We tell you if the train is enough, or plan the car and the day for you.'+k[2],re.S)
i=s.index('</head>');head,body=s[:i],s[i:]
old=json.loads(next(z for z in re.findall(r'<script type="application/ld\+json">(.*?)</script>',head,re.S) if '"BlogPosting"' in z))
ot=re.search(r'<title>(.*?)</title>',head)[1];od=re.search(r'<meta name="description" content="([^"]*)"',head)[1]
head=head.replace(f'<title>{ot}</title>',f'<title>{TITLE}</title>').replace(f'content="{ot}"',f'content="{TITLE}"').replace(f'content="{od}"',f'content="{DESC}"')
head=re.sub(r'(<meta name="keywords" content=")[^"]*',lambda z:z[1]+'casablanca to fes, train from casablanca to fes, casablanca airport to fes, how to get from casablanca to fes, casablanca to fes by car, distance casablanca to fes',head)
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
r1('numberOfItems":89','numberOfItems":90');r1('These 89 guides','These 90 guides');r1('All articles</span><b>89</b>','All articles</span><b>90</b>');r1('Planning &amp; Practical</span><b>22</b>','Planning &amp; Practical</span><b>23</b>');r1('Search 89 articles','Search 90 articles')
li=re.search(r'\{[^{}]*"position":89,[^{}]*\}',b)[0]
r1(li,li+','+json.dumps({"@type":"ListItem","position":90,"name":H1,"url":url},ensure_ascii=False,separators=(',',':')))
k=b.index('id="planning-list">');i=b.index('<li>',k);j=b.index('</li>',i)+5
c=b[i:j]
c=re.sub(r'href="[^"]*"',f'href="{F}"',c,count=1)
c=re.sub(r'<img [^>]*>',f'<img src="/{I}{HERO}" alt="{H1}" width="{HW}" height="{HH}" loading="lazy">',c,count=1)
c=re.sub(r'(<h3 class="htour__title">).*?(</h3>)',lambda z:z[1]+H1+z[2],c)
c=re.sub(r'(<p class="htour__desc">).*?(</p>)',lambda z:z[1]+'Hourly trains and landing times that work, or a day by car with Rabat, Meknes and Volubilis.'+z[2],c)
b=b[:i]+c+'\n        '+b[i:]
m=rd('sitemap.xml');o='  <url><loc>https://moroccotourshub.com/'+SRC+'</loc><lastmod>2027-01-01</lastmod><changefreq>weekly</changefreq><priority>0.6</priority></url>'
assert m.count(o)==1;ml='\r\n' if '\r\n' in m else '\n'
m=m.replace(o,o+ml+o.replace(SRC,F))
L='<a href="../'+F+'">';W={}
for f,o,n in LINKS:
    t=rd(f);assert t.count(o)==1,(f,t.count(o));W[f]=t.replace(o,n)
def box(src,dst,b,w,h,q):
    im=Image.open(I+src).convert('RGB').crop(b).resize((w,h),Image.LANCZOS);im.save(I+dst,'WEBP',quality=q,method=6);print(dst,os.path.getsize(I+dst)//1024,'KB')
box('volubilis-basilica-moulay-idriss.jpg',HERO,(0,0,1600,1067),HW,HH,74) # holding photo until the owner chooses
box('volubilis-mosaic-floor.jpg','volubilis-mosaic-casablanca-to-fes-fig.webp',(0,100,1200,900),900,600,70)
box('meknes-tiled-archway.jpg','meknes-tiled-gate-casablanca-to-fes-fig.webp',(0,100,1200,900),900,600,72)
w=lambda f,t:open(f,'w',encoding='utf8',newline='').write(t)
w(F,s);w('blog.html',b.replace('\n',nl));w('sitemap.xml',m)
for f,t in W.items():w(f,t)
print('left:',re.findall(r'.{25}(?:marrakech-to-chefchaouen|Chefchaouen to|Ryanair).{25}',s)[:8])
