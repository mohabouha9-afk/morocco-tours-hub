# One-off copy pass for tours/4-day-fes-desert-tour.html (2026-12-24). Never re-run on the finished page.
import re,json,html,sys
from PIL import Image
sys.stdout.reconfigure(encoding='utf8')
F='tours/4-day-fes-desert-tour.html'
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
H='4-Day Fes Desert Tour'
D='Private 4-day Fes desert tour to Merzouga and back: a camel ride, a night in camp, a full day at the dunes and the Todra Gorge. From €485.'
for k in('name="description"','property="og:description"','name="twitter:description"'): rx(f'<meta {k} content="[^"]*"',f'<meta {k} content="{D}"')
rx('<meta name="keywords" content="[^"]*">','<meta name="keywords" content="4-day Fes desert tour, 4 days tour from Fes, desert tour from Fes to Merzouga, Fes Sahara tour, Fes to Merzouga and back, Todra Gorge from Fes">')
rx('<img src="/assets/images/sahara-fossils-guide.jpg" alt=""','<img src="/assets/images/todra-gorge-bridge.webp" alt="Red cliffs of the Todra Gorge on the 4-day Fes desert tour"')
s=s.replace('images/sahara-fossils-guide.jpg','images/todra-gorge-bridge.webp')

# overview
rx(r'(?<=id="dt-ov">).*?(?=</h2>)','4 Days Tour from Fes to the Sahara and Back')
i=s.index('id="dt-ov"'); j=s.index('<p class="dt-route"',i); k=s.index('<p class="dt-lead">',i)
s=s[:k]+'''<p class="dt-lead">This 4-day Fes desert tour starts and ends at your door in Fes. We cross the cedar forest and follow the Ziz palms down to Merzouga. You ride a camel at sunset, sleep in a desert camp and wake up among the dunes of Erg Chebbi.</p>
        <p class="dt-lead">The second day has no long road, only the desert and its people. Then we come home a different way, by the market town of Rissani and a night at the Todra Gorge. It is a private tour, with one car and one driver-guide just for you.</p>
        '''+s[j:]
rx(r'(?<=id="dt-hi">)Highlights(?=</h2>)','Tour Highlights')
seq('<div class="dt-card dt-high">','</ul>',LI,['Ifrane and the cedar forest near Azrou','Palm groves of the Ziz Valley','Camel ride at sunset in Erg Chebbi','One night in a desert camp','4×4 day with nomads and Gnawa music','The old souk of Rissani','A fossil workshop in Erfoud','A night at the Todra Gorge','And much more along the way'])

# gallery
rx(r'(?<=id="dt-ga">).*?(?=</h2>)','Photos: Middle Atlas, Erg Chebbi and Todra Gorge')
def fig(f,a):
    w,h=Image.open('assets/images/'+f).size
    return f'<figure><img src="/assets/images/{f}" alt="{a}" width="{w}" height="{h}" loading="lazy"></figure>'
rx(r'<div class="dt-gal dt-gal--6">.*?</div>','<div class="dt-gal dt-gal--6">'+''.join(fig(*x) for x in [
 ('ifrane-alpine-houses.jpg','Houses with steep tiled roofs in Ifrane, in the Middle Atlas'),
 ('merzouga-caravan-sunset.jpg','Two camel caravans crossing the orange dunes of Merzouga'),
 ('luxury-camp-aerial.webp','White tents of a desert camp between the dunes, seen from above'),
 ('merzouga-transfer-4x4-dunes.jpg','A white 4×4 on top of a dune near Merzouga'),
 ('rissani-spice-market.jpg','Spices for sale at the market in Rissani'),
 ('todra-gorge-river.jpg','The shallow river between the cliffs of the Todra Gorge')])+'</div>')

