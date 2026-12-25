# One-off copy pass for honeymoon-in-morocco.html (2026-12-24). Never re-run on the finished page.
import re,json,html,sys
sys.stdout.reconfigure(encoding='utf8')
F='honeymoon-in-morocco.html'
s=open(F,encoding='utf8',newline='').read()
assert '\r' not in s
def rx(p,b,n0=1):
    global s
    s,n=re.subn(p,lambda m:b,s,flags=re.S); assert n==n0,(n,p[:90])
def paras(*x,cls='tsec__lead xp-lead m-paras'): return f'<p class="{cls}">'+' '.join(f'<span>{y}</span>' for y in x)+'</p>'
A=lambda f,t:f'<a href="{f}">{t}</a>'

# --- head
T='Tailor-Made Morocco Tours: Luxury, Honeymoon and Family'
D='Tailor-made Morocco tours for couples, families, luxury trips, Jewish heritage, Easter and New Year. See which one fits you, then we adapt the route.'
rx(r'<title>.*?</title>',f'<title>{T}</title>')
for k in('property="og:title"','name="twitter:title"','name="description"','property="og:description"','name="twitter:description"'):
    rx(f'<meta {k} content="[^"]*"',f'<meta {k} content="{T if "title" in k else D}"')
rx(r'<meta name="keywords" content="[^"]*">','<meta name="keywords" content="tailor-made Morocco tours, luxury Morocco tours, Morocco trips for couples, family tours in Morocco, Jewish heritage tours Morocco, Morocco Easter holidays, Morocco New Year tours">')

# --- hero, trust, intro
rx(r'<img src="/assets/images/about-experience\.jpg"[^>]*>','<img src="/assets/images/about-experience.jpg" alt="Newlyweds below the walls of Aït Ben Haddou on one of our tailor-made Morocco tours" width="960" height="1200" loading="eager" fetchpriority="high">')
rx(r'<h1>.*?</h1>\s*(?=<p style)','<h1>Tailor-Made Morocco Tours<span class="script">By Occasion and Travel Style</span></h1>\n      ')
rx(r'(?<=<p style="max-width:640px;color:rgba\(255,255,255,\.9\)">).*?(?=</p>)','A honeymoon, a holiday with the children, a trip into your family’s past, or New Year in the dunes. Start from a route we know well. Then we shape it around you.')
tr=[('Your Own Tour','Only the people you invite'),('Local Driver-Guide','English-speaking, with you all week'),('Your Own Car','Air-conditioned 4×4 or minivan'),('24/7 Support','Write to us on WhatsApp'),('Your Pace','Longer stops, slower mornings'),('Easy to Book','20–30% deposit, rest on arrival')]
a=s.index('<div class="trust__grid">'); b=s.index('</section>',a); it=iter(tr)
def tf(m): x=next(it); return f'<b>{x[0]}</b><small>{x[1]}</small>'
blk,n=re.subn(r'<b>[^<]*</b><small>[^<]*</small>',tf,s[a:b]); assert n==6,n
s=s[:a]+blk+s[b:]
rx(r'<h2 class="cstart__title" id="xp-intro-title">.*?</h2>\s*<p class="m-paras">.*?</p>','<h2 class="cstart__title" id="xp-intro-title">How to Choose a Tailor-Made Morocco Tour</h2>\n      '+paras(
 'Start with who is travelling, then count your days.',
 'With 3 to 5 days, pick one region: the desert, the coast or the north. One week joins two of them. From 9 days you can cross the country and still sleep two nights in the best places.',
 'Below are six ways to travel, each with routes that suit it. Found one that is almost right? Tell us what to change.',cls='m-paras'))

# --- sections
def sec(id,h,*p):
    global s
    pat=rf'<h2 id="xexp-{id}">.*?</h2></div></div>\s*<p class="tsec__lead xp-lead m-paras">.*?</p>'
    s,n=re.subn(pat,lambda m:f'<h2 id="xexp-{id}">{h}</h2></div></div>\n      '+paras(*p),s,flags=re.S); assert n==1,(id,n)
