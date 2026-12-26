# One-off build of blog/ultimate-10-day-morocco-itinerary.html (2026-12-26). Do not re-run on the finished page.
import re,json,os,glob
from PIL import Image
I='assets/images/'
def img(src,dst,w,h,q=80,top=.5):
    m=Image.open(I+src).convert('RGB'); W,H=m.size; n=int(W*h/w); y=int((H-n)*top)
    m.crop((0,y,W,y+n)).resize((w,h),Image.LANCZOS).save(I+dst,'WEBP',quality=q,method=6); print(dst,os.path.getsize(I+dst)//1024,'KB')
img('fes-medina-narrow-alley.jpg','fes-medina-narrow-alley-fig.webp',900,600,78,.62)
img('chefchaouen-blue-steps.webp','chefchaouen-blue-steps-fig.webp',780,520,80,.35)
src=open('.claude/tools/tour-build/route-guide-copy.py',encoding='utf8').read()
exec(src[src.index('def mp('):src.index("T3='tours")])
F='blog/ultimate-10-day-morocco-itinerary.html'; U='https://moroccotourshub.com/'; url=U+F; HERO='ait-ben-haddou-dawn-river.jpg'
H1=TITLE='10 Days in Morocco: Where to Spend Your Nine Nights'
DESC='Plan 10 days in Morocco by nights: how many for Marrakech, Fes, the Sahara and Chefchaouen, six itineraries compared, and what to cut first.'
CM='tours/10-days-morocco-journey.html';MC='tours/10-day-marrakech-to-casablanca-tour.html';MT='tours/10-day-morocco-tour-marrakech-to-tangier.html'
CC='tours/10-day-morocco-tour-casablanca-round.html';TM='tours/10-day-morocco-tour-from-tangier.html';NO='tours/10-day-merzouga-desert-nomad-experience.html'
CO='tours/7-day-coastal-morocco-tour-from-marrakech.html';G12='tours/12-days-grand-morocco.html'
B7='blog/ultimate-7-day-morocco-itinerary.html';BW='blog/best-time-to-visit-sahara-desert.html';BK='blog/sahara-desert-with-kids.html';BC='blog/best-things-to-do-in-chefchaouen.html'
UL=lambda *x:'<ul class="article__ul">'+''.join(f'<li>{i}</li>' for i in x)+'</ul>'
note=lambda b,x:'<div class="note-callout" role="note"><svg aria-hidden="true" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="9"/><path d="M12 11v5M12 8h.01"/></svg><div><b>'+b+'</b><p>'+x+'</p></div></div>'
B=[
mp('With 10 days in Morocco you have nine nights to share out. Our usual split is two in Marrakech, two in Fes, two by the Sahara dunes and one in Chefchaouen.','The last two go to stops on the road.'),
p('We are a local agency with six different 10-day routes. Below you see how each one uses its nights, how long you sit in the car, and what we would remove first.'),
h2('enough','Is 10 Days in Morocco Enough?'),
p('Yes. Ten days cover Marrakech, the High Atlas, the Sahara, Fes and Chefchaouen in one trip. You also keep at least four days without a long drive.'),
p('It is not enough for the whole country. Essaouira, Agadir and the far south stay out of all six routes. To add Essaouira, look at 12 days instead.'),
p(f'Is your trip shorter than that once you count the flights? Compare our {a(B7,"one-week routes")} first.'),
h2('nights','How Many Nights in Each Place'),
p('Count nights, not days. One night means you arrive in the afternoon and leave after breakfast. Two nights give you a full day.'),
table(' wk-table',['Place','Nights','Why'],[
['Marrakech','2','One guided day, one free evening'],
['Fes','2','The medina needs a full day on foot'],
['Merzouga dunes','2','One in a camp, one in a hotel with a hot shower'],
['Chefchaouen','1 or 2','One for the blue lanes, two for a walk to Akchour'],
['Dades, Todra or Aït Ben Haddou','1 or 2','They cut the road between the dunes and Marrakech'],
['Casablanca, Rabat or Tangier','0 or 1','Useful next to a flight or a ferry']]),
fig('fes-medina-narrow-alley-fig.webp','A man walking down a narrow lane between wooden shop doors in the Fes medina'),
mp('Fes is where one night hurts most.','You reach the city in the late afternoon, and cars cannot enter the old medina. Without a second night, you leave before you have really walked in it.'),
h2('routes','Six 10-Day Morocco Routes Compared'),
p('These are the nights on our own tours. The desert column counts every night around Merzouga.'),
table(' wk-table',['Route','Marra­kech','Fes','Desert','Chef­chaouen'],[
[a(CM,'Casablanca to Marrakech'),'2','2','2','1'],
[a(MC,'Marrakech to Casablanca'),'1','2','2','2'],
[a(MT,'Marrakech to Tangier'),'0','2','2','2'],
[a(CC,'Casablanca round trip'),'2','2','2','1'],
[a(TM,'Tangier to Marrakech'),'1','2','2','2'],
[a(NO,'Fes to Marrakech, with nomads'),'3','1','3','0']]),
p('The other nights are in the Dades Valley, the Todra Gorge, Aït Ben Haddou, Rabat, Casablanca or Tangier. Here is the driving, with the first and the last day:'),
table(' wk-table',['Route','Hours driving','Day 1','Day 10'],[
['Casablanca to Marrakech','30','Meets your flight','Free morning, then the airport'],
['Marrakech to Casablanca','33','Meets your flight','Hassan II Mosque, then the airport'],
['Marrakech to Tangier','30.5','Morning pick-up','Tangier kasbah, then the port'],
['Casablanca round trip','33','Meets your flight','Marrakech to Casablanca airport'],
['Tangier to Marrakech','30','Meets your ferry or flight','Guided morning, then the airport'],
['Fes to Marrakech, with nomads','25','Morning in Fes','Free morning, then the airport']]),
p('Two routes start in the morning: Marrakech to Tangier, and Fes to Marrakech. For those, arrive the day before and add a hotel night.'),
mp('All six have one day of about 8 hours, between Fes and Merzouga.','We leave Fes around 07:30, and stop in Ifrane, in the cedar forest and in Midelt. If that is too long for you, sleep in Midelt and make it two easy days.'),
h2('which-route','Which Route Fits Your Trip'),
UL(f'<strong>First visit:</strong> {a(CM,"Casablanca to Marrakech")}. It has the most even split. The long roads are behind you when you reach Marrakech.',
f'<strong>Same airport both ways:</strong> the {a(CC,"Casablanca round trip")}. On the last day we leave Marrakech about six and a half hours before your flight.',
f'<strong>Landing in Marrakech:</strong> {a(MC,"Marrakech to Casablanca")}. You get a free day in Chefchaouen and finish by the ocean.',
f'<strong>You already know Marrakech:</strong> {a(MT,"Marrakech to Tangier")}. No night in the city, and more time in the north.',
f'<strong>Coming from Spain:</strong> {a(TM,"Tangier to Marrakech")}. We meet your ferry, and you sleep in Chefchaouen the same evening.',
f'<strong>People before monuments:</strong> {a(NO,"Fes to Marrakech with a nomad family")}. It has the fewest hours in the car. It also has a day in Imlil, in the High Atlas.'),
note('Check the weekday before you book','Many shops in the Fes medina close on Friday. From Casablanca or Tangier, your Fes day is day 4, so avoid a Tuesday start. From Marrakech it is day 6, so avoid a Sunday start.'),
h2('cut-first','What to Cut First'),
p('Is your list too long for nine nights? We remove places in this order:'),
UL('<strong>1. The night in Casablanca or Rabat.</strong> Visit on the way and sleep further on. Keep it only if your flight lands late or leaves early.',
'<strong>2. The second night in Chefchaouen.</strong> The town is small. One evening and one early morning show you the lanes at their quietest.',
'<strong>3. Chefchaouen itself.</strong> Do this if you do not go through the north. From Fes it is about 4 hours each way.',
'<strong>4. The second night by the dunes.</strong> Cut it last. Without it, you ride out at sunset and drive away the next morning.'),
p('We do not cut the second night in Fes on these routes. The nomad route has only one, because its guided day starts on the first morning.'),
fig('chefchaouen-blue-steps-fig.webp','Stone steps between blue and white houses in Chefchaouen').replace('width="900" height="600"','width="780" height="520"'),
p('What can you do with a night you save?'),
UL('<strong>A third night in Marrakech:</strong> time for the Atlas Mountains or a slow day with a hammam.',
'<strong>A night in Midelt:</strong> the 8-hour day becomes two short ones. This is our first choice with children.',
f'<strong>Essaouira:</strong> one saved night is not enough, because the road takes about 3 hours each way. Our {a(G12,"12-day tour from Tangier")} has a night there.'),
h2('cost','What 10 Days in Morocco Cost'),
p('All six private tours start from €1,355 per person. That covers the car, the driver-guide, nine nights, nine breakfasts and three to five dinners. Your dates, hotels and group size set the final price.'),
p('On the way, you pay for:'),
UL('<strong>Lunches:</strong> about €10 to €15 each.',
'<strong>Entrance tickets:</strong> about 170 to 430 MAD per adult for the whole trip, or €15 to €40.',
'<strong>Other dinners:</strong> mostly in the cities, where you choose the table.',
'<strong>Before you travel:</strong> flights and travel insurance.'),
p('For Casablanca to Marrakech, count €1,355 for the tour, €100 to €150 for ten lunches and about €40 for tickets. That is around €1,500 to €1,550 per person, before flights, city dinners and tips.'),
]
FAQ=[
('Is 10 days in Morocco too much?','Not if you want the desert and the old cities. If you prefer to stay in one or two places, a week is enough. You can also keep the 10 days and spend the last three by the sea in Essaouira.'),
('Can you do 10 days in Morocco without a car?','Yes, but plan around the cities. Trains link Marrakech, Casablanca, Rabat, Fes and Tangier. Marrakech to Fes takes about 7 hours. Chefchaouen and Merzouga have no train, so you need a bus, a taxi or a driver.'),
('Is a 10-day trip good with children?','Yes, with fewer stops. Add a night in Midelt, keep two nights in each main place, and tell us their ages so we bring child seats. If long drives are a problem, choose the Atlantic coast instead of the desert.'),
('How much cash do you need for 10 days in Morocco?','On our tours, plan about 1,300 to 2,100 MAD per person for lunches and tickets, plus your city dinners. Small places rarely take cards. Take money out in the cities, before the road to the desert.'),
('Can you combine Spain and Morocco in 10 days?','Yes, if you stay in the north. The ferry from Tarifa to Tangier takes about an hour. Five days are enough for Tangier, Chefchaouen and Fes. Leave the Sahara for a longer trip, because the dunes are 8 hours beyond Fes.'),
]
FH,FI='10 Days in Morocco: Planning FAQ','ten-days-faq'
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
asd=asd.replace(uls[0],rel(uls[0],[(CM,'10-Day Itinerary from Casablanca'),(MC,'10-Day Tour from Marrakech'),(TM,'10-Day Tour from Tangier'),(NO,'10-Day Tour from Fes'),(G12,'12-Day Morocco Grand Tour')]))
asd=asd.replace(uls[1],rel(uls[1],[(B7,'One Week in Morocco: Which Itinerary to Choose'),(BC,'Best Things to Do in Chefchaouen'),(BW,'Best Time to Visit the Sahara')]))
print('aside titles:',re.findall(r'<h3[^>]*>(?:<svg.*?</svg>)?\s*(.*?)</h3>',asd,re.S))
asd=asd.replace('Plan Your Desert Tour','Plan Your 10 Days')
sub(r'<aside>.*?</aside>',lambda k:asd,re.S)
sub(r'<img src="/assets/images/ait-ben-haddou-dawn-river\.jpg"[^>]*>',f'<img src="/assets/images/{HERO}" alt="10 days in Morocco: dawn over the earth houses and river of Aït Ben Haddou" width="648" height="909" loading="eager" fetchpriority="high">')
sub(r'<img class="hcta__bg"[^>]*>','<img class="hcta__bg" src="/assets/images/volubilis-basilica-moulay-idriss.webp" alt="Roman ruins of Volubilis with Moulay Idriss on the hill behind" width="1600" height="1067" loading="lazy">')
sub(r'<h1>.*?</h1>',f'<h1>{H1}</h1>')
sub(r'(<p class="article__meta">.*?</svg>).*?</p>',lambda k:k[1]+' 2 December 2025 · Updated 26 December 2026 · Morocco Tours Hub team</p>',re.S)
sub(r'(<h2 id="hcta-title">).*?(</h2>)',lambda k:k[1]+'Plan Your 10 Days in Morocco'+k[2])
sub(r'(<p class="hcta__sub">).*?(</p>)',lambda k:k[1]+'Send us your dates, your airports and your list of places. We share out the nine nights and send you a clear price.'+k[2],re.S)
sub(r'<title>.*?</title>',f'<title>{TITLE}</title>')
for k in ('name="description"','property="og:description"','name="twitter:description"'): sub(rf'(<meta {k} content=")[^"]*',lambda z:z[1]+DESC)
for k in ('property="og:title"','name="twitter:title"'): sub(rf'(<meta {k} content=")[^"]*',lambda z:z[1]+TITLE)
sub(r'<meta property="og:type" content="website">','<meta property="og:type" content="article">')
sub(r'(<meta name="keywords" content=")[^"]*',lambda z:z[1]+'10 days in morocco, is 10 days in morocco enough, best itinerary for 10 days in morocco, 10 days in morocco cost, 10 days in morocco from casablanca')
ld=lambda d:'<script type="application/ld+json">'+json.dumps(d,ensure_ascii=False,separators=(',',':'))+'</script>'
mb=json.loads(next(x for x in re.findall(r'<script type="application/ld\+json">(.*?)</script>',m,re.S) if '"BlogPosting"' in x))
mb.update(headline=H1,description=DESC,image=U+I+HERO,datePublished='2025-12-02',dateModified='2026-12-26',mainEntityOfPage=url if isinstance(mb.get('mainEntityOfPage'),str) else {**mb['mainEntityOfPage'],'@id':url})
print('schema:',{k:v for k,v in mb.items() if k not in('author','publisher')})
bc={"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":i+1,"name":n,"item":x} for i,(n,x) in enumerate([("Home",U),("Blog",U+"blog.html"),(H1,url)])]}
fq={"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":x}} for q,x in FAQ]}
sub(r'<script type="application/ld\+json">\{"@context":"https://schema.org","@type":"Article".*?</script>',lambda z:ld(mb)+'\n'+ld(bc)+'\n'+ld(fq))
out={F:s.replace('\n',nl)}
def edit(f,pairs):
    t=out.get(f) or open(f,encoding='utf8',newline='').read()
    for o,n in pairs: assert t.count(o)==1,(f,o,t.count(o)); t=t.replace(o,n)
    out[f]=t
