# One-off: Marrakech hub copy, 2026-12-23. Do not re-run on the finished page.
import re,json,html,os
from PIL import Image, ImageOps
P='destinations/marrakech.html'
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
# --- head
T='Visit Marrakech: Private Tours, Day Trips and Local Tips'
D='Visit Marrakech with a local team: private medina walks, day trips and desert tours, how many days to stay, the weather by month and how to arrive.'
sub(r'<title>.*?</title>',f'<title>{T}</title>')
sub(r'(<meta (?:property="og|name="twitter):title" content=")[^"]*',lambda m:m[1]+T,2)
sub(r'(<meta (?:name="description"|property="og:description"|name="twitter:description") content=")[^"]*',lambda m:m[1]+D,3)
sub(r'(<meta name="keywords" content=")[^"]*',lambda m:m[1]+'visit Marrakech, Marrakech private tours, Marrakech weather by month, how many days in Marrakech, is it safe to visit Marrakech')
# --- hero
rep('alt="Jemaa el-Fnaa square at dusk with the Koutoubia minaret behind"','alt="Visit Marrakech: Jemaa el-Fnaa square at dusk with the Koutoubia minaret"')
sub(r'<h1>.*?</h1>','<h1>Visit Marrakech<span class="script">Private tours, day trips and local advice</span></h1>')
sub(r'(<p style="max-width:640px[^>]*>).*?</p>',lambda m:m[1]+'Spend the morning in the souks and the evening on a rooftop. Go up to the Atlas for a day, or south to the dunes for a few nights. We plan it around you, with your own guide and driver.</p>')
sub(r'<b>Stay 3 days</b><small>.*?</small>','<b>2 to 3 days</b><small>For the city and one day trip.</small>')
sub(r'<b>Riad pick-up</b><small>.*?</small>','<b>Riad pick-up</b><small>At your door or the nearest medina gate.</small>')
sub(r'<b>Best time to visit</b><small>.*?</small>','<b>Best months</b><small>March to May, September to November.</small>')
sub(r'<b>3 main deserts</b><small>.*?</small>','<b>Desert in 40 minutes</b><small>Agafay is the nearest to the city.</small>')
# --- intro
sub(r'(id="mk-intro-title">).*?</div>',lambda m:m[1]+'Why Visit Marrakech?</h2>\n      <p class="m-paras">'+S('Visit Marrakech for its old city first. Behind the red walls you find souks, tiled palaces and the great square of Jemaa el-Fnaa.','At dusk the food stalls light up and the storytellers and musicians arrive.')+'</p>\n      <p class="m-paras fs-why2">'+S('Then look outside the walls. The High Atlas is about an hour away, the Atlantic about three.','Most of our desert tours start here too, so one city gives you the medina, the mountains and the Sahara.')+'</p>\n    </div>')
rep('<span>Month by Month</span>','<span>Weather</span>')
# --- section heads
def head(hid,h2,p1,p2):
    sub(rf'(<h2 id="{hid}">).*?</div></div>',lambda m:m[1]+h2+'</h2>\n        <p class="tg-lead m-paras">'+S(*p1)+'</p>\n        <p class="tg-lead m-paras">'+S(*p2)+'</p>\n      </div></div>')
head('mk-desert-tours','Private Desert Tours from Marrakech',
 ('The Sahara begins on the far side of the High Atlas. We cross the Tizi n’Tichka pass, stop at Aït Ben Haddou and carry on to the dunes.','Every tour is private, with a night in a desert camp.'),
 ('Two days are enough for Zagora. The high dunes of Merzouga need three or four, and so does Erg Chigaga.','These six are a good start. '+L('../contact.html','Tell us your dates')+' and we suggest the one that fits.'))