sec('luxury','Luxury Morocco Tours',
 'On these tours, luxury means time and good beds. You stay two nights in the main stops, so you are not packing every morning.',
 'Each tour page names the hotel for every night, at three levels. Choose the Luxury level for the best riads and a camp tent with its own bathroom.',
 'Only want one special night? See our '+A('tours/merzouga-luxury-desert-camp.html','luxury desert camp in Merzouga')+'.')
sec('honeymoon','Morocco Trips for Couples and Honeymoons',
 'Do you want dunes, the ocean, or both? That is the first question for two.',
 'The 9-day honeymoon tour has a luxury camp and two slow days in the desert. Essaouira is an easy 3-day escape. The coastal tour suits couples who prefer the beach to a long drive.',
 'Tell us if it is your honeymoon, and we let your riads and your camp know.')
sec('family','Family Tours in Morocco with Children',
 'Long drives are the hard part for children, so we begin there.',
 'The 6-day Merzouga tour breaks the road out into short days. The Marrakech tour keeps the same beds for five nights. On the coast there is a beach at the end of the drive.',
 'Staying in Marrakech? Take one of the two day trips. Child seats are on request.')
sec('jewish-heritage','Jewish Heritage Tours in Morocco',
 'Every tour here walks through at least one mellah, the old Jewish quarter of a Moroccan city.',
 'In Fes, it is part of the guided day in the medina. In Marrakech, it lies beside the Bahia Palace. In Essaouira, the 14-day and 17-day tours also visit Bayt Dakira, a house of memory about Jewish life in the town.',
 'Is there a family name, a town or a cemetery you want to find? Write to us first, and we plan the days around it.')
sec('easter','Morocco Easter Holidays',
 'In 2027, Easter Sunday is 28 March. Late March is mild, with about 23 °C in Marrakech by day.',
 'These tours fit a school break, from 5 to 10 days. Most join the old cities with a night in the Sahara. The 7-day northern tour stays by the sea and the Rif, with no desert.',
 'Riads fill early for this week, so send us your dates once you have your flights.')
sec('new-year','Morocco New Year Tours in the Sahara',
 'Pick your tour by the night you want to spend in the dunes.',
 'To sleep in the camp on 31 December, start a 3-day tour from Marrakech on 30 December. From Fes, start on 31 December, because the camp is the first night.',
 'For quieter dunes, go to Erg Chigaga. For more than one desert, take the 6-day tour.')
rx(r'<h2 id="xp-why-title">.*?</h2></div></div>\s*<p class="tsec__lead xp-lead m-paras">.*?</p>','<h2 id="xp-why-title">How We Tailor Your Tour</h2></div></div>\n    '+paras(
 'You send us your dates, who is coming and the tour you like. We answer with a day-by-day plan and one price.',
 'Then you change it. Add a night, drop a stop, choose better hotels or start from another city. We tell you when a change makes a day too long on the road.',
 'You pay a deposit only when the plan is right. What we agree on is what you pay.'))
rx(r'(?<=<p><b>)Everything else is on each tour page\.</b> <span>.*?</span>','See the full plan before you ask.</b> <span>Each tour page shows the days, the driving hours, the hotels, what is included and a starting price where we have one.</span>')
rx(r'(?<=<h2 id="xrb-rev-title">).*?(?=</h2>)','What Our Travellers Say')
rx(r'(?<=<h2 id="xp-enq-title">).*?(?=</h2>)','Ask for a Tailor-Made Tour')
rx(r'<span>Tell us who travels and when;</span> <span>we suggest the right tour\.</span>','<span>Tell us who is travelling, when, and for how long.</span> <span>We suggest a route.</span>')
rx(r'(?<=<h2 id="hcta-title">).*?(?=</h2>)','Plan Your Tailor-Made Morocco Trip')
rx(r'(?<=<p class="hcta__sub">).*?(?=</p>)','Not sure which tour fits? Tell us about your trip, and we help you choose.')

