# December and Christmas posts, 2026-12-28. Takes the April post as shell. Run once, never again after text fixes.
import re,json,os
from PIL import Image
SRC='blog/morocco-in-april.html';U='https://moroccotourshub.com/';I='assets/images/'
DE='blog/morocco-in-december.html';XM='blog/christmas-in-morocco.html'
M4='tours/4-day-marrakech-to-merzouga-desert-tour.html';CO='tours/7-day-coastal-morocco-tour-from-marrakech.html';EA='tours/4-day-marrakech-essaouira-agadir-tour.html';AT='tours/marrakech-atlas-mountains-day-trip.html';IF='tours/fes-middle-atlas-ifrane-azrou-day-trip.html';LX='tours/merzouga-luxury-desert-camp.html';AG='tours/agafay-desert-camp-overnight.html';FM='tours/6-day-morocco-family-tour-marrakech-merzouga.html';HM='tours/9-day-morocco-honeymoon-tour-from-marrakech.html'
RG='blog/marrakech-to-merzouga-route-guide.html';BT='blog/best-time-to-visit-morocco.html';BS='blog/best-time-to-visit-sahara-desert.html';PK='blog/what-to-pack-for-morocco.html';MK='blog/best-things-to-do-in-marrakech.html';CP='blog/sleeping-in-a-sahara-desert-camp.html'
OM='https://open-meteo.com/en/docs/historical-weather-api';NV='https://aa.usno.navy.mil/data/MoonPhases';LE='https://fr.le360.ma/vacances-jours-feries-maroc/';TQ='https://telquel.ma/instant-t/2025/12/16/fermeture-a-la-circulation-du-col-de-tichka-entre-marrakech-et-ouarzazate-suite-a-de-fortes-neige_1965628/'
MA='https://dioceserabat.org/accueil-2/horaires-des-celebrations/';EF='https://el-fenn.com/christmas-and-new-year-at-el-fenn/';MJ='https://www.jardinmajorelle.com/en/'
TOC=[]
a=lambda u,t:f'<a href="../{u}">{t}</a>'
x=lambda u,t:f'<a href="{u}" target="_blank" rel="noopener">{t}</a>'
def h2(i,t):TOC.append((i,t));return f'<h2 class="article__h2" id="{i}">{t}</h2>'
def p(*s):return f'<p>{s[0]}</p>' if len(s)==1 else '<p class="m-paras">'+' '.join(f'<span>{z}</span>' for z in s)+'</p>'
UL=lambda *l:'<ul class="article__ul">'+''.join(f'<li>{z}</li>' for z in l)+'</ul>'
def T(head,rows):
    return '<div class="dt-acc-wrap"><table class="dt-acc sdh-table mz-months wk-table"><thead><tr>'+''.join(f'<th scope="col">{z}</th>' for z in head)+'</tr></thead><tbody>'+''.join(f'<tr><th scope="row">{r[0]}</th>'+''.join(f'<td>{z}</td>' for z in r[1:])+'</tr>' for r in rows)+'</tbody></table></div>'
