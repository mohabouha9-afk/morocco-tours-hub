# One-off copy pass for tours/2-day-fes-to-marrakech-desert-tour.html (2027-01-01). Never re-run.
import re,json,html,sys
from PIL import Image
sys.stdout.reconfigure(encoding='utf8')
F='tours/2-day-fes-to-marrakech-desert-tour.html'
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
def items(a,z,new):
    global s
    i=s.index(a); u=s.index('<li',i); j=s.index(z,u)
    old=re.findall(r'<li[^>]*><svg[^>]*>.*?</svg><span>',s[u:j],re.S); assert old,a
    s=s[:u]+''.join(old[min(k,len(old)-1)]+x+'</span></li>' for k,x in enumerate(new))+s[j:]
def lead(anchor,text):
    global s
    i=s.index(anchor); k=s.index('<p class="dt-lead">',i); j=s.index('</p>',k)
    s=s[:k]+'<p class="dt-lead">'+text+s[j:]
L=lambda f,t:f'<a href="{f}">{t}</a>'
P=lambda x:' '.join(f'<span>{y}</span>' for y in x)
def img(f,a,c=''):
    w,h=Image.open('assets/images/'+f).size
    return f'<img {c}src="/assets/images/{f}" alt="{a}" width="{w}" height="{h}" loading="lazy">'

# head
D='Fes to Marrakech desert tour in 2 days, private: cedar forest, Ziz Valley, a camel ride and one camp night in Merzouga, then Marrakech. From €235 pp.'
for k in('name="description"','property="og:description"','name="twitter:description"'):
    rx(f'<meta {k} content="[^"]*"',f'<meta {k} content="{D}"')
rx('<meta name="keywords" content="[^"]*">','<meta name="keywords" content="Fes to Marrakech desert tour 2 days, 2 day desert tour from Fes to Marrakech, 2 days tour from Fes to Marrakech, Fes to Marrakech via Merzouga, Erg Chebbi desert camp">')

# hero
rx('alt="Camel caravan on a golden dune ridge in Erg Chebbi[^"]*"','alt="Camels crossing an Erg Chebbi dune under small clouds, Fes to Marrakech desert tour in 2 days"')
rx(r'(?<=<span class="script">)The Sahara on the Way to Marrakech(?=</span>)','One Night in the Merzouga Dunes')

# overview
rx(r'(?<=id="dt-ov">).*?(?=</h2>)','Fes to Marrakech by the Sahara in 2 Days')
i=s.index('id="dt-ov"'); j=s.index('<p class="dt-route"',i); k=s.index('<p class="dt-lead">',i)
s=s[:k]+"""<p class="dt-lead">You have to get from Fes to Marrakech. Why not sleep in the Sahara on the way? This private Fes to Marrakech desert tour takes 2 days and takes you to Merzouga, by the high dunes of Erg Chebbi.</p>
        <p class="dt-lead">You ride a camel at sunset and have dinner by the fire. The next day we follow the kasbah road and cross the High Atlas. Your bags travel in your own car, and one driver-guide stays with you to Marrakech.</p>
        """+s[j:]
seq('<dl class="dt-glance">','</dl>',r'(</svg>)(<dt>.*?</dd>)(</div>)',[
 '<dt>Start &amp; end</dt><dd>Fes → Marrakech</dd>','<dt>Type</dt><dd>Private tour</dd>','<dt>Desert night</dt><dd><a href="#stay">Erg Chebbi camp</a></dd>',
 '<dt>Camel ride</dt><dd>45 min to 1 hour</dd>','<dt>Payment</dt><dd>Small deposit to book</dd>','<dt>Cancellation</dt><dd>Free up to 24 h before</dd>'])