# itinerary
rx(r'(?<=id="dt-it">).*?(?=</h2>)','Fes to Merzouga and Todra Gorge Itinerary, 4 Days')
days=[
 ['We pick you up in Fes at 07:30. An hour later we are in Ifrane, a mountain town with clean streets and pointed roofs. In the cedar forest near Azrou we look for Barbary macaques. They are wild, so we watch and do not feed them.',
  'We have lunch in Midelt. Then the green hills end and the Ziz Valley begins, with a long line of palms between bare cliffs.',
  'We reach Merzouga in the late afternoon. Your camel is waiting, and the ride into Erg Chebbi takes 45 minutes to 1 hour. Dinner is in camp, with drums by the fire.'],
 ['Climb the dune behind the camp before sunrise. It is quiet, and the sand is still cold under your feet. After breakfast there is time to try sandboarding.',
  'Then we go around the dunes by 4×4. A nomad family welcomes us with tea in their tent. In the village of Khamlia we sit down to listen to Gnawa music. We also cross the black desert, a flat plain covered in dark stones.',
  'We are back before the evening, so you can walk on the dunes again. Sleep in a hotel at the edge of the sand, or ask us for another night in camp.'],
 ['We leave Merzouga at 08:00 for Rissani. We walk through its old souk, where farmers still park their donkeys on market days. In Erfoud we see how craftsmen cut and polish stone full of fossils.',
  'The road then runs west over open desert, with the High Atlas on the horizon. We stop for lunch on the way. Near Tinghir, thousands of palms appear below the road.',
  'We enter the Todra Gorge late in the day, when it is calmer. You walk on flat ground beside the river, with red cliffs on both sides. Dinner and your bed are close by.'],
 ['Take a last look at the gorge in the morning, before the day visitors arrive. After breakfast we drive east along the foot of the High Atlas, through small oasis towns, to Errachidia.',
  'Here we join the road north. We pass the Ziz gorges again and stop for lunch in Midelt, below the peaks of Jebel Ayachi.',
  'The land turns green as we climb back to the cedars. We take a coffee break in Ifrane, then drive the last hour down to Fes. You arrive at around 19:00, at your riad, your hotel, the train station or the airport.']]
seq('<ol class="dt-prog','</ol>',r'(<p class="m-paras">)(.*?)(</p>)',[P(d) for d in days])
rx('<h3>A full day around Merzouga</h3>','<h3>Merzouga by 4×4: nomads, Khamlia and the black desert</h3>')
rx('<h3>Todra Gorge → Errachidia → Midelt → Ifrane → Fes</h3>','<h3>Todra Gorge → Errachidia → Midelt → Ifrane → Fes</h3>')
rx('<span>About 8 hours on the road</span>','<span>8 to 9 hours on the road</span>')
rx('<span>About 4 hours on the road</span>','<span>4 to 5 hours on the road</span>')
i=s.index('<span class="dt-prog__t">Day 4'); s=s[:i]+s[i:].replace('<span>8 to 9 hours on the road</span>','<span>About 9 hours on the road</span>',1)

# included
rx(r'(?<=id="dt-in">).*?(?=</h2>)','What’s Included in the Tour')
seq('dt-inc__box--yes"><h3>Included','</ul>',LI,['Private air-conditioned 4×4 or minivan ('+L('../index.html#fleet','see our fleet')+')','One English-speaking driver-guide for the whole tour','Hotel pick-up and drop-off in Fes','1 night in a desert camp','1 night in Merzouga (hotel or camp)','1 night at the Todra Gorge','Breakfast and dinner, 3 of each','Camel ride at sunset and sandboarding','4×4 day around the dunes','Fuel'])
seq('dt-inc__box--no"><h3>Not included','</ul>',LI,['Lunches and drinks','Tips','Travel insurance','Quad biking (on request)'])
seq('dt-inc__box--info"><h3>Good to know','</ul>',LI,['Pack one small bag for the camp; the rest stays in the car','The Middle Atlas has many bends: sit in front if you get car-sick','Ifrane is cold in winter and the desert is cold at night: bring layers','Rissani is busiest on Sunday, Tuesday and Thursday','Take cash from Fes; card machines are rare on this route'])
seq('<div class="dt-card dt-costs">','</ul>',LI,['<b>Lunches:</b> about €10–15 each; you choose where','<b>Sites:</b> all the sites on this route are free','<b>Tips:</b> up to you, also for the musicians in Khamlia'])
rx('Fes to the Sahara and back, about 1,200 km in 4 days\\.','The loop from Fes to Merzouga, Todra and back: about 1,200 km in 4 days.')

