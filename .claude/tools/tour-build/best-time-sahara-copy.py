# One-off build of blog/best-time-to-visit-sahara-desert.html (2026-12-25). Do not re-run on the finished page.
import re,json,os
src=open('.claude/tools/tour-build/route-guide-copy.py',encoding='utf8').read()
exec(src[src.index('def mp('):src.index("T3='tours")])   # shared helpers: mp p h2 h3 fig table a ext TOC
F='blog/best-time-to-visit-sahara-desert.html'; U='https://moroccotourshub.com/'; url=U+F
TITLE='Best Time to Visit the Sahara Desert in Morocco by Month'
H1='Best Time to Visit the Sahara Desert in Morocco'
DESC='The best months for the Sahara Desert in Morocco are March, April, October and November. See Merzouga weather, sunset times and wind month by month.'
ALT='Camel caravan at sunset in Merzouga, at the best time to visit the Sahara Desert in Morocco'
HERO='erg-chebbi-caravan-sunset-wide.webp'; BAN='sahara-dunes-grass-tufts.webp'
T2='tours/2-day-marrakech-to-merzouga-desert-tour.html';T3='tours/3-days-desert-tour-marrakech-to-merzouga.html';T4='tours/4-day-marrakech-to-merzouga-desert-tour.html'
TC='tours/3-day-marrakech-erg-chigaga-tour.html';TZ='tours/2-day-marrakech-to-zagora-desert-tour.html'
TE='tours/4-day-marrakech-essaouira-agadir-tour.html';TL='tours/merzouga-luxury-desert-camp.html';TS='tours/merzouga-stargazing-night.html'
UL=lambda *x:'<ul class="article__ul">'+''.join(f'<li>{i}</li>' for i in x)+'</ul>'
B=[
mp('The best time to visit the Sahara Desert in Morocco is March, April, October or November. Days are about 23 to 29 °C, and nights are cool but easy with a jacket.','May and September are good too, only hotter. Winter is sunny with cold nights. July and August are for people who can live with 40 °C.'),
p('We are a local agency, and the road to the dunes is our daily work. Below you find each month in numbers, then the tour that fits each season.'),
h2('merzouga-weather','Merzouga Weather by Month'),
p('Merzouga is the village beside the Erg Chebbi dunes, where most desert tours sleep. These are the average day and night temperatures, with the sunset in the middle of each month:'),
table('',['Month','Day / night','Sunset','Our verdict'],[
['January','18 / 4 °C','17:35','Sunny, cold nights'],
['February','20 / 7 °C','18:00','Mild days, cold nights'],
['March','25 / 11 °C','18:25','<strong>Best</strong>, some wind'],
['April','29 / 15 °C','18:45','<strong>Best</strong>, some wind'],
['May','33 / 20 °C','19:05','Good, hot afternoons'],
['June','38 / 24 °C','19:20','Very hot'],
['July','42 / 28 °C','19:20','Hottest month'],
['August','41 / 27 °C','19:00','Very hot'],
['September','35 / 22 °C','18:25','Good late in the month'],
['October','29 / 17 °C','17:45','<strong>Best</strong>, warm evenings'],
['November','23 / 10 °C','17:20','<strong>Best</strong>, cool nights'],
['December','18 / 5 °C','17:15','Sunny, cold nights']]),
f'<p class="dt-acc__note">Averages for 2016 to 2025 from {ext("https://open-meteo.com/en/docs/historical-weather-api","Open-Meteo")} weather data. Sunset is our calculation in Moroccan time.</p>',
mp('These are air temperatures in the shade. At midday the sand is much hotter, and before sunrise it is cold to touch.',f'Check the clock on older websites too. {ext("https://www.cg.gov.ma/en/node/13036","Morocco has stayed on GMT")} since 20 September 2026, so many printed sunset times are one hour late.'),
h2('spring','Sahara Desert in Spring: March to May'),
mp('Spring gives you warm days, long evenings and nights you can enjoy outside. In April a light jacket is enough beside the fire.','The weak point is wind, mostly in March and April. It often blows for part of a day and then drops.'),
p('May is the hottest of the three. Afternoons reach about 33 °C, so walk early and rest after lunch. On the road from Marrakech, the roses bloom around Kelaat M’Gouna from mid-April to mid-May.'),
p(f'<strong>Tour that fits:</strong> the {a(T4,"4-day tour from Marrakech to Merzouga")}, from €485 per person. The days are long, so the extra day gives you real time in the valleys.'),
fig('camel-dune-ridge-card.webp','Two travellers on camels crossing a dune ridge with their guide'),
h2('summer','Sahara Desert in Summer: June to August'),
mp('Summer in Merzouga is very hot. The average day passes 40 °C in July and August, and the night stays near 27 °C.','You can still see the dunes, if your day follows the sun:'),
UL('<strong>About 05:10 in June:</strong> sunrise on the dunes. This is the coolest part of the day.',
'<strong>10:00 to 17:00:</strong> shade, a pool or the car. Do not walk on the sand.',
'<strong>After 18:00:</strong> the camel ride. In summer we start later, when the heat drops.'),
fig('desert-acacia-shade-card.webp','Camels resting in the shade of an acacia tree in the desert'),
p(f'Sleep with air conditioning. Our {a(TL,"luxury camp in Merzouga")} has it in the tent at night. With young children or older parents, or if heat is a health risk for you, choose another season.'),
p(f'<strong>Trip that fits better:</strong> the {a(TE,"4-day tour to Essaouira and Agadir")}. The Atlantic keeps this coast much cooler than the desert.'),
h2('autumn','Sahara Desert in Autumn: September to November'),
mp('October is our first choice of the whole year. Days are about 29 °C, nights about 17 °C, and there is usually less wind than in spring.','Early September still feels like summer. If you can choose, come after the 20th.'),
mp('November is cooler. Bring a warm jacket and start the day early, because the sun is gone by about 17:20.','Autumn is also date season. In Erfoud and Rissani, on the road to Merzouga, the markets fill with fresh dates.'),
p(f'Rain is rare, but it can be strong. In September 2024, {ext("https://www.cbsnews.com/news/sahara-desert-flooding-morocco/","storms flooded parts of the southeast")} and filled dry lakes near Merzouga. In September and October, check the forecast for the whole road, not only for the dunes.'),
p(f'<strong>Tour that fits:</strong> the {a(T3,"3-day tour from Marrakech to Merzouga")}, from €340 per person. You sleep one night in the Dades Valley and one night in the dunes.'),
h2('winter','Sahara Desert in Winter: December to February'),
mp('Winter days are sunny and about 18 to 20 °C, so walking in the dunes is a pleasure. The nights are the hard part, with about 3 to 5 °C in December and January.','Winter also has the easiest sunrise. In mid-December the sun comes up at about 07:05, two hours later than in June.'),
p('Three things make a winter night comfortable:'),
UL('<strong>A heater in the tent.</strong> Ask before you book, because not every camp has one. Our luxury camp does.',
'<strong>Layers.</strong> Pack thermals, a fleece, a warm jacket, a hat and thick socks. Put on dry socks before bed.',
'<strong>A jacket on the camel.</strong> It turns cold as soon as the sun is down, and you may still be riding.'),
p(f'Snow can close the Tizi n’Tichka pass for some hours, sometimes for a day or more. Do not fly home the day after the desert. Keep one free day in Marrakech. Our {a("blog/marrakech-to-merzouga-route-guide.html","Marrakech to Merzouga route guide")} explains the pass.'),
p(f'<strong>Tour that fits:</strong> the 3-day tour again, because each driving day is shorter. On the {a(T2,"2-day tour")} we leave Marrakech at 05:00 from November to February, to reach the dunes in daylight.'),
h2('sandstorms','Sandstorm Season in Merzouga'),
mp('Sand and wind are most likely from March to May, with a smaller chance in October. No month is completely free of wind.','Most of the time it is blowing sand, not a big storm. It stings on the crests and is weaker between the dunes.'),
UL('<strong>Bring</strong> a long cotton scarf, sunglasses that close at the sides, and a zip bag for your phone or camera.',
'<strong>Contact lenses?</strong> Pack your glasses as well.',
'<strong>Plan two nights</strong> if the camel ride is the reason you travel. If the wind takes one sunset, you have another.'),
h2('erg-chigaga-zagora','Best Months for Erg Chigaga and Zagora'),
mp('For Erg Chigaga and Zagora, come between October and April. Both are further south and west than Merzouga.','Zagora has milder winter nights, about 7 to 8 °C, so it is the easier choice in December and January. Its summer days also reach about 40 °C.'),
p(f'We found no weather station at Erg Chigaga, so treat any exact table for it with care. The last part of the way is off-road, and heavy rain can slow it. Ask us about the track before you travel. The {a(TC,"3-day Erg Chigaga tour")} starts at €365 per person, and the {a(TZ,"2-day Zagora tour")} at €235.'),
p(f'Not sure which desert you want? Compare {a("blog/merzouga-or-zagora.html","Merzouga and Zagora")}.'),
h2('ramadan-holidays-2027','Ramadan, Holidays and Busy Weeks in 2027'),
p('The weather is not the only thing to check. These dates change the crowds or the rhythm of the day:'),
table('',['When','What','What to do'],[
['About 8 February to 9 March','Ramadan','Plan your lunch stops'],
['About 10 March','Eid al-Fitr','Many shops close, so carry cash and snacks'],
['28 March','Easter Sunday','Busy weeks around it. Book early'],
['About 16 to 17 May','Eid al-Adha','Shops and souks close. Avoid long travel days'],
['Late October','Erfoud date fair','Book rooms near Erfoud early'],
['Late December','Christmas and New Year','Good camps fill first. Book early']]),
f'<p class="dt-acc__note">Ramadan and Eid follow the moon. These are {ext("https://gulfnews.com/uae/ramadan/when-does-ramadan-2027-begin-everything-you-need-to-know-1.500630523","forecasts")}, and Morocco can be one day later. We found no 2027 dates for the date fair yet. In 2026 it ran from 28 October to 1 November.</p>',
p(f'For good weather between the busy weeks, choose late November or early December. For fewer people in any month, choose Erg Chigaga. When you have your month, see all our {a("sahara-desert-tours.html","Sahara desert tours")}.'),
]
FAQ=[
('Is Merzouga too hot in August?','For most people, yes, between about 10:00 and 17:00. One night can work if you handle heat well and go out only early and late. If August is your only month and you do not like heat, choose the coast.'),
('Does it get below freezing in the Sahara at night?','It can, on the coldest nights of December and January. The usual winter night in Merzouga is about 3 to 5 °C. The hour before sunrise is the coldest, so keep your hat and jacket beside the bed.'),
('Can you visit the desert during Ramadan?','Yes. Guests eat and drink as usual. Some small restaurants close at midday, so choose the lunch stop with your driver in the morning. Your driver may be fasting, and everybody stops to eat at sunset. It is a warm moment to share.'),
('Which months are best for stars and the Milky Way?','The bright centre of the Milky Way shows from about February to October, and best from late May to early July. The moon matters more than the month. Come within five days of a new moon. In 2027, good dates are 6 April, 6 May, 4 June and 30 September. See our stargazing night.'),
('How far ahead should I book a desert camp?','For March, April, October and New Year, book at the same time as your flights. Reserve the camp first and the hotels on the road after it, because a camp has only a few tents. In summer there is more choice.'),
]
links={'our stargazing night':TS}
def lk(x):
    for t,u in links.items(): x=x.replace(t,a(u,t),1)
    return x
