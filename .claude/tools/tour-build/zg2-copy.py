# One-off copy pass for tours/2-day-marrakech-to-zagora-desert-tour.html (2026-12-25). Never re-run.
import re,json,html,sys
from PIL import Image
sys.stdout.reconfigure(encoding='utf8')
F='tours/2-day-marrakech-to-zagora-desert-tour.html'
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
    "rewrite a list of <li><svg/><span>..</span></li>, any length, reusing each icon (the last one repeats)"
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

# head
H='2-Day Marrakech to Zagora Desert Tour'
T='2-Day Zagora Desert Tour from Marrakech | Private'
D='Private 2-day Zagora desert tour from Marrakech: walk Aït Ben Haddou, follow the Draa Valley, ride a camel at sunset and sleep in camp. From €235.'
for k in('name="description"','property="og:description"','name="twitter:description"'):
    rx(f'<meta {k} content="[^"]*"',f'<meta {k} content="{D}"')
rx('<meta name="keywords" content="[^"]*">','<meta name="keywords" content="2 day Zagora desert tour from Marrakech, Marrakech to Zagora desert, Zagora desert trip from Marrakech, Zagora desert camp, Zagora Draa Valley">')

# hero
rx('alt="Camels in the shade of an acacia on a stony desert plain"','alt="Camels under an acacia tree on the desert plain, 2-day Zagora desert tour from Marrakech"')
rx('<h1>.*?</h1>',f'<h1>{H}<span class="script">Draa Valley and Zagora Desert Camp</span></h1>')

# overview
rx(r'(?<=id="dt-ov">).*?(?=</h2>)','Marrakech to Zagora Desert Trip')
i=s.index('id="dt-ov"'); j=s.index('<p class="dt-route"',i); k=s.index('<p class="dt-lead">',i)
s=s[:k]+"""<p class="dt-lead">Two days are enough to cross the High Atlas and sleep in the desert. This private 2-day Zagora desert tour from Marrakech follows the Draa Valley. Palm groves and earth villages line the road, beside Morocco’s longest river.</p>
        <p class="dt-lead">On the way you walk through Aït Ben Haddou. In the evening you ride a camel at sunset, then eat by the fire at your camp. You have your own car and driver-guide, so we can stop wherever a view is worth it.</p>
        """+s[j:]
seq('<dl class="dt-glance">','</dl>',r'(</svg>)(<dt>.*?</dd>)(</div>)',[
 '<dt>Pick-up</dt><dd>Around 07:30, earlier in winter</dd>','<dt>Return</dt><dd>Day 2, early evening</dd>','<dt>Desert night</dt><dd><a href="#stay">Camp near Zagora</a></dd>',
 '<dt>Camel ride</dt><dd>At sunset</dd>','<dt>Payment</dt><dd>Small deposit to book</dd>','<dt>Cancellation</dt><dd>Free up to 24 h before</dd>'])
rx(r'(?<=id="dt-hi">)Highlights(?=</h2>)','Tour Highlights')
hi=['The mountain road over the Tizi n’Tichka','A walk to the top of Aït Ben Haddou','Palm groves and earth villages in the Draa Valley','A camel ride at sunset near Zagora','Dinner and drums around the camp fire','Sunrise over the desert plain','The Taourirt Kasbah or the film studios in Ouarzazate']
i=s.index('<div class="dt-card dt-high">'); u=s.index('<li',i); j=s.index('<li class="dt-high__more">',u)
one=re.match(r'<li><svg[^>]*>.*?</svg><span>',s[u:j],re.S)[0]
s=s[:u]+''.join(one+x+'</span></li>' for x in hi)+s[j:]

# gallery
rx(r'(?<=id="dt-ga">).*?(?=</h2>)','Photos: Aït Ben Haddou, Ouarzazate and the Desert')
def fig(f,a):
    w,h=Image.open('assets/images/'+f).size
    return f'<figure><img src="/assets/images/{f}" alt="{a}" width="{w}" height="{h}" loading="lazy"></figure>'
