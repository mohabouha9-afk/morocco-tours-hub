# 8-day itinerary post, 2026-12-27. Takes the 10-day post as shell. Run once, never again after text fixes.
import re,json,os
F='blog/morocco-8-day-itinerary.html';SRC='blog/ultimate-10-day-morocco-itinerary.html'
U='https://moroccotourshub.com/';url=U+F;I='assets/images/'
HERO='bahia-palace-courtyard-hero.webp';HALT='Morocco 8-day itinerary: the tiled courtyard of the Bahia Palace in Marrakech'
TITLE='Morocco 8-Day Itinerary: Cities and Sahara in 7 Nights'
H1='Morocco 8-Day Itinerary: Casablanca to Marrakech with the Sahara'
DESC='An 8-day Morocco itinerary from Casablanca to Marrakech, with Fes and a night in the Sahara. See the hours per day, the costs and what to swap.'
IMP='tours/8-day-morocco-imperial-cities-sahara-tour.html';MC='tours/8-day-marrakech-to-casablanca-tour.html';TM='tours/8-day-morocco-tour-from-tangier.html'
C9='tours/9-day-morocco-private-tour-from-casablanca.html';M4='tours/4-day-marrakech-to-merzouga-desert-tour.html';IT='tours/7-day-tangier-to-marrakech-imperial-cities-tour.html'
C10='tours/10-days-morocco-journey.html';G12='tours/12-days-grand-morocco.html';EDT='tours/marrakech-to-essaouira-day-trip.html'
B7='blog/ultimate-7-day-morocco-itinerary.html';B10=SRC;RB='blog/best-things-to-do-in-rabat.html';FS='blog/best-things-to-do-in-fes.html';MZ='blog/best-things-to-do-in-merzouga.html'
TOC=[]
a=lambda u,t:f'<a href="../{u}">{t}</a>'
x=lambda u,t:f'<a href="{u}" target="_blank" rel="noopener">{t}</a>'
def h2(i,t):TOC.append((i,t));return f'<h2 class="article__h2" id="{i}">{t}</h2>'
h3=lambda t:f'<h3 class="article__h3">{t}</h3>'
def p(*s):return f'<p>{s[0]}</p>' if len(s)==1 else '<p class="m-paras">'+' '.join(f'<span>{z}</span>' for z in s)+'</p>'
UL=lambda *l:'<ul class="article__ul">'+''.join(f'<li>{z}</li>' for z in l)+'</ul>'
def T(head,rows,c=''):
    return f'<div class="dt-acc-wrap"><table class="dt-acc sdh-table mz-months wk-table{c}"><thead><tr>'+''.join(f'<th scope="col">{z}</th>' for z in head)+'</tr></thead><tbody>'+''.join(f'<tr><th scope="row">{r[0]}</th>'+''.join(f'<td>{z}</td>' for z in r[1:])+'</tr>' for r in rows)+'</tbody></table></div>'
