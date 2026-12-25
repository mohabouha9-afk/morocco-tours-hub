# One-off copy pass for tours/4-day-marrakech-to-merzouga-desert-tour.html (2026-12-24). Never re-run on the finished page.
# Small fixes were made on the page after this script.
import re,json,html,sys
from PIL import Image
sys.stdout.reconfigure(encoding='utf8')
F='tours/4-day-marrakech-to-merzouga-desert-tour.html'
s=open(F,encoding='utf8',newline='').read()
crlf='\r\n' in s; s=s.replace('\r\n','\n')
def rx(p,b,n0=1):
    global s
    s,n=re.subn(p,lambda m:b,s,flags=re.S); assert n==n0,(n,p[:90])
def seq(a,z,pat,new):
    "replace each match of pat (3 groups: before, text, after) between markers a and z, in order"
    global s
    i=s.index(a); j=s.index(z,i); it=iter(new)
    b,n=re.subn(pat,lambda m:m.group(1)+next(it)+m.group(3),s[i:j],flags=re.S); assert n==len(new),(n,len(new),a)
    s=s[:i]+b+s[j:]
L=lambda f,t:f'<a href="{f}">{t}</a>'
P=lambda x:' '.join(f'<span>{y}</span>' for y in x)
LI=r'(</svg><span>)((?:(?!</span></li>).)*)(</span></li>)'

# head
H='4-Day Desert Tour from Marrakech to Merzouga'
T=H+' | Private'
D='Private 4-day desert tour from Marrakech: the Dades Valley, Todra Gorge and a night in the Merzouga dunes, then back by the Draa Valley. From €485.'
rx('<title>.*?</title>',f'<title>{T}</title>')
for k in('property="og:title"','name="twitter:title"','name="description"','property="og:description"','name="twitter:description"'):
    rx(f'<meta {k} content="[^"]*"',f'<meta {k} content="{T if "title" in k else D}"')
rx('<meta name="keywords" content="[^"]*">','<meta name="keywords" content="4 day desert tour from Marrakech, Marrakech to Merzouga 4 days, 4 days Sahara desert tour from Marrakech, Marrakech to Merzouga itinerary, private desert tour">')

# hero
rx('alt="A camel caravan with travellers below the big dune of Erg Chebbi"','alt="Camel caravan below the great dune of Erg Chebbi on a 4-day desert tour from Marrakech"')
rx(r'(?<=<span class="sep">›</span><span>)4-Day Marrakech to Merzouga Desert Tour(?=</span></nav>)',H)
rx('<h1>.*?</h1>',f'<h1>{H}<span class="script">Back by the Draa Valley and Ouarzazate</span></h1>')

# overview
rx(r'(?<=id="dt-ov">).*?(?=</h2>)','4 Days from Marrakech to the Merzouga Desert')
i=s.index('id="dt-ov"'); j=s.index('<p class="dt-route"',i)
k=s.index('<p class="dt-lead">',i)
s=s[:k]+'''<p class="dt-lead">This private 4-day desert tour from Marrakech takes you to the Merzouga dunes and home again. You cross the High Atlas, sleep in the Dades Valley and walk into the Todra Gorge. On the second evening a camel carries you into Erg Chebbi, and your bed is in the dunes.</p>
        <p class="dt-lead">The way back shows you another side of the south. You pass the kasbahs of N’Kob, follow the palms of the Draa Valley and sleep in Ouarzazate. Your last morning is for Aït Ben Haddou. The car is only for you, with one local driver-guide for all four days.</p>
        '''+s[j:]
seq('<dl class="dt-glance">','</dl>',r'(</svg>)(<dt>.*?</dd>)(</div>)',[
 '<dt>Start &amp; end</dt><dd>Marrakech and back</dd>','<dt>Type</dt><dd>Private tour</dd>','<dt>Accommodation</dt><dd><a href="#stay">Check below</a></dd>',
 '<dt>Desert night</dt><dd>Camp in the dunes</dd>','<dt>Payment</dt><dd>Small deposit to book</dd>','<dt>Cancellation</dt><dd>Free up to 24 h before</dd>'])
rx(r'(?<=id="dt-hi">)Highlights(?=</h2>)','Tour Highlights')
seq('<div class="dt-card dt-high">','</ul>',LI,['High Atlas views from the Tizi n’Tichka','Skoura palm grove and the Valley of Roses','The Todra Gorge on foot','Camel ride at sunset in Erg Chebbi','A night in a Merzouga desert camp','Sunrise and sandboarding on the dunes','N’Kob kasbahs and Draa Valley palms','Aït Ben Haddou with your driver-guide','And much more along the way'])