rx(r'<div class="dt-gal dt-gal--6">.*?</div>','<div class="dt-gal dt-gal--6">'+''.join(fig(*x) for x in [
 ('ait-ben-haddou-kasbah-walk.jpg','A lane between the clay walls of Aït Ben Haddou'),
 ('high-atlas-valley-aerial.webp','A green valley with villages in the High Atlas'),
 ('ait-ben-haddou-dawn-river.jpg','The roofs of Aït Ben Haddou, with the river and palm trees below'),
 ('desert-camel-acacia-tree.jpg','A camel beside a large acacia tree on the desert plain'),
 ('desert-camp-firepit-sunset.jpg','Seats around a fire pit at a desert camp, under an orange sky'),
 ('ouarzazate-kasbah.jpg','The red towers of a kasbah in Ouarzazate')])+'</div>')

# itinerary
rx(r'(?<=id="dt-it">).*?(?=</h2>)','2-Day Zagora Itinerary from Marrakech')
days=[
 ['We meet you at your hotel around 07:30, earlier in winter. If your riad is inside the medina, the driver waits at the nearest gate. The road winds up through Berber villages to the Tizi n’Tichka pass, at 2,260 m.',
  'At Aït Ben Haddou we walk up the lanes of the old clay ksar. From the top you look down on the river and its palms. We have lunch in Ouarzazate, then cross the Tizi n’Tinifift pass to Agdz.',
  'Here the Draa Valley begins. For almost two hours we drive beside palm groves and mud-brick kasbahs. Near Zagora your camel is ready for the sunset ride. Dinner comes next, with drums by the fire.'],
 ['Get up early for the sunrise. The plain is silent and the light changes every minute. We have breakfast at the camp and leave at around 08:00. The Draa palms look different in the morning sun, and there is time for mint tea.',
  'In Ouarzazate you choose one visit. The Taourirt Kasbah shows you how a powerful family lived. The film studios have old sets from desert films. Lunch is in town, at a place you like.',
  'Then we cross the High Atlas again, with a last photo stop at the pass. The road drops to the plain and the traffic of Marrakech returns. You are back at your hotel or riad in the early evening.']]
seq('<ol class="dt-prog','</ol>',r'(<p class="m-paras">)(.*?)(</p>)',[P(d) for d in days])

# included
rx(r'(?<=id="dt-in">).*?(?=</h2>)','What’s Included in the Tour')
items('dt-inc__box--yes"><h3>Included','</ul>',['Private A/C 4×4 or minivan ('+L('../index.html#fleet','see our fleet')+')','English-speaking driver-guide','Hotel pick-up and drop-off in Marrakech','1 night in a desert camp near Zagora','Dinner and breakfast at the camp','Camel ride at sunset','Fuel'])
items('dt-inc__box--no"><h3>Not','</ul>',['Lunches and drinks','Entrance fees','Tips','Travel insurance'])
items('dt-inc__box--info"><h3>Good to know','</ul>',['This is a suggestion: tell us what you want to change','Take the front seat if mountain bends make you sick','Bring a small overnight bag; suitcases stay in the car','Wear shoes with grip for the steps of Aït Ben Haddou','From November to February, pack a warm jacket and socks','In summer it can pass 40 °C: bring a hat and plenty of water'])
seq('<h3>Costs on the way</h3>','</ul>',r'(<li><svg[^>]*>(?:(?!</svg>).)*</svg><span>)(.*?)(</span></li>)',[
 '<b>Lunch:</b> about €10–15 per person each day','<b>Taourirt Kasbah:</b> a small ticket, if you visit','<b>Film studios:</b> an entrance ticket, if you prefer them','All other sites are free','<b>Tips:</b> up to you'])
rx('Marrakech to Zagora and back, about 720 km in 2 days\\.','Marrakech to Zagora and back by the Draa Valley, about 700 km in 2 days.')
rx('"text":"About 720 km in 2 days","textM":"720 km"','"text":"About 700 km in 2 days","textM":"700 km"')