fig=lambda n,alt:f'<figure class="article__fig"><img src="/{I}{n}" alt="{alt}" width="900" height="600" loading="lazy"></figure>'
P={}
# ---------------------------------------------------------------- December
B=[
p('Yes, December is a good time to visit Morocco, if you plan for cold nights. Marrakech is about 21 °C by day, and the Sahara is sunny and dry.','The days are short, and snow can close the mountain road to the desert. So we plan every December trip around three things: daylight, a warm bed and one spare day.'),
h2('weather','Weather in Morocco in December, Place by Place'),
p('The south and the coast are the mild side of the country. The north is wet, and the mountains are cold.'),
T(['Place','Day / night','Rain days','Plan for'],[
['Agadir','22 / 12 °C','3','Beach walks, a cool sea'],
['Marrakech','21 / 7 °C','6','Sunny lunches, a warm coat at night'],
['Essaouira','20 / 12 °C','4','A windproof jacket'],
['Merzouga (Sahara)','18 / 5 °C','1','Clear days, a heated tent'],
['Ouarzazate','18 / 4 °C','1','Sun, then a sharp drop after dark'],
['Fes','18 / 7 °C','8','Madrasas and museums on wet days'],
['Chefchaouen','16 / 7 °C','10','Rain on one day in three'],
['Imlil (High Atlas)','13 / 3 °C','5','Short walks, frost at night']]),
p(f'These are averages for 2016 to 2025 from the {x(OM,"Open-Meteo weather archive")}. A rain day has at least 1 mm.','The desert gets colder as the month goes on. Nights in Merzouga are about 6 to 7 °C before the 15th, and about 4 °C after it. If you feel the cold, come early in the month.'),
h2('where-to-go','Best Places to Visit in Morocco in December'),
p('Go south first. Agadir is the warmest place in our table, and Merzouga is the driest.'),
UL('<strong>For winter sun:</strong> our '+a(CO,'7-day coastal tour from Marrakech')+' goes to Essaouira, Taghazout and Agadir, from €920. With less time, take the '+a(EA,'4-day coast tour')+', from €485.',
'<strong>For the dunes:</strong> the '+a(M4,'4-day tour from Marrakech to Merzouga')+' starts from €485.',
'<strong>For mountain views:</strong> our '+a(AT,'Atlas Mountains day trip')+' takes you to Imlil, from €70. The peaks are often white, but we cannot promise snow on the path.',
'<strong>For snow near Fes:</strong> the '+a(IF,'Ifrane and Azrou day trip')+' goes to the cedar forest. Ask us that week if there is snow.'),
fig('agadir-promenade-oufella-hill-fig.webp','Agadir beach promenade below the Oufella hill'),
p('Chefchaouen is the place we would leave for spring. If it is your dream, stay two nights, so one wet day does not spoil the visit.'),
h2('sahara-nights','Sahara Desert Nights in December'),
p('A December night in the dunes is cold but rarely freezing. In those ten Decembers, Merzouga had about six nights below 0 °C. The coldest was -1.6 °C.'),
UL('<strong>Ask for a heater when you book.</strong> Simple camps often give thick blankets and no heating. From December to February we book heated tents at our '+a(LX,'luxury camp in Merzouga')+'.',
'<strong>Take your coat on the camel.</strong> In mid-December the sun sets at about 17:15, and the cold comes at once.',
'<strong>Enjoy the late sunrise.</strong> The sun comes up at about 07:05, so you do not need to wake in the middle of the night.'),
p('We advise 4 days for the desert in December, not 3. The 3-day tour comes back to Marrakech in the dark. With 4 days you sleep in Ouarzazate on the third night, and you cross the mountains in daylight.'),
h2('tichka-snow','Snow on the Tizi n’Tichka Road'),
p('The road from Marrakech to the desert climbs to 2,260 m at the Tizi n’Tichka pass. It is open on most December days, but heavy snow can close it.',f'It happened on {x(TQ,"16 December 2025")}, after a night of snow. A closure often lasts some hours, and sometimes a day or more.'),
fig('high-atlas-first-snow-fig.webp','Fresh snow on the High Atlas mountains above brown hills in Morocco'),
UL('<strong>What we do:</strong> the driver checks the road that morning. If it is closed, we wait or change the order of your days with you.',
'<strong>What you can do:</strong> keep your last night in Marrakech free before your flight. Never plan the desert for the day before you fly.',
'<strong>If you drive yourself:</strong> ask your hotel before you leave, and cross before dark.'),
p('Our '+a(RG,'Marrakech to Merzouga route guide')+' explains the whole road, stop by stop.'),
h2('busy','Is Morocco Busy in December?'),
p('It is calm until about 18 December, then very busy until 2 January. For 2027, our pick is 1 to 10 December: milder desert nights and fewer visitors.'),
T(['Dates in 2027','What happens','Good for'],[
['1 to 10 December','Quiet weeks, and the mildest desert nights of the month','First trips and better choice of rooms'],
['11 to 19 December','Full moon on the 13th. It hides most of the Geminid shooting stars, which peak around the 14th','Walking on bright dunes at night'],
['20 December to 2 January','Christmas and New Year guests. New moon on the 27th','Dark skies for stars. Book by September']]),
p(f'Moon dates come from the {x(NV,"US Naval Observatory")}. Coming for the holidays? Read our guide to '+a(XM,'Christmas in Morocco')+'.'),
h2('what-to-wear','What to Wear in Morocco in December'),
p('Pack for two seasons. The mistake we see most is a suitcase for the sunny afternoon, with nothing for the evening.'),
UL('<strong>Cities:</strong> a T-shirt, a jumper and a real coat. Many old riads are cool inside, so add warm socks.',
'<strong>Desert camp:</strong> thermals, a fleece, a hat and gloves. Keep dry socks for the night.',
'<strong>North:</strong> a rain jacket and shoes with a good grip.',
'<strong>Coast:</strong> light layers and something against the wind.'),
p('Our '+a(PK,'packing list for Morocco')+' has the rest.'),
h2('december-or-january','December or January?'),
p('Choose early December for milder nights. Choose mid-January for quieter hotels and less rain in Marrakech.'),
T(['','December','January'],[
['Marrakech, day / night','21 / 7 °C','20 / 6 °C'],
['Marrakech, rain days','6','3'],
['Merzouga, day / night','18 / 5 °C','18 / 4 °C'],
['Imlil, nights below 0 °C','5','10'],
['Watch out for','Full hotels from the 20th','New Year guests in the first days']]),
p('Ramadan 2028 should start around 28 January, so a late January trip can touch it. For the other months, see the '+a(BT,'best time to visit Morocco')+'.'),
]
FAQ=[
('Can you swim in Morocco in December?','Yes, but it is fresh. The sea in Agadir is about 18 to 19 °C. For a warm swim, choose a hotel with a heated pool and ask for the water temperature.'),
('Can you ski in Morocco in December?','Sometimes. Oukaimeden, near Marrakech, needs enough natural snow, and its season changes every year. Ask that week if the lifts are running before you go.'),
('Does it snow in Marrakech in December?','Not in the city: the weather archive shows no snow day there from 2016 to 2025. You see the white Atlas peaks from Marrakech on a clear morning.'),
('Are there public holidays in Morocco in December?','No national holiday falls in December. The next ones are 1 January and 14 January, the Amazigh New Year. Shops and sights keep their usual days.'),
('How many hours of daylight are there in December?','About ten. In mid-December, Marrakech has light from about 07:25 to 17:30. See the outdoor sights first, and keep the hammam for the evening.'),
]
P[DE]=dict(b=B,toc=TOC,faq=FAQ,fh='FAQ: Morocco in December',fi='december-faq',note=f'Public holidays: {x(LE,"Le360, in French")}.',
 title='Morocco in December: Weather, Snow and Where to Go',h1='Morocco in December: Weather and Where to Go',
 desc='Morocco in December has sunny days and cold nights. Compare the weather in eight places, see where to go, and plan for snow on the mountain road.',
 kw='morocco in december, weather in morocco in december, is it cold in morocco in december, best places to visit in morocco in december, what to wear in morocco in december',
 hero='azrou-cedar-snow-hero.webp',halt='Snow under the cedar trees near Azrou, a winter view of Morocco in December',calt='Snow under tall cedar trees near Azrou',
 ban='takerkoust-lake-snowy-atlas-banner.webp',balt='Lalla Takerkoust lake with the snowy High Atlas behind it',
 pub='2026-06-28',pubt='28 June 2026',bt='Plan Your December Trip to Morocco',bs='Tell us your dates and how you feel about cold nights. We answer with a route for the short days, a warm room and a clear price.',
 card='Day and night temperatures for eight places, cold nights in the Sahara, snow on the Tichka road and the best dates of December 2027.',
 r1=[(M4,'4-Day Tour to Merzouga'),(CO,'7-Day Coastal Tour'),(AT,'Atlas Mountains Day Trip')],r2=[(XM,'Christmas in Morocco'),(BT,'Best Time to Visit Morocco'),(BS,'Best Time for the Sahara')])
