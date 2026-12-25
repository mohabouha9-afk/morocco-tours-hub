# One-off copy pass for tours/4-day-marrakech-to-fes-desert-tour-via-merzouga.html (2026-12-24). Never re-run on the finished page.
import re,json,html,sys
from PIL import Image
sys.stdout.reconfigure(encoding='utf8')
F='tours/4-day-marrakech-to-fes-desert-tour-via-merzouga.html'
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
P=lambda x:' '.join(f'<span>{y}</span>' for y in x)
LI=r'(</svg><span>)((?:(?!</span></li>).)*)(</span></li>)'
H='4-Day Marrakech to Fes Desert Tour'
D='Private Marrakech to Fes desert tour, 4 days: Aït Ben Haddou, Todra Gorge, a camel ride, a night in camp and a full day in Merzouga. From €485.'
for k in('name="description"','property="og:description"','name="twitter:description"'): rx(f'<meta {k} content="[^"]*"',f'<meta {k} content="{D}"')
rx('<meta name="keywords" content="[^"]*">','<meta name="keywords" content="4-day Marrakech to Fes desert tour, Marrakech to Fes desert tour 4 days, private desert tour from Marrakech to Fes, Marrakech to Fes desert tour itinerary, Sahara desert tour from Marrakech to Fes">')
rx('alt="The red Dades Valley"','alt="Red cliffs of the Dades Valley on the 4-day Marrakech to Fes desert tour"')

# overview
rx(r'(?<=id="dt-ov">).*?(?=</h2>)','Marrakech to Fes by the Sahara Desert in 4 Days')
i=s.index('id="dt-ov"'); j=s.index('<p class="dt-route"',i); k=s.index('<p class="dt-lead">',i)
s=s[:k]+'''<p class="dt-lead">This private desert tour takes you from Marrakech to Fes through the Sahara. We cross the High Atlas, visit Aït Ben Haddou and sleep in the Dades Valley. On the second evening you ride a camel into Erg Chebbi and spend the night in camp.</p>
        <p class="dt-lead">Then we stay. You have a full day in Merzouga to meet the people who live beside the dunes, and a second night at their edge. On the last day we drive north to Fes. The car is yours alone, with the same driver-guide from start to end.</p>
        '''+s[j:]
rx(r'(?<=id="dt-hi">)Highlights(?=</h2>)','Tour Highlights')
seq('<div class="dt-card dt-high">','</ul>',LI,['Aït Ben Haddou, a UNESCO earth-built village','A walk in the Todra Gorge','A sunset camel ride in Erg Chebbi','A full day around Merzouga by 4×4','Gnawa music in Khamlia','Cedar forest and wild macaques near Azrou','And much more along the way'])

# gallery
rx(r'(?<=id="dt-ga">)Gallery(?=</h2>)','Photos: Dades, Erg Chebbi, Khamlia and Fes')
def fig(f,a):
    w,h=Image.open('assets/images/'+f).size
    return f'<figure><img src="/assets/images/{f}" alt="{a}" width="{w}" height="{h}" loading="lazy"></figure>'
rx(r'<div class="dt-gal dt-gal--6">.*?</div>','<div class="dt-gal dt-gal--6">'+''.join(fig(*x) for x in [
 ('dades-monkey-fingers-rocks.jpg','Rounded red rocks called the Monkey Fingers in the Dades Valley'),
 ('merzouga-camel-caravan.jpg','Travellers on camels crossing the Erg Chebbi dunes'),
 ('merzouga-4x4-day-tour-dunes.jpg','A white 4×4 on the desert plain near Merzouga'),
 ('khamlia-gnawa.jpg','Four Gnawa musicians in white playing in Khamlia'),
 ('barbary-macaque-cedar-forest.jpg','A Barbary macaque sitting in the cedar forest near Azrou'),
 ('fes-medina.jpg','A carved wooden door in the Fes medina')])+'</div>')

