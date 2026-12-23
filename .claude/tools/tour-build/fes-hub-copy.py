# One-off: Fes hub copy, 2026-12-23. Do not re-run on the finished page.
import re,json,html,os
from PIL import Image, ImageOps
P='destinations/fes.html'
t=open(P,encoding='utf-8',newline='').read()
crlf='\r\n' in t; t=t.replace('\r\n','\n')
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
# --- head
T='Visit Fes, Morocco: Medina Guide, Day Trips &amp; Desert Tours'
D='Visit Fes with a local team: a guided medina walk with no shop stops, day trips, desert tours, how many days to stay, the weather and how to arrive.'
sub(r'<title>.*?</title>',f'<title>{T}</title>')
sub(r'(<meta (?:property="og|name="twitter):title" content=")[^"]*',lambda m:m[1]+T,2)
sub(r'(<meta (?:name="description"|property="og:description"|name="twitter:description") content=")[^"]*',lambda m:m[1]+D,3)
sub(r'(<meta name="keywords" content=")[^"]*',lambda m:m[1]+'visit Fes, visit Fes Morocco, is Fes worth visiting, how many days in Fes, day trips from Fes, Fes or Marrakech')
# --- hero
rep('alt="The golden gates of the Royal Palace in Fes"','alt="Visit Fes: the golden gates of the Royal Palace"')
sub(r'<h1>.*?</h1>','<h1>Visit Fes<span class="script">Medina walks, day trips and desert tours</span></h1>')
sub(r'(<p style="max-width:640px[^>]*>).*?</p>',lambda m:m[1]+'Walk lanes where donkeys still carry the goods and coppersmiths work in the open. Climb to a terrace over the tannery, then finish with mint tea on a rooftop. We plan your days here with a private local guide.</p>')
sub(r'<b>Stay 2–3 days</b><small>.*?</small>','<b>2 to 3 days</b><small>The medina first, then a day trip.</small>')
sub(r'<b>Car-free medina</b><small>.*?</small>','<b>No cars inside</b><small>We pick you up at your riad or its gate.</small>')
sub(r'<b>Guide on day one</b><small>.*?</small>','<b>Guided walk</b><small>3 to 4 hours, only your group.</small>')
sub(r'<b>Best time to visit</b><small>.*?</small>','<b>Best months</b><small>March to May, September to November.</small>')
# --- intro
sub(r'(id="fs-intro-title">).*?</div>',lambda m:m[1]+'Is Fes Worth Visiting?</h2>\n      <p class="m-paras">'+S('Yes, if you want to see a Moroccan city that still works by hand.','In Fes el-Bali, the old walled city, tanners, weavers and coppersmiths share thousands of narrow lanes.','You also visit Fes for its carved madrasas and the Qaraouiyine, founded in 859.')+'</p>\n      <p class="m-paras fs-why2">'+S('It feels more traditional than Marrakech, and it takes more effort to find your way.','A local guide on the first morning solves that.','After it you know the main lanes, and the rest of your stay is easier.')+'</p>\n    </div>')
# --- medina
rep('id="fs-start-title">Fes Medina Guided Tour<','id="fs-start-title">See the Fes Medina with a Guide<')
rep('alt="The dye pits of the Chouara tannery seen from a terrace"','alt="Chouara tannery in the Fes medina, seen from a leather shop terrace"')
sub(r'(<div class="fs-start__body">\s*)<p class="m-paras">.*?</p>',lambda m:m[1]+'<p class="m-paras">'+S('Start here. In 3 to 4 hours your guide takes you from the palace doors down to the tannery, mostly downhill.','You can begin at 09:00 or 15:00. The morning is best for the dye pits.')+'</p>')
rep('We collect you at your riad gate, with no shop stops unless you ask.','No carpet shops and no sales talk on the way, unless you ask for a shop. We finish with mint tea on a rooftop.')
rep('>View the medina tour</a>\n        </div>','>See the medina walk</a>\n        </div>')
# --- desert
sub(r'id="fs-desert-title">.*?</div></div>',lambda m:'id="fs-desert-title">From Fes to the Sahara Desert</h2>\n        <p class="tg-lead m-paras">'+S('The dunes of Merzouga are about 470 km from Fes, 8 to 9 hours with stops.','The road is part of the trip: cedar forest with wild macaques, then the palm groves of the Ziz Valley.')+'</p>\n        <p class="tg-lead m-paras">'+S('You can return to Fes or continue to Marrakech, so you never drive the same road twice.','These three tours are the ones most travellers choose. Not sure? '+L('../contact.html','Tell us your dates')+' and we suggest one.')+'</p>\n      </div></div>')
rep('Heading south? The dunes on your first night, then finish in Marrakech.','Dunes on night one, then on to Marrakech.')
rep('More desert time: a full day around Erg Chebbi, then back to Fes.','A full day in the desert, then back to Fes.')
rep('Only two days free: one night in the dunes, with a long drive each way.','One night in the dunes when time is short.')
rep('alt="3-Day Fes to Marrakech Desert Tour"','alt="Desert camp in the dunes on the 3-day tour from Fes to Marrakech"')
rep('alt="3-Day Fes to Merzouga Desert Tour"','alt="Rissani market street, a stop on the 3-day tour from Fes to Merzouga"')
rep('alt="2-Day Fes to Merzouga Desert Tour"','alt="Camel ride in the Merzouga dunes on the 2-day tour from Fes"')
# --- trips
sub(r'(id="fs-trips-title">Day Trips from Fes</h2>\s*)<p class="tg-lead m-paras">.*?</p>',lambda m:m[1]+'<p class="tg-lead m-paras">'+S('Want one easy day out? Volubilis and Meknes have Roman mosaics and a second imperial city.','The Middle Atlas is cooler and good with children. Chefchaouen is the longest day, and the most photographed.','Each trip is private and starts at your riad or hotel.')+'</p>')
rep('>Guided Tour of the Fes Medina</h3>','>Fes Guided Tour of the Medina</h3>')
rep('>Fes to Chefchaouen Day Trip</h3>','>Chefchaouen Day Trip from Fes</h3>')
rep('about 11 hours','about 11.5 hours')
rep('New in Fes? Start here, with a guide.','The best first morning in the city.')
rep('Blue streets, but 3.5 hours each way.','The blue town, with 4 to 5 hours there.')
rep('History lovers. Uneven stones to walk.','Roman ruins, a holy town and Meknes.')
rep('Monkeys and cool air, few monuments.','Lake, cedar forest and wild macaques.')
rep('>Chouara Tannery terrace<','>Chouara tannery terrace<')
rep('alt="A medina alley in Fes with the minaret of the Bou Inania madrasa"','alt="Fes medina lane with the Bou Inania minaret above it"')
rep('alt="The blue steps of the Chefchaouen medina in the Rif Mountains"','alt="Blue steps in Chefchaouen, on a day trip from Fes"')
rep('alt="Volubilis, Moulay Idriss and Meknes day trip from Fes"','alt="Roman basilica of Volubilis, on a day trip from Fes"')
rep('alt="Middle Atlas day trip from Fes to Ifrane and the Azrou cedar forest"','alt="Dayet Aoua lake near Ifrane in the Middle Atlas"')
sub(r'<p class="sdh-note">Want a night.*?</p>','<p class="sdh-note">Chefchaouen in one day too long for you? Sleep there on our <a href="../tours/3-day-fes-chefchaouen-volubilis-tour.html">3-day tour from Fes</a>, or read the <a class="sdh-link" href="../destinations/chefchaouen.html">Chefchaouen guide</a>. You can also compare <a href="../tours/morocco-tours-from-fes.html">all our tours from Fes</a>.</p>')
# --- days
sub(r'<p class="fs-days__lead m-paras">.*?</p>','<p class="fs-days__lead m-paras">'+S('Plan two or three days.','One is enough for the main sights, but you will move fast. The second gives you time to go back to what you liked.')+'</p>')
def day(h,txt,links):
    a=''.join(L(u,x) for u,x in links)
    sub(r'(<h3>'+h+r'</h3>\s*)<p>.*?</p>(?=\s*</article>)',lambda m:m[1]+f'<p>{txt}<span class="fs-days__links">{a}</span></p>')