# stay
rx(r'(?<=id="dt-st">).*?(?=</h2>)','Zagora Desert Camps')
lead('id="dt-st"','You sleep in a tent with a real bed, at a camp near Zagora. Comfort and bathrooms change from one camp to another, so choose the level you want:')
rx(r'Or similar, depending on availability\. Prefer another camp\? Tell us when you book\.','Or similar, depending on availability. Is a private bathroom important to you? Tell us, and we confirm it before you pay the deposit.')
items('dt-inc__box--yes"><h3>Great for','</ul>',['City breaks in Marrakech with two days free','Families who want a desert night and less driving','People who like palm valleys, kasbahs and quiet places'])
items('<h3>Think twice if','</ul>',[
 'Do you dream of tall orange dunes? The '+L('3-days-desert-tour-marrakech-to-merzouga.html','3-day Merzouga tour')+' takes you to Erg Chebbi',
 'Do you have only one day? The '+L('marrakech-agafay-desert-day-trip.html','Agafay day trip')+' is about 40 minutes from Marrakech',
 'Do you want wild dunes, far from any road? The '+L('3-day-marrakech-erg-chigaga-tour.html','3-day Erg Chigaga tour')+' goes there by 4×4'])

# faq
rx(r'(?<=id="dt-fq">).*?(?=</h2>)','FAQ: Zagora Desert Tour')
faq=[
('Is Zagora worth it for 2 days?','<p>Yes, if you enjoy the journey as much as the desert. You see the High Atlas, Aït Ben Haddou and the Draa Valley, then sleep in a camp. If high dunes matter most, read '+L('../blog/merzouga-or-zagora.html','Merzouga or Zagora')+' before you choose.</p>'),
('Is Zagora in the Sahara, and does it have dunes?','<p>Zagora is at the edge of the Sahara. Most of the land is open stone plain, with some low dunes. The best known are at Tinfou, about 28 km past the town. Our '+L('../destinations/erg-chigaga-zagora.html','Zagora and Erg Chigaga guide')+' explains the area.</p>'),
('How far is Zagora from Marrakech?','<p>It is about 360 km each way, or about 7 hours of driving. The stops at the pass, at Aït Ben Haddou and for lunch divide the day into short parts. You can ask for another break at any time.</p>'),
('Do we arrive before sunset in winter?','<p>That is the plan, so we start earlier in winter. In late December the sun sets at about 17:30. We send you the exact pick-up time on WhatsApp the day before. If the road is slow, we can move your camel ride to sunrise.</p>'),
('When are we back, and can I fly that evening?','<p>You are back in the early evening of day 2. Snow or traffic on the Tichka can delay us, so please book your flight for the next day. We can also arrange your '+L('marrakech-airport-transfer.html','airport transfer')+'.</p>'),
('How cold is the camp at night?','<p>In December and January the average night in Zagora is about 7–8 °C, and some nights are colder. The camp gives you blankets. Bring warm layers for dinner outside. In July the days reach about 40 °C, so spring and autumn are easier.</p>'),
('Is the tour good for children?','<p>Yes, because the drives are shorter than on a Merzouga trip. We stop often, and child seats are available on request. A child who is afraid of camels can go to the camp by car. Tell us the ages when you write.</p>'),
('How do I book and pay?','<ol class="dt-steps"><li><b>Send us your date</b> and the number of travellers, by the form or on WhatsApp.</li><li><b>Pay a 20–30% deposit</b> by bank transfer. You pay the rest on arrival, in cash (EUR, USD or MAD) or by card.</li></ol><p>Cancellation is free up to 24 hours before the tour.</p>')]
a='<div class="hfaq__list dt-faq">'; i=s.index(a)+len(a); j=s.index('</section>',i)
ds=re.findall(r'\s*<details class="hfaq-item".*?</details>',s[i:j],re.S); assert len(ds)==9
end=i+s[i:j].rindex('</details>')+10
last=ds[8]; s=s[:i]+''.join(ds[:7]+[last])+s[end:]
seq(a,'</section>',r'(<summary><h3>)([^<]*)(</h3>)',[q for q,_ in faq])
seq(a,'</section>',r'(<div class="hfaq-item__a">)(.*?)(</div></details>)',[x for _,x in faq])

