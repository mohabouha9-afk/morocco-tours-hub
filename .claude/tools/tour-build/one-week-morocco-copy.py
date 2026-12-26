# One-off build of blog/ultimate-7-day-morocco-itinerary.html (2026-12-26). Do not re-run on the finished page.
import re,json,os,glob
from PIL import Image
I='assets/images/'
def img(src,dst,w,h,q=80,top=.5):
    m=Image.open(I+src).convert('RGB'); W,H=m.size; n=int(W*h/w); y=int((H-n)*top)
    m.crop((0,y,W,y+n)).resize((w,h),Image.LANCZOS).save(I+dst,'WEBP',quality=q,method=6); print(dst,os.path.getsize(I+dst)//1024,'KB')
img('dades-road-banner.webp','dades-gorge-hairpins-fig.webp',810,540,80,.72)
src=open('.claude/tools/tour-build/route-guide-copy.py',encoding='utf8').read()
exec(src[src.index('def mp('):src.index("T3='tours")])
F='blog/ultimate-7-day-morocco-itinerary.html'; U='https://moroccotourshub.com/'; url=U+F; HERO='tinghir-town.jpg'
H1='One Week in Morocco: Which Itinerary to Choose'; TITLE='One Week in Morocco: 8 Itineraries Compared by Drive Time'
DESC='One week in Morocco, eight ways. Compare each itinerary by hours on the road, longest day, desert nights and start city, then pick the week for you.'
MF='tours/7-days-morocco-tour.html';CM='tours/7-day-morocco-tour-from-casablanca.html';TM='tours/7-day-morocco-tour-tangier-to-marrakech.html';MT='tours/7-day-marrakech-to-tangier-tour.html'
EC='tours/7-day-marrakech-erg-chigaga-merzouga-tour.html';IM='tours/7-day-tangier-to-marrakech-imperial-cities-tour.html';NO='tours/7-day-northern-morocco-tour.html';CO='tours/7-day-coastal-morocco-tour-from-marrakech.html'
T4='tours/4-day-marrakech-to-merzouga-desert-tour.html'
B10='blog/ultimate-10-day-morocco-itinerary.html';BW='blog/best-time-to-visit-sahara-desert.html';BK='blog/sahara-desert-with-kids.html'
UL=lambda *x:'<ul class="article__ul">'+''.join(f'<li>{i}</li>' for i in x)+'</ul>'
note=lambda b,x:'<div class="note-callout" role="note"><svg aria-hidden="true" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="9"/><path d="M12 11v5M12 8h.01"/></svg><div><b>'+b+'</b><p>'+x+'</p></div></div>'
B=[
mp('One week in Morocco is enough for one half of the country. For a first trip, we suggest Marrakech to Fes through the Sahara, with a night in Midelt on the way north.','If you do not want long drives, choose the coast or the north.'),
p('We are a local agency, and we run eight different one-week routes. Here they are side by side, with the real hours in the car, so you can choose before you book a flight.'),
h2('compared','8 One-Week Morocco Itineraries Compared'),
p('We added up the driving hours of every day on each route. Stops for walks, photos and lunch come on top.'),
table('',['Route','Total driving','Longest day','Nights by the dunes'],[
[a(MF,'Marrakech to Fes'),'23 hours, plus a day by 4×4','6.5 hours','2'],
[a(TM,'Tangier to Marrakech'),'26.5 hours','8 hours','2'],
[a(CM,'Casablanca to Marrakech'),'29 hours','8 hours','1'],
[a(MT,'Marrakech to Tangier'),'29 hours','8 hours','1'],
[a(EC,'Merzouga and Erg Chigaga loop'),'32 to 35 hours, partly off-road','6 to 7 hours','3'],
[a(IM,'Imperial cities, from Tangier'),'14 hours','5 hours','None'],
[a(NO,'Northern Morocco'),'12 hours','4.5 hours','None'],
[a(CO,'Atlantic coast, from Marrakech'),'11 hours','3 hours','None']]),
p('Look at the longest day before the total. One day of eight hours feels harder than two days of four.'),
h2('with-sahara','One Week in Morocco with the Sahara'),
p('The big dunes of Erg Chebbi, at Merzouga, are 560 km from Marrakech and about 470 km from Fes. That distance decides your week. These five routes go there:'),
UL(f'<strong>First visit:</strong> {a(MF,"Marrakech to Fes")}. You sleep at Aït Ben Haddou, in the Dades Valley, in a desert camp, by the dunes, in Midelt and in Fes. You do not visit Marrakech itself, so add a day there first.',
f'<strong>Desert and blue streets:</strong> {a(MT,"Marrakech to Tangier")}. One camp night, a day in Fes and two nights in Chefchaouen. The price is an 8-hour day from Merzouga to Fes.',
f'<strong>Landing in Casablanca:</strong> {a(CM,"Casablanca to Marrakech")}. You see the most places, with Rabat, Chefchaouen, Fes and the dunes. You also change bed almost every night.',
f'<strong>Coming from Spain:</strong> {a(TM,"Tangier to Marrakech")}. It starts at the ferry and keeps a full day free around Merzouga.',
f'<strong>Only for the desert:</strong> {a(EC,"Merzouga and Erg Chigaga")}. Two seas of dunes and long 4×4 tracks, but no Fes and no Chefchaouen.'),
fig('dades-gorge-hairpins-fig.webp','A white car on the hairpin bends of the Dades Gorge, on the road from Marrakech to the Sahara').replace('width="900" height="600"','width="810" height="540"'),
mp('Avoid any plan that goes from Merzouga to Fes and visits Fes on the same day.','The road alone takes about 8 hours. You arrive for dinner, not for the medina.'),
note('Travelling in July or August?',f'Merzouga passes 40 °C on an average afternoon. Take the coast week, or read our {a(BW,"month-by-month desert guide")} before you choose.'),
h2('without-desert','One Week in Morocco without the Desert'),
p('Without the Sahara, you drive about half as much. You also stay two nights in most places, so you unpack more and rush less.'),
UL(f'<strong>Old cities:</strong> {a(IM,"imperial cities from Tangier")}. Fes, Meknes, Rabat and Marrakech, with Chefchaouen on the way. Choose it for palaces, markets and history.',
f'<strong>Mountains and small towns:</strong> {a(NO,"Northern Morocco")}. Tangier, Asilah, Chefchaouen, the Akchour waterfalls and Fes. The best months are April to June, September and October.',
f'<strong>Sea and slow days:</strong> {a(CO,"the Atlantic coast")}. Essaouira, Imsouane, Taghazout and Agadir. No drive is longer than about 3 hours.'),
fig('chefchaouen-sunset-panorama-card.webp','The blue houses of Chefchaouen on the hillside at sunset'),
p('Will you miss the dunes? Some guests think so on the last day. If the Sahara is your main reason to come, do not give it up to save a few hours in the car.'),
h2('where-to-start','Where to Start: Marrakech, Casablanca or Tangier'),
p('Buy your flights after you choose the route. A one-way trip saves you a long drive back, so look for a ticket that lands in one city and leaves from another.'),
UL('<strong>Marrakech:</strong> the best start for the desert and the coast. The road to the Atlas begins right outside the city.',
'<strong>Casablanca:</strong> good for long flights. The city itself needs half a day, mainly for the Hassan II Mosque.',
'<strong>Tangier:</strong> the natural start if you come by ferry, or if you want Chefchaouen on your first evening.',
'<strong>Fes:</strong> best at the end. After the road, you explore the medina on foot and the car stays parked.'),
p('Is your return ticket already from Marrakech? Take the coast, the Erg Chigaga loop, or one of the three routes that finish there.'),
h2('flight-times','How Flight Times Change a 7-Day Trip'),
p('This is the mistake we correct most often. Seven days off work are not seven days on the road. Some routes start on the morning of day 1, so you must already be in the city.'),
table('',['Route','Day 1','Day 7','Extra hotel night'],[
['Marrakech to Fes','Pick-up around 09:00','Fes medina, ends in the evening','Before, and usually after'],
['Marrakech to Tangier','Pick-up around 08:00','Arrival in Tangier','Before'],
['Erg Chigaga loop','Pick-up at 07:00','Marrakech in the early afternoon','Before'],
['Atlantic coast','Pick-up in the morning','Marrakech in the early afternoon','Before'],
['Casablanca to Marrakech','Meets your flight','Marrakech in the early evening','Usually after'],
['Tangier to Marrakech','Meets your ferry or flight','Marrakech in the early evening','Usually after'],
['Imperial cities','Meets your ferry or flight','Free morning, then the airport','None'],
['Northern Morocco','Meets your ferry or flight','Free morning, then the airport','None']]),
mp('Do your seven days include both flights, and do you still want the Sahara? Then a shorter desert tour is the better plan:'),
UL('<strong>Day 1:</strong> land in Marrakech and sleep there.',
f'<strong>Days 2 to 5:</strong> our {a(T4,"4-day Marrakech to Merzouga tour")}, from €485 per person.',
'<strong>Day 6:</strong> a full day in Marrakech.',
'<strong>Day 7:</strong> fly home.'),
h2('cost','What One Week in Morocco Costs'),
p('Seven of our eight private weeks start from €920 per person. The Erg Chigaga loop starts from €995, because it needs a 4×4 for the tracks. Your final price depends on the group and the hotels.'),
p('The real difference is what you pay on the way:'),
UL('<strong>Dinners:</strong> the Marrakech to Fes week includes five and the Erg Chigaga loop six. The coast, the north and the imperial cities include breakfast only.',
'<strong>Lunches:</strong> about €10 to €15 each. You choose where.',
'<strong>Tickets:</strong> low on the desert roads, higher in the cities. Volubilis, the Hassan II Mosque, the Bahia Palace and the Saadian Tombs cost 440 MAD together, about €40.',
'<strong>Not included:</strong> flights, travel insurance and any hotel night before or after the tour.'),
p('An example for Marrakech to Fes: €920 for the tour, €70 to €105 for seven lunches, and a few small tickets. That makes about €1,000 to €1,050 per person, before flights, extra nights and tips.'),
h2('leave-out','What to Leave Out in One Week'),
p('Most bad weeks have the same problem: one stop too many. When guests send us their own plan, we often cut one of these:'),
UL('<strong>Essaouira and the Sahara together.</strong> One is west of Marrakech, the other is far to the east. Choose one.',
'<strong>Chefchaouen as a detour.</strong> It is about 4 hours north of Fes. Take a route that passes through it, or leave it for next time.',
'<strong>A full day in Casablanca.</strong> See the mosque, then continue to Rabat.',
'<strong>Two deserts.</strong> One sea of dunes is enough, unless the desert is the whole point of your trip.'),
p(f'Is it hard to cut anything? Then you need more days, not a faster car. The {a(B10,"10-day Morocco itinerary")} gives you room for the desert and the north.'),
]
FAQ=[
('Should we spend the whole week in Marrakech?','You can, if you prefer one hotel. Three days are enough for the medina, the palaces and the gardens. Use the others for day trips to the Atlas Mountains, Essaouira or the Agafay desert. The big dunes are too far for a day trip.'),
('Which one-week route is best with children?','With small children, take the Atlantic coast. Drives are short and there is a beach almost every day. For the Sahara, choose Marrakech to Fes, because its longest day is about 6.5 hours. We can carry on by 4×4 instead of camel.'),
('Can we do one week in Morocco by train?','Yes, between the big cities. The fast train from Tangier to Casablanca takes about 2 hours 10 minutes. Marrakech to Fes takes about 7 hours. No train goes to Chefchaouen, Aït Ben Haddou or Merzouga, so you need a bus or a car there.'),
('What happens if snow closes the Atlas road?','It can happen from December to February, often for a few hours, sometimes for a day or two. We follow the road news, then wait or change the plan with you. In these months, do not book a flight for the evening you come back over the pass.'),
('Does Ramadan change a one-week trip?','A little. In 2027 it is expected from about 8 February to 9 March, and the moon decides the exact days. Tours run as usual. Some monuments close earlier and many local cafés stay shut until sunset, so we plan lunch stops in advance.'),
]
FH,FI='One Week in Morocco FAQ','one-week-faq'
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
asd=asd.replace(uls[0],rel(uls[0],[(MF,'7-Day Marrakech to Fes Tour'),(CM,'7-Day Tour from Casablanca'),(CO,'7-Day Coastal Morocco Tour'),(T4,'4-Day Marrakech to Merzouga Tour')]))
asd=asd.replace(uls[1],rel(uls[1],[(B10,'The Ultimate 10-Day Morocco Itinerary'),(BW,'Best Time to Visit the Sahara'),(BK,'Sahara Desert with Kids')]))
asd=asd.replace('Plan Your Desert Tour','Plan Your Week')
sub(r'<aside>.*?</aside>',lambda k:asd,re.S)
sub(r'<img src="/assets/images/tinghir-town\.jpg"[^>]*>',f'<img src="/assets/images/{HERO}" alt="One week in Morocco: the kasbahs and minaret of Tinghir below the mountains" width="1500" height="1000" loading="eager" fetchpriority="high">')
sub(r'<img class="hcta__bg"[^>]*>','<img class="hcta__bg" src="/assets/images/ait-ben-haddou-terrace.webp" alt="Terrace above the earth houses of Aït Ben Haddou" width="1500" height="1000" loading="lazy">')
sub(r'<h1>.*?</h1>',f'<h1>{H1}</h1>')
sub(r'(<p class="article__meta">.*?</svg>).*?</p>',lambda k:k[1]+' 27 November 2025 · Updated 26 December 2026 · Morocco Tours Hub team</p>',re.S)
sub(r'(<h2 id="hcta-title">).*?(</h2>)',lambda k:k[1]+'Plan Your Week in Morocco'+k[2])
sub(r'(<p class="hcta__sub">).*?(</p>)',lambda k:k[1]+'Send us your flight times and the places you do not want to miss. We tell you which route fits, and what to leave out.'+k[2],re.S)
sub(r'<title>.*?</title>',f'<title>{TITLE}</title>')
for k in ('name="description"','property="og:description"','name="twitter:description"'): sub(rf'(<meta {k} content=")[^"]*',lambda z:z[1]+DESC)
for k in ('property="og:title"','name="twitter:title"'): sub(rf'(<meta {k} content=")[^"]*',lambda z:z[1]+TITLE)
sub(r'<meta property="og:type" content="website">','<meta property="og:type" content="article">')
sub(r'(<meta name="keywords" content=")[^"]*',lambda z:z[1]+'one week in morocco, one week morocco itinerary, week in morocco, what to see in morocco in one week, one week in morocco cost')
ld=lambda d:'<script type="application/ld+json">'+json.dumps(d,ensure_ascii=False,separators=(',',':'))+'</script>'
mb=json.loads(next(x for x in re.findall(r'<script type="application/ld\+json">(.*?)</script>',m,re.S) if '"BlogPosting"' in x))
mb.update(headline=H1,description=DESC,image=U+I+HERO,datePublished='2025-11-27',dateModified='2026-12-26',mainEntityOfPage=url if isinstance(mb.get('mainEntityOfPage'),str) else {**mb['mainEntityOfPage'],'@id':url})
print('schema:',{k:v for k,v in mb.items() if k not in('author','publisher')})
bc={"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":i+1,"name":n,"item":x} for i,(n,x) in enumerate([("Home",U),("Blog",U+"blog.html"),(H1,url)])]}
fq={"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":x}} for q,x in FAQ]}
sub(r'<script type="application/ld\+json">\{"@context":"https://schema.org","@type":"Article".*?</script>',lambda z:ld(mb)+'\n'+ld(bc)+'\n'+ld(fq))
out={F:s.replace('\n',nl)}
def edit(f,pairs):
    t=open(f,encoding='utf8',newline='').read()
    for o,n in pairs: assert t.count(o)==1,(f,o,t.count(o)); t=t.replace(o,n)
    out[f]=t