OLD='The Ultimate 10-Day Morocco Itinerary'
b=open('blog.html',encoding='utf8').read(); d=re.search(r'<p class="htour__desc">(A 10-day Morocco itinerary covering.*?)</p>',b)[1]
edit('blog.html',[(f'alt="{OLD}" width="1200" height="800"','alt="Dawn over the earth houses and river of Aït Ben Haddou" width="648" height="909"'),(f'<h3 class="htour__title">{OLD}</h3>',f'<h3 class="htour__title">{H1}</h3>'),(d,'How to share nine nights between Marrakech, Fes, the Sahara and Chefchaouen, with six routes compared and what to cut first.')])
edit('sitemap.xml',[(url+'</loc><lastmod>2026-11-09',url+'</loc><lastmod>2026-12-26')])
for f in glob.glob('blog/*.html'):
    f=f.replace('\\','/')
    if f==F: continue
    t=open(f,encoding='utf8',newline='').read()
    n=re.sub(r'(<a [^>]*ultimate-10-day-morocco-itinerary\.html[^>]*>(?:(?!</a>).)*?)The Ultimate 10-Day Morocco Itinerary',lambda z:z[1]+H1,t,flags=re.S)
    if n!=t: out[f]=n
edit(B7,[('The <a href="../blog/ultimate-10-day-morocco-itinerary.html">10-day Morocco itinerary</a> gives you room','Our guide to <a href="../blog/ultimate-10-day-morocco-itinerary.html">10 days in Morocco</a> gives you room')])
for f,t in out.items(): open(f,'w',encoding='utf8',newline='').write(t)
print('written',len(out),list(out))
for q,x in FAQ: print(len(x.split()),q)
