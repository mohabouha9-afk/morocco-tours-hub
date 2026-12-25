# One-off copy pass for tours/3-day-marrakech-to-fes-desert-tour.html (2026-12-24). Never re-run on the finished page.
import re,json,html,sys
from PIL import Image
sys.stdout.reconfigure(encoding='utf8')
F='tours/3-day-marrakech-to-fes-desert-tour.html'
s=open(F,encoding='utf8',newline='').read()
crlf='\r\n' in s; s=s.replace('\r\n','\n')
def rx(p,b,n0=1):
    global s
    s,n=re.subn(p,lambda m:b,s,flags=re.S); assert n==n0,(n,p[:90])
def seq(a,z,pat,new):
    global s
    i=s.index(a); j=s.index(z,i); it=iter(new)
    b,n=re.subn(pat,lambda m:m.group(1)+next(it)+m.group(3),s[i:j],flags=re.S); assert n==len(new),(n,len(new),a)
    s=s[:i]+b+s[j:]
L=lambda f,t:f'<a href="{f}">{t}</a>'
p=lambda t:f'<p>{t}</p>'
P=lambda x:' '.join(f'<span>{y}</span>' for y in x)
LI=r'(</svg><span>)((?:(?!</span></li>).)*)(</span></li>)'
H='3-Day Marrakech to Fes Desert Tour'
D='Private 3-day Marrakech to Fes desert tour with your own driver-guide: Dades Valley, Todra Gorge, a camel ride and a night in a Merzouga camp. From €340.'
for k in('name="description"','property="og:description"','name="twitter:description"'): rx(f'<meta {k} content="[^"]*"',f'<meta {k} content="{D}"')
rx('<meta name="keywords" content="[^"]*">','<meta name="keywords" content="3-day Marrakech to Fes desert tour, 3 day desert tour from Marrakech to Fes, 3 days tour from Marrakech to Fes, Marrakech to Fes desert trip, Marrakech to Fes Sahara tour">')
rx('alt="Red cliffs and green fields in the Dades Valley"','alt="Red cliffs above green fields in the Dades Valley, on the 3-day Marrakech to Fes desert tour"')
rx('<span class="script">Through the Sahara, on the Way to Fes</span>','<span class="script">With a Night in the Merzouga Dunes</span>')

# overview
rx(r'(?<=id="dt-ov">).*?(?=</h2>)','Private Sahara Tour from Marrakech to Fes')
i=s.index('id="dt-ov"'); j=s.index('<p class="dt-route"',i); k=s.index('<p class="dt-lead">',i)
s=s[:k]+'''<p class="dt-lead">Going from Marrakech to Fes? On this 3-day desert tour, the Sahara is on your way. You sleep one night in the Dades Valley and one night in a camp in the Merzouga dunes. A camel takes you there at sunset.</p>
        <p class="dt-lead">Every day brings a new road, and you never turn back. You start among the palms of Marrakech and finish at the gates of old Fes. It is only you, your driver-guide and your own car, so we stop where you like.</p>
        '''+s[j:]
rx(r'<dt>Driving</dt><dd>5 to 9 h a day</dd>','<dt>Vehicle</dt><dd>Private, with driver</dd>')
rx(r'(?<=id="dt-hi">)Highlights(?=</h2>)','Tour Highlights')
seq('<div class="dt-card dt-high">','</ul>',LI,['The High Atlas by the Tizi n’Tichka pass','The earth houses of Aït Ben Haddou','A walk between the cliffs of Todra','Camel ride to your camp in Erg Chebbi','Sunrise from the top of a dune','Ziz palms, cedars and wild macaques','And much more along the way'])

# gallery
rx(r'(?<=id="dt-ga">).*?(?=</h2>)','Photos: Aït Ben Haddou, Todra Gorge, Merzouga and Fes')
def fig(f,a):
    w,h=Image.open('assets/images/'+f).size
    return f'<figure><img src="/assets/images/{f}" alt="{a}" width="{w}" height="{h}" loading="lazy"></figure>'
