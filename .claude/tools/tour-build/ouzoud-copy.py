# One-off copy pass for tours/marrakech-to-ouzoud-waterfalls-day-trip.html (2026-12-24). Never re-run on the finished page.
import re,json,html,sys
from PIL import Image
sys.stdout.reconfigure(encoding='utf8')
F='tours/marrakech-to-ouzoud-waterfalls-day-trip.html'
s=open(F,encoding='utf8',newline='').read()
I='assets/images/'
for n,q in(('falls',80),('pool',80),('valley',72)):
    Image.open(f'{I}ouzoud-{n}.jpg').convert('RGB').save(f'{I}ouzoud-{n}.webp',quality=q,method=6)
def rx(p,b,n0=1):
    global s
    s,n=re.subn(p,lambda m:b,s,flags=re.S); assert n==n0,(n,p[:90])
def lst(anchor,items):
    """rewrite the first <ul> after anchor, reusing its first icon"""
    global s
    i=s.index(anchor); a=s.index('<li>',i); z=s.index('</ul>',a)
    svg=re.match(r'<li>(<svg.*?</svg>)',s[a:z],re.S).group(1)
    s=s[:a]+''.join(f'<li>{svg}<span>{t}</span></li>' for t in items)+s[z:]
L=lambda f,t:f'<a href="{f}">{t}</a>'

T='Ouzoud Waterfalls Day Trip from Marrakech | Private Tour'
D='Private Ouzoud waterfalls day trip from Marrakech. Walk down to the 110 m falls with a local guide, see wild macaques and have lunch facing the water.'
rx('<title>.*?</title>',f'<title>{T}</title>')
for k in('property="og:title"','name="twitter:title"'): rx(f'<meta {k} content="[^"]*"',f'<meta {k} content="{T}"')
for k in('name="description"','property="og:description"','name="twitter:description"'): rx(f'<meta {k} content="[^"]*"',f'<meta {k} content="{D}"')
rx('<meta name="keywords" content="[^"]*">','<meta name="keywords" content="Ouzoud waterfalls day trip from Marrakech, Marrakech to Ouzoud waterfalls, Ouzoud falls, Ouzoud private tour, Ouzoud boat ride">')

# hero
rx(r'<img src="/assets/images/ouzoud-falls.jpg" alt="[^"]*" width="1600" height="1000" loading="eager"','<img src="/assets/images/ouzoud-falls.webp" alt="The three drops of the falls and the green pool on our Ouzoud waterfalls day trip from Marrakech" width="1080" height="1163" loading="eager"')
rx('<span class="script">Morocco’s highest cascades</span>','<span class="script">Private Tour with a Local Guide</span>')
rx('<a href="#programme">Programme</a>','<a href="#programme">Itinerary</a>')

# headings
for i,t in {'dt-ov':'Private Tour to the Ouzoud Falls','dt-gl':'Ouzoud Trip Key Facts','dt-hi':'Ouzoud Falls Highlights','dt-ga':'Photos of the Ouzoud Waterfalls','dt-pr':'Marrakech to Ouzoud Itinerary, Hour by Hour','dt-in':'What’s Included and What You Pay at Ouzoud','dt-cu':'Add to Your Ouzoud Day Trip','dt-fq':'Ouzoud Waterfalls Day Trip FAQ','hcta-title':'Book Your Ouzoud Waterfalls Tour'}.items():
    rx(rf'(?<=id="{i}">).*?(?=</h2>)',t)

# overview
i=s.index('id="dt-ov"'); k=s.index('<p class="dt-lead">',i); j=s.index('<p class="dt-route"',i)
s=s[:k]+'''<p class="dt-lead">Our Ouzoud waterfalls day trip from Marrakech takes you to a red gorge in the Middle Atlas. The river falls about 110 metres here, in three drops.</p>
        <p class="dt-lead">You start at the top with your guide and take the path down through the olive trees. Wild macaques live here, so look up. At the bottom, a small boat goes close to the spray.</p>
        <p class="dt-lead">Then you choose a terrace and eat lunch facing the water. It is your own car, driver and guide, so nobody calls you back to a bus.</p>
        '''+s[j:]

# key facts
CARD='<rect x="3" y="6" width="18" height="12" rx="2"/><path d="M3 10h18M7 15h3"/>'
facts=[('Pick-up','08:00, back around 18:00'),('Drive','2.5 to 3 hours each way'),('Guide','Local guide included'),('Shopping stops','None'),('At the falls','About 4 hours'),('Cancellation','Free up to 24 h before')]
a=s.index('<dl class="dt-glance">'); z=s.index('</dl>',a); b=s[a:z]
it=iter(facts)
b,n=re.subn(r'<dt>.*?</dt><dd>.*?</dd>',lambda m:'<dt>%s</dt><dd>%s</dd>'%next(it),b); assert n==6
q=b.rindex('<svg'); g=b.index('>',q)+1; b=b[:g]+CARD+b[b.index('</svg>',g):]
s=s[:a]+b+s[z:]