# itinerary
rx(r'(?<=id="dt-it">).*?(?=</h2>)','4-Day Itinerary from Marrakech to Fes via Merzouga')
days=[
 ['We leave Marrakech at 08:00. If your riad is inside the medina, we meet you at the nearest gate. The road winds up to the Tizi n’Tichka pass, at 2,260 m, and we stop for photos and mint tea.',
  'By midday we are at Aït Ben Haddou. You walk through its earth houses with your driver-guide, up to the top of the hill. Parts of Gladiator were filmed here. Lunch is close by.',
  'The afternoon road passes Ouarzazate and the Valley of Roses. In the evening we reach the Dades Valley, where dinner is waiting.'],
 ['Our first stop is the Todra Gorge. A shallow river runs between two tall rock walls, and the path beside it is flat. Take your shoes off if you like. The water is cold, even in summer.',
  'We drive on through Tinghir, with its long palm grove, then Erfoud and the market town of Rissani. After that the first orange dunes appear.',
  'In Merzouga you take a small bag and meet your camel. The ride lasts 45 minutes to 1 hour, as the sand turns from gold to red. We have dinner in camp and music by the fire.'],
 ['Get up early today, because sunrise from the top of a dune is worth it. You can try a sandboard before breakfast. Then we go back to Merzouga and start the day by 4×4.',
  'We drink tea with a nomad family and hear how they live with their goats and camels. In Khamlia, Gnawa musicians play for you. We also see how fossils are cut from the rock. When there is water, we stop at the lake to look for birds.',
  'Late in the day the dunes are yours again. Walk, sit, or watch the sun go down. Tonight you sleep in a hotel beside the sand.'],
 ['We say goodbye to the desert after breakfast. The road follows the Ziz Valley, where thousands of palms fill the bottom of a dry canyon. We stop at a viewpoint above them.',
  'Lunch is in Midelt, a mountain town known for its apples. Next come the cedars near Azrou, where wild Barbary macaques live. Please do not feed them. In Ifrane, the houses have steep red roofs, like a village in the Alps.',
  'It is a long drive, so we break it often. You arrive at your hotel or riad in Fes at around 19:00.']]
seq('<ol class="dt-prog','</ol>',r'(<p class="m-paras">)(.*?)(</p>)',[P(d) for d in days])
i=s.index('<ol class="dt-prog'); j=s.index('</ol>',i); b=s[i:j]
for o,n in [('6 to 7 hours driving','6 to 7 hours on the road'),('About 5 hours driving','About 5 to 6 hours on the road'),('8 to 9 hours driving','8 to 9 hours on the road'),('<h3>Dades Valley → Todra Gorge → Merzouga</h3>','<h3>Dades Valley → Todra Gorge → Rissani → Merzouga</h3>'),('<h3>A full day around Merzouga</h3>','<h3>Full day in Merzouga: nomads, Khamlia and the dunes</h3>'),('<h3>Merzouga → Ziz Valley → Midelt → Ifrane → Fes</h3>','<h3>Merzouga → Ziz Valley → Midelt → Azrou → Ifrane → Fes</h3>')]:
    assert b.count(o)==1,o; b=b.replace(o,n)
s=s[:i]+b+s[j:]

# included
rx(r'(?<=id="dt-in">).*?(?=</h2>)','What’s Included in the Tour')
seq('dt-inc__box--yes"><h3>Included','</ul>',LI,['Private 4×4 or minivan with air conditioning (<a href="../index.html#fleet">see our fleet</a>)','English-speaking driver-guide for all 4 days','Pick-up in Marrakech, drop-off in Fes','1 hotel night in the Dades Valley','1 night in a desert camp','1 hotel night in Merzouga','3 breakfasts and 3 dinners','Sunset camel ride and sandboarding','The 4×4 day around Merzouga','Fuel'])
seq('dt-inc__box--no"><h3>Not included','</ul>',LI,['Lunches and drinks','Entrance fees','Tips','Travel insurance'])
seq('dt-inc__box--info"><h3>Good to know','</ul>',LI,['A small bag is enough for the camp','Do bends make you sick? Take the front seat','Desert nights from December to February can drop close to 0 °C: bring a warm coat','The Merzouga lake is dry in some years','Get cash in Ouarzazate or Rissani; few places on the way take cards','In winter we check the Atlas roads before we leave'])
seq('<div class="dt-card dt-costs">','</ul>',LI,['<b>Lunches:</b> about €10–15 each; you choose where','<b>Taourirt Kasbah in Ouarzazate:</b> a small fee, only if you go in','<b>All other sites are free</b>','<b>Tips:</b> up to you, also for the Khamlia musicians'])
rx(r'Marrakech to Fes by the Sahara, about 1,100 km in 4 days\.','The route from Marrakech to Fes, about 1,100 km in 4 days.')