OLD='The Ultimate 7-Day Morocco Itinerary'
b=open('blog.html',encoding='utf8').read(); d=re.search(r'<p class="htour__desc">(A perfectly paced 7-day.*?)</p>',b)[1]
edit('blog.html',[(f'alt="{OLD}" width="1200" height="800"','alt="Kasbahs and minaret of Tinghir below the mountains" width="1500" height="1000"'),(f'<h3 class="htour__title">{OLD}</h3>',f'<h3 class="htour__title">{H1}</h3>'),(d,'Eight one-week routes side by side: hours in the car, desert nights, flight times and costs, with our pick for a first trip.')])
edit('index.html',[(f'<h3 class="hblog-card__title">{OLD}</h3><span class="hblog-card__ex">Marrakech to Fes through the Sahara.</span>',f'<h3 class="hblog-card__title">{H1}</h3><span class="hblog-card__ex">Eight routes, compared by hours in the car.</span>')])
edit('sitemap.xml',[(url+'</loc><lastmod>2026-11-09',url+'</loc><lastmod>2026-12-26')])
# link text in the other posts
for f in glob.glob('blog/*.html'):
    if f.replace('\\','/')==F: continue
    t=open(f,encoding='utf8',newline='').read()
    n=re.sub(r'(<a [^>]*ultimate-7-day-morocco-itinerary\.html[^>]*>(?:(?!</a>).)*?)The Ultimate 7-Day Morocco Itinerary',lambda z:z[1]+H1,t,flags=re.S)
    if n!=t: out[f]=n
for f,t in out.items(): open(f,'w',encoding='utf8',newline='').write(t)
print('written',len(out),list(out))