# gallery
rx(r'(?<=id="dt-ga">)Gallery(?=</h2>)','Photos: Dades, Todra, Merzouga and Aït Ben Haddou')
def fig(f,a):
    w,h=Image.open('assets/images/'+f).size
    return f'<figure><img src="/assets/images/{f}" alt="{a}" width="{w}" height="{h}" loading="lazy"></figure>'
rx(r'<div class="dt-gal dt-gal--6">.*?</div>','<div class="dt-gal dt-gal--6">'+''.join(fig(*x) for x in [
 ('dades-road.jpg','The winding road up the Dades Gorge'),('todra-gorge-photographer.jpg','Taking photos between the high walls of the Todra Gorge'),
 ('erg-chebbi-dune-sunset-traveller.jpg','Sitting on the Erg Chebbi dunes in the last light of the day'),('desert-camp-night-dunes.jpg','Lit tents of a desert camp at night in the dunes'),
 ('desert-mesa.jpg','A flat-topped rock hill on the desert plain'),('ait-ben-haddou-terrace-tea.jpg','Mint tea on a terrace above the river at Aït Ben Haddou')])+'</div>')

# itinerary
rx(r'(?<=id="dt-it">).*?(?=</h2>)','Marrakech to Merzouga Itinerary, 4 Days')
days=[
 (['We pick you up around 08:00 and head for the mountains. The road climbs past Berber villages to the Tizi n’Tichka pass, at 2,260 m. We stop here so you can look back over the valleys.',
   'On the other side the land turns dry and red. We reach Ouarzazate, where you can visit the Taourirt Kasbah. Some rooms may be closed for restoration, and the outside alone is worth the stop.',
   'In the afternoon we cross the palm grove of Skoura and the Valley of Roses. If there is still light, we drive up the bends of the Dades Gorge. Then dinner, and a quiet night between red cliffs.'],['About 6 to 7 hours on the road','Night: Dades Valley']),
 (['After breakfast we drive to Tinghir and the Todra Gorge. The walls stand so close that you tip your head back to find the sky. We walk along the river and take our time.',
   'From there the land opens and flattens. We pass Erfoud, known for its fossils, and Rissani, an old caravan town. A little later the sand of Erg Chebbi fills the windscreen.',
   'You pack a small bag, leave the rest in the car and climb on your camel. The ride takes about 45 minutes to 1 hour, while the sun goes down. Dinner is at the camp, then drums by the fire.'],['About 5 hours on the road','Night: desert camp']),
 (['We wake you before the sun, and you climb the nearest dune. The sand is cold and the colours change every minute. Try a sandboard, have breakfast, then return to the car by camel or 4×4.',
   'We now drive west, on a road you have not seen yet. First comes Alnif, the village of trilobite fossils. Then the dark hills of the Jebel Saghro, and N’Kob with its earth kasbahs.',
   'After lunch we follow the Draa, Morocco’s longest river, past its date palms to Agdz. One more climb and we are in Ouarzazate by evening. Our <a class="sdh-link" href="../destinations/ouarzazate.html">Ouarzazate guide</a> has ideas for your night there.'],['About 6 to 7 hours on the road','Night: Ouarzazate']),
 (['Aït Ben Haddou is about 30 minutes away, so we arrive in the morning. Your driver-guide leads you up the earth lanes to the old granary. From the top you see the river, the palms and the whole ksar.',
   'We then follow the green Ounila Valley to Telouet, once the palace of the Glaoui family. Inside are painted cedar ceilings and tiled halls. We check first that it is open. If not, you get more time at Aït Ben Haddou.',
   'Last, we join the Tichka road and come down the other side of the Atlas. We reach Marrakech in the late afternoon and drop you at your hotel, your riad or the airport.'],['About 5 hours on the road'])]
seq('<ol class="dt-prog','</ol>',r'(<p class="m-paras">)(.*?)(</p>)',[P(d[0]) for d in days])
seq('<ol class="dt-prog','</ol>',r'(<li><svg[^>]*>(?:(?!</svg>).)*</svg><span>)([^<]*)(</span></li>)',[x for d in days for x in d[1]])