# --- heritage card swaps (approved 2026-12-24), cloned so the markup stays the same
CARD=r'<article class="htour"><a class="htour__link" href="tours/%s\.html">.*?</article>'
def swap(old,new,title,days,img,alt,w,h,start,end):
    global s
    i=s.index('id="jewish-heritage"'); j=s.index('id="easter"',i)
    m=re.search(CARD%re.escape(old),s[i:j],re.S); c=m[0]
    c=c.replace(old,new)
    c=re.sub(r'<img [^>]*>',lambda _:f'<img src="/assets/images/{img}" alt="{alt}" width="{w}" height="{h}" loading="lazy">',c)
    c=re.sub(r'(htour__title">).*?(</h3>)',lambda q:q[1]+title+q[2],c)
    c=re.sub(r'</svg>\d+ Days</span>',f'</svg>{days} Days</span>',c)
    c=re.sub(r'<b>Start:</b> [^<]*',f'<b>Start:</b> {start}',c); c=re.sub(r'<b>End:</b> [^<]*',f'<b>End:</b> {end}',c)
    s=s[:i+m.start()]+c+s[i+m.end():]
swap('7-day-tangier-to-marrakech-imperial-cities-tour','14-days-best-of-morocco','14-Day Morocco Tour from Casablanca',14,'el-jadida-medina-lane.webp','A lane in the old medina of El Jadida, on the coast road',2240,1260,'Casablanca','Casablanca')
swap('10-day-marrakech-to-casablanca-tour','17-day-tangier-to-marrakech-grand-tour','17-Day Morocco Tour from Tangier to Marrakech',17,'desert-acacia-shade.webp','Camels under an acacia tree on a desert plain in southern Morocco',1300,866,'Tangier','Marrakech')
swap('7-day-marrakech-to-tangier-tour','4-day-fes-to-tangier-via-chefchaouen','4-Day Fes to Tangier via Chefchaouen',4,'chefchaouen-blue-hour.jpg','The blue medina of Chefchaouen at dusk',800,600,'Fes','Tangier')