# ---------------------------------------------------------------- Christmas
TOC=[]
B=[
p('Christmas in Morocco is a normal day. The souks are open, guides and drivers work, and Marrakech is about 21 °C in the afternoon.','You decide how much Christmas you want. Big hotels put up a tree and serve a special dinner. A small riad or a desert camp can feel like any other quiet night.'),
p('In 2027, Christmas Eve is a Friday and Christmas Day is a Saturday. That changes what is open, so we use those days below.'),
h2('celebrate','Do They Celebrate Christmas in Morocco?'),
p(f'Most Moroccans do not. Morocco is a Muslim country, and 25 December is not on the {x(LE,"list of public holidays")}. The next days off are 1 January and 14 January, the Amazigh New Year.','You are free to celebrate. Churches hold services, and hotels for visitors decorate. You will find trees and lights in malls and new districts such as Gueliz in Marrakech, and very few in the old medinas.'),
h2('what-is-open','What Is Open on Christmas Day in Morocco?'),
p('Almost everything that opens on a normal Saturday. Friday the 24th is the slower day, because of the midday prayer.'),
T(['','Friday 24 December','Saturday 25 December'],[
['Souks and shops','Slower around midday, many closed in the Fes medina','Open'],
['Bahia Palace, Marrakech','Usually 09:00 to 17:00','Usually 09:00 to 17:00'],
['Bou Inania Madrasa, Fes','Usually closed','Usually open'],
['Banks','Open','Closed, like every Saturday']]),
p(f'Hours for 2027 are not published yet, so check them that week. {x(MJ,"Majorelle Garden")} sells its tickets online only, so book your hour before you travel.','Take out cash on the 24th. On Sunday the 26th, the big souk of Rissani is open, close to the Merzouga dunes.'),
fig('bahia-palace-marble-courtyard-fig.webp','Marble courtyard and small fountain of Bahia Palace in Marrakech'),
h2('where-to-go','Best Places to Spend Christmas in Morocco'),
p('Our first choice depends on who travels with you. We send couples to the dunes for the 24th, and families to Marrakech first.'),
UL('<strong>Couples: Merzouga, then a riad.</strong> Leave on 23 December with our '+a(M4,'4-day desert tour')+', from €485. You are in the camp on the 24th, in Ouarzazate on the 25th and in Marrakech on the 26th.',
'<strong>Families: Marrakech, then the desert.</strong> Have your dinner and gifts in the city, in a warm room. Then leave on the 26th for the same 4 days. With small children, take the slower '+a(FM,'6-day family tour')+', from €775.',
'<strong>A camp close to the city: Agafay.</strong> It is a stone desert near Marrakech. The tents at our three camps there have heating, and each camp has a bar with beer and wine. The '+a(AG,'overnight trip')+' starts from €115.',
'<strong>A mountain Christmas Day: Imlil.</strong> The 25th is a Saturday, so our '+a(AT,'Atlas day trip')+' can stop at the weekly market in Asni. It starts from €70.'),
T(['Place','24 to 26 December, day / night'],[
['Agadir','23 / 13 °C'],['Marrakech','21 / 6 °C'],['Fes','18 / 7 °C'],['Merzouga (Sahara)','18 / 4 °C'],['Imlil (High Atlas)','13 / 2 °C']]),
p(f'These are averages for 2016 to 2025 from the {x(OM,"Open-Meteo weather archive")}. For rain, snow on the road and clothes, read '+a(DE,'Morocco in December')+'.'),
h2('sahara-christmas-eve','Christmas Eve in the Sahara Desert'),
p('In the Merzouga camps, 24 December is normally an evening like the others: sunset on the dunes, dinner, then drums by the fire. There is no tree and no carols, and many guests come for exactly that.'),
UL('<strong>17:20:</strong> the sun sets. Be on a dune with your coat already on.',
'<strong>After dinner:</strong> look up. In 2027 the moon is thin and rises late in the night, so the evening sky is very dark.',
'<strong>Night:</strong> about 4 °C outside. Ask for a heated tent when you book.',
'<strong>About 07:10:</strong> sunrise on Christmas morning, before breakfast.'),
fig('desert-camp-evening-lights-fig.webp','Desert camp with warm lights at night between the dunes'),
p('Would you like a cake, a special dinner or a small surprise? Tell us before you book. We ask the camp, then tell you what is possible and what it costs.','For the tents themselves, read our guide to '+a(CP,'sleeping in a Sahara desert camp')+'.'),
h2('christmas-dinner','Christmas Dinner in Marrakech'),
p(f'Hotels and larger riads serve a set menu on the 24th, the 25th or both. As an example, {x(EF,"El Fenn")} asked 980 MAD per person on 25 December 2026, without drinks. With wine it was 1,450 MAD.','Some hotels and camps add a compulsory dinner to the room price. So ask these four questions before you pay:'),
UL('Is the dinner compulsory, and is it already in the price?','Are drinks included?','What do children pay?','Is there a minimum stay over Christmas?'),
p('You do not need a festive menu to eat well. Most restaurants serve their normal dishes that night. See '+a(MK,'what to do in Marrakech')+' for the evening at Jemaa el-Fnaa.'),
h2('christmas-mass','Christmas Mass in Morocco'),
p('Yes, you can go to Mass, in Marrakech and in several other cities. These were the times for Christmas 2026.'),
T(['City','24 December','25 December'],[
['Marrakech','20:30','10:30 in French, 12:30 in English'],
['Casablanca, Notre-Dame de Lourdes','19:00 and 22:00','11:00'],
['Rabat, cathedral','21:00','11:00'],
['Rabat, St Francis','19:00, English and Spanish','19:00, English and Spanish'],
['Fes','20:00','10:30'],['Agadir','20:00','11:00'],['Essaouira','20:00','11:00'],['Ouarzazate','19:00','11:00']]),
p(f'They come from the {x(MA,"Archdiocese of Rabat")}, which published its list in early December. Check the 2027 list there before you go. In Marrakech, the church is in Gueliz, outside the old city.'),
h2('when-to-book','When to Book a Christmas Trip'),
p('Book early, because 20 December to 2 January is the busiest part of our winter.'),
UL('<strong>By September:</strong> your flights and a heated desert camp. Camps have few tents, and the warm ones go first.',
'<strong>By late October:</strong> your riad, your driver and your tour.',
'<strong>Three to four weeks before:</strong> your Christmas dinner and the Majorelle tickets.'),
p('Keep your last night in Marrakech if you go to the desert. Snow can close the mountain road for some hours, and you do not want to miss your flight home. For a longer trip for two, see our '+a(HM,'9-day honeymoon tour')+'.'),
]
FAQ=[
('Are there Christmas markets in Morocco?','There is no large market like in Germany or France. In some years, hotels in Marrakech host small craft fairs in December. For gifts, the souks are open.'),
('Is there snow in Morocco at Christmas?','On the high peaks, often. In the village of Imlil, it is rare: the weather archive shows snow on 1 of the 30 days from 24 to 26 December, 2016 to 2025.'),
('Can you drink wine at Christmas in Morocco?','Yes, in licensed hotels, restaurants and bars. Many small riads and some desert camps do not serve it. Tell us when you book, and we choose places that do.'),
('How can we keep Christmas special for children?','Bring the stockings, a few small gifts and a string of battery lights. Ask for a heated room. Then plan one big surprise, such as a camel ride.'),
('How do you say Merry Christmas in Morocco?','In Arabic you can say “Milad majid”. “Joyeux Noël” works too, because many Moroccans speak French. People in hotels will often say it to you first.'),
]
P[XM]=dict(b=B,toc=TOC,faq=FAQ,fh='FAQ: Christmas in Morocco',fi='christmas-faq',note='',
 title='Christmas in Morocco: What Is Open and Where to Go',h1='Christmas in Morocco: What to Expect and Where to Go',
 desc='Christmas in Morocco is a normal day with open souks and mild weather. See where to spend it, church times, dinner prices and when to book your trip.',
 kw='christmas in morocco, do they celebrate christmas in morocco, best place to spend christmas in morocco, weather in morocco at christmas, christmas day in morocco, christmas dinner marrakech',
 hero='marrakech-covered-souk-lamps-hero.webp',halt='Lamps and brass in a covered Marrakech souk, open as usual at Christmas in Morocco',calt='Lamps and brass in a covered souk in Marrakech',
 ban='desert-camp-carpet-lanterns-banner.webp',balt='Carpet and carved lanterns between desert camp tents at night',
 pub='2026-07-30',pubt='30 July 2026',bt='Plan Your Christmas Trip to Morocco',bs='Tell us your dates, who is coming and how festive you want it. We answer with a route, a warm place to sleep and a clear price.',
 card='What is open on 24 and 25 December, where couples and families should go, church times, dinner prices and when to book.',
 r1=[(M4,'4-Day Tour to Merzouga'),(FM,'6-Day Family Tour'),(AG,'Agafay Desert Overnight')],r2=[(DE,'Morocco in December'),(CP,'Sleeping in a Desert Camp'),(BT,'Best Time to Visit Morocco')])