# custom
lead('id="dt-cu"','This is your trip, so change what you like. These are the extras our guests can add:')
items('<ul class="dt-ticks dt-ticks--2">','</ul>',['A camp with more comfort','A second camel ride, at sunrise','A stop in Tamegroute for its green pottery and old library',L('marrakech-hot-air-balloon-ride.html','A hot air balloon flight')+' before or after the tour','A '+L('marrakech-medina-guided-tour.html','guided medina tour')+' in Marrakech','A '+L('marrakech-hammam-experience.html','hammam')+' when you are back in the city'])

# similar tours, banner
card=re.search(r'<li><article class="htour"><a class="htour__link" href="3-day-marrakech-erg-chigaga-tour\.html">.*?</article></li>',open('tours/2-day-ouarzazate-to-merzouga-desert-tour.html',encoding='utf8').read().replace('\r\n','\n'),re.S)[0]
rx(r'<li><article class="htour"><a class="htour__link" href="4-day-marrakech-erg-chigaga-tour\.html">.*?</article></li>',card)
seq('id="others"','</section>',r'(<p class="htour__desc">)([^<]*)(</p>)',['One more day, for the high dunes of Erg Chebbi, the Dades Valley and the Todra Gorge.','Also two days, with a longer drive and a night in the big Merzouga dunes.','The same Draa Valley road, then off-road by 4×4 to a camp in the wild dunes.'])
rx(r'(?<=<h2 id="hcta-title">).*?(?=</h2>)','Plan Your 2-Day Zagora Tour')
rx(r'(?<=<p class="hcta__sub">).*?(?=</p>)','Send us your date, your group size and the camp level you like. We answer with a clear price.')
w,h=Image.open('assets/images/ait-ben-haddou-village-hero.webp').size
rx('<img class="hcta__bg"[^>]*>',f'<img class="hcta__bg" src="/assets/images/ait-ben-haddou-village-hero.webp" alt="The clay houses of Aït Ben Haddou above palm trees" width="{w}" height="{h}" loading="lazy">')

# schema
txt=lambda h:re.sub(r'\s+([.,])',r'\1',re.sub(r'\s+',' ',html.unescape(re.sub('<[^>]+>','',re.sub('</(li|p)>',' ',h))))).strip()
def ld(m):
    j=json.loads(m.group(1)); t=j.get('@type')
    if t=='TouristTrip':
        j['description']=D
        names=['Tizi n’Tichka pass','Aït Ben Haddou','Draa Valley','Sunset camel ride and desert camp near Zagora (night 1)','Ouarzazate: Taourirt Kasbah or film studios','Back to Marrakech']
        assert len(j['itinerary']['itemListElement'])==len(names)
        for x,n in zip(j['itinerary']['itemListElement'],names): x['item']['name']=n
    elif t=='FAQPage': j['mainEntity']=[{'@type':'Question','name':q,'acceptedAnswer':{'@type':'Answer','text':txt(x)}} for q,x in faq]
    else: return m.group(0)
    return '<script type="application/ld+json">'+json.dumps(j,ensure_ascii=False,separators=(',',':'))+'</script>'
s=re.sub(r'<script type="application/ld\+json">(.*?)</script>',ld,s,flags=re.S)
m=open('sitemap.xml',encoding='utf8',newline='').read()
m,n=re.subn(r'(/2-day-marrakech-to-zagora-desert-tour\.html</loc><lastmod>)[\d-]+',r'\g<1>2026-12-25',m); assert n==1
open(F,'w',encoding='utf8',newline='').write(s.replace('\n','\r\n') if crlf else s)
open('sitemap.xml','w',encoding='utf8',newline='').write(m); print('ok')
