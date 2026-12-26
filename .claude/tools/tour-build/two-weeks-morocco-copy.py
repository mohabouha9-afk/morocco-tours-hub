# One-off build of blog/ultimate-14-day-morocco-itinerary.html (2026-12-26). Do not re-run on the finished page.
import re,json,os,glob
I='assets/images/'
src=open('.claude/tools/tour-build/route-guide-copy.py',encoding='utf8').read()
exec(src[src.index('def mp('):src.index("T3='tours")])
ten=open('.claude/tools/tour-build/ten-days-morocco-copy.py',encoding='utf8').read()
exec(ten[ten.index('UL=lambda'):ten.index('B=[')])
F='blog/ultimate-14-day-morocco-itinerary.html'; U='https://moroccotourshub.com/'; url=U+F; HERO='ait-ben-haddou-ksar-palm-view.webp'
H1='2 Weeks in Morocco: Three Itineraries, Day by Day'
TITLE='2 Weeks in Morocco: Three 14-Day Itineraries Compared'
DESC='Plan 2 weeks in Morocco with three 14-day itineraries side by side: where you sleep, hours on the road, free days, costs, and how to slow it down.'
CA='tours/14-days-best-of-morocco.html';MA='tours/14-day-morocco-tour-from-marrakech.html';TA='tours/14-day-tangier-to-tangier-tour.html'
M13='tours/13-day-marrakech-to-casablanca-tour.html';T13='tours/13-day-tangier-to-marrakech-tour.html';D15='tours/15-day-marrakech-to-casablanca-tour.html'
G12='tours/12-days-grand-morocco.html';CO='tours/7-day-coastal-morocco-tour-from-marrakech.html';CC='tours/10-day-morocco-tour-casablanca-round.html'
B10='blog/ultimate-10-day-morocco-itinerary.html';BW='blog/best-time-to-visit-sahara-desert.html';BK='blog/sahara-desert-with-kids.html';BE='blog/best-things-to-do-in-essaouira.html'
days=[('Casablanca','arrival','Marrakech','arrival','Rabat','3 h'),
('Chefchaouen','5.5 h','Marrakech','no drive','Oualidia','4 h'),
('Chefchaouen','no drive','Aït Ben Haddou','4 h','Essaouira','3 h'),
('Fes','5 h','Dades Valley','3.5 h','Essaouira','no drive'),
('Fes','no drive','Desert camp','5.5 h','Marrakech','3 h'),
('Desert camp','8 h','Merzouga','4×4 day','Marrakech','no drive'),
('Merzouga','4×4 day','Fes','8 h','Aït Ben Haddou','4 h'),
('Dades Valley','5 h','Fes','no drive','Dades Valley','3.5 h'),
('Marrakech','6 h','Chefchaouen','5.5 h','Desert camp','5.5 h'),
('Marrakech','no drive','Rabat','4 h','Merzouga','4×4 day'),
('Essaouira','3 h','Oualidia','4 h','Fes','8 h'),
('Essaouira','no drive','Essaouira','3 h','Fes','no drive'),
('Oualidia','3 h','Essaouira','no drive','Chefchaouen','5 h'),
('Flight home','3 h','Flight home','3 h','Ferry or flight','2.5 h')]
cell=lambda n,h:f'<strong>{n}</strong><br>{h}' if h in('no drive','4×4 day') else f'{n}<br>{h}'
B=[
mp('With 2 weeks in Morocco you can see the Sahara, Fes, Marrakech, blue Chefchaouen and the Atlantic coast in one circle.','You drive about 40 hours in all, and four to six of your days have no long road.'),
p('We are a local agency, and we run this circle from three cities: Casablanca, Marrakech and Tangier. Here are the three plans next to each other, so you can pick by your flight and your pace.'),
h2('too-long','Is 2 Weeks in Morocco Too Long?'),
p('No, if you want the desert, the old cities and the ocean in the same trip. The full circle is 2,300 to 2,600 km. Over 14 days, that is less than three hours a day on average.'),
p(f'It is too long if you only want one or two of them. For the cities and the desert without the coast, {a(B10,"10 days in Morocco")} are enough. For one night in Essaouira as well, our {a(G12,"12-day tour from Tangier")} does it.'),
h2('day-by-day','Three 14-Day Morocco Itineraries, Day by Day'),
p('Each box shows where you sleep and the hours on the road that day. The days in bold have no long drive.'),
table(' wk-table wk-days',['Day',a(CA,'From Casablanca'),a(MA,'From Marrakech'),a(TA,'From Tangier')],[[str(i+1),cell(*d[:2]),cell(*d[2:4]),cell(*d[4:])] for i,d in enumerate(days)]),
p('These are our own private tours. All three have a guided day in Fes and one in Marrakech, a camel ride at sunset, one night in a desert camp and two nights in Essaouira.'),
mp('The hardest day is the same in every plan: about 8 hours between Fes and Merzouga.','The road goes through the cedar forest, Midelt and the palms of the Ziz Valley. The day after is always an easy one.'),
h2('flights','Which Two-Week Route Fits Your Flights'),
table(' wk-table',['Start and end','Hours driving','Hotels and camps','Leaving on day 14'],[
['Casablanca','39','9','Flights from 16:00, or 14:00 if we start early'],
['Marrakech','40','10','Flights from 14:00'],
['Tangier','41','10','An afternoon ferry']]),
UL(f'<strong>Choose {a(CA,"Casablanca")} for the calmest pace.</strong> It has the fewest hotel changes. You get two nights each in Chefchaouen, Fes, Marrakech and Essaouira.',
f'<strong>Choose {a(MA,"Marrakech")} to reach the desert early.</strong> You sleep in the dunes on night five. The Atlantic coast is your way back, so the last days are the quiet ones.',
f'<strong>Choose {a(TA,"Tangier")} if you come from Spain.</strong> We meet your ferry and take you back to it. The coast comes first, and Chefchaouen is your last night.'),
p(f'Can you fly into one city and out of another? Then you do not have to close the circle. Our {a(M13,"13 days from Marrakech to Casablanca")} finish near the airport. The {a(D15,"15-day version")} adds Tangier and a second night in Chefchaouen.'),
note('Check which day is your Fes day','Many medina shops close on Friday. Avoid a Monday start from Casablanca or Tangier, and a Friday start from Marrakech.'),
h2('four-more-days','What Four More Days Add to a 10-Day Trip'),
p(f'Mostly the ocean. Compare our two circles from Casablanca. The {a(CC,"10-day round trip")} has about 33 hours of driving. The 14-day one has about 39.'),
p('So you get four more nights for only six more hours in the car:'),
UL('<strong>Two nights in Essaouira.</strong> The second day is for the port, the beach and the walled town.',
'<strong>One night in Oualidia.</strong> It is a small resort on a lagoon, known for its oysters. It also cuts the coast road in two.',
'<strong>A second night in Chefchaouen.</strong> You have a full day in the town, or time to walk to the Akchour waterfalls.'),
fig('essaouira-sea-walls-dusk-card.webp','Sea walls and harbour tower of Essaouira at dusk, with pink clouds over the Atlantic'),
p(f'Do you prefer sand to sea? The {a(T13,"13-day tour from Tangier to Marrakech")} skips the coast. It goes on from Merzouga to the small dunes of Ouzina, then follows old rally tracks by 4×4 to Zagora.'),
h2('slow-down','How to Slow Down a Two-Week Trip'),
p('Two weeks feel rushed when every day has a new town. If you want shorter roads and more rest, try these changes. The smallest comes first:'),
UL('<strong>1. Sleep in Midelt.</strong> It breaks the road between Fes and Merzouga into two easy days. On the Casablanca plan, use the second Chefchaouen night for it.',
'<strong>2. Leave out Chefchaouen and the north.</strong> On the Casablanca plan, this frees two nights. Give one to Midelt and one to Marrakech, for a day in the Atlas Mountains.',
'<strong>3. Stay longer by the sea.</strong> A third night in Essaouira is a real rest day, with no guide and no alarm.'),
p(f'Are long roads a problem for your back or your children? Then leave out the desert. Our {a(CO,"7-day coastal tour from Marrakech")} stays close to the Atlantic, and you can add free days at either end.'),
h2('best-months','Best Months for a Two-Week Route'),
p('April and October are the easiest months, because the desert, the cities and the coast are all pleasant together. In the other months, one part of the circle needs a small change.'),
table(' wk-table',['Months','What to expect','What we change'],[
['March to May','Dunes at 25 to 33 °C by day, some wind in the sand','Nothing. Book hotels early for April'],
['June to August','Dunes near 40 °C, strong wind in Essaouira','Desert walks at sunrise and sunset, rest at midday'],
['September to November','The heat drops week by week, and the sea is still warm in September','Nothing in October. In early September, plan as for summer'],
['December to February','Sun by day, 4 to 7 °C at night by the dunes, rain in the north','A heated tent, and a spare hour or two for the Atlas pass']]),
p('Snow can close the Tizi n’Tichka pass in winter, for some hours and sometimes for a day or more. Our plans cross it on day 3, 7 or 9, never in the last days. A closed road can cost you a stop, but you still have days in hand before your flight.'),
p(f'For the dunes alone, see each month in our guide to {a(BW,"the best time to visit the Sahara")}.'),
h2('cost','What 2 Weeks in Morocco Cost'),
p('Our three 14-day tours start from €1,935 per person. The price has the private car, the driver-guide, 13 nights, 13 breakfasts and three or four dinners. It changes with your dates, your hotels and the number of travellers.'),
table(' wk-table',['Per person','For the 14 days'],[
['Private tour','From €1,935'],
['14 lunches','€140 to €210'],
['Entrance tickets','410 to 570 MAD, about €40 to €55'],
['<strong>Total</strong>','<strong>From about €2,115 to €2,200</strong>']]),
p('Not in this total: flights, travel insurance, tips, and the nine or ten dinners you choose yourself. The Majorelle Garden and a boat on the Oualidia lagoon are extra too, if you want them.'),
]
FAQ=[
('Can you spend 2 weeks in Morocco without a car?','Yes. The fast train from Casablanca to Tangier takes a little over two hours. Trains also reach Rabat, Fes and Marrakech, and a bus to Essaouira takes about three hours. For the desert, book a 3-day private tour from Fes to Marrakech. It replaces the long train ride between them.'),
('Is a two-week Morocco itinerary good for children?','Yes, if they can sit in a car for a few hours. Start from Casablanca, because it has the fewest hotel changes. Add a night in Midelt, and keep both nights in Essaouira for the beach. Tell us their ages, so we bring the right child seats.'),
('Do we need to pack for 14 days?','No. Pack for one week and wash once. Two-night stops are best for laundry, such as Fes, Marrakech or Essaouira. Bring layers, a light windproof jacket for the coast and warm clothes for desert nights in winter. Take only a small bag to the camp.'),
('How much cash do we need for two weeks?','For lunches and tickets on our tours, plan about 1,900 to 2,850 MAD per person. Add your own dinners, drinks and shopping. You do not need it all on day one. Take out more in Fes or Marrakech, before the road to the desert.'),
('Can we combine Spain and Morocco in two weeks?','Yes, with one week in each. The ferry from Tarifa reaches Tangier in about an hour. One week is enough for Tangier, Chefchaouen and Fes. If the Sahara matters most to you, keep all 14 days for Morocco and start from Tangier.'),
]
FH,FI='2 Weeks in Morocco FAQ','two-weeks-faq'
faq=f'<section class="card faq" style="margin-top:36px">\n        <h2 class="sec-title" id="{FI}"><span class="bar"></span> {FH}</h2>\n        '+''.join(f'<details><summary>{q}<span class="plus"></span></summary><p>{x}</p></details>' for q,x in FAQ)+'\n      </section>'
TOC.append((FI,FH))
s=open(F,encoding='utf8',newline='').read(); nl='\r\n' if '\r\n' in s else '\n'; s=s.replace('\r\n','\n')
def sub(pat,rep,fl=0):
    global s
    s,n=re.subn(pat,rep,s,flags=fl); assert n==1,(pat,n)