# ---------------------------------------------------------------- build
rd=lambda f:open(f,encoding='utf8',newline='').read()
out={};blog=rd('blog.html');sm=rd('sitemap.xml');shell=rd(SRC).replace('\r\n','\n')
for F,d in P.items():
    s=shell;url=U+F
    def sub(pat,rep,fl=0):
        global s
        s,n=re.subn(pat,rep,s,flags=fl);assert n==1,(pat,n)
    note=f'\n        <p class="dt-acc__note">{d["note"]}</p>' if d['note'] else ''
    faq=f'<section class="card faq" style="margin-top:36px">\n        <h2 class="sec-title" id="{d["fi"]}"><span class="bar"></span> {d["fh"]}</h2>\n        '+''.join(f'<details><summary>{q}<span class="plus"></span></summary><p>{z}</p></details>' for q,z in d['faq'])+note+'\n      </section>'
    d['toc'].append((d['fi'],d['fh']))
    art='<article class="detail__main article">\n      '+'\n      '.join(d['b'])+'\n      '+faq+'\n    </article>'
    for u in set(re.findall(r'href="\.\./([^"#]+)"',art)):assert os.path.exists(u),u
    sub(r'<article class="detail__main article">.*?</article>',lambda m:art,re.S)
    asd=re.search(r'<aside>.*?</aside>',s,re.S)[0]
    asd=re.sub(r'(<nav class="article__toc">).*?(</nav>)',lambda k:k[1]+''.join(f'<a href="#{i}">{t}</a>' for i,t in d['toc'])+k[2],asd,flags=re.S)
    uls=re.findall(r'<ul class="article__related">.*?</ul>',asd,re.S);assert len(uls)==2
    for old,items in zip(uls,(d['r1'],d['r2'])):
        ic=re.search(r'<svg.*?</svg>',old,re.S)[0]
        asd=asd.replace(old,'<ul class="article__related">'+''.join(f'<li><a href="../{u}">{ic}<span>{t}</span></a></li>' for u,t in items)+'</ul>')
    sub(r'<aside>.*?</aside>',lambda k:asd,re.S)
    tag=re.findall(r'<img[^>]*fetchpriority="high"[^>]*>',s);assert len(tag)==1
    OH=re.search(r'images/([^"]+)"',tag[0])[1]
    s=s.replace(tag[0],f'<img src="/{I}{d["hero"]}" alt="{d["halt"]}" width="1200" height="800" loading="eager" fetchpriority="high">')
    sub(r'<img class="hcta__bg"[^>]*>',f'<img class="hcta__bg" src="/{I}{d["ban"]}" alt="{d["balt"]}" width="1200" height="800" loading="lazy">')
    sub(r'<h1>.*?</h1>',f'<h1>{d["h1"]}</h1>')
    sub(r'(<p class="article__meta">.*?</svg>).*?</p>',lambda k:k[1]+f' {d["pubt"]} · Updated 28 December 2026 · Morocco Tours Hub team</p>',re.S)
    sub(r'(<h2 id="hcta-title">).*?(</h2>)',lambda k:k[1]+d['bt']+k[2])
    sub(r'(<p class="hcta__sub">).*?(</p>)',lambda k:k[1]+d['bs']+k[2],re.S)
    i=s.index('</head>');head,body=s[:i],s[i:]
    old=json.loads(next(z for z in re.findall(r'<script type="application/ld\+json">(.*?)</script>',head,re.S) if '"BlogPosting"' in z))
    ot=re.search(r'<title>(.*?)</title>',head)[1];od=old['description']
    head=head.replace(f'<title>{ot}</title>',f'<title>{d["title"]}</title>').replace(f'content="{ot}"',f'content="{d["title"]}"').replace(f'content="{od}"',f'content="{d["desc"]}"')
    head=re.sub(r'(<meta name="keywords" content=")[^"]*',lambda z:z[1]+d['kw'],head)
    head=re.sub(r'<script type="application/ld\+json">\{"@context":"https://schema.org","@type":"(BlogPosting|BreadcrumbList|FAQPage)".*?</script>\n?','',head,flags=re.S)
    old.update(headline=d['h1'],description=d['desc'],image=U+I+d['hero'],datePublished=d['pub'],dateModified='2026-12-28',mainEntityOfPage=url)
    bc={"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":k+1,"name":n,"item":z} for k,(n,z) in enumerate([("Home",U),("Blog",U+"blog.html"),(d['h1'],url)])]}
    fq={"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":z}} for q,z in d['faq']]}
    head=head.rstrip()+'\n'+'\n'.join('<script type="application/ld+json">'+json.dumps(z,ensure_ascii=False,separators=(',',':'))+'</script>' for z in(old,bc,fq))+'\n'
    head=head.replace(SRC,F).replace(OH,d['hero'])
    s=head+body
    print(F,'April left:',len(re.findall(r'[Aa]pril',s)),'old hero left:',s.count(OH),'title',len(d['title']),'desc',len(d['desc']),'dash',art.count('—'),'excl',re.sub('<!--.*?-->','',art).count('!'))
    out[F]=s
    k=blog.index('href="'+F+'"');e=blog.index('</article>',k);c=blog[k:e]
    c,n1=re.subn(r'<img src="/assets/images/[^>]*>',f'<img src="/{I}{d["hero"]}" alt="{d["calt"]}" width="1200" height="800" loading="lazy">',c,count=1)
    c,n2=re.subn(r'(<h3 class="htour__title">)[^<]*',lambda m:m[1]+d['h1'],c)
    c,n3=re.subn(r'(<p class="htour__desc">)[^<]*(</p>)',lambda m:m[1]+d['card']+m[2],c);assert (n1,n2,n3)==(1,1,1)
    blog=blog[:k]+c+blog[e:]
    o=url+'</loc><lastmod>2026-11-09';assert sm.count(o)==1;sm=sm.replace(o,url+'</loc><lastmod>2026-12-28')
    for q,z in d['faq']:print('  ',len(z.split()),q)
