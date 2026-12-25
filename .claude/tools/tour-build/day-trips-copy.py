# One-off copy pass for day-trips.html (2026-12-24). Never re-run on the finished page.
import re,json,html,sys
sys.stdout.reconfigure(encoding='utf8')
F='day-trips.html'
s=open(F,encoding='utf8',newline='').read()
def one(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:90]); s=s.replace(a,b)
def rx(p,b):
    global s
    s,n=re.subn(p,lambda m:b,s,flags=re.S); assert n==1,(n,p[:90])
def paras(*x): return '<p class="m-paras">'+' '.join(f'<span>{y}</span>' for y in x)+'</p>'

T='Day Trips from Marrakech: 7 Private Tours with Drive Times'
D='Private day trips from Marrakech with hotel pick-up: Atlas, Ourika, Ouzoud, Essaouira, Aït Ben Haddou and Agafay. Compare drive times and choose.'
rx(r'<title>.*?</title>',f'<title>{T}</title>')
for k in('property="og:title"','name="twitter:title"'): rx(f'<meta {k} content="[^"]*"',f'<meta {k} content="{T}"')
for k in('name="description"','property="og:description"','name="twitter:description"'): rx(f'<meta {k} content="[^"]*"',f'<meta {k} content="{D}"')

one('alt="A 4x4 on a red mountain track in the High Atlas"','alt="4x4 on a High Atlas track, one of our day trips from Marrakech"')
one('Half a day or a whole one','Private, with Hotel Pick-Up')
one('Private day trips and experiences to add to your tour, or to enjoy if you are already in Marrakech. Every one starts with a pick-up at your hotel or riad.','Mountains, waterfalls, desert hills or the sea, and back in Marrakech the same evening. You travel in your own car with a local guide.')
for a,b in [('Half day or full day','Three hours to a full day'),('Fits around your itinerary.','Pick the length that suits you.'),
 ('Always private','Only your group'),('Just your group, no waiting.','Your own car, your own pace.'),
 ('Hotel pick-up included','Pick-up at your door'),('We collect you at your hotel or riad.','Or at the gate nearest your riad.'),
 ('Local drivers & guides','Local team'),('Licensed, English-speaking team.','English-speaking drivers and guides.')]:
    one(f'>{a}</',f'>{b}</')
rx(r'(?<=id="dtl-intro-title">Private Day Trips from Marrakech</h2>)\s*<p class="m-paras">.*?</p>','\n'+paras(
 'Our day trips from Marrakech are private, from the hotel pick-up to the drive home.',
 'The Agafay hills are 40 minutes away. The Atlas valleys take an hour or so. Essaouira and Aït Ben Haddou need the whole day.',
 'We tell you the real drive before you book, so you know how much of the day is yours.'))
one('Which Day Trip Is Right for You?','Best Day Trips from Marrakech Compared')
one('<span>A quick way to compare, shortest day first. Time out is about how long you are away, door to door.</span>','<span>Shortest day first. “Time out” runs from your hotel door and back again.</span>')
one('aria-label="Day trips from Marrakech, best for, and about how long you are out"','aria-label="Day trips from Marrakech: best for, drive each way and time out"')
one('<th scope="col">Time out</th>','<th scope="col">Drive each way</th><th scope="col">Time out</th>')
R=[('agafay-desert-camel-ride-dinner-show','Agafay Camel Ride &amp; Dinner','Sunset, dinner and fire show','40 min','5–7 hours'),
('marrakech-agafay-desert-day-trip','Agafay Desert','Camels, pool, very little driving','40 min','8 hours or more'),
('marrakech-ourika-valley-day-trip','Ourika Valley','Waterfall walk, riverside lunch','1–1.5 h','8.5 hours'),
('marrakech-atlas-mountains-day-trip','Atlas Mountains &amp; Imlil','Walking below Toubkal','1.5 h','8.5 hours'),
('marrakech-three-valleys-day-trip','Three Valleys','Atlas views with little walking','4 h loop','9 hours'),
('marrakech-to-ouzoud-waterfalls-day-trip','Ouzoud Waterfalls','Big falls and wild macaques','2.5–3 h','10 hours'),
('marrakech-to-essaouira-day-trip','Essaouira','Sea air, port and medina','2.5–3 h','11 hours'),
('marrakech-to-ait-ben-haddou-day-trip','Aït Ben Haddou','Clay ksar and film sets','3.5 h','12 hours')]
rx(r'(?<=<tbody>).*?(?=</tbody>)','\n'+'\n'.join(f'<tr><th scope="row"><a href="tours/{u}.html">{n}</a></th><td>{b}</td><td>{d}</td><td>{o}</td></tr>' for u,n,b,d,o in R)+'\n')
one('Search 13 day trips and experiences','Search 21 day trips and activities')
one('No day trips match your search. Try a shorter word, like desert, Atlas or camel.','Nothing matches that search. Try one word, such as waterfall, desert or camel.')
one('<h2 id="dtl-day">Day Trips from Marrakech</h2><p>Full-day private trips with hotel or riad pick-up and a local driver-guide.</p>','<h2 id="dtl-day">Full-Day Trips from Marrakech</h2><p>You have your own car, driver and local guide. Lunch is your choice on the day.</p>')
one('Experiences in &amp; around Marrakech','Half-Day Trips and Activities in Marrakech')
rx(r'(?<=Half-Day Trips and Activities in Marrakech</h2>)<p class="m-paras">.*?</p>',paras(
 'Most of these take three to five hours, so your day keeps room for the souks or a rest.',
 'You can fly at sunrise, ride before sunset or cook your own lunch. The Agafay night is the one that keeps you until morning.'))