art='<article class="detail__main article">\n      '+'\n      '.join(B)+'\n      '+faq+'\n    </article>'
for u in set(re.findall(r'href="\.\./([^"#]+)"',art)): assert os.path.exists(u),u
sub(r'<article class="detail__main article">.*?</article>',lambda m:art,re.S)
m=open('blog/best-things-to-do-in-merzouga.html',encoding='utf8').read().replace('\r\n','\n')
asd=re.search(r'<aside>.*?</aside>',s,re.S).group(0)
asd=re.sub(r'(<nav class="article__toc">).*?(</nav>)',lambda k:k[1]+''.join(f'<a href="#{i}">{t}</a>' for i,t in TOC)+k[2],asd,flags=re.S)
uls=re.findall(r'<ul class="article__related">.*?</ul>',asd,re.S); assert len(uls)==2
def rel(old,items):
    ic=re.search(r'<svg.*?</svg>',old,re.S).group(0)
    return '<ul class="article__related">'+''.join(f'<li><a href="../{u}">{ic}<span>{t}</span></a></li>' for u,t in items)+'</ul>'
asd=asd.replace(uls[0],rel(uls[0],[(CA,'14-Day Morocco Tour from Casablanca'),(MA,'14-Day Morocco Tour from Marrakech'),(TA,'14-Day Morocco Tour from Tangier'),(M13,'13-Day Tour, Marrakech to Casablanca'),(T13,'13-Day Tour, Tangier to Marrakech')]))
asd=asd.replace(uls[1],rel(uls[1],[(B10,'10 Days in Morocco: Where to Spend Your Nine Nights'),(BE,'Best Things to Do in Essaouira'),(BK,'The Sahara Desert with Kids')]))
print('aside titles:',re.findall(r'<h3[^>]*>(?:<svg.*?</svg>)?\s*(.*?)</h3>',asd,re.S))
asd=asd.replace('Plan Your Desert Tour','Plan Your Two Weeks')
sub(r'<aside>.*?</aside>',lambda k:asd,re.S)
sub(r'<img src="/assets/images/sahara-vibes\.webp"[^>]*>',f'<img src="/assets/images/{HERO}" alt="2 weeks in Morocco: the earth towers of Aït Ben Haddou behind palm trees" width="790" height="922" loading="eager" fetchpriority="high">')
sub(r'<img class="hcta__bg"[^>]*>','<img class="hcta__bg" src="/assets/images/rabat-hassan-tower-esplanade-1600.webp" alt="Hassan Tower and its stone columns in Rabat" width="@W" height="@H" loading="lazy">')
from PIL import Image
w,h=Image.open(I+'rabat-hassan-tower-esplanade-1600.webp').size; s=s.replace('"@W"',f'"{w}"').replace('"@H"',f'"{h}"')
s=s.replace(U+I+'sahara-vibes.webp',U+I+HERO)
sub(r'<h1>.*?</h1>',f'<h1>{H1}</h1>')
sub(r'(<p class="article__meta">.*?</svg>).*?</p>',lambda k:k[1]+' 7 December 2025 · Updated 26 December 2026 · Morocco Tours Hub team</p>',re.S)
sub(r'(<h2 id="hcta-title">).*?(</h2>)',lambda k:k[1]+'Plan Your 2 Weeks in Morocco'+k[2])
sub(r'(<p class="hcta__sub">).*?(</p>)',lambda k:k[1]+'Send us your flights, your dates and the pace you like. We answer with a day-by-day plan and a clear price.'+k[2],re.S)
sub(r'<title>.*?</title>',f'<title>{TITLE}</title>')
for k in ('name="description"','property="og:description"','name="twitter:description"'): sub(rf'(<meta {k} content=")[^"]*',lambda z:z[1]+DESC)
for k in ('property="og:title"','name="twitter:title"'): sub(rf'(<meta {k} content=")[^"]*',lambda z:z[1]+TITLE)
sub(r'<meta property="og:type" content="website">','<meta property="og:type" content="article">')
sub(r'(<meta name="keywords" content=")[^"]*',lambda z:z[1]+'2 weeks in morocco, two weeks in morocco itinerary, 14 day morocco itinerary, is 2 weeks in morocco too long, 2 weeks in morocco cost')
ld=lambda d:'<script type="application/ld+json">'+json.dumps(d,ensure_ascii=False,separators=(',',':'))+'</script>'
mb=json.loads(next(x for x in re.findall(r'<script type="application/ld\+json">(.*?)</script>',m,re.S) if '"BlogPosting"' in x))
mb.update(headline=H1,description=DESC,image=U+I+HERO,datePublished='2025-12-07',dateModified='2026-12-26',mainEntityOfPage=url if isinstance(mb.get('mainEntityOfPage'),str) else {**mb['mainEntityOfPage'],'@id':url})
print('schema:',{k:v for k,v in mb.items() if k not in('author','publisher')})
bc={"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":i+1,"name":n,"item":x} for i,(n,x) in enumerate([("Home",U),("Blog",U+"blog.html"),(H1,url)])]}
fq={"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":x}} for q,x in FAQ]}
sub(r'<script type="application/ld\+json">\{"@context":"https://schema.org","@type":"Article".*?</script>',lambda z:ld(mb)+'\n'+ld(bc)+'\n'+ld(fq))
out={F:s.replace('\n',nl)}
def edit(f,pairs):
    t=out.get(f) or open(f,encoding='utf8',newline='').read()
    for o,n in pairs: assert t.count(o)==1,(f,o,t.count(o)); t=t.replace(o,n)
    out[f]=t