day('One Day','Take the guided walk in the morning and a slow lunch in the medina. Before sunset, drive up to the Marinid Tombs for the view.',[('../tours/fes-medina-guided-tour.html','Guided medina walk')])
day('Two Days','Medina on day one. On day two, visit Volubilis and Meknes, or stay for the Mellah, the museums and the gardens.',[('../tours/fes-volubilis-meknes-day-trip.html','Volubilis and Meknes')])
day('Three Days','Add the cedar forest or Chefchaouen to your two days. Short on time but want the Sahara? Use all three for Merzouga.',[('#day-trips','Day trips'),('../tours/3-day-fes-to-merzouga-desert-tour.html','3-day desert tour')])
day('Four Days or More','One day in the medina, then three to Marrakech across the desert. Or go north, through Chefchaouen to Tangier.',[('../tours/3-day-fes-to-marrakech-desert-tour.html','3 days to Marrakech'),('../tours/4-day-fes-to-tangier-via-chefchaouen.html','4 days to Tangier')])
# --- access
rep('How Are You Arriving in Fes?</h2>','Getting to Fes by Plane, Train or Car</h2>')
sub(r'(id="fs-get">.*?</h2>\s*)<p class="m-paras tg-lead">.*?</p>',lambda m:m[1]+'<p class="m-paras tg-lead">'+S('Fes has its own airport and a train station.','By car, the way in can be a tour of its own, over the desert or through the Rif Mountains.')+'</p>')
def acc(h,txt):
    sub(r'(<h3>'+h+r'</h3>\s*)<p>.*?</p>',lambda m:m[1]+f'<p>{txt}</p>')