fig=lambda n,alt:f'<figure class="article__fig"><img src="/{I}{n}" alt="{alt}" width="900" height="600" loading="lazy"></figure>'
note=lambda b,t:f'<div class="note-callout" role="note"><svg aria-hidden="true" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="9"/><path d="M12 11v5M12 8h.01"/></svg><div><b>{b}</b><p>{t}</p></div></div>'
B=[
p('The Morocco 8-day itinerary we recommend starts in Casablanca and ends in Marrakech. You sleep in Rabat, Fes, the Sahara, the Dades Valley, Aït Ben Haddou and Marrakech.','Both flights fit inside the eight days, so you have seven nights.'),
p('We stop in Rabat on the first evening for a simple reason. After a flight, 1.5 hours in the car is enough.'),
h2('day-by-day','Our 8 Days in Morocco, Day by Day'),
p('You spend about 25 hours in the car over the whole trip. The hours below are driving time, without stops.'),
T(['Day','What you do','Drive','Night'],[
['1','Casablanca, then Rabat','1.5 h','Rabat'],
['2','Meknes and Volubilis','4 h','Fes'],
['3','Fes with a local guide','None','Fes'],
['4','Cedar forest, Ziz Valley, camel ride','8 h','Desert camp'],
['5','Rissani and the Todra Gorge','5 h','Dades Valley'],
['6','Skoura and Aït Ben Haddou','3 h','Aït Ben Haddou'],
['7','High Atlas, free afternoon','3.5 h','Marrakech'],
['8','Marrakech with a local guide','None','Fly home']],' wk-days'),
h3('Days 1 to 3: Rabat, Meknes and Fes'),
p('Casablanca has one sight you should not miss, the Hassan II Mosque. Then you leave for Rabat, a calmer city for a first dinner. Our guide to '+a(RB,'things to do in Rabat')+' helps with the evening.'),
p('On day 2, the road to Fes passes Meknes and the Roman town of Volubilis.','Day 3 has no car at all. Fes needs that day, because its old town is a maze of lanes and you see it on foot. Choose your stops from our '+a(FS,'Fes guide')+'.'),
fig('rabat-hassan-tower-dusk-fig.webp','The Hassan Tower and its stone columns in Rabat under a pink evening sky'),
h3('Days 4 and 5: The Sahara and the Todra Gorge'),
p('Day 4 is the hard one. Fes to Merzouga is about 470 km, and we leave around 07:30.','We stop in Ifrane, at the cedar forest, in Midelt for lunch and above the Ziz Valley. You reach the dunes in time to ride a camel at sunset.'),
p('Set an alarm for sunrise the next morning. The sand is cool, and the camp is still quiet.','After breakfast you drive to Rissani, then walk between the high walls of the Todra Gorge. More ideas are in our '+a(MZ,'Merzouga guide')+'.'),
fig('camel-dune-ridge-card.webp','Camels walking along the ridge of a sand dune in the Sahara near Merzouga'),
h3('Days 6 to 8: Aït Ben Haddou and Marrakech'),
p('Day 6 is short on purpose. Most people see Aït Ben Haddou on a day trip and leave in the afternoon.','You sleep there, so you can walk up through the old earth village in the evening, when the lanes are almost empty.'),
p('On day 7, you cross the Tizi n’Tichka pass and reach Marrakech around lunchtime.','A guide shows you the Bahia Palace, the souks and the Ben Youssef Madrasa on the last morning.'),
p('This is the route of our private '+a(IMP,'8-day tour from Casablanca')+', from €1,065 per person.'),
h2('flights','When to Land and When to Fly Home'),
p('Search for a “multi-city” ticket, into Casablanca and out of Marrakech. Your landing time then decides day 1:'),
T(['You land','Day 1','What changes'],[
['By 09:00','Hassan II Mosque, then Rabat','Nothing'],
['Later in the day','Straight to Rabat','You miss the visit inside the mosque'],
['Late evening','Sleep in Casablanca','Mosque at 09:00 on day 2, less time in Rabat and Meknes']]),
p('Why so early? The airport is about 45 minutes from the mosque, and you also wait for passports and bags.','The last morning visit is at 12:00, and at 10:00 on Fridays. Check the '+x('https://www.fmh2.ma/en/mosque/visits/paid-guided-tour','official visit times')+' before you book.'),
p('For the way home, look for a flight after 16:00. The guided walk ends around midday, and Marrakech airport is about 15 minutes away.','If you fly in the morning, use the free afternoon of day 7 for the Bahia Palace.'),
note('Land on a Sunday','Your day in Fes is then a Tuesday, when the workshops are open. You also pass Rissani on a Thursday, a market day. Avoid landing on a Wednesday, because your Fes day is a Friday and many shops close.'),
h2('swaps','How to Add Chefchaouen or a Second Desert Night'),
p('Seven nights are full. To add something, take something out. These are the two changes that work on this route:'),
T(['You add','You give up','Driving'],[
['A night in Chefchaouen','The night in Aït Ben Haddou','29.5 h'],
['A second night in Merzouga','The night in Rabat, plus Meknes and Volubilis','23.5 h']]),
UL('<strong>Chefchaouen:</strong> you go from Rabat to the blue town, then to Fes the next day. You still stop at Aït Ben Haddou, but only for a visit. That day has 6 hours of driving.',
'<strong>More desert:</strong> you drive from Casablanca to Fes on day 1, about 4 hours. Do this only if you land in the morning. You gain a full day around the dunes.'),
p('Would we do both? Not in eight days. Our '+a(C9,'9-day tour from Casablanca')+' has two nights in Chefchaouen and two by the dunes.','It starts from €1,210, which is €145 more than the eight days. If you can take one more day off, this is the best use of it.'),
h2('enough','Is 8 Days Enough for Morocco?'),
p('Yes, for the old cities, the Sahara and the High Atlas in one trip. No, if you also want the Atlantic beaches or slow days.','The weak points of this route are honest ones: one night in the desert and one in Marrakech.'),
T(['Your time','What it changes'],[
['7 days','Choose cities or desert with care. See our '+a(B7,'one-week routes')],
['8 days','The route on this page'],
['9 days','Chefchaouen and a second desert night'],
['10 days','Also a second night in Marrakech. See '+a(B10,'how to plan 10 days')],
['12 days','Also Essaouira, on our '+a(G12,'tour from Tangier')]]),
p('Do long drives spoil a holiday for you? Then skip the Sahara this time.','Our '+a(IT,'imperial cities tour from Tangier')+' has 14 hours of driving in seven days, and never more than five in one day.'),
h2('other-starts','8 Days in Morocco If You Land in Marrakech or Tangier'),
p('Do not drive back to Casablanca to follow this plan. We have an 8-day route for each city, at the same price:'),
T(['Route','Driving','What is different'],[
[a(MC,'Marrakech to Casablanca'),'33 h','Two nights in Chefchaouen, none in Rabat'],
[a(TM,'Tangier to Marrakech'),'26.5 h','One night in Chefchaouen, two by the dunes']]),
p('The Marrakech route leaves around 08:00, so you must land the day before. The Tangier route waits for your ferry or your flight.'),
p('Do you fly in and out of Marrakech? Keep it as your base:'),
UL('<strong>Day 1:</strong> land and sleep in Marrakech.',
'<strong>Days 2 to 5:</strong> our '+a(M4,'4-day tour to Merzouga')+', from €485 per person.',
'<strong>Days 6 and 7:</strong> one day in the city, and one '+a(EDT,'day by the sea in Essaouira')+'.',
'<strong>Day 8:</strong> fly home. You see less of the country, but you never need a second airport.'),
h2('cost','What 8 Days in Morocco Cost'),
p('Count about €1,185 to €1,225 per person for this route, before flights:'),
T(['What','Per person'],[
['Private 8-day tour','from €1,065'],
['Eight lunches, €10 to €15 each','€80 to €120'],
['Entrance tickets, about 430 MAD','about €40']]),
p('The tour price covers the car, the driver-guide, the city guides, seven nights, seven breakfasts and six dinners.','Your last dinner in Marrakech, travel insurance and tips are extra.'),
p('The biggest tickets are the Hassan II Mosque at 140 MAD, then Volubilis and the Bahia Palace at 100 MAD each.','The desert part costs almost nothing in tickets. Carry cash, because some gates do not take cards.'),
]
FAQ=[
('Can you do 8 days in Morocco by train?','Only the cities. Trains link Casablanca, Rabat, Meknes, Fes and Marrakech. The ride from Fes to Marrakech takes about 7 hours. No train goes to Merzouga, so you need a bus or a driver for the desert.'),
('Can we add Essaouira to this route?','Not without losing the desert. Essaouira is about 3 hours west of Marrakech, so it takes at least one more night. If you stay longer, we can add it at the end.'),
('Does this 8-day route work with children?','Yes, if they are fine with one long day in the car. We can split day 4 with a night in Midelt, and the trip becomes 9 days. A 4×4 can take them to the camp if they do not want to ride a camel.'),
('Is this itinerary a good idea in winter?','Yes, with warm clothes for the camp. From December to February, snow can close the Tizi n’Tichka pass for a few hours, sometimes for two days. You cross it the day before your flight, so add a night in Marrakech in those months.'),
('Can we do the same route in reverse?','Yes. You start in Marrakech and fly home from Casablanca. Plan the Hassan II Mosque for the last morning, and book a flight from about 14:00.'),
]
FH,FI='8 Days in Morocco FAQ','eight-days-faq'
faq=f'<section class="card faq" style="margin-top:36px">\n        <h2 class="sec-title" id="{FI}"><span class="bar"></span> {FH}</h2>\n        '+''.join(f'<details><summary>{q}<span class="plus"></span></summary><p>{z}</p></details>' for q,z in FAQ)+'\n      </section>'
TOC.append((FI,FH))
rd=lambda f:open(f,encoding='utf8',newline='').read()
s=rd(SRC).replace('\r\n','\n')
def sub(pat,rep,fl=0):
    global s
    s,n=re.subn(pat,rep,s,flags=fl);assert n==1,(pat,n)