# included
rx(r'(?<=id="dt-in">).*?(?=</h2>)','What’s Included in the Tour')
seq('dt-inc__box--yes"><h3>Included','</ul>',LI,['Private A/C 4×4 or minivan ('+L('../index.html#fleet','see our fleet')+')','English-speaking local driver-guide','Hotel pick-up and drop-off in Marrakech','1 night in the Dades Valley','1 night in a Merzouga desert camp','1 night in Ouarzazate','3 breakfasts and 3 dinners','Camel ride and sandboarding','Fuel'])
seq('dt-inc__box--no"><h3>Not','</ul>',LI,['Lunches and drinks','Entrance fees','Tips','Travel insurance'])
seq('dt-inc__box--info"><h3>Good to know','</ul>',LI,['Riad in the medina? We meet you at the nearest gate','Car-sick on bends? The front seat is yours','Pack one small bag for the camp night','Bring a warm layer from November to March','Snow can close the Tichka for a while in winter; we then adapt the day with you','Take cash in MAD: few places in the south accept cards'])
seq('<div class="dt-card dt-costs">','</ul>',LI,['<b>Lunches:</b> about €10–15 each; you choose where','<b>Taourirt Kasbah:</b> small fee, if you go in','<b>Telouet Kasbah:</b> small fee, when it is open','<b>All other sites are free</b>','<b>Tips:</b> up to you'])
rx('Marrakech to the Sahara and back, about 1,160 km in 4 days\\.','Marrakech to Merzouga and back, about 1,160 km in 4 days.')

# stay
rx(r'(?<=id="dt-st">).*?(?=</h2>)','Hotels in Dades and Ouarzazate, Camp in Merzouga')
i=s.index('id="dt-st"'); k=s.index('<p class="dt-lead">',i); j=s.index('</p>',k)
s=s[:k]+'<p class="dt-lead">You sleep in three places: a valley hotel, a tent in the dunes and a hotel in Ouarzazate. Pick one level for the whole tour, or mix them:'+s[j:]
rx('Or similar, depending on availability\\. Prefer another hotel or camp\\? Tell us when you book\\.','Or similar, depending on availability. Have another hotel in mind? Tell us and we ask for it.')
seq('<div class="dt-inc dt-fit">','</div></div>\n',LI,['Trips that start and end with a Marrakech flight','Families who want the long drive home split in two','A first visit to the south: dunes, gorges and kasbahs',
 'Only 3 days free? The '+L('3-days-desert-tour-marrakech-to-merzouga.html','3-day private desert tour')+' still has the camp night',
 'Want a full day in the dunes? The '+L('4-day-marrakech-to-fes-desert-tour-via-merzouga.html','4-day tour to Fes')+' stays 2 nights in Merzouga',
 'Alone or on a budget? On the '+L('3-day-marrakech-merzouga-group-tour.html','3-day shared tour')+' you pay for one seat only'])

# faq
rx(r'(?<=id="dt-fq">).*?(?=</h2>)','FAQ: Marrakech Desert Tour, 4 Days')
faq=[
('Should we choose 3 or 4 days?','<p>Take four if you have them. The 3-day tour returns from Merzouga in one long day, 9 to 10 hours. Here you stop for the night in Ouarzazate, so you also have a calm morning at Aït Ben Haddou. Our '+L('../blog/3-days-vs-4-days-marrakech-to-merzouga.html','3 or 4 days guide')+' compares both.</p>'),
('How long is the drive each day?','<p>Days 1 and 3 are the longer ones, about 6 to 7 hours each. Days 2 and 4 are about 5 hours. The time is split by visits, lunch and photo stops. The car is private, so we also stop when you ask.</p>'),
('Do we come back by the same road?','<p>Mostly not. You go out by Skoura, the Dades and the Todra Gorge. You return by Alnif, N’Kob, the Draa Valley and Telouet. Only the Tichka mountain road and short stretches near Ouarzazate and Merzouga are repeated.</p>'),
('How cold is the desert camp at night?','<p>From December to February it can drop to about 3–5 °C. The camp gives you blankets. Bring a warm jacket, a hat and thick socks. From March to May and in October and November the nights are milder. See '+L('../blog/best-time-to-visit-sahara-desert.html','the best time for the Sahara')+'.</p>'),
('Can we skip the camel ride?','<p>Yes. A 4×4 takes you to the camp and you still see the sunset from the dunes. Some of you can ride while the others drive. Tell us when you book, so the camp is ready for you.</p>'),
('Is the Telouet Kasbah open to visitors?','<p>Not always. It suffered in the 2023 earthquake, and recent visitors report different things. We check before we set off. If it is closed, you keep the Ounila Valley drive and get more time at Aït Ben Haddou.</p>'),
('What time are we back in Marrakech?','<p>In the late afternoon on day 4. We can drop you at the airport for an evening flight. Is your flight earlier? We leave Ouarzazate sooner and skip Telouet. Send us your flight time when you book.</p>'),
('How do I book and pay?','<ol class="dt-steps"><li><b>Send your request</b> with the form or on WhatsApp.</li><li><b>Pay a 20–30% deposit</b> by bank transfer to confirm. The rest is paid on arrival, in cash (EUR, USD or MAD) or by card.</li></ol><p>Cancellation is free up to 24 hours before the tour.</p>')]
a='<div class="hfaq__list dt-faq">'
seq(a,'</section>',r'(<summary><h3>)([^<]*)(</h3>)',[q for q,_ in faq])
seq(a,'</section>',r'(<div class="hfaq-item__a">)(.*?)(</div></details>)',[x for _,x in faq])