lst('<h3>Highlights</h3>',['The full view of the three drops from the top','Wild Barbary macaques in the olive trees','Old grain mills beside the river','A boat ride close to the falls','Lunch on a terrace facing the water','And much more along the way'])

# gallery
a=s.index('<div class="dt-gal dt-gal--4">'); z=s.index('</section>',a)
G=[('ouzoud-cascade.jpg','Upper drops of the Ouzoud falls between red cliffs',790,620),('ouzoud-pool.webp','Green pool under the last drop of the Ouzoud falls',1080,623),('ouzoud-terrace.jpg','Boats and riverside cafés below the falls after rain, when the water turns red',780,620),('ouzoud-valley.webp','The whole Ouzoud gorge, with the falls, the boats and the steps down',1080,1350)]
s=s[:a]+'<div class="dt-gal dt-gal--4">'+''.join(f'<figure><img src="/assets/images/{f}" alt="{t}" width="{w}" height="{h}" loading="lazy"></figure>' for f,t,w,h in G)+'</div>\n      '+s[z:]

# itinerary
ST=[('Pick-up in Marrakech','Your driver meets you at your hotel. If your riad is in the medina, you meet at the nearest gate. We send you the time and place on WhatsApp the day before.'),
('Coffee stop on the road','We break the drive about halfway, for a coffee and a stretch. After the flat plain, the road climbs into the hills of the Middle Atlas.'),
('Viewpoints above the falls','You meet your guide and see the falls from above first. Then you take the path down, past the old mills and the olive trees. Going down takes about 30 minutes, longer with photos.'),
('Boat ride at the bottom','The boats wait in the pool below the last drop. The ride is short and you may get wet. It is optional and paid on the spot.'),
('Lunch facing the falls','Pick the terrace you like. Most serve tagines, grilled meat and salads. Your guide asks the price before you order.'),
('Walk up and drive back','You climb back slowly, with a café break when you want one. We leave in the afternoon and reach your hotel around 18:00.')]
a=s.index('<ol class="dt-prog'); z=s.index('</ol>',a); it=iter(ST)
def f(m):
    t,p=next(it); return f'<h3>{t}</h3>{m.group(1)}<p>{p}</p></details>'
b,n=re.subn(r'<h3>[^<]*</h3>(<span class="dt-prog__ic".*?</summary>)<p>.*?</p></details>',f,s[a:z],flags=re.S); assert n==6
s=s[:a]+b+s[z:]

# included
lst('<h3>Included</h3>',['Private air-conditioned 4×4 or minivan ('+L('../index.html#fleet','see our fleet')+')','English-speaking driver, with you all day','Local professional guide at the falls','Hotel or riad pick-up and drop-off','Parking at Ouzoud','Bottled water'])
lst('<h3>Not included</h3>',['Lunch and drinks','Boat ride at the falls','Tips','Travel insurance'])
lst('<h3>Good to know</h3>',['This is a suggestion: tell us your preferences','There are several hundred steps: wear shoes with grip','No wheelchairs or strollers on the path: ask us for an easier day','You may get wet on the boat: bring a light jacket','Summer middays are hot: bring a hat and water','The road has bends: ask for the front seat if you get car-sick'])
lst('<h3>Costs on the day</h3>',['<b>Lunch:</b> around €10 per person (about 100–120 MAD), depending on what you eat','<b>Boat ride:</b> about 30–50 MAD per person, if you take it','<b>The falls and paths:</b> free, there is no ticket','<b>Guide and parking:</b> already in our price','<b>Tips:</b> up to you','<b>Cash:</b> bring dirhams, as cafés and boats rarely take cards'])
rx('"note":"Boat, pools, lunch"','"note":"Viewpoints, boat, lunch"')
rx('Marrakech to the Ouzoud waterfalls: about 150 km north-east, 2.5 to 3 hours each way.','Ouzoud is about 150 km north-east of Marrakech, in Azilal province.')

# add to your trip
i=s.index('id="dt-cu"'); a=s.index('<p class="dt-lead">',i); z=s.index('</p>',a)
s=s[:a]+'<p class="dt-lead">This is your private day, so you can change it. Tell us your wishes when you book.'+s[z:]
lst('<p class="dt-lead">This is your private day',['Start at 07:00 for cooler air and a quieter path','Continue to Bin El Ouidane lake, about 45 minutes further','Walk the quieter trail along the river','Sleep at Ouzoud and see the falls early in the morning','Visit an argan cooperative, only if you ask','Child seats and special diets, on request'])
lst('<h3>Great for</h3>',['Travellers who want to see one big waterfall well','Families with children who enjoy walking','Photographers: cliffs, water and wildlife in one place'])
lst('<h3>Think twice if</h3>',['You have only a day or two in Marrakech: the '+L('marrakech-ourika-valley-day-trip.html','Ourika Valley day trip')+' is about half the drive','Steps are hard for you: our '+L('marrakech-agafay-desert-day-trip.html','Agafay desert day trip')+' has very little walking','You want mountain villages more than water: take the '+L('marrakech-atlas-mountains-day-trip.html','Atlas Mountains day trip')])