FH,FI='FAQ: Visiting the Sahara Desert by Season','sahara-season-faq'
faq=f'<section class="card faq" style="margin-top:36px">\n        <h2 class="sec-title" id="{FI}"><span class="bar"></span> {FH}</h2>\n        '+''.join(f'<details><summary>{q}<span class="plus"></span></summary><p>{lk(x)}</p></details>' for q,x in FAQ)+'\n      </section>'
TOC.append((FI,FH))

s=open(F,encoding='utf8',newline='').read(); nl='\r\n' if '\r\n' in s else '\n'; s=s.replace('\r\n','\n')
def sub(pat,rep,fl=0):
    global s
    s,n=re.subn(pat,rep,s,flags=fl); assert n==1,(pat,n)
art='<article class="detail__main article">\n      '+'\n      '.join(B)+'\n      '+faq+'\n    </article>'
for u in set(re.findall(r'href="\.\./([^"#]+)"',art)): assert os.path.exists(u),u
sub(r'<article class="detail__main article">.*?</article>',lambda m:art,re.S)
m=open('blog/best-things-to-do-in-merzouga.html',encoding='utf8').read().replace('\r\n','\n')
asd=re.search(r'<aside>.*?</aside>',m,re.S).group(0)
asd=re.sub(r'(<nav class="article__toc">).*?(</nav>)',lambda k:k[1]+''.join(f'<a href="#{i}">{t}</a>' for i,t in TOC)+k[2],asd,flags=re.S)
uls=re.findall(r'<ul class="article__related">.*?</ul>',asd,re.S)
def rel(old,items):
    ic=re.search(r'<svg.*?</svg>',old,re.S).group(0)
    return '<ul class="article__related">'+''.join(f'<li><a href="../{u}">{ic}<span>{t}</span></a></li>' for u,t in items)+'</ul>'