OLD='The Ultimate 14-Day Morocco Itinerary'
b=open('blog.html',encoding='utf8').read(); d=re.search(r'<p class="htour__desc">(Two weeks to see it all.*?)</p>',b)[1]
edit('blog.html',[(f'<img src="/assets/images/sahara-vibes.webp" alt="{OLD}" width="1200" height="800"',f'<img src="/assets/images/{HERO}" alt="Earth towers of Aït Ben Haddou behind palm trees" width="790" height="922"'),(f'<h3 class="htour__title">{OLD}</h3>',f'<h3 class="htour__title">{H1}</h3>'),(d,'Two-week plans from Casablanca, Marrakech and Tangier side by side: where you sleep, how long you drive, what it costs and how to slow it down.')])
edit('sitemap.xml',[(url+'</loc><lastmod>2026-11-09',url+'</loc><lastmod>2026-12-26')])
for f in glob.glob('blog/*.html'):
    f=f.replace('\\','/')
    if f==F: continue
    t=open(f,encoding='utf8',newline='').read()
    n=re.sub(r'(<a [^>]*ultimate-14-day-morocco-itinerary\.html[^>]*>(?:(?!</a>).)*?)The Ultimate 14-Day Morocco Itinerary',lambda z:z[1]+H1,t,flags=re.S)
    if n!=t: out[f]=n
for f,t in out.items(): open(f,'w',encoding='utf8',newline='').write(t)
print('written',len(out),list(out))
for q,x in FAQ: print(len(x.split()),q)
