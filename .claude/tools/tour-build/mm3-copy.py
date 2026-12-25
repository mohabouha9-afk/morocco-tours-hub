# One-off copy pass for tours/3-days-desert-tour-marrakech-to-merzouga.html (2026-12-24). Never re-run: text was shortened on the page after it.
import re,json,html,sys
from PIL import Image
sys.stdout.reconfigure(encoding='utf8')
F='tours/3-days-desert-tour-marrakech-to-merzouga.html'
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
    old=re.findall(r'(<li[^>]*><svg[^>]*>.*?</svg><span>).*?</span></li>',s[u:j],re.S); assert old,a
    s=s[:u]+''.join(old[min(k,len(old)-1)]+x+'</span></li>' for k,x in enumerate(new))+s[j:]
def lead(anchor,text):
    global s
    i=s.index(anchor); k=s.index('<p class="dt-lead">',i); j=s.index('</p>',k)
    s=s[:k]+'<p class="dt-lead">'+text+s[j:]
L=lambda f,t:f'<a href="{f}">{t}</a>'
P=lambda x:' '.join(f'<span>{y}</span>' for y in x)

# head
H='3-Day Desert Tour from Marrakech to Merzouga'
T=H+' | Private'
D='Private 3-day desert tour from Marrakech with your own driver-guide: Aït Ben Haddou, Todra Gorge, a sunset camel ride and a night in the dunes. From €340.'
rx('<title>.*?</title>',f'<title>{T}</title>')
for k in('property="og:title"','name="twitter:title"','name="description"','property="og:description"','name="twitter:description"'):
    rx(f'<meta {k} content="[^"]*"',f'<meta {k} content="{T if "title" in k else D}"')
rx('<meta name="keywords" content="[^"]*">','<meta name="keywords" content="3 day desert tour from Marrakech, private 3 day desert tour from Marrakech to Merzouga, 3 day Sahara desert tour from Marrakech, Marrakech desert tour 3 days">')

# hero
rx('alt="Camel caravan crossing the Merzouga dunes on a 3-day desert tour from Marrakech"','alt="Traveller watching a camel caravan in the Merzouga dunes on a 3-day desert tour from Marrakech"')
rx('<h1>.*?</h1>',f'<h1>{H}<span class="script">By Aït Ben Haddou and the Todra Gorge</span></h1>')

# overview
rx(r'(?<=id="dt-ov">).*?(?=</h2>)','Private 3-Day Sahara Tour from Marrakech')
i=s.index('id="dt-ov"'); j=s.index('<p class="dt-route"',i); k=s.index('<p class="dt-lead">',i)
s=s[:k]+'''<p class="dt-lead">Three days are enough to leave Marrakech, sleep in the Sahara and be back in your riad. On this private 3-day desert tour from Marrakech, you see Aït Ben Haddou on the first day. On the second you walk in the Todra Gorge, then ride a camel into the Merzouga dunes.</p>
        <p class="dt-lead">You watch the sun go down over Erg Chebbi, and come up again the next morning. Then we take you home by the palms of the Draa Valley. One driver-guide stays with you from start to finish, and nobody else shares your car.</p>
        '''+s[j:]
seq('<dl class="dt-glance">','</dl>',r'(</svg>)(<dt>.*?</dd>)(</div>)',[
 '<dt>Start &amp; end</dt><dd>Your Marrakech hotel</dd>','<dt>Type</dt><dd>Private tour</dd>','<dt>Accommodation</dt><dd><a href="#stay">Check below</a></dd>',
 '<dt>Camel ride</dt><dd>At sunset, to your camp</dd>','<dt>Payment</dt><dd>Small deposit to book</dd>','<dt>Cancellation</dt><dd>Free up to 24 h before</dd>'])
rx(r'(?<=id="dt-hi">)Highlights(?=</h2>)','Tour Highlights')
hi=['The mountain road over Tizi n’Tichka','Aït Ben Haddou, a UNESCO village of earth','Kasbahs and rose fields on the way to Dades','A riverside walk in the Todra Gorge','Sunset from the back of a camel','Music by the fire and a night in the dunes','Sunrise over Erg Chebbi','The palm groves of the Draa Valley']
i=s.index('<div class="dt-card dt-high">'); u=s.index('<li',i); j=s.index('<li class="dt-high__more">',u)
one=re.match(r'<li><svg[^>]*>.*?</svg><span>',s[u:j],re.S)[0]
s=s[:u]+''.join(one+x+'</span></li>' for x in hi)+s[j:]

