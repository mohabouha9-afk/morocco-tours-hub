# One-off: rewrote tours/morocco-tours-from-casablanca.html on 2026-12-23. Copy the idea, never re-run.
import re, json, html, os
from PIL import Image
F='tours/morocco-tours-from-casablanca.html'
raw=open(F,encoding='utf8',newline='').read()
nl='\r\n' if '\r\n' in raw else '\n'
h=raw.replace('\r\n','\n')
def rx(p,b,n=1):
    global h
    h,c=re.subn(p,(b if callable(b) else (lambda m:b)),h,flags=re.S); assert c==n,(c,p[:90])
def P(*s): return ' '.join('<span>%s</span>'%x for x in s)
def L(u,t): return '<a class="sdh-link" href="%s">%s</a>'%(u,t)
D='assets/images/'
def pic(src,alt,out=None,width=900,cap=150):
    if out is None: out=os.path.splitext(src)[0]+'-card.webp'
    if not os.path.exists(D+out):
        im=Image.open(D+src).convert('RGB')
        if im.width>width: im=im.resize((width,round(im.height*width/im.width)),Image.LANCZOS)
        for q in (80,74,68,62,55,48,40):
            im.save(D+out,'WEBP',quality=q,method=6)
            if os.path.getsize(D+out)<=cap*1024: break
        print('new',out,im.size,os.path.getsize(D+out)//1024,'KB')
    w,g=Image.open(D+out).size
    return 'src="/assets/images/%s" alt="%s" width="%d" height="%d"'%(out,html.escape(alt),w,g)

# head
URL='https://moroccotourshub.com/tours/morocco-tours-from-casablanca.html'
T='Morocco Tours from Casablanca | Private Trips, 4 to 16 Days'
M='Private Morocco tours from Casablanca, 4 to 16 days: Rabat, Chefchaouen, Fes and the Sahara. End in Marrakech or return to Casablanca for your flight.'
rx(r'Morocco Tours from Casablanca \| Private Grand (?:&amp;|&) Desert Tours',T,3)
rx(r'Private Morocco tours from Casablanca —[^"]*',M,3)

# hero
rx(r'(<section class="page-hero.*?<img[^>]*?)src="[^"]*" alt="[^"]*" width="\d+" height="\d+"',lambda m:m[1]+pic('rabat-oudaya-gate.jpg','Morocco tours from Casablanca: the carved Oudaya gate in Rabat, one of the first stops','rabat-oudaya-gate-hero.webp',1800,200))
rx(r'Private tours from a half day to 16 days, with pick-up[^<]*','You land by the Atlantic, and your driver-guide is waiting. Rabat is an hour up the coast. Then come Fes, the blue lanes of Chefchaouen and the Sahara dunes.')

def sec(i,title,paras):
    global h
    a=h.index('id="%s"'%i); b=h.index('</div>',a); s=h[a:b]
    s,c=re.subn(r'(<h2 class="cstart__title"[^>]*>).*?</h2>',lambda m:m[1]+title+'</h2>',s,flags=re.S); assert c==1
    s=s[:s.index('</h2>')+5]+''.join('\n      <p class="m-paras">%s</p>'%p for p in paras)+'\n    '
    h=h[:a]+s+h[b:]

# intro
rx(r'(id="cs-intro-title">).*?</p>',lambda m:m[1]+'Private Morocco Tours Starting in Casablanca</h2>\n      <p class="m-paras">'+P(
 'Most long flights to Morocco land in Casablanca, so many trips begin here.',
 'It is a good starting point. The road north passes Rabat, then turns inland to Fes and south to the desert.',
 'Our Morocco tours from Casablanca follow that natural line, with one car and one driver-guide just for you.',
 'Do you have free hours in the city first? Our <a href="../destinations/casablanca.html">Casablanca guide</a> shows you how to use them.')+'</p>')

sec('desert','Desert Tours from Casablanca to Marrakech, 4 to 8 Days',[P(
 'These four tours cross the country from the ocean to the dunes, then finish in Marrakech.',
 'On each one you ride a camel at sunset and sleep in a camp at Merzouga.',
 'The days before the desert make the difference. You can go straight there, stay longer in Fes, or add Chefchaouen or Meknes.')])
sec('grand','Longer Morocco Tours from Casablanca, 9 to 16 Days',[P(
 'With nine days or more, you change hotel less often.',
 'You sleep twice in Fes and twice by the dunes, so there is a full day to explore each one.',
 'The two longest tours also reach Essaouira and the oyster lagoon of Oualidia.')])
sec('day-tours','Casablanca City Tour and Marrakech Transfer',[P(
 'Only here for a few hours, or going straight to Marrakech?',
 'Both services are private, and both can start at Mohammed V airport.')])

# cards: slug -> photo, alt, text
C={
'4-day-casablanca-to-merzouga-desert-tour':('merzouga-dunes.webp','Camel and traveller in white at the foot of the Merzouga dunes','Our shortest way to the dunes, with a first night in Fes.'),
'6-day-casablanca-to-marrakech-tour':('fes-medina-narrow-alley.webp','Man walking down a narrow lane in the Fes medina','A full guided day in Fes before you drive to the desert.'),
'7-day-morocco-tour-from-casablanca':('casablanca-mosque-night.webp','Hassan II Mosque lit up above the ocean at night','Blue Chefchaouen, old Fes and the Sahara in one week.'),
'8-day-morocco-imperial-cities-sahara-tour':('meknes-tiled-archway.jpg','Carved and tiled archway in Meknes','Rabat, Meknes, Fes and Marrakech, with the dunes between.'),
'9-day-morocco-private-tour-from-casablanca':('merzouga-blue-dress-camel.jpg','Traveller leading a camel over a dune near Merzouga','Two nights each in Chefchaouen, Fes and by the dunes.'),
'10-days-morocco-journey':('merzouga-couple-orange.jpg','Couple with a resting camel on the Merzouga sand','First night in Rabat, last two nights in Marrakech.'),
'10-day-morocco-tour-casablanca-round':('ouarzazate-kasbah.jpg','Red towers of the Taourirt Kasbah in Ouarzazate','See the north, Sahara and Marrakech, then fly from here.'),
'11-day-morocco-photography-tour-from-casablanca':('merzouga-caravan-sunset.jpg','Camel caravan and its shadows below a high orange dune','Blue lanes at dawn, dunes at sunset and time to wait.'),
'14-days-best-of-morocco':('el-jadida-medina-lane.webp','Sunny lane with blue doors and paintings in old El Jadida','Two nights in most places, and the ocean road to finish.'),
'16-day-complete-morocco-tour':('tinghir-oasis.webp','Mud-brick houses and palm grove of the Tinghir oasis','Adds Asilah, Tangier and a night at Aït Ben Haddou.'),
'hassan-ii-mosque-casablanca-city-tour':('casablanca-mosque-blue-hour.webp','The Hassan II Mosque in Casablanca at dusk','Go inside the mosque with a guide, then see the old city.'),
'casablanca-to-marrakech-transfer':('marrakech-medina-cart.jpg','Handcart in a red-walled lane of the Marrakech medina','A direct private drive to your riad, or back the other way.'),
}
used=set()
def card(m):
    x=m[0]; slug=re.search(r'href="\.\./tours/([^"]+)\.html"',x)[1]; used.add(slug)
    src,alt,txt=C[slug]
    keep=src if os.path.getsize(D+src)<=150*1024 else None
    x,c=re.subn(r'<img src="[^"]*" alt="[^"]*" width="\d+" height="\d+"',lambda k:'<img '+pic(src,alt,keep),x); assert c==1,slug
    x,c=re.subn(r'(htour__desc">).*?</p>',lambda k:k[1]+txt+'</p>',x,flags=re.S); assert c==1
    if not 45<=len(txt)<=60: print('LEN',len(txt),slug)
    return x
h=re.sub(r'<li><article class="htour.*?</article></li>',card,h,flags=re.S)
assert used==set(C),used^set(C)
# longer tours: shortest first (11-day before 14 and 16)
a=h.index('<ul class="htours__list">',h.index('id="grand"')); b=h.index('</ul>',a)
lis=re.findall(r'<li><article.*?</article></li>',h[a:b],re.S); assert len(lis)==6
lis=lis[:3]+[lis[5]]+lis[3:5]
h=h[:a]+'<ul class="htours__list">\n        '+'\n        '.join(lis)+'\n    '+h[b:]

# jump bar
rx(r'(<nav class="cat-nav".*?>)(<div class="wrap">).*?</div></nav>',lambda m:m[1]+m[2]+'<a href="#desert">4 to 8 Days</a><a href="#grand">9 to 16 Days</a><a href="#day-tours">City Tour &amp; Transfer</a><a href="#where-to-end">Where to End</a></div></nav>')

# where to end (new) + why
def lead(b,*s): return '      <p class="m-paras"><b class="mk-fit__lead">%s</b>%s</p>\n'%(b,P(*s))
t='%s.html'
NEW='''<section class="section cstart mz-intro mk-tours mk-priv mk-intro mk-fit" id="where-to-end" aria-labelledby="cs-end-title"><div class="wrap">
    <div class="cstart__intro">
      <h2 class="cstart__title" id="cs-end-title">End in Marrakech or Return to Casablanca?</h2>
'''+lead('No flight yet:','Look for a ticket into Casablanca and home from Marrakech.','You drive the country once, in one direction, and you do not need the last road back.')\
+lead('Home from Marrakech:','Choose any tour from 4 to 9 days, the '+L(t%'10-days-morocco-journey','10-day tour with two nights in Marrakech')+' or the '+L(t%'11-day-morocco-photography-tour-from-casablanca','photography tour')+'.')\
+lead('Home from Casablanca:','Three tours bring you back to the airport.','The '+L(t%'10-day-morocco-tour-casablanca-round','10-day round trip')+' is the shortest. The '+L(t%'14-days-best-of-morocco','14-day tour')+' and the '+L(t%'16-day-complete-morocco-tour','16-day tour')+' return slowly, along the ocean.')\
+lead('Return ticket, under 10 days:','You can still take a shorter tour.','Finish in Marrakech, then add our '+L(t%'casablanca-to-marrakech-transfer','private transfer')+' to Casablanca. The drive is about 3 hours.')\
+'''    </div>
  </div></section>

  '''
i=h.index('<section class="section cstart mz-intro mk-tours mk-priv" id="why-private"'); h=h[:i]+NEW+h[i:]
sec('why-private','Why Choose a Private Tour from Casablanca?',[
 P('The first day depends on your flight, not on a bus timetable.','If you land tired, we go slowly. If you land fresh, we start with the mosque.'),
 P('On the road, you decide the stops.','Ask for a coffee in Rabat, a walk in the cedar forest or ten more minutes at a view.'),
 P('In Fes the car stays outside the walls, and a local guide walks with you.','Your own driver-guide is there again the next morning.')])
sec('why-us','Why Morocco Tours Hub',[
 P('We are a Moroccan agency with more than 7 years on these roads.','The desert is where we feel most at home.'),
 P('The price we agree is the price you pay.','Each tour page lists what is included and what is not, before you send any money.'),
 P('Our team answers on WhatsApp 24/7, in English.','Write to us before you book, from the airport or on the road.')])

# FAQ
Q=[
('Which tour from Casablanca is best for a first visit?','Take the '+L(t%'7-day-morocco-tour-from-casablanca','7-day tour')+', our most popular one. You see the Hassan II Mosque, Chefchaouen, Fes and the Merzouga dunes in a week. If you have 10 days, you also get a second night by the dunes and a guided day in Marrakech.'),
('How many days do I need in Morocco?','Four days are enough to reach the Sahara. Six give you a full day in Fes, and seven add Chefchaouen. With 9 or 10 days you can slow down. Two weeks or more take you to the Atlantic coast as well.'),
('Can you pick us up at Casablanca airport?','Yes. Send us your flight number, and your driver waits for you in arrivals at Mohammed V airport. Already in the city? We come to your hotel.'),
('What if our flight lands late?','Your driver follows the flight, so a delay is no problem. For a late landing, choose a tour with its first night in Casablanca: 7, 9, 14 or 16 days, or the 10-day round trip. For the other tours, we can book you a hotel, and you start the next morning.'),
('How long is the drive from Casablanca to the Sahara?','Merzouga is about 10 hours away by road, so we never do it in one day. You sleep in Fes on the way. The longest day is Fes to Merzouga, about 8 hours on the road. We break it with stops in the cedar forest and the Ziz Valley.'),
('Can we add Chefchaouen or an extra day?','Yes. The 7-day tour and all our tours from 9 days already sleep in Chefchaouen. On the 4, 6 and 8-day tours, we can add it with an extra day. Tell us your dates and we will send you the new plan and price.'),
('What is included in the price?','Your vehicle, an English-speaking driver-guide and pick-up in Casablanca. The tours of 4 days or more also include your hotels, the desert camp and the meals listed on their page. Plan some extra money for lunches, drinks and entrance tickets.'),
('How do I book and pay?','Send us the form or a WhatsApp message with your dates. You confirm with a deposit of 20 to 30% by bank transfer. The rest is paid when you arrive, by card or in cash (EUR, USD or MAD). You can cancel free of charge up to 24 hours before.'),
]
rx(r'(id="cs-faq-title">).*?</h2>',lambda m:m[1]+'FAQ: Morocco Tours Starting in Casablanca</h2>')
a=h.index('<div class="hfaq__list">')+len('<div class="hfaq__list">'); end=h.rindex('</details>',a,h.index('</section>',a))+len('</details>')
ic=re.search(r'<span class="hfaq-item__ic">.*?</span>',h[a:end],re.S)[0]
h=h[:a]+''.join('''
            <details class="hfaq-item"%s>
              <summary><h3>%s</h3>%s</summary>
              <div class="hfaq-item__a"><p>%s</p></div>
            </details>'''%(' open' if k==0 else '',q,ic,x) for k,(q,x) in enumerate(Q))+h[end:]
strip=lambda x:html.unescape(re.sub('<[^>]+>','',x))
J=lambda o:'<script type="application/ld+json">'+json.dumps(o,ensure_ascii=False,separators=(',',':'))+'</script>'
faq=J({"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":strip(x)}} for q,x in Q]})
seen=[(s,strip(n)) for s,n in re.findall(r'htour__link" href="\.\./tours/([^"]+)".*?htour__title">(.*?)</h3>',h,re.S)]
assert len(seen)==len(set(seen))==12,len(seen)
col=J({"@context":"https://schema.org","@type":"CollectionPage","name":T,"description":M,"url":URL,"mainEntity":{"@type":"ItemList","name":"Private Morocco tours from Casablanca","itemListElement":[{"@type":"ListItem","position":k+1,"url":"https://moroccotourshub.com/tours/"+s,"name":n} for k,(s,n) in enumerate(seen)]}})
bc=J({"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"Home","item":"https://moroccotourshub.com/"},{"@type":"ListItem","position":2,"name":"Tours","item":"https://moroccotourshub.com/tours/index.html"},{"@type":"ListItem","position":3,"name":"From Casablanca","item":URL}]})
rx(r'<script type="application/ld\+json">\{"@context":\s*"https://schema.org",\s*"@type":\s*"FAQPage".*?</script>',faq+'\n'+col+'\n'+bc)

# other cities + banner
rx(r'(id="cother-title">).*?</h2>\s*<p class="cother__sub">.*?</p>',lambda m:m[1]+'Start Your Tour in Another City</h2>\n      <p class="cother__sub">Not flying into Casablanca? We also meet travellers in Marrakech, Tangier, Fes, Errachidia and Agadir.</p>')
rx(r'(<img class="hcta__bg" )src="[^"]*" alt="[^"]*" width="\d+" height="\d+"',lambda m:m[1]+pic('erg-chebbi-caravan-sunset.jpg','Camel caravan on an Erg Chebbi dune under a sunset sky','erg-chebbi-caravan-sunset-banner.webp',1800,200))
rx(r'(id="hcta-title">).*?</h2>\s*<p class="hcta__sub">.*?</p>',lambda m:m[1]+'Book Your Tour from Casablanca</h2>\n      <p class="hcta__sub">Send us your flight times and the places you want to see. We will reply with a route and a price.</p>')
open(F,'w',encoding='utf8',newline='').write(h.replace('\n',nl))
print('ok',len(T),len(M))