art='<article class="detail__main article">\n      '+'\n      '.join(B)+'\n      '+faq+'\n    </article>'
for u in set(re.findall(r'href="\.\./([^"#]+)"',art)):assert os.path.exists(u),u
sub(r'<article class="detail__main article">.*?</article>',lambda m:art,re.S)
asd=re.search(r'<aside>.*?</aside>',s,re.S)[0]
asd=re.sub(r'(<nav class="article__toc">).*?(</nav>)',lambda k:k[1]+''.join(f'<a href="#{i}">{t}</a>' for i,t in TOC)+k[2],asd,flags=re.S)
uls=re.findall(r'<ul class="article__related">.*?</ul>',asd,re.S);assert len(uls)==2
def rel(old,items):
    ic=re.search(r'<svg.*?</svg>',old,re.S)[0]
    return '<ul class="article__related">'+''.join(f'<li><a href="../{u}">{ic}<span>{t}</span></a></li>' for u,t in items)+'</ul>'
asd=asd.replace(uls[0],rel(uls[0],[(IMP,'8-Day Tour from Casablanca'),(MC,'8-Day Tour from Marrakech'),(TM,'8-Day Tour from Tangier'),(C9,'9-Day Tour from Casablanca')]))
asd=asd.replace(uls[1],rel(uls[1],[(B7,'One Week in Morocco: Which Itinerary to Choose'),(B10,'10 Days in Morocco: Where to Spend Your Nine Nights'),('blog/best-morocco-itinerary-first-time-visitors.html','Morocco Itinerary for First-Time Visitors')]))
assert asd.count('Plan Your 10 Days')==1
asd=asd.replace('Plan Your 10 Days','Plan Your 8 Days')
sub(r'<aside>.*?</aside>',lambda k:asd,re.S)
sub(r'<img src="/assets/images/ait-ben-haddou-dawn-river\.jpg"[^>]*>',f'<img src="/{I}{HERO}" alt="{HALT}" width="1400" height="934" loading="eager" fetchpriority="high">')
from PIL import Image
bw,bh=Image.open(I+'volubilis-arch-of-caracalla-banner.webp').size
sub(r'<img class="hcta__bg"[^>]*>',f'<img class="hcta__bg" src="/{I}volubilis-arch-of-caracalla-banner.webp" alt="The Roman triumphal arch of Volubilis under a blue sky" width="{bw}" height="{bh}" loading="lazy">')
sub(r'<h1>.*?</h1>',f'<h1>{H1}</h1>')
sub(r'(<p class="article__meta">.*?</svg>).*?</p>',lambda k:k[1]+' 20 December 2025 · Updated 27 December 2026 · Morocco Tours Hub team</p>',re.S)
sub(r'(<h2 id="hcta-title">).*?(</h2>)',lambda k:k[1]+'Plan Your 8 Days in Morocco'+k[2])
sub(r'(<p class="hcta__sub">).*?(</p>)',lambda k:k[1]+'Send us your flight times and the places you want most. We tell you what fits in seven nights, with a clear price.'+k[2],re.S)
i=s.index('</head>');head,body=s[:i],s[i:]
old=json.loads(next(z for z in re.findall(r'<script type="application/ld\+json">(.*?)</script>',head,re.S) if '"BlogPosting"' in z))
ot,od=old['headline'],old['description']
head=head.replace(f'<title>{ot}</title>',f'<title>{TITLE}</title>').replace(f'content="{ot}"',f'content="{TITLE}"').replace(f'content="{od}"',f'content="{DESC}"')
head=re.sub(r'(<meta name="keywords" content=")[^"]*',lambda z:z[1]+'morocco 8 day itinerary, 8 days in morocco, morocco in 8 days, best 8 day morocco itinerary, is 8 days enough for morocco',head)
head=re.sub(r'<script type="application/ld\+json">\{"@context":"https://schema.org","@type":"(BlogPosting|BreadcrumbList|FAQPage)".*?</script>\n?','',head,flags=re.S)
old.update(headline=H1,description=DESC,image=U+I+HERO,datePublished='2025-12-20',dateModified='2026-12-27',mainEntityOfPage=url)
bc={"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":k+1,"name":n,"item":z} for k,(n,z) in enumerate([("Home",U),("Blog",U+"blog.html"),(H1,url)])]}
fq={"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":z}} for q,z in FAQ]}
head=head.rstrip()+'\n'+'\n'.join('<script type="application/ld+json">'+json.dumps(d,ensure_ascii=False,separators=(',',':'))+'</script>' for d in(old,bc,fq))+'\n'
head=head.replace(SRC,F).replace('ait-ben-haddou-dawn-river.jpg',HERO)
s=head+body
out={F:s}
def edit(f,pairs):
    t=out.get(f) or rd(f)
    for o,n in pairs:assert t.count(o)==1,(f,o[:80],t.count(o));t=t.replace(o,n)
    out[f]=t