# gallery
rx(r'(?<=id="dt-ga">).*?(?=</h2>)','Photos: Aït Ben Haddou, Dades, Tinghir and Erg Chebbi')
def fig(f,a):
    w,h=Image.open('assets/images/'+f).size
    return f'<figure><img src="/assets/images/{f}" alt="{a}" width="{w}" height="{h}" loading="lazy"></figure>'
rx(r'<div class="dt-gal dt-gal--6">.*?</div>','<div class="dt-gal dt-gal--6">'+''.join(fig(*x) for x in [
 ('ait-ben-haddou-dawn-river.jpg','View from the top of Aït Ben Haddou over the roofs and the river'),
 ('dades-gorge-winding-tarmac.jpg','Hairpin bends climbing the Dades Gorge'),
 ('tinghir-oasis-kasbahs.jpg','Earth houses above the palm grove of Tinghir'),
 ('merzouga-white-camel.jpg','A white camel in front of the orange dunes of Erg Chebbi'),
 ('desert-camp-night-dunes.jpg','A desert camp with its lamps lit after dark'),
 ('luxury-camp-bathtub.jpg','Bathtub with a desert view inside a luxury tent')])+'</div>')

# itinerary
rx(r'(?<=id="dt-it">).*?(?=</h2>)','Marrakech Desert Tour, 3-Day Itinerary')
days=[
 (['We meet at 08:00, at your hotel or at the gate closest to your riad. An hour later the city is gone and the road is climbing. At 2,260 m we stop on the Tizi n’Tichka pass, and you see the bends you have just driven.',
   'By midday we are at Aït Ben Haddou. This old village of red earth stands above the Ounila river, and you may know it from Gladiator. We walk up to the top together, then have lunch nearby.',
   'In the afternoon we pass Ouarzazate and the rose fields of Kelaat M’Gouna. Then the first cliffs of the Dades Valley appear. Dinner is at your hotel, and the only sound outside is the river.'],['6 to 7 hours on the road','Night: Dades Valley']),
 (['After breakfast the road follows the palm groves to Tinghir. Here we turn into the Todra Gorge. We walk on the flat ground beside the water, between two walls of rock. Put your hand in the stream: it is cold even in summer.',
   'We then cross the plains by Erfoud and Rissani. Around the last corner the dunes of Erg Chebbi rise from flat ground, higher than you expect. In Merzouga you take your small bag and meet your camel.',
   'The ride lasts 45 minutes to 1 hour, and we time it for sunset. Your tent is ready when you arrive. We eat together, listen to the drums and let the fire burn down. Then look up, because there are no street lamps here.'],['About 5 hours on the road','Night: desert camp']),
 (['We wake you while it is still dark. Climb the dune behind the camp and wait. The first light turns the sand pink, then gold. After breakfast a camel or a 4×4 brings you back to the car.',
   'Today we drive a new road to the west, by Alnif and its fossil shops. After Tazzarine come the date palms of the Draa Valley, and we stop for lunch on the way. Then we climb to Ouarzazate.',
   'In the evening we cross the High Atlas one last time. This is the longest day, so we stop often for coffee and photos. We leave you at the door of your hotel, or at the medina gate, between 19:00 and 20:00.'],['9 to 10 hours on the road'])]
seq('<ol class="dt-prog','</ol>',r'(<p class="m-paras">)(.*?)(</p>)',[P(d[0]) for d in days])
seq('<ol class="dt-prog','</ol>',r'(<li><svg[^>]*>(?:(?!</svg>).)*</svg><span>)([^<]*)(</span></li>)',[x for d in days for x in d[1]])

# included
rx(r'(?<=id="dt-in">).*?(?=</h2>)','What’s Included in the Tour')
items('dt-inc__box--yes"><h3>Included','</ul>',['Private A/C 4×4 or minivan ('+L('../index.html#fleet','see our fleet')+')','One English-speaking driver-guide for 3 days','Hotel pick-up and drop-off','1 hotel night in the Dades Valley','1 night in a desert camp, in your own tent','2 breakfasts and 2 dinners','Camel ride and sandboarding','Fuel'])
items('dt-inc__box--no"><h3>Not','</ul>',['Lunches and drinks','Entrance fees','Tips','Travel insurance'])
items('dt-inc__box--info"><h3>Good to know','</ul>',['Leave big suitcases at your Marrakech hotel, or keep them in our car','For the camp: a scarf against the sand, a torch and a warm layer','Shoes with grip help on the steps of Aït Ben Haddou','In summer the camels leave later, when the sand is cooler','If snow closes the Tichka road, we adapt the day with you','Take out cash in Marrakech: few places on this road take cards'])
items('<div class="dt-card dt-costs">','</ul>',['<b>Lunches:</b> about €10–15 each; you choose where','<b>Sites:</b> all the sites on this route are free','<b>Tips:</b> up to you'])
rx('<h3 class="dt-h3">Route Map: Marrakech to Merzouga and Back</h3>','<h3 class="dt-h3">Tour Map</h3>')
rx('About 1,150 km in three days: out by Aït Ben Haddou, Dades and Todra, back by the Draa Valley\\.','A loop of about 1,150 km: out by the Dades and Todra, home by the Draa Valley.')

