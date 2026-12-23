# One-off: Casablanca hub copy, 2026-12-23. Do not re-run on the finished page.
import re,json,html,os
from PIL import Image, ImageOps
P='destinations/casablanca.html'
t=open(P,encoding='utf-8',newline='').read()
B='https://moroccotourshub.com/'
def rep(a,b,n=1):
    global t
    assert t.count(a)==n,(t.count(a),a[:90]); t=t.replace(a,b)
def sub(pat,b,n=1):
    global t
    t,k=re.subn(pat,lambda m:b if isinstance(b,str) else b(m),t,flags=re.S); assert k==n,(k,pat[:90])
S=lambda *a:' '.join(f'<span>{x}</span>' for x in a)
L=lambda h,x:f'<a class="sdh-link" href="{h}">{x}</a>'
WA='https://wa.me/212621460083?text='
# --- photos
def light(src,dst,w,cap):
    im=ImageOps.exif_transpose(Image.open('assets/images/'+src)).convert('RGB')
    if im.width>w: im=im.resize((w,round(im.height*w/im.width)),Image.LANCZOS)
    for q in range(82,40,-4):
        im.save('assets/images/'+dst,'WEBP',quality=q,method=6)
        if os.path.getsize('assets/images/'+dst)<=cap*1024: break
    print(dst,im.size,os.path.getsize('assets/images/'+dst)//1024,'KB'); return im.size
def photo(src,dst,alt,n=1,w=900,cap=150):
    W,H=light(src,dst,w,cap)
    sub(r'<img src="/assets/images/'+re.escape(src)+r'" alt="[^"]*" width="\d+" height="\d+"',f'<img src="/assets/images/{dst}" alt="{alt}" width="{W}" height="{H}"',n)
# --- head
T='Visit Casablanca, Morocco: Mosque, Day Trips &amp; Layovers'
D='Visit Casablanca with a local team: the Hassan II Mosque, layover and cruise visits, day trips to Rabat, private tours, how long to stay and the weather.'
sub(r'<title>.*?</title>',f'<title>{T}</title>')
sub(r'(<meta (?:property="og|name="twitter):title" content=")[^"]*',lambda m:m[1]+T,2)
sub(r'(<meta (?:name="description"|property="og:description"|name="twitter:description") content=")[^"]*',lambda m:m[1]+D,3)
sub(r'(<meta name="keywords" content=")[^"]*',lambda m:m[1]+'visit Casablanca, is Casablanca worth visiting, Casablanca or Marrakech, how many days in Casablanca, Casablanca layover, day trips from Casablanca')
# --- hero
W,H=light('casablanca-hassan-ii-sunset.jpg','casablanca-hassan-ii-sunset-1600.webp',1600,200)
rep('src="/assets/images/casablanca-hassan-ii-sunset.jpg" alt="The Hassan II Mosque in golden sunset light above the Atlantic shore in Casablanca" width="1600" height="1200"',f'src="/assets/images/casablanca-hassan-ii-sunset-1600.webp" alt="Visit Casablanca: the Hassan II Mosque above the Atlantic at sunset" width="{W}" height="{H}"')
sub(r'<h1>.*?</h1>','<h1>Visit Casablanca<span class="script">Mosque tour, day trips and layovers</span></h1>')
sub(r'(<p style="max-width:640px[^>]*>).*?</p>',lambda m:m[1]+'Stand under a 210-metre minaret while the Atlantic breaks on the rocks below. Then try almond pastries in the Habous and grilled fish by the ocean. We plan your hours here around your flight, your ship or your tour.</p>')
sub(r'<b>Stay 1 day</b><small>.*?</small>','<b>Half a day to a day</b><small>The mosque first, then the city.</small>')
sub(r'<b>Airport about 45 min</b><small>.*?</small>','<b>Airport 45 to 60 min</b><small>By road from Mohammed V.</small>')
sub(r'<b>Mosque at set times</b><small>.*?</small>','<b>Mosque open to all</b><small>Guided visits every day, at set times.</small>')
sub(r'<b>Rabat about 1 h 15</b><small>.*?</small>','<b>Rabat in a day</b><small>About 1 h 15 up the coast.</small>')
# --- intro
sub(r'(id="cb-intro-title">).*?</div>',lambda m:m[1]+'Should You Visit Casablanca?</h2>\n      <p class="m-paras">'+S('Yes, for the Hassan II Mosque alone.','It stands partly over the ocean, and it is one of the few mosques in Morocco that welcomes non-Muslims inside.','Around it is a working port city, with white Art Deco streets, busy cafés and a long seafront.')+'</p>\n      <p class="m-paras fs-why2">'+S('Most travellers visit Casablanca at the start or the end of a trip, because the main airport is here.','Half a day shows you the best of it.','For old lanes and souks, go on to Fes or Marrakech. We can drive you there.')+'</p>\n    </div>')
# --- tab bar
for a,b in [('Mosque Tour','Mosque Tour'),('Services','Day Trips &amp; Layovers'),('Things to Do','Places to Visit'),('Month by Month','Weather')]:
    rep(f'<span>{a}</span></a></li>',f'<span>{b}</span></a></li>')
# --- mosque
rep('id="cb-start-title">Hassan II Mosque &amp; City Tour<','id="cb-start-title">Hassan II Mosque and City Half-Day Tour<')
sub(r'<img class="fs-start__img"[^>]*>','<img class="fs-start__img" src="/assets/images/casablanca-mosque-blue-hour.webp" alt="Hassan II Mosque and its minaret lit up at blue hour" width="1200" height="900" loading="lazy">')
sub(r'(<div class="fs-start__body">\s*)<p class="m-paras">.*?</p>',lambda m:m[1]+'<p class="m-paras">'+S('This is the tour to book if you only have a morning.','Your local guide buys the mosque tickets while you look up at the minaret.','After the visit inside, about five hours in all take you through the old medina, downtown and the Habous.')+'</p>')
for a,b in [('Inside the mosque','The prayer hall'),('Medina &amp; Sqala','Old medina and Sqala'),('Art Deco centre','Art Deco downtown'),('Habous quarter','Habous pastry shops'),('Palace gates','Royal Palace gates'),('The Corniche','Corniche seafront')]:
    sub(r'(</svg>)'+re.escape(a)+r'</li>',lambda m:m[1]+b+'</li>')
rep('We collect you at your hotel, the port or the airport and plan the day around a mosque visit time.','We pick you up at your hotel, the port gate or arrivals. Prefer the afternoon? There is a later mosque visit too.')
rep('>View the city tour</a>','>See the Mosque Tour</a>')
# --- tours
rep('id="cb-tours-title">Morocco Tours from Casablanca<','id="cb-tours-title">Private Tours Starting in Casablanca<')
sub(r'(id="cb-tours-title">[^<]*</h2>\s*)<p class="tg-lead m-paras">.*?</p>\s*<p class="tg-lead m-paras">.*?</p>',lambda m:m[1]+'<p class="tg-lead m-paras">'+S('Your driver-guide meets you at arrivals, and the trip begins there.','The big dunes are about 10 hours away by road. So we break the drive with Rabat and a night in Fes.')+'</p>\n        <p class="tg-lead m-paras">'+S('Four of these tours end in Marrakech, so you never drive the same road twice.','The 10-day tour brings you back to Casablanca airport.','Not sure how many days you need? '+L('../contact.html','Tell us your flight dates')+'.')+'</p>')
for a,b in [('Fastest to the dunes, with long drives.','Rabat, Fes and the dunes when time is short.'),('The classic: Fes, dunes, then Marrakech.','A guided day in Fes, then a desert night.'),('Adds the blue town of Chefchaouen.','A slow first day, then blue Chefchaouen.'),('Meknes, Volubilis and a kasbah night.','All four imperial cities and the Sahara.'),('Fly home from Casablanca, at an easier pace.','The full loop, with a day around the dunes.')]:
    rep(f'<p class="htour__desc">{a}</p>',f'<p class="htour__desc">{b}</p>')
photo('fes-medina-narrow-alley.webp','fes-medina-narrow-alley-card.webp','Narrow alley in the Fes medina on the 6-day tour from Casablanca')
photo('meknes-tiled-archway.jpg','meknes-tiled-archway-card.webp','Tiled archway in Meknes on the 8-day tour from Casablanca')
photo('ouarzazate-kasbah.jpg','ouarzazate-kasbah-card.webp','Kasbah in Ouarzazate on the 10-day round trip from Casablanca')
rep('alt="4-Day Casablanca to Merzouga Desert Tour"','alt="Merzouga dunes on the 4-day desert tour from Casablanca"')
rep('alt="7-Day Morocco Tour from Casablanca"','alt="Hassan II Mosque at night on the 7-day tour from Casablanca"')
# --- services
rep('id="cb-services-title">Our Services in Casablanca<','id="cb-services-title">Casablanca Day Trips, Layovers and Transfers<')
sub(r'(id="cb-services-title">[^<]*</h2>\s*)<p class="tg-lead m-paras">.*?</p>',lambda m:m[1]+'<p class="tg-lead m-paras">'+S('Between flights or off a ship, you need 7 hours or more to see the city calmly. We count back from your departure time.','With a full day, go up the coast to Rabat, or down it to El Jadida. Our '+L('rabat.html','Rabat travel guide')+' helps you choose.','Moving on? A private car takes you to your hotel or to Marrakech.')+'</p>')
for a,b in [('The calm capital, an easy day by road.','Royal tombs, a river kasbah and Roman ruins.'),('A small, quiet old port on the Atlantic.','Portuguese walls above a fishing harbour.'),('A few hours ashore or between flights.','The mosque and the city, timed to your departure.'),('Met at arrivals, driven to your door.','Your name on a sign when you land.'),('No train changes, no taxi haggling.','One car from arrivals to your riad gate.')]:
    rep(f'<p class="htour__desc">{a}</p>',f'<p class="htour__desc">{b}</p>')
rep('</svg>From 6 hours</span>','</svg>From 7 hours</span>'); rep('</svg>About 45 min</span>','</svg>45 to 60 min</span>')
rep('</svg>Back on time</span>','</svg>Old medina or Habous</span>')
rep('</svg>Azemmour if you like</span>','</svg>Azemmour on request</span>')
photo('rabat-chellah-ruins.webp','rabat-chellah-ruins-card.webp','Chellah ruins and minaret on a Rabat day trip from Casablanca')
photo('el-jadida-medina-lane.jpg','el-jadida-medina-lane-card.webp','Lane with blue shopfronts in the old town of El Jadida')
photo('casablanca.webp','casablanca-mosque-dusk-card.webp','Hassan II Mosque at dusk, the main stop on a Casablanca layover')
photo('marrakech-medina-cart.jpg','marrakech-medina-cart-card.webp','Red-walled lane in the Marrakech medina')
rep('alt="One of our private minivans"','alt="Private minivan for Casablanca airport transfers"')
# layover card goes to the page that explains the layover and cruise plan
i=t.index('casablanca-mosque-dusk-card.webp'); a=t.rindex('href="../contact.html"',0,i); t=t[:a]+'href="../tours/hassan-ii-mosque-casablanca-city-tour.html"'+t[a+len('href="../contact.html"'):]
i=t.index('casablanca-mosque-dusk-card.webp'); c=t.index('Send Enquiry',i); t=t[:c]+'View Details'+t[c+len('Send Enquiry'):]
# --- places
sub(r'(id="cb-todo-title">).*?</p>',lambda m:m[1]+'Places to Visit in Casablanca</h2><p class="m-paras">'+S('The Hassan II Mosque comes first.','After it, choose the Habous for olives and pastries, downtown for Art Deco fronts, or the Corniche for a sunset walk.','Our guide describes each place and how to fill your day.')+'</p>')
rep('>Read the Casablanca Guide</a>','>See All the Places</a>')
# --- weather
sub(r'(id="cb-months-title">).*?</p>',lambda m:m[1]+'Casablanca Weather and Sea Temperature</h2><p class="m-paras tg-lead">'+S('The ocean keeps Casablanca mild all year. Even in August it is far cooler here than in Marrakech.','April to October is the driest time. In winter, pack a rain jacket for the seafront.')+'</p>')
rep('Best for day trips</small>','Mild and fresh</small>'); rep('Walk the city and take a day trip to Rabat or El Jadida.','Good walking weather for downtown, Rabat and El Jadida.')
rep('Warm and dry</small>','Dry, with sea air</small>'); rep('rarely hot, misty some mornings.','rarely hot. Some mornings start in mist.'); rep('Enjoy the Corniche and the beach, later in the day if the morning is grey.','See the mosque in the morning and the Corniche in the afternoon, when the mist has gone.')
rep('Warm sea, first rain</small>','Sea still warm</small>'); rep('See the city on dry days or start a tour from here.','A good time to land here and head for the desert. A shower or two is possible.')
rep('Mild, some rain</small>','Cool, some rain</small>'); rep('Visit the mosque and the downtown, and leave the beach for another season.','Plan indoor stops: the mosque, the Central Market and a long lunch.')
# --- FAQ
F=[
('Should we stay in Casablanca or go straight to Marrakech?',['Give Casablanca half a day, then go on. Marrakech has the souks, the palaces and the gardens, so it deserves more of your nights.','Landing late? Sleep here, see the mosque in the morning, and be in Marrakech for dinner. The drive takes about 3 hours.']),
('How many days do we need in Casablanca?',['Half a day covers the mosque, the old medina, downtown and the Habous. One full day adds a slow lunch and the Corniche.','With two days, spend the second one in Rabat or El Jadida.']),
('Is Casablanca safe for visitors?',['Most visits go without trouble. It is a big city, so keep your phone and bag close in crowds and markets.','After dark, stay on lit, busy streets and take a taxi back. On our tours, your driver brings you to the door.']),
('Can we leave the airport on a 7-hour layover?',['Usually yes, if your nationality can enter Morocco and your bags are checked through. The drive is 45 to 60 minutes each way, and we bring you back 3 hours before a long-haul flight.','That leaves time for the mosque and little more. You go inside if a visit time fits. With under 7 hours, stay at the airport.']),
('What can we see on a cruise day?',['The mosque, the old medina, downtown and the Habous fit in one morning. We meet you at the port gate and plan around your all-aboard time.','With a long day ashore, Rabat is possible too. Send us your ship’s times and we tell you which one fits.']),
('How do we get from the airport to the city?',['A train runs from Mohammed V airport to the city stations. There is also an airport bus to Casa Port station.','With luggage, children or a late flight, a private car is easier. Your driver waits in arrivals and takes you to your hotel.']),
('How do we travel on to Rabat, Fes or Marrakech?',['By road, allow about 1 h 15 to Rabat, 3 hours to Marrakech and 3 h 30 to Fes. Trains link all three cities.','For Marrakech, see our '+L('../tours/casablanca-to-marrakech-transfer.html','private transfer from Casablanca')+'. For Rabat and Fes, ask us for a car.']),
('What is open in Casablanca during Ramadan 2027?',['Ramadan is expected from about 8 February to 9 March 2027. The mosque still opens to visitors, with earlier last visits.','Many cafés stay closed until sunset, but hotels serve lunch. In the evening the streets fill up again.']),
('What should we wear, and is alcohol served?',['Wear what you like in the city, with shoulders and knees covered for the mosque. A light layer helps by the ocean.','Licensed hotels, restaurants and bars serve alcohol.']),
('How do I book and pay?',['Send the enquiry form on this page, or write to us on WhatsApp. A 20–30% deposit by bank transfer confirms your booking.','You pay the rest on arrival, in cash (EUR, USD or MAD) or by card. Cancellation is free up to 24 hours before.']),
]
ic=re.search(r'<span class="hfaq-item__ic">.*?</span>',t,re.S)[0]
items='\n'.join(f'          <details class="hfaq-item"{" open" if i==0 else ""}>\n            <summary><h3>{q}</h3>{ic}</summary>\n            <div class="hfaq-item__a"><p class="m-paras">{S(*a)}</p></div>\n          </details>' for i,(q,a) in enumerate(F))
sub(r'(<div class="hfaq__list">\n).*?(\n        </div>\n        <div class="hdest__more hfaq__more">)',lambda m:m[1]+items+m[2])
rep('id="cb-faq-title">Casablanca FAQ<','id="cb-faq-title">Casablanca Travel FAQ<')
plain=lambda a:html.unescape(re.sub(r'<[^>]+>','',' '.join(a)))
faq={"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":plain(a)}} for q,a in F]}
items=[('tours/hassan-ii-mosque-casablanca-city-tour.html','Hassan II Mosque Tour & Casablanca City Tour'),('tours/4-day-casablanca-to-merzouga-desert-tour.html','4-Day Casablanca to Merzouga Desert Tour'),('tours/6-day-casablanca-to-marrakech-tour.html','6-Day Morocco Tour from Casablanca'),('tours/7-day-morocco-tour-from-casablanca.html','7-Day Morocco Tour from Casablanca'),('tours/8-day-morocco-imperial-cities-sahara-tour.html','8-Day Morocco Tour from Casablanca'),('tours/10-day-morocco-tour-casablanca-round.html','10-Day Morocco Tour from Casablanca'),('tours/rabat-private-city-tour.html','Rabat Day Trip'),('tours/casablanca-to-marrakech-transfer.html','Casablanca to Marrakech Transfer')]
il={"@context":"https://schema.org","@type":"ItemList","name":"Private tours, day trips and transfers from Casablanca","itemListElement":[{"@type":"ListItem","position":i+1,"url":B+u,"name":n} for i,(u,n) in enumerate(items)]}
J=lambda o:'<script type="application/ld+json">'+json.dumps(o,ensure_ascii=False,separators=(',',':'))+'</script>'
sub(r'<script type="application/ld\+json">\{"@context":"https://schema.org","@type":"FAQPage".*?</script>',J(il)+'\n'+J(faq))
# --- closing
sub(r'(id="dtl-comb">).*?</p>',lambda m:m[1]+'Add Casablanca to a Morocco Tour</h2><p>Your mosque visit can open the trip or fill the last morning before your flight. Tell us which one suits you.</p>')
rep('id="hcta-title">Plan Your Time in Casablanca<','id="hcta-title">Plan Your Casablanca Stop<')
sub(r'(<p class="hcta__sub">).*?</p>',lambda m:m[1]+'Send your flight, ship or travel dates. We answer with a plan that fits the hours you have.</p>')
rep("help%20planning%20my%20time%20in%20Casablanca","help%20planning%20my%20Casablanca%20stop")
W,H=light('erg-chebbi-caravan-sunset.jpg','erg-chebbi-caravan-sunset-wide.webp',1600,200)
rep('src="/assets/images/erg-chebbi-caravan-sunset.jpg" alt="Camel caravan crossing the Erg Chebbi dunes at sunset" width="1800" height="1200"',f'src="/assets/images/erg-chebbi-caravan-sunset-wide.webp" alt="Camels on the Erg Chebbi dunes, reached on our tours from Casablanca" width="{W}" height="{H}"')
open(P,'w',encoding='utf-8',newline='').write(t)
# --- links in
def link(f,a,b):
    s=open(f,encoding='utf-8',newline='').read(); i=s.find('<main'); assert s.count(a,i)==1,(f,s.count(a,i)); j=s.index(a,i); open(f,'w',encoding='utf-8',newline='').write(s[:j]+b+s[j+len(a):])