head('mk-agafay','Agafay Desert Trips near Marrakech',
 ('Agafay is a stony desert 40 minutes from the city. The hills are bare and pale, with the High Atlas behind them.','It has no sand dunes. For those, choose '+L('#desert','Zagora or Merzouga')+'.'),
 ('It suits a short stay well: a camel ride at sunset, dinner by the fire, and your own bed the same night.','Our '+L('agafay.html','Agafay desert guide')+' compares the options.'))
head('mk-todo','Marrakech City Tours and Activities',
 ('Start with the guided walk. After one morning you can read the lanes, and the rest of your stay is easier.','Then add what you like: gardens, street food, a cooking class or a hammam.'),
 ('Four activities take you just outside the city: camels and horses in the palm grove, a balloon at sunrise and paragliding.','For more ideas, read our guide to the '+L('../blog/best-things-to-do-in-marrakech.html','best things to do in Marrakech')+'.'))
i=t.index('id="day-trips"'); m=re.search(r'<h2 id="([^"]+)"',t[i:]); 
head(m[1],'One-Day Trips Outside Marrakech',
 ('Leave after breakfast with your own driver and sleep in the same riad. Imlil, Ourika and the Three Valleys are the closest.','With a free night, climb Morocco’s highest peak on our '+L('../tours/toubkal-2-day-trek-from-marrakech.html','2-day Toubkal trek')+'.'),
 (L('essaouira.html','Essaouira')+' and Ouzoud are 2.5 to 3 hours each way. Aït Ben Haddou is 3.5 hours, so it is the longest day.','If that feels long, see it on the way to the dunes on a '+L('#desert','desert tour')+'.'))
# --- cards: href -> (title, desc, meta, badge, facts)
C={
'3-days-desert-tour-marrakech-to-merzouga':(None,'The high dunes of Erg Chebbi in three days, there and back.'),
'3-day-marrakech-to-fes-desert-tour':('3-Day Marrakech to Fes Desert Tour','The same dunes, but you finish in Fes. No long drive back.'),
'4-day-marrakech-to-merzouga-desert-tour':(None,'One more day for the same dunes, so the drive home is split in two.'),
'2-day-marrakech-to-zagora-desert-tour':(None,'One night away: Aït Ben Haddou, the Draa palms and a desert camp.'),
'3-day-marrakech-erg-chigaga-tour':(None,'A night in Zagora, then by 4×4 to the quiet dunes of Erg Chigaga.'),
'5-day-marrakech-to-fes-sahara-desert-tour':('5-Day Marrakech to Fes Desert Tour','Two nights in Merzouga, then a guided day in the Fes medina.'),
'marrakech-agafay-desert-day-trip':(None,'A camel or quad ride, lunch at a desert camp, then the sun going down behind the hills.'),
'agafay-desert-camel-ride-dinner-show':(None,'Ride out at sunset, sit down to a Moroccan dinner and stay for the music by the fire.'),
'agafay-desert-quad-biking':(None,'Two hours on your own quad over stony tracks, with an instructor and a break for tea.'),
'agafay-desert-buggy-tour':(None,'Sit side by side and drive behind your guide. The 2-hour ride stops for tea in a Berber village.'),
'agafay-desert-camp-overnight':(None,'Stay when the evening visitors leave. Dinner, music, stars, then sunrise over the High Atlas.'),
'marrakech-medina-guided-tour':(None,'Koutoubia, Bahia Palace, the souks and Ben Youssef Madrasa with a guide who grew up with these lanes.'),
'majorelle-garden-palaces-marrakech-tour':(None,'Be at the blue villa for the 08:00 slot, then see two palaces and the Saadian Tombs.'),
'marrakech-food-tour':(None,'Olives, msemen, slow-cooked tanjia and the night stalls. Come hungry, it replaces dinner.'),
'marrakech-cooking-class':(None,'Buy your vegetables in the Mellah market, then cook your own tagine and eat it on the roof.'),
'marrakech-hammam-experience':(None,'Warm steam, black soap, a good scrub and a 45-minute argan oil massage. Ideal after a long flight.'),
'marrakech-hot-air-balloon-ride':(None,'Take off in the first light, float over villages and stony hills, and land for breakfast.'),
'marrakech-palmeraie-camel-ride':(None,'A quiet hour on a camel between the palms, close to the city.'),
'marrakech-palmeraie-horse-riding':(None,'A short lesson first, then an hour on the sandy palm grove tracks.'),
'marrakech-paragliding':(None,'Fly in tandem from Aguergour, with Lake Lalla Takerkoust below you.'),
'marrakech-atlas-mountains-day-trip':(None,'Through the Moulay Brahim gorge to Imlil, then a walk under walnut trees to a mountain village.','Marrakech · 1 day (about 8.5 hours)'),
'marrakech-ourika-valley-day-trip':(None,'A green river valley with cafés by the water and a walk to the falls of Setti Fatma.'),
'marrakech-to-essaouira-day-trip':(None,'Sea air, ramparts, blue boats and grilled fish. You get about five hours in town.','Marrakech · 1 day (about 11 hours)'),
'marrakech-to-ait-ben-haddou-day-trip':(None,'Over the Tizi n’Tichka pass to the earthen ksar, with about two hours inside its walls.','Marrakech · 1 day (about 12 hours)'),
'marrakech-three-valleys-day-trip':(None,'A loop with little walking: tea in a Berber house, the Kik plateau and Lake Lalla Takerkoust.'),
'marrakech-to-ouzoud-waterfalls-day-trip':(None,'The highest falls in Morocco, about 110 metres. Walk down to the pools and look for macaques.'),
}
done=set()
def card(m):
    a=m[0]; k=re.search(r'href="\.\./tours/([^"]+)\.html"',a)[1]; v=C[k]; done.add(k)
    a,n=re.subn(r'(<p class="htour__desc">).*?</p>',lambda x:x[1]+v[1]+'</p>',a,flags=re.S); assert n==1
    if v[0]:
        old=re.search(r'htour__title">(.*?)</h3>',a,re.S)[1]; a=a.replace(old,v[0])
    if len(v)>2:
        a,n=re.subn(r'Marrakech · 1 day \([^)]*\)',v[2],a); assert n==1
    return a