# stay
rx(r'(?<=id="dt-st">).*?(?=</h2>)','Hotel in the Dades, Camp in Erg Chebbi')
lead('id="dt-st"','Night 1 is a hotel in the Dades Valley. Night 2 is a tent in the dunes, with a real bed. Choose the level you like:')
rx('Or similar, depending on availability\\. Prefer another hotel or camp\\? Tell us when you book\\.','Or similar, depending on availability. If you already have a favourite, send us its name.')
items('dt-inc__box--yes"><h3>Great for','</ul>',['A Marrakech holiday with 3 days to spare','Couples, families and friends who want their own car','People who want both sunset and sunrise in the dunes'])
items('<h3>Think twice if','</ul>',[
 'Is the last day too long for you? The '+L('4-day-marrakech-to-merzouga-desert-tour.html','4-day Merzouga tour')+' adds a night in Ouarzazate',
 'Going on to the north? The '+L('3-day-marrakech-to-fes-desert-tour.html','3-day tour to Fes')+' finishes there',
 'Travelling alone? The '+L('3-day-marrakech-merzouga-group-tour.html','3-day shared tour')+' splits the cost of the car'])

# faq
rx(r'(?<=id="dt-fq">).*?(?=</h2>)','3-Day Marrakech Desert Tour FAQ')
faq=[
('Are 3 days enough for the Sahara from Marrakech?','<p>Yes, for one evening and one morning in the dunes. You also see Aït Ben Haddou and the Todra Gorge. You will spend many hours in the car, so take 4 days if you want a slower trip. Our '+L('../blog/3-days-vs-4-days-marrakech-to-merzouga.html','3 vs 4 days guide')+' helps you choose.</p>'),
('How far is Merzouga from Marrakech, and how long do we drive?','<p>About 560 km by road. We take two days to get there: 6 to 7 hours on day 1 and about 5 hours on day 2. Day 3 is the full way back, 9 to 10 hours. See each stop in our '+L('../blog/marrakech-to-merzouga-route-guide.html','route guide')+'.</p>'),
('What time are we back, and can we fly that evening?','<p>We arrive between 19:00 and 20:00. Please do not book a flight that evening, because snow or traffic can slow us down. Sleep in Marrakech and fly the next day. If you must fly on the last day, ask us about the 4-day tour.</p>'),
('Do you stop at carpet or argan shops?','<p>Only if you ask. We do not plan shopping stops. If you want to see how a carpet is made, your driver-guide can take you, and you are free to leave without buying. Lunch works the same way: we suggest places, you decide.</p>'),
('How long is the camel ride, and can we skip it?','<p>It takes 45 minutes to 1 hour each way, at walking speed. If you prefer not to ride, a 4×4 drives you to the camp. You can also ride in the evening and take the 4×4 in the morning. Read our '+L('../blog/camel-trekking-in-merzouga.html','camel trekking guide')+' first.</p>'),
('What is the desert camp like, and is it cold?','<p>You have your own tent with a real bed and a private bathroom. Winter nights, from December to February, drop to about 3–5 °C and sometimes lower. The camp has blankets,. See '+L('../blog/sleeping-in-a-sahara-desert-camp.html','what a night in camp is like')+'.</p>'),
('I get car-sick. Is the mountain road a problem?','<p>The Tizi n’Tichka road has many bends, on day 1 and day 3. The front seat is yours, we drive slowly and we stop when you need air. Tell us before you leave. With children, our '+L('../blog/sahara-desert-with-kids.html','Sahara with kids guide')+' has more tips.</p>'),
('How do I book and pay?','<ol class="dt-steps"><li><b>Send us your dates</b> by the form or on WhatsApp.</li><li><b>Pay a 20–30% deposit</b> by bank transfer. You pay the rest on arrival, in cash (EUR, USD or MAD) or by card.</li></ol><p>Cancellation is free up to 24 hours before the tour.</p>')]
a='<div class="hfaq__list dt-faq">'; i=s.index(a)+len(a); j=s.index('</section>',i)
ds=re.findall(r'\s*<details class="hfaq-item".*?</details>',s[i:j],re.S); assert len(ds)==10
end=i+s[i:j].rindex('</details>')+10
s=s[:i]+''.join(ds[:8])+s[end:]
seq(a,'</section>',r'(<summary><h3>)([^<]*)(</h3>)',[q for q,_ in faq])
seq(a,'</section>',r'(<div class="hfaq-item__a">)(.*?)(</div></details>)',[x for _,x in faq])