# stay
rx(r'(?<=id="dt-st">).*?(?=</h2>)','Hotels and Desert Camp in Merzouga and Todra')
rx('Three nights, three styles of stay: .*?suits you:','You spend the first night in a camp, the second in Merzouga and the third beside the Todra Gorge. Choose a level for each night:')
rx('Or similar, depending on availability\\. Night 2 is your choice: .*?when you book\\.','Or similar, depending on availability. Tell us before you book if you want the camp for both desert nights.')
seq('dt-inc__box--yes"><h3>Great for','</ul>',LI,['Trips based in Fes, with flights in and out of Fes','Travellers who want the dunes and a mountain gorge','Families who like a slow day between two long roads'])
seq('<h3>Think twice if','</ul>',LI,['Only 3 days? The '+L('3-day-fes-to-merzouga-desert-tour.html','3-day Fes to Merzouga tour')+' has the same desert day, without Todra','Going on to Marrakech? The '+L('4-day-fes-to-marrakech-desert-tour.html','4-day Fes to Marrakech tour')+' takes you there by the desert','Want to see the kasbahs too? The '+L('5-day-fes-to-marrakech-desert-tour.html','5-day Fes to Marrakech tour')+' adds Dades and Aït Ben Haddou'])

# faq
rx(r'(?<=id="dt-fq">).*?(?=</h2>)','4-Day Desert Tour from Fes FAQ')
faq=[
('How long is the drive from Fes to Merzouga?',p('It is about 465 km, or 8 to 9 hours of driving. We break it up in Ifrane, in the cedar forest, at lunch in Midelt and above the Ziz palms. You still arrive in time for the camel ride. The next day there is no long drive at all.')),
('Do we take the same road back to Fes?',p('Only from Errachidia. On day 3 we go west to Rissani, Erfoud and the Todra Gorge, so that part is all new. On day 4 we follow the High Atlas east, then join the road you know. You see the Ziz gorges in the other direction.')),
('Is it better to take 3 or 4 days from Fes?',p('Both tours give you a night in camp and a full day in Merzouga. The '+L('3-day-fes-to-merzouga-desert-tour.html','3-day tour')+' drives straight home on the last day. With 4 days you also visit Todra and sleep there. Compare every length on our '+L('../desert-tours-from-fes.html','desert tours from Fes')+' page.')),
('Can we sleep in the desert camp for two nights?',p('Yes. The second night is a hotel at the edge of the dunes, or the camp again. The hotel is good for a hot shower and a rest. The camp gives you one more sunset on the sand. Tell us which you prefer before you book.')),
('What if it snows in the Middle Atlas?',p('In winter, snow sometimes closes the road between Azrou and Midelt for a while. Your driver-guide checks it before each long drive. If it is closed, we look for another road or change the plan with you. On day 4, do not book a flight for the same evening.')),
('Can you collect us from a riad in the Fes medina?',p('Yes. Cars cannot enter the old medina, so we meet you at the gate nearest to your riad. The day before, we confirm the place and time on WhatsApp. Suitcases stay in the car during the tour. Many riads can also keep a bag until you return, so ask yours.')),
('How much is a 4-day desert tour from Fes?',p('This tour starts from €485 per person. That covers the car, the driver-guide, fuel, three nights, breakfasts and dinners, the camel ride and the 4×4 day. You pay for lunches, drinks and tips. The final price depends on your dates, your hotels and the size of your group.')),
('How do I book and pay?','<ol class="dt-steps"><li><b>Write to us</b> with your dates, by the form or on WhatsApp.</li><li><b>Send a 20–30% deposit</b> by bank transfer. You pay the rest on arrival, by card or in cash (EUR, USD or MAD).</li></ol><p>Cancellation is free up to 24 hours before.</p>')]
seq('id="dt-fq"','</section>',r'(<summary><h3>)(.*?)(</h3>)',[q for q,_ in faq])
seq('id="dt-fq"','</section>',r'(<div class="hfaq-item__a">)(.*?)(</div></details>)',[x for _,x in faq])