out['blog.html']=blog;out['sitemap.xml']=sm
def crop(src,dst,w,h,cy=.5,q=80):
    assert not os.path.exists(I+dst),dst
    im=Image.open(I+src).convert('RGB');W,H=im.size;r=w/h
    if W/H>r:nw=int(H*r);im=im.crop(((W-nw)//2,0,(W-nw)//2+nw,H))
    else:nh=int(W/r);t=int((H-nh)*cy);im=im.crop((0,t,W,t+nh))
    im=im.resize((w,h),Image.LANCZOS)
    while 1:
        im.save(I+dst,'WEBP',quality=q,method=6)
        if os.path.getsize(I+dst)<(195000 if 'hero' in dst else 145000):break
        q-=5
    print(dst,os.path.getsize(I+dst),q)
crop('azrou-cedar-forest-snow.jpg','azrou-cedar-snow-hero.webp',1200,800,cy=.7)
crop('marrakech-covered-souk-banner.webp','marrakech-covered-souk-lamps-hero.webp',1200,800)
crop('agadir-oufella-beach.jpg','agadir-promenade-oufella-hill-fig.webp',900,600,cy=.75)
crop('atlas-snow-autumn.jpg','high-atlas-first-snow-fig.webp',900,600)
crop('lalla-takerkoust-lake-atlas-view.webp','takerkoust-lake-snowy-atlas-banner.webp',1200,800,cy=.3)
crop('bahia-palace-courtyard.jpg','bahia-palace-marble-courtyard-fig.webp',900,600)
crop('desert-camp-night-dunes.jpg','desert-camp-evening-lights-fig.webp',900,600,cy=1)
crop('luxury-camp-night-wide.webp','desert-camp-carpet-lanterns-banner.webp',1200,800)
for f,t in out.items():open(f,'w',encoding='utf8',newline='').write(t)
print('written',list(out))