rx(r'(?<=id="dt-hi">)Highlights(?=</h2>)','Tour Highlights')
hi=['Wild macaques in the cedar forest','The palm groves of the Ziz Valley','A camel ride in Erg Chebbi','Dinner and drums by the camp fire','Sunrise and sandboarding on the dunes','The oasis of Tinghir','Earth kasbahs in the Dades Valley','A photo stop at Aït Ben Haddou']
i=s.index('<div class="dt-card dt-high">'); u=s.index('<li',i); j=s.index('<li class="dt-high__more">',u)
one=re.match(r'<li><svg[^>]*>.*?</svg><span>',s[u:j],re.S)[0]
s=s[:u]+''.join(one+x+'</span></li>' for x in hi)+s[j:]

# gallery
rx(r'(?<=id="dt-ga">).*?(?=</h2>)','Photos: Ifrane, Ziz Valley, Merzouga and Aït Ben Haddou')
rx(r'<div class="dt-gal dt-gal--6">.*?</div>','<div class="dt-gal dt-gal--6">'+''.join('<figure>'+img(*x)+'</figure>' for x in [
 ('ifrane-alpine-houses.jpg','Steep red roofs in the mountain town of Ifrane'),
 ('barbary-macaque-cedar-forest-fig.webp','A Barbary macaque sitting on a rock in the cedar forest'),
 ('ziz-valley-palms-viewpoint-fig.webp','Palm groves filling the Ziz Valley, seen from the road above'),
 ('erg-chebbi-double-rainbow.jpg','A rainbow over the orange sand of Erg Chebbi'),
 ('desert-camp-night-dunes.jpg','The lights of a desert camp at night, between the dunes'),
 ('ait-ben-haddou-river-view.jpg','Aït Ben Haddou on its hill, seen from across the river')])+'</div>')

# itinerary
rx(r'(?<=id="dt-it">).*?(?=</h2>)','2-Day Itinerary from Fes to Marrakech')
days=[
 ['We pick you up in Fes at 07:30, or at 06:00 from October to March. The first stop is Ifrane, for a coffee between its red roofs. Then we walk a little in the cedar forest near Azrou, where wild macaques live.',
  'The land opens and the trees disappear. We have lunch in Midelt, a town known for its apples. After the next pass we stop above the Ziz Valley. Thousands of palms fill the bottom of the canyon.',
  'Beyond Erfoud you see the first line of dunes. In Merzouga you take a small bag and get on your camel. The ride ends at your camp, in the sand. Dinner is hot, and the drums start by the fire.'],
 ['We wake you before sunrise. Climb the dune behind the camp and watch the sand turn from grey to orange. Slide down on a sandboard, then have breakfast. You return to the car by camel or 4×4, and we leave at about 08:00.',
  'The road goes west to Tinghir, where earth houses stand above a long palm grove. We have lunch near Boumalne Dades. Then we follow the valley, past old kasbahs, and stop across the river from Aït Ben Haddou for photos.',
  'The last part is the High Atlas. We cross it by the Tizi n’Tichka pass, at 2,260 m, and take a tea break if you want one. We drop you at your hotel, or at the gate nearest your riad, between 20:00 and 21:00.']]
seq('<ol class="dt-prog','</ol>',r'(<p class="m-paras">)(.*?)(</p>)',[P(d) for d in days])
rx('About 10 hours on the road','10 to 11 hours on the road')

# included
rx(r'(?<=id="dt-in">).*?(?=</h2>)','What’s Included in the Tour')
items('dt-inc__box--yes"><h3>Included','</ul>',['Private A/C 4×4 or minivan ('+L('../index.html#fleet','see our fleet')+')','English-speaking driver-guide','Pick-up in Fes and drop-off in Marrakech','1 night in an Erg Chebbi camp','Dinner and breakfast at the camp','Camel ride and sandboard','Fuel'])
items('dt-inc__box--no"><h3>Not','</ul>',['Lunches and drinks','Tips','Travel insurance'])
items('dt-inc__box--info"><h3>Good to know','</ul>',['This is a suggestion: tell us what to change','Your suitcase stays in the car; pack a small bag for the camp','Take the front seat if mountain bends make you sick','Early start? Ask your riad for a breakfast box','From November to March, bring a warm jacket and a hat','Ifrane is high and cool: keep a jumper in the car'])
items('<h3>Costs on the way</h3>','</ul>',['<b>Lunch:</b> about €10–15 per person each day','<b>Tips:</b> up to you'])
rx('Fes to the Sahara and on to Marrakech, about 1,040 km in 2 days\\.','Fes to Merzouga, then Marrakech: about 1,020 km in 2 days.')
rx('"text":"About 1,040 km in 2 days","textM":"1,040 km"','"text":"About 1,020 km in 2 days","textM":"1,020 km"')