# --- card texts, per section
C={'luxury':{
'9-day-morocco-private-tour-from-casablanca':'The shortest of our slow tours. After one night in Casablanca, stay two nights each in Chefchaouen, Fes and Merzouga.',
'12-days-grand-morocco':'Step off the ferry and take your time. Four places get two nights each, and you wake up once by the ocean.',
'14-days-best-of-morocco':'Five stops, two nights in each. Stay in Fes, by the dunes and in Marrakech, then come home by the Oualidia lagoon.',
'16-day-complete-morocco-tour':'The whole loop without a second flight. You also sleep one night at Aït Ben Haddou, after the day visitors have left.',
'21-day-complete-morocco-tour':'For travellers with three free weeks. Two deserts, quiet Taroudant, the sea and one night in a High Atlas valley.',
'morocco-yoga-retreat-sahara-desert':'Yoga on the sand at sunrise and at sunset. Five nights in Merzouga give your body time to rest.'},
'honeymoon':{
'9-day-morocco-honeymoon-tour-from-marrakech':'Our main honeymoon route. Ride camels at sunset, sleep in a luxury camp and enjoy a pool afternoon in Erfoud.',
'3-day-marrakech-essaouira-tour':'A short break for two. Walk the Marrakech souks with a guide, then watch the sun go down on Essaouira beach.',
'7-day-marrakech-erg-chigaga-merzouga-tour':'For couples who love the desert. Two camp nights in two different seas of dunes, with a 4×4 track between them.',
'7-day-coastal-morocco-tour-from-marrakech':'No desert, only ocean. Fresh fish in Essaouira, sunsets in Taghazout and a swim in Paradise Valley.',
'4-day-marrakech-to-fes-desert-tour-via-merzouga':'A full day together around the Merzouga dunes, after your camp night. Then you travel on to Fes.',
'10-day-merzouga-desert-nomad-experience':'Something different to remember. Spend a night with a nomad family, then three easy nights in Marrakech.'},
'family':{
'6-day-morocco-family-tour-marrakech-merzouga':'Our tour made for children. They slide down the dunes, hear Gnawa drums and finish by a hotel pool.',
'6-day-marrakech-surroundings-tour':'One riad, five nights, no repacking. Go out to a waterfall, a green valley and a mud-brick village, then come back to the same room.',
'4-day-marrakech-essaouira-agadir-tour':'Souks first, then the sea. The trip ends on Agadir beach, so the children can play while you rest.',
'6-day-morocco-tour-agadir-essaouira-marrakech':'Two nights by the beach in Taghazout, a stop at Paradise Valley and a night in Essaouira. Fly home from Marrakech.',
'marrakech-to-ouzoud-waterfalls-day-trip':'Wild macaques on the path and spray from the falls. The drive takes 2.5 to 3 hours each way, so it suits children who travel well.',
'marrakech-agafay-desert-day-trip':'Only 40 minutes from the city. A camel ride, lunch at a camp and a whole afternoon by the pool.'},
'jewish-heritage':{
'14-days-best-of-morocco':'Two mellahs on one route, in Marrakech and in Essaouira. In Essaouira you also visit Bayt Dakira.',
'17-day-tangier-to-marrakech-grand-tour':'From the strait to the far south. The Marrakech Mellah and Bayt Dakira in Essaouira come in the last days.',
'12-day-marrakech-to-casablanca-tour':'You walk the old Mellah of Essaouira, near the ramparts. Later come the dunes, Fes, Chefchaouen and Rabat.',
'4-day-fes-to-tangier-via-chefchaouen':'The Fes Mellah after lunch, on your guided day. Then Meknes, Volubilis and two nights in Chefchaouen.',
'3-day-fes-chefchaouen-volubilis-tour':'The short choice, there and back from Fes. Your guided walk in the medina finishes in the Mellah.',
'5-day-tangier-chefchaouen-fes-tour':'Begin at the strait and end in Fes. The afternoon of your guided day is for the Mellah.'},
'easter':{
'5-day-marrakech-to-fes-sahara-desert-tour':'Fits a one-week break with your flights. Two gorges, a camp in the dunes and a guided day in Fes.',
'7-days-morocco-tour':'A full week at an easy pace. You sleep at Aït Ben Haddou and stay two nights by the Merzouga dunes.',
'8-day-morocco-imperial-cities-sahara-tour':'Four imperial cities and the Sahara. A good first trip if your flight lands in Casablanca.',
'7-day-northern-morocco-tour':'Spring in the green north. Walk to the Akchour waterfalls, see blue Chefchaouen and visit Roman Volubilis.',
'5-day-morocco-tour-tangier-to-marrakech':'Coming from Spain for the holiday? Cross by ferry, then see Fes, the dunes and Marrakech in five days.',
'10-days-morocco-journey':'For a longer school break. Two nights in Fes and two by the dunes leave you time to rest.'},
'new-year':{
'3-days-desert-tour-marrakech-to-merzouga':'The camp is on your second night. You are back in Marrakech the next evening.',
'3-day-marrakech-to-fes-desert-tour':'The same camp night, but you finish in Fes. Good if you want a second city after the holiday.',
'4-day-fes-to-marrakech-desert-tour':'Leave Fes in the morning and reach the dunes for the evening. You end with a night in Marrakech.',
'4-day-marrakech-erg-chigaga-tour':'Far from the road, by 4×4 track. Your camp night in Erg Chigaga is the second one.',
'5-day-fes-to-marrakech-desert-tour':'One night in the camp, then one in a Merzouga hotel with a hot shower. No rush the next morning.',
'6-day-marrakech-zagora-ouzina-merzouga-tour':'A slower way into the desert, by Zagora and little Ouzina. The Merzouga camp comes on the fourth night.'}}
ids=list(C)
for k,v in C.items():
    i=s.index(f'<section class="section xexp" id="{k}"'); j=s.index('</section>',i); blk=s[i:j]
    for slug,txt in v.items():
        blk,n=re.subn(rf'(href="tours/{re.escape(slug)}\.html">(?:(?!</article>).)*?<p class="htour__desc">)(?:(?!</p>).)*(</p>)',lambda m:m[1]+txt+m[2],blk,flags=re.S); assert n==1,(k,slug,n)
    assert blk.count('htour__desc')==len(v)==6,(k,blk.count('htour__desc'))
    s=s[:i]+blk+s[j:]