# stay
rx(r'(?<=id="dt-st">).*?(?=</h2>)','Hotels in Dades and Merzouga, One Night in Camp')
i=s.index('id="dt-st"'); k=s.index('<p class="dt-lead">',i); j=s.index('</p>',k)
s=s[:k]+'<p class="dt-lead">You sleep in two hotels and one desert camp. Pick one level for the whole tour, or mix them. Many guests choose a simple hotel in Dades and a better camp.'+s[j:]
rx('Or similar, depending on availability\\. Prefer another hotel or camp\\? Tell us when you book\\.','Or similar, depending on availability. Do you have another hotel in mind? Tell us when you book.')
i0=s.index('Is this tour for you?')
seq('<div class="dt-inc dt-fit">','</section>',LI,['A real desert day, not only one night','Families who want one day with little driving','Trips that start in Marrakech and end in Fes',
 'Only 3 days? The '+L('3-day-marrakech-to-fes-desert-tour.html','3-day Marrakech to Fes tour')+' keeps the night in camp',
 'Want to see Fes with a guide? The '+L('5-day-marrakech-to-fes-sahara-desert-tour.html','5-day tour to Fes')+' adds a day in the medina',
 'Flying home from Marrakech? The '+L('4-day-marrakech-to-merzouga-desert-tour.html','4-day Merzouga tour')+' brings you back there'])

# faq
rx(r'(?<=id="dt-fq">).*?(?=</h2>)','Marrakech to Fes via Merzouga FAQ')
p=lambda x:f'<p>{x}</p>'
faq=[
('Should we take 3 or 4 days from Marrakech to Fes?',p('Take 4 if you can. In 3 days you reach the dunes in the evening and leave the next morning. The fourth day gives you a full day in Merzouga, with almost no road. If you have only 3, the '+L('3-day-marrakech-to-fes-desert-tour.html','3-day tour')+' still includes the camel ride and the camp.')),
('What do we do on the full day in Merzouga?',p('After sunrise we go out by 4×4 to a nomad family, the village of Khamlia and the fossil workshops. The order is up to you, and you can skip a stop. We leave time for the dunes before sunset. Our '+L('../destinations/merzouga.html','Merzouga guide')+' shows what else is near.')),
('Do we sleep in a camp or a hotel on the third night?',p('In a hotel beside the dunes. It means a hot shower and a good bed before the drive to Fes, and some of our hotels have a pool. Do you want a second night in camp? Tell us before you book and we arrange it.')),
('How long is the drive from Merzouga to Fes?',p('About 470 km, which is 8 to 9 hours of driving. With lunch and stops it fills the day, from around 08:00 to 19:00. If that is too long for you, add a night in Midelt or Ifrane and arrive the next day.')),
('What happens if there is snow on the road to Fes?',p('Snow can close the road between Midelt and Azrou for a short time in winter. We check it before we leave Merzouga. If it is closed, your driver-guide looks for another road, or we change the plan with you. Keep the evening in Fes free of flights and trains.')),
('Where does our luggage go, and where do you drop us in Fes?',p('Your suitcases travel with us in the car all the way. You only carry a small bag to the camp. In Fes we take you to your hotel, the train station or the airport. For a riad in the medina, we stop at the nearest gate.')),
('How much does the 4-day tour from Marrakech to Fes cost?',p('From €485 per person for 2 travellers in 3★ hotels. For 3–4 travellers it is €415 each, for 5–6 it is €380, and from 7 it is €340. A solo traveller pays €800. Lunches, entrance fees and tips are extra.')),
('How do I book and pay?','<ol class="dt-steps"><li><b>Send us your dates</b> with the form or on WhatsApp.</li><li><b>Pay a 20–30% deposit</b> by bank transfer. The rest is paid on arrival, in cash (EUR, USD or MAD) or by card.</li></ol><p>Cancellation is free up to 24 hours before.</p>')]
seq('id="dt-fq"','</section>',r'(<summary><h3>)(.*?)(</h3>)',[q for q,_ in faq])
seq('id="dt-fq"','</section>',r'(<div class="hfaq-item__a">)(.*?)(</div></details>)',[x for _,x in faq])