t=re.sub(r'<article class="htour.*?</article>',card,t,flags=re.S); assert done==set(C),set(C)-done
rep('Free time in the medina','Guide in the medina')
rep('View All 15 Desert Tours from Marrakech','View All Desert Tours from Marrakech'); rep('View all 15 desert tours from Marrakech','View all desert tours from Marrakech')
# --- how many days
sub(r'<p class="fs-days__lead m-paras">.*?</p>','<p class="fs-days__lead m-paras">'+S('Two full days cover the main sights at a calm pace, and a third lets you leave the city.','With four or more, add a night in the Sahara.')+'</p>')
def day(h,txt,links):
    ls=''.join(L(a,b) for a,b in links)
    sub(rf'(<h3>{h}</h3>\s*<p>).*?</p>',lambda m:m[1]+txt+'<span class="fs-days__links">'+ls+'</span></p>')
day('One Day','Give it all to the medina. See Bahia Palace early, then Ben Youssef Madrasa and the souks. End on a terrace above Jemaa el-Fnaa as the stalls light up.',[('../tours/marrakech-medina-guided-tour.html','Guided medina tour'),('../tours/marrakech-food-tour.html','Food tour')])
day('Two Days','Keep day one for the medina. On day two, see Majorelle at 08:00, then slow down with a hammam or a cooking class. Agafay fits in the evening.',[('../tours/majorelle-garden-palaces-marrakech-tour.html','Majorelle tour'),('../tours/marrakech-hammam-experience.html','Hammam'),('#agafay','Agafay')])
day('Three Days','<strong>Most popular.</strong> Two good choices. Spend two days in the city and one in the Atlas or Essaouira. Or use all three for the dunes of Merzouga.',[('#day-trips','Day trips'),('../tours/3-days-desert-tour-marrakech-to-merzouga.html','3-day Merzouga tour')])
day('Four Days or More','See the medina first, then take the desert road and finish in Fes. With five days or more, Merzouga in four is gentler. A full week reaches Chefchaouen and Tangier.',[('../tours/3-day-marrakech-to-fes-desert-tour.html','3 days to Fes'),('../tours/4-day-marrakech-to-merzouga-desert-tour.html','4-day Merzouga tour'),('../tours/7-day-marrakech-to-tangier-tour.html','7 days to Tangier')])
# --- getting here
sub(r'(<h2 id="mk-get">).*?</header>',lambda m:m[1]+'How to Get to Marrakech</h2>\n        <p class="m-paras tg-lead">'+S('Most visitors land at Marrakech Menara airport, 6 to 7 km from the medina.','You can also come by road from Casablanca, Fes or the coast, and see more of Morocco on the way.')+'</p>\n      </header>')
g=t.index('id="getting-here"'); e=t.index('</section>',g); q=t[g:e]
G={'By Plane':('Your driver waits in arrivals with your name on a sign. The drive takes 15 to 25 minutes, and he walks you from the nearest gate to your riad.',[('../tours/marrakech-airport-transfer.html','Marrakech airport transfer')]),
'From Casablanca':('About 3 hours by private car, from the city or the airport. The high-speed train does not come to Marrakech. With 4 days, take the desert road instead.',[('../tours/casablanca-to-marrakech-transfer.html','Private transfer'),('../tours/4-day-casablanca-to-merzouga-desert-tour.html','4-day desert tour')]),
'From Fes':('Turn the journey into a tour. In 3 days you cross the Middle Atlas, sleep in the dunes and come over the High Atlas to Marrakech.',[('../tours/3-day-fes-to-marrakech-desert-tour.html','3-day desert tour')]),
'From Essaouira or Agadir':('Both are about 3 hours away by road. Spend a night or two by the sea before the city, or see the whole coast on one tour.',[('../tours/6-day-morocco-tour-agadir-essaouira-marrakech.html','6-day coast tour'),('essaouira.html','Essaouira guide'),('agadir.html','Agadir guide')])}
for h,(txt,links) in G.items():
    k=re.search(rf'(<h3>{h}</h3>\s*<p[^>]*>)(.*?)(</p>)',q,re.S); assert k,h
    inner=k[2]; w=re.search(r'<span class="([^"]*links[^"]*)">',inner)
    ls=''.join(L(a,b) for a,b in links)
    new=txt+(f'<span class="{w[1]}">{ls}</span>' if w else ' '+' '.join(L(a,b) for a,b in links))
    q=q.replace(k[0],k[1]+new+k[3])