asd=asd.replace(uls[0],rel(uls[0],[(T3,'3-Day Marrakech to Merzouga Desert Tour'),(T4,'4-Day Marrakech to Merzouga Desert Tour'),(TC,'3-Day Erg Chigaga Tour'),(TL,'Merzouga Luxury Desert Camp')]))
asd=asd.replace(uls[1],rel(uls[1],[('blog/morocco-desert-tours-complete-guide.html','How to Choose a Morocco Desert Tour'),('blog/best-things-to-do-in-merzouga.html','Best Things to Do in Merzouga'),('blog/sahara-desert-with-kids.html','Sahara Desert with Kids')]))
sub(r'<aside>.*?</aside>',lambda k:asd,re.S)
sub(r'<img src="/assets/images/camel-silhouettes-sunrise\.jpg"[^>]*>',f'<img src="/assets/images/{HERO}" alt="{ALT}" width="1600" height="1067" loading="eager" fetchpriority="high">')
sub(r'<img class="hcta__bg"[^>]*>',f'<img class="hcta__bg" src="/assets/images/{BAN}" alt="Golden dunes with desert grass in the Moroccan Sahara" width="1600" height="1067" loading="lazy">')
sub(r'<h1>.*?</h1>',f'<h1>{H1}</h1>')
sub(r'(<p class="article__meta">.*?</svg>).*?</p>',lambda k:k[1]+' 10 June 2026 · Updated 25 December 2026 · Morocco Tours Hub team</p>',re.S)
sub(r'(<h2 id="hcta-title">).*?(</h2>)',lambda k:k[1]+'Ask Us About Your Travel Month'+k[2])
sub(r'(<p class="hcta__sub">).*?(</p>)',lambda k:k[1]+'Send us your dates. We tell you what the desert is like then, and which tour fits.'+k[2],re.S)
sub(r'<title>.*?</title>',f'<title>{TITLE}</title>')
for k in ('name="description"','property="og:description"','name="twitter:description"'): sub(rf'(<meta {k} content=")[^"]*',lambda z:z[1]+DESC)
for k in ('property="og:title"','name="twitter:title"'): sub(rf'(<meta {k} content=")[^"]*',lambda z:z[1]+TITLE)
for k in ('property="og:image"','name="twitter:image"'): sub(rf'(<meta {k} content=")[^"]*',lambda z:z[1]+U+'assets/images/'+HERO)
sub(r'<meta property="og:type" content="website">','<meta property="og:type" content="article">')
sub(r'(<meta name="keywords" content=")[^"]*',lambda z:z[1]+'best time to visit the sahara desert in morocco, best time to visit merzouga, merzouga weather by month, sandstorm season merzouga')
ld=lambda d:'<script type="application/ld+json">'+json.dumps(d,ensure_ascii=False,separators=(',',':'))+'</script>'
mb=json.loads(next(x for x in re.findall(r'<script type="application/ld\+json">(.*?)</script>',m,re.S) if '"BlogPosting"' in x))
mb.update(headline=H1,description=DESC,image=U+'assets/images/'+HERO,datePublished='2026-06-10',dateModified='2026-12-25',mainEntityOfPage=url if isinstance(mb.get('mainEntityOfPage'),str) else {**mb['mainEntityOfPage'],'@id':url})
print('schema:',{k:v for k,v in mb.items() if k not in('author','publisher')})
bc={"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":i+1,"name":n,"item":x} for i,(n,x) in enumerate([("Home",U),("Blog",U+"blog.html"),(H1,url)])]}
fq={"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":x}} for q,x in FAQ]}
sub(r'<script type="application/ld\+json">\{"@context":"https://schema.org","@type":"Article".*?</script>',lambda z:ld(mb)+'\n'+ld(bc)+'\n'+ld(fq))
out={F:s.replace('\n',nl)}
def edit(f,pairs):
    t=open(f,encoding='utf8',newline='').read()
    for o,n in pairs: assert t.count(o)==1,(f,o,t.count(o)); t=t.replace(o,n)
    out[f]=t
OLD='The Best Time to Visit the Sahara Desert in Morocco'
b=open('blog.html',encoding='utf8').read(); d=re.search(r'<p class="htour__desc">(Spring and autumn are the best times for the Merzouga Sahara.*?)</p>',b)[1]
edit('blog.html',[(f'<img src="/assets/images/camel-silhouettes-sunrise.jpg" alt="{OLD}" width="1200" height="800"','<img src="/assets/images/erg-chebbi-caravan-sunset-card.webp" alt="Camel caravan on the Merzouga dunes at sunset" width="900" height="600"'),(f'<h3 class="htour__title">{OLD}</h3>',f'<h3 class="htour__title">{H1}</h3>'),(d,'Merzouga weather and sunset times for all 12 months, the windy weeks, the 2027 holidays and the tour that fits each season.')])
edit('sitemap.xml',[(url+'</loc><lastmod>2026-11-09',url+'</loc><lastmod>2026-12-25')])
for f,t in out.items(): open(f,'w',encoding='utf8',newline='').write(t)
print('written',list(out))