rx(r'<div class="dt-gal dt-gal--6">.*?</div>','<div class="dt-gal dt-gal--6">'+''.join(fig(*x) for x in [
 ('ait-ben-haddou-river-crossing.jpg','Stepping stones across the river below Aït Ben Haddou'),
 ('dades-gorge-cliff-hotels.jpg','A red kasbah hotel under the cliffs of the Dades Gorge'),
 ('todra-gorge-sunset-sky.jpg','Orange evening clouds between the walls of the Todra Gorge'),
 ('sahara-caravan-ridge-golden.jpg','Riders on camels crossing a dune ridge under golden clouds'),
 ('desert-camp-dunes.jpg','Two rows of tents in a desert camp, with the Erg Chebbi dunes behind'),
 ('fes-medina-sunlit-lane.jpg','A narrow lane with yellow walls in the Fes medina')])+'</div>')

# itinerary
rx(r'(?<=id="dt-it">).*?(?=</h2>)','3-Day Desert Tour Itinerary, Marrakech to Fes')
days=[
 ['Your driver-guide is at your door in Marrakech at 08:00. We leave the city and climb into the High Atlas, past villages the same colour as the hills. At the Tizi n’Tichka pass you are 2,260 m high, so keep a jacket near you.',
  'On the other side the land is dry and golden. We cross the river to Aït Ben Haddou and walk up its narrow lanes. The view from the old granary at the top is worth the steps. Then we have lunch.',
  'After Ouarzazate the road follows one kasbah after another. We pass the Valley of Roses and arrive in the Dades Valley for dinner. Your hotel stands among red rocks.'],
 ['After breakfast we drive to the Todra Gorge. The cliffs come so close that the sun reaches the ground for only part of the day. We walk beside the stream, and you may see climbers high on the rock.',
  'Next come the palms of Tinghir, then wide, empty plains. We pass through Erfoud and Rissani. Soon there is a line of orange on the horizon. That is Erg Chebbi.',
  'In Merzouga you leave your suitcase in the car. The camels walk slowly for 45 minutes to 1 hour, and the evening light moves over the dunes. At the camp there is mint tea, a hot dinner and drums by the fire.'],
 ['We wake you before sunrise. Climb a dune, sit down and watch the light arrive. You can try sandboarding, then have breakfast. A camel or a 4×4 takes you back to the car.',
  'We drive north above the Ziz Valley, where a river of palms runs between bare cliffs. Lunch is in Midelt. The air gets cooler as we climb to the cedar forest near Azrou. Wild Barbary macaques live there, and we watch them without giving food.',
  'We take a last break in Ifrane, a town with pointed roofs and tidy gardens. From there it is about one hour down to Fes. We bring you to your hotel or riad at around 19:00.']]
seq('<ol class="dt-prog','</ol>',r'(<p class="m-paras">)(.*?)(</p>)',[P(d) for d in days])
rx('<span>About 5 hours on the road</span>','<span>5 to 6 hours on the road</span>')

# included
def cut(a,z,item,n):  # drop the extra items at the end of a list
    global s
    i=s.index(a); j=s.index(z,i); b=s[i:j]; m=list(re.finditer(item,b,flags=re.S)); assert len(m)>=n,(len(m),n)
    for x in reversed(m[n:]): b=b[:x.start()]+b[x.end():]
    s=s[:i]+b+s[j:]
cut('<div class="dt-card dt-costs">','</ul>',r'<li>.*?</li>',3)
rx(r'(?<=id="dt-in">).*?(?=</h2>)','What’s Included in the Tour')
seq('dt-inc__box--yes"><h3>Included','</ul>',LI,['Private 4×4 or minivan with A/C ('+L('../index.html#fleet','see our fleet')+')','The same English-speaking driver-guide for 3 days','Pick-up in Marrakech and drop-off in Fes','1 hotel night in the Dades Valley','1 night in a Merzouga desert camp','2 breakfasts and 2 dinners','Camel ride at sunset','Sandboarding at the camp','Fuel'])
seq('dt-inc__box--no"><h3>Not included','</ul>',LI,['Lunches and drinks','Entrance fees, if you add a museum or kasbah','Tips','Travel insurance'])
seq('dt-inc__box--info"><h3>Good to know','</ul>',LI,['Prepare your camp bag before day 2: warm layer, toothbrush, charger','Closed shoes are best for Aït Ben Haddou and the gorge','The Tichka road has many bends: the front seat is the easiest place','In winter it can snow on the Atlas and in Ifrane; we check the roads first','Bring cash from Marrakech for lunches and small stops','Keep your evening in Fes free on day 3'])
seq('<div class="dt-card dt-costs">','</ul>',LI,['<b>Lunches:</b> about €10–15 each; you choose where','<b>Sites:</b> all the sites on this route are free','<b>Tips:</b> up to you'])
rx('Marrakech to Fes by the Sahara, about 1,060 km in 3 days\\.','One way from Marrakech to Merzouga and Fes: about 1,060 km in 3 days.')