t=t[:g]+q+t[e:]
# --- months
sub(r'(<h2 id="mk-months-title">).*?</p>',lambda m:m[1]+'Marrakech Weather by Month</h2><p class="m-paras tg-lead">'+S('Spring and autumn are the easiest seasons for walking and day trips.','Summer and winter work too, with the right hours. More detail in our '+L('../blog/best-time-to-visit-marrakech.html','best time to visit guide')+'.')+'</p>')
R=[('March to May','Best time','24–29&nbsp;°C by day, 11–15&nbsp;°C at night.','Everything is comfortable, from the souks to the Atlas. Bring a light layer for dinner on a terrace.'),
('June to August','Very hot','34–38&nbsp;°C by day. Heat waves can pass 45&nbsp;°C.','Visit before 11:00 and after 17:00, with a pool or a nap between. Ourika and Essaouira are cooler.'),
('September to November','Best time','32&nbsp;°C in September, 23&nbsp;°C by November.','Good months for the desert. Some rain is possible in November, so pack a light jacket.'),
('December to February','Mild days, cold nights','19–21&nbsp;°C by day, 6–8&nbsp;°C at night.','Clear days for the city, often with snow on the Atlas. Pack warm clothes for the evening.')]
rows='\n'.join(f'          <tr><th scope="row">{a}<small>{b}</small></th><td>{c}</td><td>{d}</td></tr>' for a,b,c,d in R)
g=t.index('id="month-by-month"'); u=t.index('<tbody>',g)+7; v=t.index('</tbody>',u); t=t[:u]+'\n'+rows+'\n        '+t[v:]
# --- why us
rep('<h2 id="mk-why">Why Visit Marrakech With Us</h2>','<h2 id="mk-why">Why Book Marrakech With Us</h2>')
g=t.index('id="why-us"'); e=t.index('</section>',g); q=t[g:e]
for h,x in {'Transparent Pricing':'What we agree on is what you pay. Entrance fees and lunches are named before you book.','Always Private':'Your guide, your driver and your car are only for your group.','No Shop Stops':'We take no commission from shops. Want to buy a rug? Ask, and we make time.','Local Guides':'They know the lanes, the quiet hours and a fair price for a taxi.','Free Cancellation':'Plans change. Cancel up to 24 hours before at no cost.','Local Team 24/7':'We answer in English on WhatsApp, before and during your trip.'}.items():
    q,n=re.subn(rf'(<h3>{h}</h3>\s*<p>).*?</p>',lambda m:m[1]+x+'</p>',q,flags=re.S); assert n==1,h