C={
'ait-ben-haddou':('1 day (about 12 hours)','Over the Tizi n’Tichka to a clay village used in films.',['2 hours in the ksar','Your own local guide','Film studios (optional)'],'Palm trees in front of the clay ksar of Aït Ben Haddou'),
'essaouira':('1 day (about 11 hours)','Ramparts, blue boats and fish grilled at the port.',['About 5 hours in town','Local guide in the medina','Flat, easy road'],'Essaouira harbour seen beside the Skala ramparts'),
'imlil':('1 day (about 8.5 hours)','Walnut groves and mule paths at the foot of Toubkal.',['Walk of 1 to 3 hours','Imlil at 1,740 metres','Lunch facing the peaks'],'Berber village on a High Atlas slope near Imlil'),
'ourika':('1 day (about 8.5 hours)','Up the river to Setti Fatma, then on foot to the falls.',['20–40 min to the first fall','Guide walks with you','Cafés set by the river'],'Ourika river running past a Berber village'),
'three-valleys':('1 day (about 9 hours)','Berber tea, the Kik plateau and a lake in one loop.',['Tea in a family home','Souk on Tue and Sat','Easy village strolls'],'Lake Lalla Takerkoust with snow on the High Atlas'),
'ouzoud':('1 day (about 10 hours)','Walk down through olive trees to a 110-metre waterfall.',['About 2 hours on foot','Wild Barbary macaques','Boat ride (optional)'],'Ouzoud waterfalls dropping into the red gorge'),
'agafay':('1 day (about 8 hours)','Stone hills, a camel and a camp pool facing the Atlas.',['One hour on a camel','Camp pool access','Sunset before you leave'],'White camp domes in the Agafay desert'),
'balloon':('4 to 5 hours (early morning)','Watch the first sun reach the Atlas from the basket.',['45 to 60 minutes in the air','Berber breakfast after landing','New date or refund if windy'],'Balloons rising over Agafay at sunrise'),
'paragliding':('About 4 hours (morning)','Run a few steps with your pilot, then see the lake below.',['10–20 minutes in the air','First-timers welcome','Helmet and harness included'],'Tandem pilot and passenger starting their run'),
'camel-dinner':('5 to 7 hours (afternoon and evening)','Ride at sunset, then dine by lantern light at a camp.',['About 1 hour on the camel','Your own dinner table','Drums and a fire show'],'Last light over the Agafay hills'),
'palmeraie':('About 3 hours (sunset or morning)','An hour on a camel, only 20 minutes from your hotel.',['One full hour in the saddle','Tea in a Berber home','Robe and turban to wear'],'Camels waiting between palms in the Palmeraie'),
'horse':('About 3 hours (sunset or morning)','A horse matched to your level, on sandy palm tracks.',['One hour of riding','Short lesson first','Helmet included'],'Two riders in helmets on a dry, sandy track'),
'agafay-night':('Overnight, back by late morning','Sunset, music and stars, then breakfast facing the Atlas.',['Private tent with bathroom','Dinner and breakfast','Sunset camel ride'],'Camels grazing beside a camp in the Agafay hills'),
'quad':('About 4 hours','Two hours on open stone tracks, with a tea break.',['Your own quad','No licence needed, 16+','Morning or late afternoon'],'Quad bikes on a stony track in Agafay'),
'buggy':('3 to 4 hours','Sit side by side and follow your guide over the hills.',['1 or 2 hours of driving','2 or 4 seats','Drivers 18+ with a licence'],'Buggy raising dust on a desert track'),
'medina':('Half day (about 4 hours)','Souks, Bahia Palace and Ben Youssef with your own guide.',['About 5 km, flat lanes','No shop stops','Start at 09:00 or 15:00'],'Carved courtyard of the Ben Youssef Madrasa'),
'majorelle':('About 5 hours (morning)','See the blue villa first, then two palaces and the tombs.',['08:00 ticket booked by us','4 sights in one morning','Car between the sights'],'Majorelle Garden villa behind tall cactus'),
'food':('About 4 hours (evening)','Eat your way from the Mellah market to Jemaa el-Fnaa.',['About 10 tastings included','Enough for a full dinner','2 km on foot'],'Smoke and lights at the Jemaa el-Fnaa food stalls'),
'hammam':('About 3 hours','Steam, black soap and a massage, with a car both ways.',['45-minute hammam ritual','45-minute argan massage','Room for two on request'],'Marble basins and brass taps inside a hammam'),
'cooking':('About 5 hours','Buy the vegetables, bake the bread and cook your tagine.',['Mellah market with your cook','Your own cooking station','You eat what you cook'],'Hand lifting the lid of a vegetable tagine'),
'airport':('On request, 24 hours','A driver with your name sign, waiting even if you land late.',['15–25 minutes by car','Flight tracked','Walked to your riad door'],'Date palms on the edge of Marrakech'),
}
items=[]
for k,(meta,desc,facts,alt) in C.items():
    m=re.search(rf'<li id="dt-{k}">.*?</article></li>',s,re.S); assert m,k
    b=m[0]
    b,n=re.subn(r'(?<=alt=")[^"]*',alt,b,count=1); assert n
    b,n=re.subn(r'(<span class="htour__meta"><svg.*?</svg>)[^<]*',lambda x:x[1]+'Marrakech · '+meta,b,flags=re.S); assert n==1
    b,n=re.subn(r'(<p class="htour__desc">).*?</p>',lambda x:x[1]+desc+'</p>',b,flags=re.S); assert n==1
    it=iter(facts); b,n=re.subn(r'(<span class="htour__fact"><svg.*?</svg>)[^<]*',lambda x:x[1]+next(it),b,flags=re.S); assert n==3,(k,n)
    s=s.replace(m[0],b)
    if not 40<=len(desc)<=62: print('desc',k,len(desc))