# the two day-trip cards: facts checked against their pages
rx(r'(?<=</svg>)Marrakech · 1 day \(about 8 hours\)','Marrakech · 1 day (back after sunset)')

# --- alts
for img,alt in {'merzouga-blue-dress-camel.jpg':'Traveller in a blue dress beside a camel in the Merzouga dunes','marrakech-medina-arch.jpg':'An archway in the medina of Marrakech','sahara-couple-sunset.jpg':'A couple on a Sahara dune at sunset','camel-trek.webp':'Camels crossing the Sahara dunes','dades-red-valley.jpg':'The red rock of the Dades Valley','erg-chebbi-dune-walkers.jpg':'Walkers on the Erg Chebbi dunes','ouzoud-falls.jpg':'The Ouzoud waterfalls dropping into the gorge','agafay-domes.jpg':'Dome tents in the stony Agafay desert','spice-market-pyramids.jpg':'Cones of spices in a Moroccan souk','volubilis-arch-of-caracalla.jpg':'The Arch of Caracalla in Roman Volubilis','chefchaouen-city.webp':'The blue town of Chefchaouen','ait-ben-haddou-walk.jpg':'The earthen village of Aït Ben Haddou','meknes-tiled-archway.jpg':'A tiled archway in Meknes','asilah-blue-door.webp':'A blue door in the white medina of Asilah','tangier-medina-rooftops.jpg':'The rooftops of the Tangier medina','merzouga-couple-orange.jpg':'Two travellers on the orange dunes of Merzouga','hero-desert-caravan.webp':'A camel caravan in the Merzouga dunes','dades-valley-red-green.jpg':'Red cliffs and green fields in the Dades Valley','dades-valley-villages.jpg':'Villages below the cliffs of the Dades Valley','desert-mesa.jpg':'A flat-topped hill in the desert south','todra-gorge-walk.jpg':'The high walls of the Todra Gorge','grand-desert-plateau.jpg':'A wide desert plateau in southern Morocco','grand-remote-desert-hikers.jpg':'Hikers in the open desert','el-jadida-medina-lane.webp':'A lane in the old medina of El Jadida, on the coast road'}.items():
    i=s.index('<section class="section xexp" id="luxury"')
    t,n=re.subn(rf'(<img src="/assets/images/{re.escape(img)}" alt=")[^"]*',lambda m:m[1]+alt,s[i:]); assert n>=1,img
    s=s[:i]+t