# FAQ
Q=[('Is Ouzoud worth the drive from Marrakech?','<p>Yes, if you love waterfalls and have four days or more in Marrakech. You spend 5 to 6 hours on the road, and about four at the falls. To make it easier, stay the night at Ouzoud and drive back the next day.</p>'),
('Ouzoud or Ourika: which one should I choose?','<p>Choose Ouzoud for the bigger waterfall and the macaques. Choose the '+L('marrakech-ourika-valley-day-trip.html','Ourika Valley')+' for a shorter day. It is only 1 to 1.5 hours from Marrakech, and its falls are smaller.</p>'),
('How hard is the walk at Ouzoud?','<p>Going down is easy. Coming back up is the harder part, with several hundred steps. There are cafés on the way for a rest. Your guide can also take a gentler path through the olive trees.</p>'),
('Can you swim at Ouzoud?','<p>We advise against it. People drowned in the lower pool in May and June 2026, and swimming is now banned in some areas. The water is deep and the currents are hard to see. Take the boat instead.</p>'),
('How much is the Ouzoud boat ride?','<p>Expect about 30 to 50 MAD per person, paid in cash to the boatman. Your guide checks the price with you before you get in. After heavy rain, the boats may not run.</p>'),
('When is the best time to visit Ouzoud?','<p>Spring is best. The water is strong and the days are mild. From July to September there is less water and more people. The falls run all year, and heavy rain can turn them red-brown for a while.</p>'),
('Are the monkeys at Ouzoud dangerous?','<p>They are wild, but used to people. Do not feed them, even if someone sells you food for them. Keep snacks and shiny things in your bag. Stay away from mothers with babies.</p>'),
('Is there an entrance fee at Ouzoud?','<p>No, the falls are free. At the car park, some men offer to guide you and may lead you to shops. You do not need them, because your local guide is already in our price.</p>'),
('Can children and older travellers do this trip?','<p>Yes, if they can manage steps at a slow pace. Hold small children by the hand near the edges and on wet rock. If someone gets tired, they can wait on a terrace with a view of the falls.</p>'),
('How do I book, and what if it rains?','<ol class="dt-steps"><li><b>Send your request</b> with the form or on WhatsApp.</li><li><b>Pay a small deposit</b> to confirm. You pay the rest on the day, in cash or by card.</li></ol><p>Cancellation is free up to 24 hours before. If heavy rain makes the path unsafe, you choose a new date or a refund.</p>')]
a=s.index('<div class="hfaq__list dt-faq">'); z=s.index('</section>',a); b=s[a:z]
ic=re.search(r'<span class="hfaq-item__ic".*?</svg></span>',b,re.S).group(0)
s=s[:a]+'<div class="hfaq__list dt-faq">\n'+''.join(f'          <details class="hfaq-item"{" open" if n==0 else ""}><summary><h3>{q}</h3>{ic}</summary><div class="hfaq-item__a">{t}</div></details>\n' for n,(q,t) in enumerate(Q))+'          </div>\n        '+s[z:]

# booking note, banner
rx(r'(?<=dt-book__note--price">).*?(?=</p>)','The price depends on your date and the number of travellers.')
rx(r'<img class="hcta__bg" src="[^"]*" alt="[^"]*" width="\d+" height="\d+"','<img class="hcta__bg" src="/assets/images/ouzoud-valley.webp" alt="Ouzoud gorge with the waterfall, red cliffs and boats" width="1080" height="1350"')
rx(r'(?<=<p class="hcta__sub">).*?(?=</p>)','Send us your date and your hotel in Marrakech. We answer on WhatsApp and plan the day with you.')

# schema
txt=lambda t:html.unescape(re.sub(r'\s+',' ',re.sub('<[^>]+>','',re.sub(r'</li>|</p>',' ',t)))).strip()
def ld(m):
    d=json.loads(m.group(1))
    if d['@type']=='TouristTrip':
        d['description']=D
        d['itinerary']['itemListElement']=[{"@type":"ListItem","position":n+1,"name":t} for n,(t,_) in enumerate(ST)]
    elif d['@type']=='FAQPage':
        d['mainEntity']=[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":txt(t)}} for q,t in Q]
    else: return m.group(0)
    return '<script type="application/ld+json">'+json.dumps(d,ensure_ascii=False,separators=(',',':'))+'</script>'
s=re.sub(r'<script type="application/ld\+json">(.*?)</script>',ld,s,flags=re.S)
open(F,'w',encoding='utf8',newline='').write(s)
print(len(T),len(D))