# stay
rx(r'(?<=id="dt-st">).*?(?=</h2>)','Dades Valley Hotel and Merzouga Desert Camp')
rx('We carefully select comfortable, authentic accommodation, .*?suits you:','The first night is in a hotel, the second in a tent with real beds. These are the places we use, in three comfort levels:')
rx('Or similar, depending on availability\\. Prefer another hotel or camp\\? Tell us when you book\\.','Or similar, depending on availability. You can also mix levels, such as a simple hotel and a luxury camp.')
seq('dt-inc__box--yes"><h3>Great for','</ul>',LI,['Travellers with 3 free days between Marrakech and Fes','A first night in the Sahara','People who enjoy the road as much as the stops'])
seq('<h3>Think twice if','</ul>',LI,['Want a full day in the dunes? The '+L('4-day-marrakech-to-fes-desert-tour-via-merzouga.html','4-day Marrakech to Fes tour')+' gives you one','Want a guide in Fes? The '+L('5-day-marrakech-to-fes-sahara-desert-tour.html','5-day Marrakech to Fes tour')+' includes a medina day','Flying home from Marrakech? The '+L('3-days-desert-tour-marrakech-to-merzouga.html','3-day Merzouga tour')+' returns there'])

# faq
rx(r'(?<=id="dt-fq">).*?(?=</h2>)','FAQ: 3 Days from Marrakech to Fes')
faq=[
('Are 3 days enough for the desert between Marrakech and Fes?',p('Yes, for one evening, one night and one sunrise in the dunes. You see the big sights on the road too. What you do not get is a free day in Merzouga. If you can add one, choose the '+L('4-day-marrakech-to-fes-desert-tour-via-merzouga.html','4-day tour')+'.')),
('How many hours do we drive each day?',p('Day 1 is 6 to 7 hours and day 2 is 5 to 6. Day 3 is the long one: about 465 km and 8 to 9 hours of driving. We cut it with the Ziz viewpoint, lunch in Midelt, the cedars and Ifrane. An extra night in Midelt or Ifrane makes it two short days.')),
('How long is the camel ride, and do we have to ride?',p('It takes 45 minutes to 1 hour, at walking pace, with a camel guide on foot. You do not have to ride. A 4×4 can take you to the camp instead. Tell us before the tour, so it is ready when you arrive.')),
('What happens to our suitcases?',p('They stay in the car, which goes with you all the way to Fes. You do not need to store anything in Marrakech. For the camp you only take a small bag with your things for one night.')),
('How cold are the nights in Dades and Merzouga?',p('From December to February they are cold, and in the desert it can get close to 0 °C. The camp gives you blankets. Bring a warm jacket, a hat and thick socks. In summer the nights are warm and the days are very hot, so bring a sun hat and drink often.')),
('Where do you drop us in Fes?',p('At your hotel, the train station or the airport. Cars cannot drive inside the old medina. If your riad is there, we stop at the nearest gate, and the riad can send someone for the bags. Please do not book a flight or train for the same evening.')),
('What is the price of a 3-day tour from Marrakech to Fes?',p('From €340 per person for 2 travellers in 3★ hotels. For 3–4 travellers it is €280 each, for 5–6 it is €245, and from 7 it is €220. If you travel alone, it is €610. The two nights, breakfasts, dinners, camel ride and fuel are in the price.')),
('How do I book and pay?','<ol class="dt-steps"><li><b>Tell us your dates</b> and the size of your group, by the form or on WhatsApp.</li><li><b>Pay a 20–30% deposit</b> by bank transfer. The rest is due on arrival, in cash (EUR, USD or MAD) or by card.</li></ol><p>Cancellation is free up to 24 hours before.</p>')]
cut('id="dt-fq"','</section>',r'\s*<details class="hfaq-item"[^>]*>.*?</details>',8)
seq('id="dt-fq"','</section>',r'(<summary><h3>)(.*?)(</h3>)',[q for q,_ in faq])
seq('id="dt-fq"','</section>',r'(<div class="hfaq-item__a">)(.*?)(</div></details>)',[x for _,x in faq])