O='Morocco in 8 Days: Complete Itinerary'
edit('blog.html',[(f'<img src="/assets/images/fes-medina-sunlit-lane.jpg" alt="{O}" width="1200" height="800"',f'<img src="/{I}{HERO}" alt="Tiled courtyard of the Bahia Palace in Marrakech" width="1400" height="934"'),(f'<h3 class="htour__title">{O}</h3>',f'<h3 class="htour__title">{H1}</h3>'),('An 8-day Morocco itinerary from Marrakech to Casablanca via the Sahara, Fes and the blue city of Chefchaouen — the country\'s highlights at a comfortable pace.','One plan with both flights inside the eight days: hours in the car, costs, and how to add Chefchaouen or a second desert night.')])
edit('sitemap.xml',[(url+'</loc><lastmod>2026-11-09',url+'</loc><lastmod>2026-12-27')])
edit('blog/morocco-travel-guide-families.html',[(O,H1)])
edit('blog/best-morocco-itinerary-first-time-visitors.html',[('One-week routes</a></td></tr>','One-week routes</a></td></tr><tr><th scope="row">8 days</th><td>Casablanca to Marrakech, with both flights inside the trip</td><td><a href="../blog/morocco-8-day-itinerary.html">8-day itinerary</a></td></tr>')])
edit(B7,[('gives you room for the desert and the north.','gives you room for the desert and the north. With one extra day, follow our <a href="../blog/morocco-8-day-itinerary.html">8-day itinerary</a>.')])
edit(B10,[('one-week routes</a> first.','one-week routes</a> or our <a href="../blog/morocco-8-day-itinerary.html">8-day itinerary</a> first.')])
for f,t in out.items():open(f,'w',encoding='utf8',newline='').write(t)
print('written',list(out),len(TITLE),len(DESC))
for q,z in FAQ:print(len(z.split()),q)