# custom
i=s.index('id="dt-cu"'); k=s.index('<p class="dt-lead">',i); j=s.index('</p>',k)
s=s[:k]+'<p class="dt-lead">This is a private tour, so you can add to it. These ideas fit the route well:'+s[j:]
seq('<ul class="dt-ticks dt-ticks--2">','</ul>',LI,[L('merzouga-quad-biking.html','A quad ride in Merzouga')+' on day 2 (extra cost)','A night in Ifrane to make day 4 shorter','A '+L('fes-medina-guided-tour.html','guided tour of the Fes medina')+' before or after','The Aït Hani mountain road home: ask us (4×4, dry months only)','Next stop Chefchaouen, with our '+L('3-day-fes-chefchaouen-volubilis-tour.html','3-day tour from Fes'),'A child seat or a special diet, on request'])

# similar tours, banner
seq('id="others"','</ul>',r'(<p class="htour__desc">)(.*?)(</p>)',['The same start, but one way. You cross the dunes and the kasbah road to Marrakech.','Two nights by the dunes, then Todra, Dades and Aït Ben Haddou at an easy pace.','For trips that begin in Marrakech. You reach Fes after a full day in Merzouga.'])
rx('The 4-day route is a starting point: add days, swap stops or upgrade hotels\\.','Send us your dates and tell us what you would like to change. We plan the days with you.')
rx('alt="Camel caravan crossing the Erg Chebbi dunes at sunset"','alt="Riders on camels in a line on a dune under orange clouds"')

# schema
txt=lambda h:re.sub(r'\s+([.,])',r'\1',re.sub(r'\s+',' ',html.unescape(re.sub('<[^>]+>','',re.sub('</(li|p)>',' ',h))))).strip()
def ld(m):
    j=json.loads(m.group(1)); t=j.get('@type')
    if t=='TouristTrip':
        j['name']=H+' to Merzouga and Back'; j['description']=D
        for x,n in zip(j['itinerary']['itemListElement'],['Ifrane and the cedar forest near Azrou','Midelt and the Ziz Valley','Erg Chebbi camel ride and desert camp (night 1)','4×4 day in Merzouga: nomad family, Khamlia, black desert (night 2)','Rissani souk and Erfoud fossil workshop','Todra Gorge (night 3)','Errachidia, Midelt, Ifrane and Fes']): x['item']['name']=n
    elif t=='FAQPage': j['mainEntity']=[{'@type':'Question','name':q,'acceptedAnswer':{'@type':'Answer','text':txt(a)}} for q,a in faq]
    else: return m.group(0)
    return '<script type="application/ld+json">'+json.dumps(j,ensure_ascii=False,separators=(',',':'))+'</script>'
s=re.sub(r'<script type="application/ld\+json">(.*?)</script>',ld,s,flags=re.S)
open(F,'w',encoding='utf8',newline='').write(s.replace('\n','\r\n') if crlf else s)
m=open('sitemap.xml',encoding='utf8',newline='').read()
m,n=re.subn(r'(tours/4-day-fes-desert-tour\.html</loc><lastmod>)[\d-]+',r'\g<1>2026-12-24',m); assert n==1
open('sitemap.xml','w',encoding='utf8',newline='').write(m); print('ok')