# custom
i=s.index('id="dt-cu"'); k=s.index('<p class="dt-lead">',i); j=s.index('</p>',k)
s=s[:k]+'<p class="dt-lead">Every part of this tour can change. Write your ideas in the message, and we build them into your plan.'+s[j:]
seq('<ul class="dt-ticks dt-ticks--2">','</ul>',LI,['A private tent in a '+L('merzouga-luxury-desert-camp.html','luxury camp in Merzouga'),
 L('merzouga-quad-biking.html','Quad biking in the dunes')+' on day 3 (extra cost)','An evening of '+L('merzouga-stargazing-night.html','stargazing in the desert'),
 'A night in Midelt or Ifrane to split day 4','On to the blue city: '+L('3-day-fes-chefchaouen-volubilis-tour.html','3 days from Fes to Chefchaouen'),'Child seats and special diets, on request'])

# booking box, similar tours, banner
rx(r'\n\s*<p class="dt-book__note dt-book__note--price">.*?</p>','')
seq('id="others"','</ul>',r'(<p class="htour__desc">)(.*?)(</p>)',['One day less on the same road. You still ride a camel and sleep in the dunes.','The same day in Merzouga, then a day in the Fes medina with a local guide.','The other direction: cedar forest and dunes first, then kasbahs and a day in Marrakech.'])
rx('The 4-day route is a starting point: add days, swap stops or upgrade hotels\\.','The 4-day route is a starting point. Tell us what to add, skip or slow down.')
rx('alt="Camel caravan crossing the Erg Chebbi dunes at sunset"','alt="A line of camels on the Erg Chebbi dunes at the end of the day"')

# schema
txt=lambda h:re.sub(r'\s+([.,])',r'\1',re.sub(r'\s+',' ',html.unescape(re.sub('<[^>]+>','',re.sub('</(li|p)>',' ',h))))).strip()
def ld(m):
    j=json.loads(m.group(1)); t=j.get('@type')
    if t=='TouristTrip':
        j['name']=H+' via Merzouga'; j['description']=D
        for x,n in zip(j['itinerary']['itemListElement'],['Marrakech and the Tizi n’Tichka pass','Aït Ben Haddou','Dades Valley (night 1)','Todra Gorge and Rissani','Erg Chebbi camel ride and desert camp (night 2)','Full day in Merzouga: nomad family and Khamlia (night 3)','Ziz Valley, Midelt, Azrou cedar forest, Ifrane and Fes']): x['item']['name']=n
    elif t=='FAQPage': j['mainEntity']=[{'@type':'Question','name':q,'acceptedAnswer':{'@type':'Answer','text':txt(a)}} for q,a in faq]
    else: return m.group(0)
    return '<script type="application/ld+json">'+json.dumps(j,ensure_ascii=False,separators=(',',':'))+'</script>'
s=re.sub(r'<script type="application/ld\+json">(.*?)</script>',ld,s,flags=re.S)
open(F,'w',encoding='utf8',newline='').write(s.replace('\n','\r\n') if crlf else s)
m=open('sitemap.xml',encoding='utf8',newline='').read()
m,n=re.subn(r'(4-day-marrakech-to-fes-desert-tour-via-merzouga\.html</loc><lastmod>)[\d-]+',r'\g<1>2026-12-24',m); assert n==1
open('sitemap.xml','w',encoding='utf8',newline='').write(m); print('ok')