for m in re.finditer(r'htour__link" href="([^"]+)".*?<h3 class="htour__title">(.*?)</h3>',s,re.S):
    items.append((m[1],html.unescape(m[2])))
assert len(items)==21
one('Too Far for One Day?</h2>','Places Too Far for a Day Trip</h2>')
one('<span>Some places are worth a night or more, so we do not sell them as day trips. Here is what we suggest instead.</span>','<span>You would spend these days looking out of a car window.</span> <span>Here is a better way to see each one.</span>')
for a,b in [('Too far for one day. Go for 2 days to Zagora or 3 days to Merzouga.','Sleep in the desert instead: 2 days for Zagora, 3 days for the high dunes.'),
('Worth its own days. Cross the desert on the way with our 3-day Marrakech to Fes tour.','Travel one way and see the Sahara between the two cities, in 3 days.'),
('Best from Fes or Tangier, as part of a longer northern trip.','The blue town is far closer to Fes or Tangier. Visit it from there.'),
('Possible, but a long day. It fits better as a stop between two cities.','You can do it, but the day is long. Stop there on your way north, or before your flight.'),
('Better with a night. Combine it with Essaouira on our 4-day coast tour.','Give the beach a night or two. Our 4-day coast tour pairs it with Essaouira.')]: one(a,b)
one('<span>Tell us your dates and what you like;</span> <span>we suggest the right day trip.</span>','<span>Send your dates and who is coming.</span> <span>We reply with the trip that fits.</span>')
one('>Day Trips FAQ</h2>','>Marrakech Day Trips FAQ</h2>')
Q=[('What is the best day trip from Marrakech?','For a first visit, we suggest the <a href="tours/marrakech-ourika-valley-day-trip.html">Ourika Valley</a>. The drive is short, and you get a river, villages and a waterfall walk. For the sea, take Essaouira. For a slow day with a pool, take Agafay.'),
('Can you see the Sahara on a day trip from Marrakech?','No. The Merzouga dunes are 8 to 9 hours away by road. Agafay is a stone desert without dunes, 40 minutes from the city. For sand, take the <a href="tours/2-day-marrakech-to-zagora-desert-tour.html">2-day Zagora tour</a> or the <a href="tours/3-days-desert-tour-marrakech-to-merzouga.html">3-day Merzouga tour</a>.'),
('Can I visit Essaouira or Casablanca in one day?','Essaouira, yes. We leave at 08:00 and you have about five hours by the sea. Casablanca is about 3 hours each way, so it works better as a stop. See <a href="#too-far">the places too far for a day trip</a>.'),
('Is a private day trip better than a shared one?','A shared bus costs less, and it follows a fixed timetable. Our trips are always private. You choose when to stop, how far to walk and how long lunch takes. Nobody else is picked up on the way.'),
('Which are the best half-day trips from Marrakech?','<a href="tours/agafay-desert-quad-biking.html">Quad biking in Agafay</a> takes about 4 hours. A camel or horse ride in the Palmeraie takes about 3. For an evening out, choose the Agafay camel ride with dinner.'),
('What are the best day trips from Marrakech with kids?','Agafay is the easiest, with a short drive, camels and a pool. In Imlil, the walk can last just one hour. At Ourika, the path to the falls is rocky, so small children can stay by the river. We bring child seats on request.'),
('Which day trip should I choose in winter or summer?','In summer, go up to Imlil for cooler air, or to Essaouira for the sea breeze. In winter, choose Agafay or the coast. Snow can close the pass to Aït Ben Haddou. If it does, we offer another trip or a new date.'),
('What is not included in a day trip?','Lunch, drinks, entrance fees and extras such as a boat ride. You pay for these on the spot, in dirhams. Tips are up to you. Each trip page lists the costs of that day, so you can plan your cash.'),
('Do your day trips have shopping stops?','No. If you want to see an argan cooperative or a pottery, ask us and we add it. Otherwise the time goes to the places you came for.'),
('How many days do I need in Marrakech?','Three days are a good start: one for the medina, one for a day trip, and one split between rest and a half-day activity. Add a day for each longer trip, such as Ouzoud, Essaouira or Aït Ben Haddou.'),
('How do I book and pay?','Send us your date by form or WhatsApp, then pay a deposit of 20 to 30% by bank transfer. The rest is due on the day, in cash or by card. Cancellation is free up to 24 hours before.')]
ic=re.search(r'<span class="hfaq-item__ic">.*?</span>',s,re.S)[0]
rx(r'(?<=<div class="hfaq__list">).*?</details>\s*(?=</div>)','\n'+'\n'.join(f'<details class="hfaq-item"{" open" if i==0 else ""}>\n<summary><h3>{q}</h3>{ic}</summary>\n<div class="hfaq-item__a"><p>{a}</p></div>\n</details>' for i,(q,a) in enumerate(Q))+'\n')
one('Want to add a day trip to your tour?','Add a Day Trip to Your Morocco Tour')
one('We fit the experiences you choose into your itinerary, with transfers and timings arranged.','Travelling with us for longer? Tell us which trip you like. We find the right day for it and arrange the car.')
one('Need Help Choosing a Day Trip?','Plan Your Marrakech Day Trip')
one('Tell us your dates and what you love, and we’ll suggest the right day out.','Send us your date, your group and how long you like to be in a car. We suggest one trip, and tell you why.')
one('src="/assets/images/erg-chebbi-caravan-sunset.jpg" alt="Camel caravan crossing the Erg Chebbi dunes at sunset" width="1800" height="1200"','src="/assets/images/asni-high-atlas-ridge.webp" alt="Snow on the High Atlas ridge above Asni" width="1600" height="1067"')
B='https://moroccotourshub.com/'
j=lambda o:'<script type="application/ld+json">'+json.dumps(o,ensure_ascii=False,separators=(',',':'))+'</script>'
il={"@context":"https://schema.org","@type":"ItemList","name":"Day trips from Marrakech","itemListElement":[{"@type":"ListItem","position":i,"url":B+u,"name":n} for i,(u,n) in enumerate(items,1)]}
fq={"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":re.sub('<[^>]+>','',a)}} for q,a in Q]}
bc={"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"Home","item":B},{"@type":"ListItem","position":2,"name":"Day Trips","item":B+F}]}
rx(r'<script type="application/ld\+json">\{"@context":"https://schema.org","@type":"ItemList".*?</script>',j(il))
rx(r'<script type="application/ld\+json">\{"@context":"https://schema.org","@type":"FAQPage".*?</script>',j(fq)+'\n'+j(bc))
open(F,'w',encoding='utf8',newline='').write(s); print('ok',len(T),len(D))