# --- FAQ
Q=[('How does a tailor-made Morocco tour work?',['Choose a tour on this page, or simply describe your trip. We send a plan with the stops, the hotels and the price. You ask for changes until it fits, and only then you book.']),
('Does it cost more to change a tour?',['Some changes cost nothing, such as another stop on the same road. Extra nights, better hotels and longer routes change the price. You see the new price before you pay a deposit.']),
('Can we join two themes in one tour?',['Yes. A family can add the Fes Mellah, and a couple can spend New Year in a luxury camp. Tell us which part matters most, and we build the days around it.']),
('Can unmarried couples share a hotel room in Morocco?',['Yes, foreign couples can, and no one asks for a marriage certificate. If one of you is Moroccan, tell us first. The rules are different, and we check with each hotel.']),
('What is the best Morocco tour with young children?',['With little ones, we suggest the '+A('tours/6-day-marrakech-surroundings-tour.html','6-day Marrakech tour')+', because you keep one room. If they dream of camels, take the '+A('tours/6-day-morocco-family-tour-marrakech-merzouga.html','6-day family tour to Merzouga')+'. Small children ride with a parent, or go to the camp by 4×4.']),
('Are Jewish heritage sites open on Saturday?',['Many close on Saturday for Shabbat, and opening hours can change. Give us your dates early. We keep Saturday for other visits, and check the hours before you arrive.']),
('Will Ramadan affect our Easter trip in 2027?',['No. Ramadan should end around 9 or 10 March 2027, more than two weeks before Easter. The exact day depends on the moon.']),
('How cold is the Sahara at New Year?',['Days are often sunny, but nights in the dunes drop to about 3–5 °C. The camp gives you blankets. Bring a warm jacket, and ask us for a heated tent when you book.']),
('How early should we book for Easter or New Year?',['As soon as you have your flights. Good riads and camps have few rooms, and these two weeks fill first. For quieter dates, look at November or early March.']),
('How do I book and pay?',None)]
pay=['Send us your dates with the form or on WhatsApp.','Pay a 20–30% deposit by bank transfer. The rest is paid on arrival, in cash (EUR, USD or MAD) or by card.']
end='Cancellation is free up to 24 hours before the tour.'
src=open('day-trips.html',encoding='utf8').read()
IC=re.search(r'<span class="hfaq-item__ic">.*?</span>',src,re.S)[0]
m=re.search(r'<h3>How do I book and pay\?</h3>.*?<div class="hfaq-item__a">(.*?)</div>',src,re.S)
old=m[1]; ol=re.search(r'<ol[^>]*>',old); print('pay markup:',old[:160])
def item(i,q,a):
    body=''.join(f'<p>{x}</p>' for x in a) if a else (ol[0] if ol else '<ol>')+''.join(f'<li>{x}</li>' for x in pay)+f'</ol><p>{end}</p>'
    return f'''          <details class="hfaq-item"{' open' if i==0 else ''}>
            <summary><h3>{q}</h3>{IC}</summary>
            <div class="hfaq-item__a">{body}</div>
          </details>
'''
faq='''  <section class="hfaq" id="faq" aria-labelledby="xp-faq-title">
    <div class="wrap">
      <div class="hfaq__faq">
        <header class="hrev__head hfaq__head">
          <h2 id="xp-faq-title">Tailor-Made Morocco Tours FAQ</h2>
        </header>
        <div class="hfaq__list">
'''+''.join(item(i,q,a) for i,(q,a) in enumerate(Q))+'''        </div>
      </div>
    </div>
  </section>
'''
k='  <section class="hcta" aria-labelledby="hcta-title">'; assert s.count(k)==1; s=s.replace(k,faq+k)

# --- schema
B='https://moroccotourshub.com/'
strip=lambda x:html.unescape(re.sub(r'<[^>]+>','',x))
tours=[];seen=set()
for m in re.finditer(r'htour__link" href="(tours/[^"]+)">.*?htour__title">(.*?)</h3>',s,re.S):
    if m[1] not in seen: seen.add(m[1]); tours.append({"@type":"ListItem","position":len(tours)+1,"url":B+m[1],"name":strip(m[2])})
ld=[{"@context":"https://schema.org","@type":"CollectionPage","name":"Tailor-Made Morocco Tours","description":D,"url":B+F,"inLanguage":"en","mainEntity":{"@type":"ItemList","numberOfItems":len(tours),"itemListElement":tours}},
{"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":strip(' '.join(a or pay+[end]))}} for q,a in Q]},
{"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"Home","item":B},{"@type":"ListItem","position":2,"name":"Tours","item":B+"tours/index.html"},{"@type":"ListItem","position":3,"name":"Morocco by Experience","item":B+F}]}]
assert s.count('</head>')==1
s=s.replace('</head>',''.join(f'<script type="application/ld+json">{json.dumps(x,ensure_ascii=False,separators=(",",":"))}</script>\n' for x in ld)+'</head>')
open(F,'w',encoding='utf8',newline='').write(s)
x=open('sitemap.xml',encoding='utf8',newline='').read()
x,n=re.subn(r'(honeymoon-in-morocco\.html</loc><lastmod>)[\d-]+',r'\g<1>2026-12-24',x); assert n==1
open('sitemap.xml','w',encoding='utf8',newline='').write(x)
print('ok',len(T),len(D),len(tours))