H='../destinations/casablanca.html'
link('tours/4-day-casablanca-to-merzouga-desert-tour.html','<span>We pick you up in Casablanca around 08:30',f'<span>We pick you up in <a href="{H}">Casablanca</a> around 08:30')
link('tours/6-day-casablanca-to-marrakech-tour.html','meets you at Casablanca airport or your hotel.',f'meets you at <a href="{H}">Casablanca</a> airport or your hotel.')
link('tours/7-day-morocco-tour-from-casablanca.html','<span>We wait for you in arrivals at Casablanca airport,',f'<span>We wait for you in arrivals at <a href="{H}">Casablanca</a> airport,')
link('tours/8-day-morocco-imperial-cities-sahara-tour.html','at your hotel or at Casablanca airport. First',f'at your hotel or at <a href="{H}">Casablanca</a> airport. First')
link('tours/10-day-morocco-tour-casablanca-round.html','<span>Casablanca is about 45 minutes away.',f'<span><a href="{H}">Casablanca</a> is about 45 minutes away.')
link('tours/rabat-private-city-tour.html','<span>These times are for a start in Rabat. From Casablanca,',f'<span>These times are for a start in Rabat. From <a href="{H}">Casablanca</a>,')
link('destinations/rabat.html','or for a day out from Casablanca.</span>','or for a day out from <a class="sdh-link" href="casablanca.html">Casablanca</a>.</span>')
s=open('sitemap.xml',encoding='utf-8',newline='').read(); a='destinations/casablanca.html</loc><lastmod>2026-11-30'; assert s.count(a)==1; open('sitemap.xml','w',encoding='utf-8',newline='').write(s.replace(a,a[:-10]+'2026-12-23'))
print('OK')