acc('From Marrakech','The direct train takes about 7 hours. If you have three days, cross the Atlas and sleep at the dunes instead. You arrive in Fes on the third evening.')
acc('By Plane','Fes Saiss airport is about 15 km from the city, 20 to 35 minutes by car. Your driver waits with your name and takes you to the gate nearest your riad.')
acc('From Tangier','Coming off the ferry or a flight? Travel south in five days, with Chefchaouen on the way and Fes at the end.')
acc('By Train','The station is in the new town, outside the medina walls. Send us your train time and riad name, and we tell you what we can arrange.')
rep('>3-day desert tour</a></p>','>3 days from Marrakech</a></p>')
rep('>Fes airport transfer</a></p>','>Private airport transfer</a></p>')
rep('>5-day tour to Fes</a>','>5 days, Tangier to Fes</a>')
rep('>7-day northern tour</a>','>7 days in the north</a>')
rep('>Ask for a station pick-up<','>Ask about station pick-up<')
sub(r'aria-label="Route map: arriving in Fes[^"]*"','aria-label="Route map to Fes: by plane or train, from Marrakech through Merzouga, or from Tangier through Chefchaouen"',2)
# --- months
sub(r'id="fs-months-title">.*?</div></div>',lambda m:'id="fs-months-title">Fes Weather through the Year</h2><p class="m-paras tg-lead">'+S('Fes lies inland, so summers are hot and winter nights are cold.','Spring and autumn are the easiest for a long walk. In the other months, we change the start time.')+' '+L('../blog/best-time-to-visit-fes.html','More on the best time to visit')+'</p></div></div>')
sub(r'<tbody>.*?</tbody>',lambda m:'<tbody>\n'+'\n'.join(f'          <tr><th scope="row">{a}<small>{b}</small></th><td>{c}</td><td>{d}</td></tr>' for a,b,c,d in [
('March to May','Best time','20 to 27&nbsp;°C by day, 7 to 11&nbsp;°C at night.','Any start time works. Carry a jacket for the evening.'),
('June to August','Very hot','31 to 35&nbsp;°C, and higher in a heat wave.','Walk at 09:00, rest after lunch, go out again at dusk.'),
('September to November','Best time','30&nbsp;°C in September, 20&nbsp;°C by November.','Good for day trips too. Bring a raincoat in November.'),
('December to February','Cool and wet','16 to 17&nbsp;°C by day, 4 to 5&nbsp;°C at night.','Wear shoes that grip on wet stone. Ask your riad about heating.')])+'\n        </tbody>')
# --- sights
sub(r'(id="fs-todo-title">).*?</div>',lambda m:m[1]+'What to See in Fes</h2><p class="m-paras">'+S('After the guided walk, these are the places to add.','The <strong>Marinid Tombs</strong> look over the whole old city, best late in the day.','The <strong>Jnan Sbil gardens</strong> give you shade between two visits.')+'</p><p class="m-paras">'+S('The <strong>Nejjarine Museum</strong> shows woodwork in an old merchants’ inn.','The <strong>Al Batha Museum</strong> of Islamic arts opened again in 2025.','In the <strong>Mellah</strong>, the old Jewish quarter, look for the <strong>Ibn Danan Synagogue</strong>.')+'</p></div>')
rep('>Read the Fes Guide</a>','>Best Things to Do in Fes</a>')
# --- why
rep('id="fs-why">Why Visit Fes With Us<','id="fs-why">Why Plan Fes with Us<')
for h,x in {'Transparent Pricing':'You see the full price before you book. What we agree on is what you pay.',
'Always Private':'No group to wait for. The guide and the car are yours.',
'No Shop Stops':'We earn nothing from carpet or leather shops, so nobody hurries you into one.',
'Local Guides':'They greet the craftsmen by name and know which lane is quiet.',
'Free Cancellation':'Cancel up to 24 hours before and pay nothing.',
'Local Team 24/7':'A late train or a wrong gate? Send us a WhatsApp message, in English.'}.items(): acc(h,x)
# --- faq
F=[('Should we visit Fes or Marrakech first?','See Fes for crafts and a medina without cars. See Marrakech for palaces, gardens and evenings out. If you can, visit both: our '+L('../tours/3-day-fes-to-marrakech-desert-tour.html','3-day desert tour')+' links them, so either city can come first.'),
('Is it safe to visit Fes, also for women?','Most travellers have a good stay. What bothers people is unwanted attention and false guides, more so for women alone. Some lanes are dark at night, so ask your riad to have someone walk with you. Read your government’s travel advice too.'),
('Do I need a guide in the Fes medina?','Not always, but on a first visit it helps a lot. Phone maps lose the signal between high walls, and strangers offer to lead you for money. On our '+L('../tours/fes-medina-guided-tour.html','private medina tour')+' you learn one simple rule: uphill leads back to the Blue Gate.'),
('Can we see the tannery without buying leather?','Yes. The view is from a leather shop terrace, and you may leave with empty hands. If you buy nothing, a small tip for the shop is polite. Your guide goes up with you, so a sales talk stays short.'),
('What is open in Fes on a Friday?','The medina stays open, but many small shops close after about 13:00. Bou Inania Madrasa is usually closed that day. The tannery and Al-Attarine Madrasa can still be visited. Start at 09:00, or keep Friday for a day trip.'),
('How do we reach a riad inside the medina?','Cars stop at the gates. From there it is a walk, and the last lanes can be hard to find with bags. With our '+L('../tours/fes-airport-transfer.html','Fes airport transfer')+' a porter takes the luggage and we walk with you to the door.'),
('Can we see the Sahara from Fes?','Yes, but not in a day. Merzouga is 8 to 9 hours away with stops. Two days give you one night in the dunes, and three give you a full day there. Compare all eight '+L('../desert-tours-from-fes.html','desert tours from Fes')+'.'),
('What should we wear in Fes?','Closed shoes come first, because the lanes are steep and slippery after rain. Clothes that cover shoulders and knees draw less attention. From November to March, pack a warm layer for the evening.'),
('Can we visit Fes during Ramadan 2027?','Yes. It is expected from about 8 February to 9 March, depending on the moon. Our walks still run, and a morning start is best. Fewer cafés open by day, and monuments may close earlier.'),
('How do I book and pay?','Write to us with the form here or on WhatsApp, with your dates. You confirm with a 20–30% deposit by bank transfer. The rest is due on arrival, in cash (EUR, USD or MAD) or by card. Cancellation is free up to 24 hours before.')]
rep('id="fs-faq-title">Fes FAQ<','id="fs-faq-title">Fes Travel FAQ<')
m=re.search(r'<div class="hfaq__list">(.*?)\n        </div>\n        <div class="hdest__more',t,re.S)
ic=re.search(r'<span class="hfaq-item__ic">.*?</svg></span>',m[1],re.S)[0]
items=''.join(f'\n          <details class="hfaq-item"{" open" if i==0 else ""}>\n            <summary><h3>{q}</h3>{ic}</summary>\n            <div class="hfaq-item__a"><p>{a}</p></div>\n          </details>' for i,(q,a) in enumerate(F))
t=t[:m.start(1)]+items+t[m.end(1):]
plain=lambda x:html.unescape(re.sub('<[^>]+>','',x))
J=lambda d:'<script type="application/ld+json">'+json.dumps(d,ensure_ascii=False,separators=(',',':'))+'</script>'
faq=J({"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":plain(a)}} for q,a in F]})
bc=J({"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":i+1,"name":n,"item":B+u} for i,(n,u) in enumerate([('Home',''),('Destinations','destinations/index.html'),('Fes','destinations/fes.html')])]})
sub(r'<script type="application/ld\+json">\{"@context":"https://schema.org","@type":"FAQPage".*?</script>',faq+'\n'+bc)
rep('"name":"Things to do in Fes"','"name":"Private tours and day trips from Fes"')
rep('"name":"Guided Tour of the Fes Medina"','"name":"Fes Guided Tour of the Medina"')
rep('"name":"Fes to Chefchaouen Day Trip"','"name":"Chefchaouen Day Trip from Fes"')
# --- strip + banner
rep('Want Fes in a longer tour?</h2><p>Many of our desert and northern tours start or end in Fes; we add your medina days before or after the route.</p>','Add Fes to a Longer Morocco Tour</h2><p>Fes fits at the start or the end of a desert or northern route. Tell us how many nights you want here, and we build the rest around them.</p>')
rep('id="hcta-title">Plan Your Days in Fes<','id="hcta-title">Plan Your Visit to Fes<')
sub(r'<p class="hcta__sub">.*?</p>','<p class="hcta__sub">Send your dates and arrival time. We reply with a simple plan for the medina, the day trips and the road after.</p>')
rep('alt="The Roman basilica of Volubilis with the town of Moulay Idriss on the hill behind"','alt="Volubilis near Fes, with Moulay Idriss on the hill"')
rep('placeholder="How you arrive, your riad, what you’d like to see…"','placeholder="Arrival time, riad name, what you want to see…"')
# --- photos
for n in ['desert-camp-dunes','rissani-market-street','merzouga-camel-ride-dunes','fes-alley-bou-inania-minaret','chefchaouen-blue-steps','volubilis-basilica-moulay-idriss','dayet-aoua-lake-ifrane']:
    o=f'assets/images/{n}-card.webp'
    im=ImageOps.exif_transpose(Image.open(f'assets/images/{n}.jpg')).convert('RGB')
    if im.width>900: im=im.resize((900,round(im.height*900/im.width)),Image.LANCZOS)
    q=80
    while True:
        im.save(o,'WEBP',quality=q,method=6)
        if os.path.getsize(o)<=150*1024 or q<=50: break
        q-=5
    print(n,im.size,q,os.path.getsize(o)//1024,'KB')
    sub(rf'(<span class="htour__media"><img src="/assets/images/){n}\.jpg(" alt="[^"]*" )width="\d+" height="\d+"',lambda m:f'{m[1]}{n}-card.webp{m[2]}width="{im.width}" height="{im.height}"')
open(P,'w',encoding='utf-8',newline='').write(t.replace('\n','\r\n') if crlf else t)