# custom
lead('id="dt-cu"','You can add to this route or upgrade it. Popular choices with our 3-day guests:')
items('<ul class="dt-ticks dt-ticks--2">','</ul>',['A second night in Merzouga, for a full day in the dunes',
 L('merzouga-quad-biking.html','Quad biking')+' before the camel ride (extra cost)','A tent in a '+L('merzouga-luxury-desert-camp.html','luxury camp in Erg Chebbi'),
 L('merzouga-stargazing-night.html','Stargazing')+' with a telescope in the dunes','A '+L('marrakech-hammam-experience.html','Marrakech hammam')+' the day after you return','Child seats and special diets, on request'])

# booking box, similar tours, banner
rx(r'\n\s*<p class="dt-book__note dt-book__note--price">.*?</p>','')
card=re.search(r'<li><article class="htour"><a class="htour__link" href="4-day-marrakech-to-merzouga-desert-tour\.html">.*?</article></li>',open('tours/2-day-ouarzazate-to-merzouga-desert-tour.html',encoding='utf8').read().replace('\r\n','\n'),re.S)[0]
rx(r'<li><article class="htour"><a class="htour__link" href="4-day-marrakech-to-fes-desert-tour-via-merzouga\.html">.*?</article></li>',card)
seq('id="others"','</section>',r'(<p class="htour__desc">)([^<]*)(</p>)',['The same two nights, then north by the Ziz Valley and the cedar forest to Fes.','One more night on the way home, in Ouarzazate, and shorter days in the car.','A wilder desert in the far south: Zagora, M’Hamid and the dunes of Erg Chigaga.'])
rx(r'(?<=<h2 id="hcta-title">).*?(?=</h2>)','Book Your 3-Day Marrakech Desert Tour')
rx(r'(?<=<p class="hcta__sub">).*?(?=</p>)','Send us your dates and the number of travellers. We check the camp and answer with a clear price.')
rx('alt="Camel caravan crossing the Erg Chebbi dunes at sunset"','alt="Riders on camels crossing a dune under orange evening clouds"')

# schema
txt=lambda h:re.sub(r'\s+([.,])',r'\1',re.sub(r'\s+',' ',html.unescape(re.sub('<[^>]+>','',re.sub('</(li|p)>',' ',h))))).strip()
def ld(m):
    j=json.loads(m.group(1)); t=j.get('@type')
    if t=='TouristTrip':
        j['description']=D
        for x,n in zip(j['itinerary']['itemListElement'],['Tizi n’Tichka pass','Aït Ben Haddou','Dades Valley (night 1)','Todra Gorge','Erg Chebbi camel ride and desert camp in Merzouga (night 2)','Draa Valley and Ouarzazate']): x['item']['name']=n
    elif t=='FAQPage': j['mainEntity']=[{'@type':'Question','name':q,'acceptedAnswer':{'@type':'Answer','text':txt(a)}} for q,a in faq]
    else: return m.group(0)
    return '<script type="application/ld+json">'+json.dumps(j,ensure_ascii=False,separators=(',',':'))+'</script>'
s=re.sub(r'<script type="application/ld\+json">(.*?)</script>',ld,s,flags=re.S)
open(F,'w',encoding='utf8',newline='').write(s.replace('\n','\r\n') if crlf else s)
m=open('sitemap.xml',encoding='utf8',newline='').read()
m,n=re.subn(r'(/3-days-desert-tour-marrakech-to-merzouga\.html</loc><lastmod>)[\d-]+',r'\g<1>2026-12-24',m); assert n==1
open('sitemap.xml','w',encoding='utf8',newline='').write(m); print('ok')