# stay
rx(r'(?<=id="dt-st">).*?(?=</h2>)','Desert Camp in Erg Chebbi, 1 Night')
lead('id="dt-st"','Your camp is in the dunes near Merzouga, and your tent has real beds. Choose the level of comfort you want:')
rx(r'Or similar, depending on availability\. Prefer another camp\? Tell us when you book\.','Or similar, depending on availability. Do you want a private bathroom or a heated tent? Ask us before you book, and we confirm which camp has it.')
items('dt-inc__box--yes"><h3>Great for','</ul>',['Trips that start in Fes and go on to Marrakech','Short holidays with one free night for the desert','People who enjoy a long road with a view'])
items('<h3>Think twice if','</ul>',[
 'Do long drives tire you? The '+L('3-day-fes-to-marrakech-desert-tour.html','3-day tour to Marrakech')+' adds a night in the Dades Valley',
 'Do you need to be back in Fes? Take the '+L('2-day-fes-to-merzouga-desert-tour.html','2-day Fes to Merzouga tour'),
 'Do you want a whole day by the dunes? The '+L('5-day-fes-to-marrakech-desert-tour.html','5-day tour')+' gives you one'])

# faq
rx(r'(?<=id="dt-fq">).*?(?=</h2>)','2-Day Fes to Marrakech Tour FAQ')
faq=[
('Are 2 days enough from Fes to Marrakech by the desert?','<p>Yes, if one night in the dunes is what you want. You spend most of both days on the road. If you only need to change cities, compare '+L('../blog/marrakech-to-fes-train-or-desert.html','the train and the desert road')+' first.</p>'),
('How many hours do we drive each day?','<p>Day 1 is about 460 km and 8 hours. Day 2 is about 560 km and 10 to 11 hours. Stops are extra. We plan a break every two hours or so, and you can ask for one at any time.</p>'),
('Do we reach the dunes before sunset in winter?','<p>Yes, on a normal day. In December the sun sets at about 17:20, so we leave Fes at 06:00. If the road is slow, a 4×4 takes you to the camp, and you ride your camel at sunrise.</p>'),
('Can we fly from Marrakech on the second evening?','<p>No, we arrive too late for that. Book your flight for the next day, and a hotel for that night. Do you want dinner in town? We can drop you at a restaurant.</p>'),
('Which places do we visit, and which do we only see?','<p>You get out in Ifrane, the cedar forest, the Ziz Valley viewpoint and Tinghir. We see Aït Ben Haddou from across the river. Walking up through it takes about an hour, and the 3-day tour has time for it.</p>'),
('What happens if snow closes the road?','<p>Snow can close the Middle Atlas road or the Tichka pass for some hours, sometimes days. We check before we leave. If one is closed, we change the route or the date with you. See '+L('../blog/tizi-n-tichka-pass-closed.html','what to do when the Tichka is closed')+'.</p>'),
('What is the camp like at night?','<p>It is quiet and very dark, so you see many stars. Winter nights can fall to about 3–5 °C, and summer evenings stay warm. Our '+L('../blog/best-time-to-visit-sahara-desert.html','guide to the best months')+' helps you choose a date.</p>'),
('How do I book and pay?','<ol class="dt-steps"><li><b>Tell us your date</b> and how many you are, by the form or on WhatsApp.</li><li><b>Pay a 20–30% deposit</b> by bank transfer. You pay the rest on arrival, in cash (EUR, USD or MAD) or by card.</li></ol><p>Cancellation is free up to 24 hours before the tour.</p>')]
a='<div class="hfaq__list dt-faq">'
seq(a,'</section>',r'(<summary><h3>)([^<]*)(</h3>)',[q for q,_ in faq])
seq(a,'</section>',r'(<div class="hfaq-item__a">)(.*?)(</div></details>)',[x for _,x in faq])