t=t[:g]+q+t[e:]
# --- faq
F=[('Is Marrakech safe to visit, also for women?',('Most visits go well. The common troubles are small: pushy sellers, false guides and unwanted comments, which women alone notice more.','Stay on busy streets after dark and walk on without answering. Check your government’s travel advice before you fly.')),
('Do I need a guide in the medina?',('Not every day, but the first one helps a lot. The lanes have few signs and phone maps lose their way.','On our '+L('../tours/marrakech-medina-guided-tour.html','guided medina tour')+' you learn the main routes, then explore alone with confidence.')),
('How do I get from the airport to my riad?',('The medina is 6 to 7 km away, 15 to 25 minutes by car. Cars cannot enter most lanes.','With our '+L('../tours/marrakech-airport-transfer.html','private airport transfer')+', the driver walks you from the gate to the door.')),
('How do I avoid fake guides and taxi problems?',('If a stranger says a street is closed or a tannery shuts today, smile and keep walking. It is an old trick.','In a taxi, ask for the meter or agree the price before you get in. On our tours, the car and guide are already booked.')),
('Can we see the Sahara from Marrakech?',('Yes, but not in one day. Zagora takes 2 days and the high dunes of Merzouga take 3 or 4.','Agafay is only 40 minutes away, but it is stony, with no dunes. See all our '+L('../desert-tours-from-marrakech.html','desert tours from Marrakech')+'.')),
('Should I bring cash, cards or euros?',('Bring a card and some cash. Hotels and larger restaurants take cards, but souks, taxis and small cafés want dirhams.','You can change euros at the airport or in town. Keep small notes for the day.')),
('What should I wear in Marrakech?',('Light clothes that cover shoulders and knees are the easiest choice in the medina and in villages.','At your hotel, dress as you like. Bring flat shoes, and a warm layer from November to March.')),
('Can we drink alcohol in Marrakech?',('Yes, in licensed hotels, restaurants and bars. Many places in the medina do not serve it.','Ask your riad before you book a table.')),
('Can non-Muslims enter the mosques?',('No, the mosques of Marrakech are for Muslims only, and that includes the Koutoubia. You can walk in its gardens and see the minaret up close.','To see that kind of tilework inside, visit Ben Youssef Madrasa (50 MAD) or Bahia Palace (100 MAD).')),
('What is Marrakech like during Ramadan 2027?',('Ramadan should start around 8 February 2027, depending on the moon. Days are quieter and some cafés close until sunset, then the evenings are lively.','Visits and tours still run. Opening hours can be shorter, so we check them for you.')),
('How do I book and pay?',('Send the form on this page or a WhatsApp message with your dates. A 20–30% deposit by bank transfer confirms the booking.','You pay the rest on arrival, in cash (EUR, USD or MAD) or by card. Cancellation is free up to 24 hours before.'))]
rep('<h2 id="mk-faq-title">Marrakech FAQ</h2>','<h2 id="mk-faq-title">Visiting Marrakech FAQ</h2>')
g=t.index('id="faq"'); a=t.index('<details',g); z=t.rindex('</details>',a,t.index('</section>',g))+10
icon=re.search(r'<span class="hfaq-item__ic">.*?</span>',t[a:z],re.S)[0]
t=t[:a]+'\n            '.join(f'<details class="hfaq-item"{" open" if i==0 else ""}>\n              <summary><h3>{q_}</h3>{icon}</summary>\n              <div class="hfaq-item__a"><p class="m-paras">{S(*an)}</p></div>\n            </details>' for i,(q_,an) in enumerate(F))+t[z:]
strip=lambda x:html.unescape(re.sub('<[^>]+>','',x))
faq={"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q_,"acceptedAnswer":{"@type":"Answer","text":strip(' '.join(an))}} for q_,an in F]}
crumb={"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"Home","item":B},{"@type":"ListItem","position":2,"name":"Destinations","item":B+"destinations/index.html"},{"@type":"ListItem","position":3,"name":"Marrakech","item":B+"destinations/marrakech.html"}]}
J=lambda o:'<script type="application/ld+json">'+json.dumps(o,ensure_ascii=False,separators=(',',':'))+'</script>'
sub(r'<script type="application/ld\+json">\{"@context":"https://schema.org","@type":"FAQPage".*?</script>',J(faq)+'\n'+J(crumb))
rep('"@type":"ItemList","name":"Things to do in Marrakech"','"@type":"ItemList","name":"Marrakech city tours and activities"')
# --- strip and banner
sub(r'(<h2 id="dtl-comb">).*?</p>',lambda m:m[1]+'Add Marrakech to a Longer Tour</h2><p>Many of our tours start or end here. We can add city days, a cooking class or a day trip before or after.</p>')
rep('<h2 id="hcta-title">Plan Your Days in Marrakech</h2>','<h2 id="hcta-title">Plan Your Marrakech Trip</h2>')
sub(r'(<p class="hcta__sub">).*?</p>',lambda m:m[1]+'Send us your dates and what you enjoy. We reply with a plan for the city, the mountains or the desert.</p>')
# --- photos: lighter WebP copies, originals untouched
g=t.index('<main'); e=t.index('</main>'); q=t[g:e]
def img(m):
    tag=m[0]; f=re.search(r'src="/assets/images/([^"]+)"',tag)
    if not f: return tag
    f=f[1]; src='assets/images/'+f; hero='fetchpriority' in tag; ban='hcta__bg' in tag
    base=os.path.splitext(f)[0]; W=1600 if hero or ban else 900
    out=f'{base}-{"1600" if W==1600 else "card"}.webp'
    im=ImageOps.exif_transpose(Image.open(src)).convert('RGB')
    if im.width>W: im=im.resize((W,round(im.height*W/im.width)),Image.LANCZOS)
    o='assets/images/'+out
    if not os.path.exists(o):
        for Q in (80,74,68,60):
            im.save(o,'WEBP',quality=Q,method=6)
            if os.path.getsize(o)<=(200 if hero else 150)*1024: break
    w,h=Image.open(o).size
    tag=tag.replace('/assets/images/'+f,'/assets/images/'+out)
    tag=re.sub(r'width="\d+"',f'width="{w}"',tag); return re.sub(r'height="\d+"',f'height="{h}"',tag)
q=re.sub(r'<img\b[^>]*>',img,q); t=t[:g]+q+t[e:]
open(P,'w',encoding='utf-8',newline='').write(t); print('written')