# custom
i=s.index('id="dt-cu"'); k=s.index('<p class="dt-lead">',i); j=s.index('</p>',k)
s=s[:k]+'<p class="dt-lead">Add something, or swap a night. Tell us in your message and we plan it with you.'+s[j:]
seq('<ul class="dt-ticks dt-ticks--2">','</ul>',LI,['A private tent in a '+L('merzouga-luxury-desert-camp.html','luxury desert camp'),
 L('merzouga-quad-biking.html','Quad biking')+' or a '+L('merzouga-buggy-tour.html','buggy ride')+' in Erg Chebbi (extra cost)','Night 3 beside Aït Ben Haddou, not in Ouarzazate',
 'A '+L('marrakech-medina-guided-tour.html','medina tour')+' before you leave Marrakech','A '+L('marrakech-hammam-experience.html','hammam')+' when you are back from the desert','Child seats and special diets, on request'])

# booking box, similar tours, banner
rx(r'\n\s*<p class="dt-book__note dt-book__note--price">.*?</p>','')
i=s.index('class="section dt-others') if 'class="section dt-others' in s else s.index('id="others"')
def one(old,new):
    global s
    j=s.index(old,i); s=s[:j]+new+s[j+len(old):]
one('Private 3-day desert tour from Marrakech to the Merzouga dunes and back: Aït Ben Haddou, the Dades Valley, the Todra Gorge, a sunset camel ride and a night in a desert camp.','One day shorter: the Dades Valley, a night in the dunes, then home in one day.')
one('Explore Morocco on a 4-day private Marrakech to Fes desert tour via Aït Ben Haddou, Dades, Todra Gorge, Merzouga Sahara, Ziz Valley and Ifrane.','Two nights in Merzouga, then north by the Ziz Valley to end in Fes.')
one('Explore the deep Sahara on a 4-day private Marrakech to Erg Chigaga tour via Aït Ben Haddou, Zagora, Tamegroute, M’Hamid, Iriqui and Ouarzazate.','Another desert: Zagora, M’Hamid and the remote dunes of Erg Chigaga.')
rx('The 4-day route is a starting point: add days, swap stops or upgrade hotels\\.','The 4-day route is a starting point. Add a day, change a stop or choose another hotel.')
rx('alt="Camel caravan crossing the Erg Chebbi dunes at sunset"','alt="Camels walking along a dune in Erg Chebbi at sunset"')

# schema
txt=lambda h:re.sub(r'\s+([.,])',r'\1',re.sub(r'\s+',' ',html.unescape(re.sub('<[^>]+>','',re.sub('</(li|p)>',' ',h))))).strip()
def ld(m):
    j=json.loads(m.group(1)); t=j.get('@type')
    if t=='TouristTrip':
        j['name']=H; j['description']=D
        for x,n in zip(j['itinerary']['itemListElement'],['Tizi n’Tichka pass, Ouarzazate and Skoura','Dades Valley (night 1)','Todra Gorge, Erfoud and Rissani','Erg Chebbi camel ride and Merzouga desert camp (night 2)','Alnif, N’Kob and the Draa Valley','Ouarzazate (night 3)','Aït Ben Haddou, Ounila Valley and Telouet']): x['item']['name']=n
    elif t=='FAQPage': j['mainEntity']=[{'@type':'Question','name':q,'acceptedAnswer':{'@type':'Answer','text':txt(a)}} for q,a in faq]
    elif t=='BreadcrumbList': j['itemListElement'][2]['name']=H
    else: return m.group(0)
    return '<script type="application/ld+json">'+json.dumps(j,ensure_ascii=False,separators=(',',':'))+'</script>'
s=re.sub(r'<script type="application/ld\+json">(.*?)</script>',ld,s,flags=re.S)
open(F,'w',encoding='utf8',newline='').write(s.replace('\n','\r\n') if crlf else s)
m=open('sitemap.xml',encoding='utf8',newline='').read()
m,n=re.subn(r'(4-day-marrakech-to-merzouga-desert-tour\.html</loc><lastmod>)[\d-]+',r'\g<1>2026-12-24',m); assert n==1
open('sitemap.xml','w',encoding='utf8',newline='').write(m); print('ok')