# custom
lead('id="dt-cu"','It is your car and your trip. These are the changes our guests can ask for:')
items('<ul class="dt-ticks dt-ticks--2">','</ul>',['A luxury camp','A 4×4 to the camp instead of the camel',L('merzouga-quad-biking.html','Quad biking')+' in the dunes (extra cost)','The same route from Marrakech to Fes','A '+L('fes-medina-guided-tour.html','guided walk in the Fes medina')+' the day before','A '+L('marrakech-hammam-experience.html','hammam in Marrakech')+' the day after'])

# similar tours, banner
seq('id="others"','</section>',r'(<p class="htour__desc">)([^<]*)(</p>)',['One more night, in the Dades Valley. You also walk in the Todra Gorge and inside Aït Ben Haddou.','Two nights by the dunes, then short days on the kasbah road to Marrakech.','The same night in the dunes, but you finish in Fes.'])
rx(r'(?<=<h2 id="hcta-title">).*?(?=</h2>)','Plan Your 2-Day Fes to Marrakech Tour')
rx(r'(?<=<p class="hcta__sub">).*?(?=</p>)','Tell us your date, your group size and the camp level you want. We send you a clear price.')
rx('<img class="hcta__bg"[^>]*>',img('dades-green-valley-kasbah-banner.webp','An earth kasbah above the green fields of the Dades Valley','class="hcta__bg" '))

# schema
txt=lambda h:re.sub(r'\s+([.,])',r'\1',re.sub(r'\s+',' ',html.unescape(re.sub('<[^>]+>','',re.sub('</(li|p)>',' ',h))))).strip()
def ld(m):
    j=json.loads(m.group(1)); t=j.get('@type')
    if t=='TouristTrip':
        j['description']=D
        names=['Ifrane and the Azrou cedar forest','Midelt and the Ziz Valley viewpoint','Camel ride and desert camp in Erg Chebbi (night 1)','Tinghir oasis and the Dades Valley','Aït Ben Haddou photo stop and the Tizi n’Tichka pass','Drop-off in Marrakech']
        assert len(j['itinerary']['itemListElement'])==len(names)
        for x,n in zip(j['itinerary']['itemListElement'],names): x['item']['name']=n
    elif t=='FAQPage': j['mainEntity']=[{'@type':'Question','name':q,'acceptedAnswer':{'@type':'Answer','text':txt(x)}} for q,x in faq]
    else: return m.group(0)
    return '<script type="application/ld+json">'+json.dumps(j,ensure_ascii=False,separators=(',',':'))+'</script>'
s=re.sub(r'<script type="application/ld\+json">(.*?)</script>',ld,s,flags=re.S)
m=open('sitemap.xml',encoding='utf8',newline='').read()
m,n=re.subn(r'(/2-day-fes-to-marrakech-desert-tour\.html</loc><lastmod>)[\d-]+',r'\g<1>2027-01-01',m); assert n==1
B='blog/flight-after-desert-tour.html'; b=open(B,encoding='utf8',newline='').read()
b,n=re.subn(r'(2 days, Fes to Marrakech</a></th><td>)19:00 to 20:00',r'\g<1>20:00 to 21:00',b); assert n==1
open(F,'w',encoding='utf8',newline='').write(s.replace('\n','\r\n') if crlf else s)
open('sitemap.xml','w',encoding='utf8',newline='').write(m)
open(B,'w',encoding='utf8',newline='').write(b); print('ok')