# custom
i=s.index('id="dt-cu"'); k=s.index('<p class="dt-lead">',i); j=s.index('</p>',k)
s=s[:k]+'<p class="dt-lead">Do you have more time, or a special wish? These changes work well on this road:'+s[j:]
i=s.index('<li>',s.index('<ul class="dt-ticks dt-ticks--2">')); j=s.index('</li>',i)+5; s=s[:i]+s[i:j]+s[i:]  # five items on the old page, six now
seq('<ul class="dt-ticks dt-ticks--2">','</ul>',LI,['A night in Midelt or Ifrane before Fes','A better tent: see our '+L('merzouga-luxury-desert-camp.html','luxury camp in Merzouga'),L('merzouga-quad-biking.html','Quad biking in the dunes')+' (extra cost)','A free day in Fes, then '+L('3-day-fes-chefchaouen-volubilis-tour.html','3 days to Chefchaouen'),'A walk in the Dades Gorge before Todra','Child seats or a special diet, on request'])

# booking box, similar tours, banner
rx(r'\n\s*<p class="dt-book__note dt-book__note--price">[^\n]*?</p>','')
seq('id="others"','</ul>',r'(<p class="htour__desc">)(.*?)(</p>)',['The same gorge and the same dunes, but the road brings you back to Marrakech.','One more day in Merzouga: nomads, Khamlia music and a second evening by the dunes.','The slowest of the three. It ends with a guided day in the old medina of Fes.'])
rx('The 3-day route is a starting point: add days, swap stops or upgrade hotels\\.','Tell us your date and where you sleep in Marrakech and Fes. We take care of the road between them.')
rx('alt="Camel caravan crossing the Erg Chebbi dunes at sunset"','alt="A camel caravan on the dunes of Erg Chebbi in the evening light"')
names=['High Atlas and the Tizi n’Tichka pass','Aït Ben Haddou','Dades Valley (night 1)','Todra Gorge','Erg Chebbi camel ride and desert camp in Merzouga (night 2)','Ziz Valley, Midelt, Ifrane and Fes']

# schema
txt=lambda h:re.sub(r'\s+([.,])',r'\1',re.sub(r'\s+',' ',html.unescape(re.sub('<[^>]+>','',re.sub('</(li|p)>',' ',h))))).strip()
def ld(m):
    j=json.loads(m.group(1)); t=j.get('@type')
    if t=='TouristTrip':
        j['name']=H+' via Merzouga'; j['description']=D
        for x,n in zip(j['itinerary']['itemListElement'],names): x['item']['name']=n
    elif t=='FAQPage': j['mainEntity']=[{'@type':'Question','name':q,'acceptedAnswer':{'@type':'Answer','text':txt(a)}} for q,a in faq]
    else: return m.group(0)
    return '<script type="application/ld+json">'+json.dumps(j,ensure_ascii=False,separators=(',',':'))+'</script>'
s=re.sub(r'<script type="application/ld\+json">(.*?)</script>',ld,s,flags=re.S)
open(F,'w',encoding='utf8',newline='').write(s.replace('\n','\r\n') if crlf else s)
m=open('sitemap.xml',encoding='utf8',newline='').read()
m,n=re.subn(r'(tours/3-day-marrakech-to-fes-desert-tour\.html</loc><lastmod>)[\d-]+',r'\g<1>2026-12-24',m); assert n==1
open('sitemap.xml','w',encoding='utf8',newline='').write(m); print('ok')
