# Agadir to the Sahara desert (NEW post), 2026-12-31. Shell: Fes to Merzouga stops. Run once, never again.
# After the build, the 3/4/5 days table got class wk-days by hand (city names broke on phones).
# Usage, from the project root: python .claude/tools/tour-build/agadir-sahara-copy.py --len (lengths only), then without --len (build)
import re,json,os,sys
from PIL import Image
F='blog/agadir-to-sahara-desert.html';SRC='blog/fes-to-merzouga-where-to-stop.html'
U='https://moroccotourshub.com/';url=U+F;I='assets/images/'
HERO='agadir-to-sahara-desert-dunes-hero.webp';HW,HH=1500,1000
HALT='Sand dunes with small trees in the Sahara desert of Morocco, far inland from Agadir'
TITLE='Agadir to the Sahara Desert: Day Trip or 3 Days or More?'
H1='Agadir to the Sahara Desert: How Far and How Many Days'
DESC='The Sahara dunes are about 650 km from Agadir, too far for a day trip. See what day tours really show, and how to reach Merzouga in 3, 4 or 5 days.'
T3='tours/3-day-desert-tour-from-agadir.html';T4='tours/4-day-desert-tour-agadir-merzouga-marrakech.html';T5='tours/5-day-desert-tour-agadir-merzouga-errachidia-airport.html'
AG='destinations/agadir.html';LS='tours/morocco-tours-from-agadir.html';CH='destinations/erg-chigaga-zagora.html'
MZ='blog/merzouga-or-zagora.html';WI='blog/is-the-sahara-desert-worth-it.html';FL='blog/flight-after-desert-tour.html'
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
p('The high Sahara dunes are at Merzouga, about 650 km from Agadir. No day trip goes there. You need 3 days at least, and 4 days are more comfortable.'),
p('Day trips sold as “Sahara” in Agadir go to small dunes near the coast or near Tiznit. They can be fun, if you know what you are buying. On our own desert tours, we sleep on the way out.'),
h2('how-far','How Far Is the Sahara Desert from Agadir?'),
p('It is about 10 hours of driving to Merzouga, without stops. A map app may show 11. The road first crosses the Anti-Atlas mountains, so it is slower than it looks on the map.'),
T(['Place','From Agadir','Driving, no stops','What you find'],[
['Timlalin','70 km','About 1 h 30','Small dunes above the ocean'],
['Rasmouka','100 km','About 1 h 30, then a track','A small dune field inland'],
['Zagora','470 km','About 7 h','Stone desert, low dunes'],
['Erg Chigaga','About 430 km','7 h or more, with a 4×4 track','Wild, high dunes'],
['Merzouga','650 km','About 10 h','High dunes beside a paved road']]),
p('So what do you do with these numbers? Under two hours means a day trip. Seven hours or more means a night in the desert, and for Merzouga a night on the way too.'),
fig('merzouga-high-dune-walker-fig.webp','Traveller walking below a high orange dune at Merzouga, the real Sahara desert reached from Agadir'),
h2('day-trips','Sahara Day Trips from Agadir: Which Dunes You See'),
p('You see sand, but not the big Sahara. Sellers use names like “Mini Sahara” or “Little Sahara”. Look at the place name, not only at the photo. Here is what each trip gives you:'),
T(['Trip','The sand','Good for'],[
['Timlalin, north of Agadir','Dunes near Tamri, with the Atlantic below','A quad ride, sandboarding, sunset'],
['Massa, south of Agadir','Coastal sand near the national park','Birds, a river and an empty beach'],
['Rasmouka, near Tiznit','A few square kilometres of inland sand','Photos that look like the desert'],
['Merzouga, 3 days or more','Dunes up to 150 m, about 28 km long','A night in a camp, sunset and sunrise']]),
p('Public reviews are mixed. Some guests were sad to find a small area with one dune. Others loved the day, often because of a good guide. It helps to know before you go.'),
p('We saw prices of about €35 to €45 per person in December 2026. Ask these five questions before you pay:'),
UL('<strong>What is the name of the dunes?</strong> If the answer is only “the Sahara”, ask again.',
'<strong>How far are they from my hotel?</strong> Under 150 km means small dunes.',
'<strong>How long do we stay on the sand?</strong> Ask for the hours, not only the list of stops.',
'<strong>What costs extra?</strong> Ask about the camel, the quad, the board and lunch.',
'<strong>How many shops do we visit?</strong> Ask for the time in each one.'),
p('There is an even quicker test. If you are back for dinner, it was not Merzouga.'),
note('Only have one free day?','Choose a place that is good for what it is. See our '+a(AG+'#day-trips','day trips from Agadir')+': Paradise Valley, Taroudant or the dunes above the ocean.'),
h2('how-many-days','Agadir to Merzouga in 3, 4 or 5 Days'),
p('Take 4 days if you can. You see the same dunes as in 3 days, but no day has more than 7 hours on the road. These are the hours on our own tours, with stops:'),
T(['','3 days','4 days','5 days'],[
['Day 1','7 to 8 h','6 to 7 h','7.5 h'],
['Day 2','7 to 8 h','6 to 7 h','4 h'],
['Day 3','9 to 10 h','5 h','6.5 h'],
['Day 4','–','6 h','A day by the dunes'],
['Day 5','–','–','2 h'],
['Ends in','Marrakech','Marrakech','Errachidia airport'],
['From','€340','€485','€630']]),
UL('<strong>3 days:</strong> for one night in the dunes when time is short. The last day is long. See the '+a(T3,'3-day desert tour from Agadir')+'.',
'<strong>4 days:</strong> for most people. The '+a(T4,'4-day Agadir to Merzouga tour')+' adds a night in the Dades Valley.',
'<strong>5 days:</strong> for two nights by the dunes. The '+a(T5,'5-day tour')+' ends with a flight, not with a long drive.'),
p('The first day is more than a transfer. You pass the red walls of Taroudant, then the saffron village of Taliouine. The flowers open in late October and November.'),
fig('taroudant-walls-agadir-desert-road-fig.webp','Red earth walls of Taroudant, the first stop on the road from Agadir to the Sahara desert'),
p('After heavy rain, this road can close. A flood cut it between Taroudant and Taliouine '+X('https://medias24.com/2026/11/12/tempete-charles-au-maroc-pluies-rafales-a-107-km-h-et-routes-coupees-le-point-sur-la-situation-1790190/','on 12 November 2026')+'. On our tours, the driver checks it and takes the detour if needed.'),
h2('two-days','Only 2 Days: Zagora, Merzouga or the Coast?'),
p('With 2 days, we advise you to stay on the coast or find a third day. Zagora is about 7 hours each way. You would spend 14 hours in the car for low dunes and one evening.'),
p('Merzouga in 2 days means about 20 hours on the road. We do not offer it from Agadir. You would be too tired to enjoy the sand.'),
p('Do you like palm groves and quiet more than big dunes? Then Zagora can still please you. Read '+a(MZ,'Merzouga or Zagora')+' before you book, and check the photos in the advert.'),
p('Erg Chigaga has high dunes and few people. The last part is a rough 4×4 track, so it also needs 3 days. We can plan it from Agadir. See our '+a(CH,'Erg Chigaga and Zagora guide')+'.'),
h2('way-back','How to Get Back to Agadir After the Desert'),
p('Do not drive straight back. It is another 10 hours at the wheel. After a sunrise in the dunes, that is too much for one day. You have three better ways:'),
UL('<strong>Finish in Marrakech.</strong> Sleep there, then drive to Agadir the next day. It takes about 3 hours by motorway.',
'<strong>Fly home from Marrakech.</strong> If your flights are not booked yet, land in Agadir and leave from Marrakech.',
'<strong>Fly from Errachidia.</strong> The airport is 2 hours from the dunes. There is no direct flight to Agadir, so check the connection first.'),
p('The drive from Marrakech to Agadir is not in the price of the 3 and 4-day tours. Tell us that you need it, and we give you the full price before you book.'),
note('Is your flight home from Agadir?','Keep one free day between the desert and the plane. We explain why in '+a(FL,'flight after a desert tour')+'.'),
h2('beach-holiday','When to Go to the Desert During a Beach Holiday'),
p('It depends on your flight home. If you leave from Marrakech, put the desert at the end. If you leave from Agadir, put it in the middle and keep the last days for the beach.'),
T(['Your holiday','Desert plan','Days left for the beach'],[
['5 days, home from Marrakech','3-day tour at the end','About 2'],
['7 days, home from Marrakech','4-day tour at the end','About 3'],
['7 days, home from Agadir','3-day tour, then 1 day to come back','About 3'],
['10 days, home from Agadir','4-day tour, then 1 day to come back','About 5']]),
fig('agadir-beach-before-desert-fig.webp','Two people on Agadir beach at sunset below the kasbah hill, before a desert trip'),
p('On a package holiday, you normally still pay for your Agadir room while you sleep in the desert. Count those nights in the real cost. If you book hotels yourself, leave them out.'),
p('Who should skip the desert this time? Anyone with less than 5 days, or anyone who came only to rest. If you are not sure, read '+a(WI,'is the Sahara desert worth it')+'.'),
h2('bus-or-car','Agadir to the Sahara by Bus or Rental Car'),
p('Both are possible, but neither is quick. We found no direct bus from Agadir to Merzouga. You go to Marrakech first and sleep there. The next day, the 08:30 bus arrives at about 20:30.'),
p('By rental car, the road is paved all the way to Merzouga. A normal car is enough. Plan two days to go and two days to come back, and do not drive after dark.'),
T(['Way','Time to the dunes','The catch'],[
['Bus by Marrakech','2 days','You arrive after dark, and the camp is extra'],
['Rental car','2 days','You drive about 1,300 km there and back'],
['Private tour','2 days, with stops','Costs more, but you do not drive']]),
p('Do you want to leave the car in Marrakech? Rental companies often charge a one-way fee. Ask for that price before you book.'),
fig('merzouga-desert-camp-from-agadir-fig.webp','White tents of a desert camp between the Merzouga dunes, the night stop on a tour from Agadir'),
p('For most guests, we suggest the '+a(T4,'4-day tour from Agadir to Marrakech')+', from €485 per person. All our routes are on '+a(LS,'Morocco tours from Agadir')+'.'),
]
FAQ=[
('Is Agadir in the Sahara desert?','No. Agadir is a beach city on the Atlantic, with mild sea air. The Anti-Atlas mountains stand between the city and the desert.'),
('Can you pick us up in Taghazout or Tamraght?','Yes. We come to any hotel or surf camp there, usually at 07:30 or 08:00. We confirm the time the day before.'),
('Where do we leave our suitcases during the camp night?','In the car. Take a small bag with warm clothes, a toothbrush and a charger. Surfboards need space, so tell us before.'),
('Do we need a 4×4 to reach Merzouga from Agadir?','No. The road is paved to the edge of the dunes. You then go to the camp by camel, or by 4×4 if you prefer.'),
('Is the desert much colder than Agadir in winter?','At night, yes. In January, Merzouga has about 18 °C by day and 4 °C at night. Bring a warm jacket and a hat for the camp.'),
]
FH,FI='Agadir to Sahara Desert FAQ','agadir-sahara-faq'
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
asd=asd.replace(uls[0],rel(uls[0],[(T4,'4-Day Agadir to Merzouga Tour'),(T3,'3-Day Desert Tour from Agadir'),(T5,'5-Day Agadir to Merzouga Tour')]))
asd=asd.replace(uls[1],rel(uls[1],[(MZ,'Merzouga or Zagora'),(WI,'Is the Sahara Desert Worth It?'),(FL,'Flight After a Desert Tour')]))
sub(r'<aside>.*?</aside>',lambda k:asd,re.S)
sub(r'(<div class="page-hero__bg">)<img [^>]*>',lambda k:k[1]+f'<img src="/{I}{HERO}" alt="{HALT}" width="{HW}" height="{HH}" loading="eager" fetchpriority="high">')
sub(r'<h1>.*?</h1>',f'<h1>{H1}</h1>')
sub(r'(<h2 id="hcta-title">).*?(</h2>)',lambda k:k[1]+'Plan Your Desert Trip from Agadir'+k[2])
sub(r'(<p class="hcta__sub">).*?(</p>)',lambda k:k[1]+'Send us your hotel, your dates and your flight home. We tell you if 3, 4 or 5 days fit, or if the beach is the better choice.'+k[2],re.S)
i=s.index('</head>');head,body=s[:i],s[i:]
old=json.loads(next(z for z in re.findall(r'<script type="application/ld\+json">(.*?)</script>',head,re.S) if '"BlogPosting"' in z))
ot=re.search(r'<title>(.*?)</title>',head)[1];od=re.search(r'<meta name="description" content="([^"]*)"',head)[1]
head=head.replace(f'<title>{ot}</title>',f'<title>{TITLE}</title>').replace(f'content="{ot}"',f'content="{TITLE}"').replace(f'content="{od}"',f'content="{DESC}"')
head=re.sub(r'(<meta name="keywords" content=")[^"]*',lambda z:z[1]+'agadir to sahara desert, how far is the sahara desert from agadir, sahara day trip from agadir, desert near agadir, agadir to merzouga, agadir desert',head)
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
r1('numberOfItems":79','numberOfItems":80');r1('These 79 guides','These 80 guides');r1('All articles</span><b>79</b>','All articles</span><b>80</b>');r1('Sahara Desert</span><b>14</b>','Sahara Desert</span><b>15</b>');r1('Search 79 articles','Search 80 articles')
li=re.search(r'\{[^{}]*"position":79,[^{}]*\}',b)[0]
r1(li,li+','+json.dumps({"@type":"ListItem","position":80,"name":H1,"url":url},ensure_ascii=False,separators=(',',':')))
k=b.index('id="sahara-desert-list">');i=b.index('<li>',k);j=b.index('</li>',i)+5
c=b[i:j]
c=re.sub(r'href="[^"]*"',f'href="{F}"',c,count=1)
c=re.sub(r'<img [^>]*>',f'<img src="/{I}{HERO}" alt="{H1}" width="{HW}" height="{HH}" loading="lazy">',c,count=1)
c=re.sub(r'(<h3 class="htour__title">).*?(</h3>)',lambda z:z[1]+H1+z[2],c)
c=re.sub(r'(<p class="htour__desc">).*?(</p>)',lambda z:z[1]+'What the day trips really show, and how to reach the high dunes in 3, 4 or 5 days.'+z[2],c)
b=b[:i]+c+'\n        '+b[i:]
m=rd('sitemap.xml');o='  <url><loc>https://moroccotourshub.com/'+SRC+'</loc><lastmod>2026-12-31</lastmod><changefreq>weekly</changefreq><priority>0.6</priority></url>'
assert m.count(o)==1;ml='\r\n' if '\r\n' in m else '\n'
m=m.replace(o,o+ml+o.replace(SRC,F))
def box(src,dst,b,w,h,q):
    im=Image.open(I+src).convert('RGB').crop(b).resize((w,h),Image.LANCZOS);im.save(I+dst,'WEBP',quality=q,method=6);print(dst,os.path.getsize(I+dst)//1024,'KB')
box('moroccan-desert-dunes-shrubs-banner.webp',HERO,(100,133,1300,933),HW,HH,78)
box('agadir-beach-sunset-walk.jpg','agadir-beach-before-desert-fig.webp',(0,560,1600,1627),900,600,76)
box('merzouga-magic.webp','merzouga-high-dune-walker-fig.webp',(0,683,1170,1463),900,600,76)
box('taroudant-ramparts.jpg','taroudant-walls-agadir-desert-road-fig.webp',(0,150,1200,950),900,600,74)
box('desert-camp-dunes.jpg','merzouga-desert-camp-from-agadir-fig.webp',(125,0,1475,900),900,600,74)
w=lambda f,t:open(f,'w',encoding='utf8',newline='').write(t)
w(F,s);w('blog.html',b.replace('\n',nl));w('sitemap.xml',m)
print('left:',re.findall(r'.{30}(?:Fes|Midelt|Ziz).{30}',s[s.index('<h1>'):s.index('</article>')])[:8],re.findall(r'.{20}fes-to-merzouga-where.{20}',s)[:5])
