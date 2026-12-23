# One-off: rewrote destinations/rabat.html on 2026-12-23. Copy the idea, never re-run.
import re, json, html, os
from PIL import Image
F='destinations/rabat.html'
raw=open(F,encoding='utf8',newline='').read()
nl='\r\n' if '\r\n' in raw else '\n'
h=raw.replace('\r\n','\n')
def rx(p,b,n=1):
    global h
    h,c=re.subn(p,(b if callable(b) else (lambda m:b)),h,flags=re.S); assert c==n,(c,p[:90])
def sub(a,b,n=1):
    global h
    c=h.count(a); assert c==n,(c,a[:90]); h=h.replace(a,b)
def P(*s): return ' '.join('<span>%s</span>'%x for x in s)
def L(u,t): return '<a class="sdh-link" href="%s">%s</a>'%(u,t)
D='assets/images/'
def pic(src,alt,out=None,width=900,cap=150):
    out=out or os.path.splitext(src)[0]+'-card.webp'
    if not os.path.exists(D+out):
        im=Image.open(D+src).convert('RGB')
        if im.width>width: im=im.resize((width,round(im.height*width/im.width)),Image.LANCZOS)
        for q in (80,74,68,62,55,48):
            im.save(D+out,'WEBP',quality=q,method=6)
            if os.path.getsize(D+out)<=cap*1024: break
    w,g=Image.open(D+out).size; print(out,w,g,os.path.getsize(D+out)//1024,'KB')
    return 'src="/assets/images/%s" alt="%s" width="%d" height="%d"'%(out,alt,w,g)
t='../tours/%s.html'
CITY=t%'rabat-private-city-tour'; RR=t%'3-day-desert-tour-rabat-merzouga-rabat'; RM=t%'3-day-desert-tour-rabat-merzouga-marrakech'
T8=t%'8-day-morocco-imperial-cities-sahara-tour'; T10=t%'10-days-morocco-journey'; T13=t%'13-day-marrakech-to-casablanca-tour'
BLOG='../blog/best-things-to-do-in-rabat.html'

# head
T='Visit Rabat, Morocco: One Day, Where to Stay & Tours'
M='Visit Rabat for a day, a night or a stop between Casablanca and Fes. What to see, where to stay, how to get there, and private tours that start here.'
sub('Rabat, Morocco: How Long to Stay, Day Trips &amp; Stopovers',T.replace('&','&amp;'),3)
rx(r'Rabat with a local operator: how long to stay[^"]*',M,3)
rx(r'<meta name="keywords" content="[^"]*">','<meta name="keywords" content="visit Rabat, is Rabat worth visiting, Rabat or Casablanca, how many days in Rabat, one day in Rabat, where to stay in Rabat, is Rabat safe">')

# hero
rx(r'(<img class="rb-hero" )src="[^"]*" alt="[^"]*" width="\d+" height="\d+"',lambda m:m[1]+pic('','Visit Rabat: the Hassan Tower and its stone columns under a pink evening sky','rabat-hassan-tower-esplanade-1600.webp'))
rx(r'<h1>.*?</h1>','<h1>Visit Rabat<span class="script">Day visits, overnight stays and private tours</span></h1>')
rx(r'(<p style="max-width:640px[^>]*>).*?</p>',lambda m:m[1]+'Storks nest on old walls, and surfers ride the waves below an old kasbah. Morocco’s capital is green, open and easy to walk. See it in a day, sleep a night by the river, or start your desert tour here.</p>')
it=iter([('1 day for the sights','Half a day for the two big ones.'),('1 h 15 from Casablanca','By road along the coast.'),('2 h 30 from Fes','Meknes and Volubilis are on the way.'),('Best in spring or autumn','Mild days and green gardens.')])
def tr(m): a,b=next(it); return '<b>%s</b><small>%s</small></div>'%(a,b)
rx(r'<b>[^<]*</b><small>[^<]*</small></div>',tr,4)

# tabs
STAR=re.search(r'<li><a href="#on-your-way">(<svg.*?</svg>)',h)[1]
SV='<svg aria-hidden="true" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round">%s</svg>'
MOON=SV%'<path d="M20 14.5A8.5 8.5 0 119.5 4a7 7 0 0010.5 10.5z"/>'
BED=SV%'<path d="M3 19V6M3 15h18v4M21 15v-2a3 3 0 00-3-3h-7v5"/><circle cx="7" cy="11" r="2"/>'
ARCH=SV%'<path d="M4 21V10a8 8 0 0116 0v11"/><path d="M8 21v-9a4 4 0 018 0v9M2 21h20"/>'
TOWER=SV%'<path d="M8 21V6h8v15M6 21h12M10 6V3h4v3"/><path d="M11 10h2M11 14h2"/>'
TRAIN=SV%'<rect x="6" y="3" width="12" height="14" rx="3"/><path d="M6 11h12M9 17l-2 4M15 17l2 4"/><path d="M9.5 14h.01M14.5 14h.01"/>'
CAR=SV%'<path d="M4 16v-4l2-5h12l2 5v4z"/><path d="M4 12h16"/><circle cx="7.5" cy="17" r="1.8"/><circle cx="16.5" cy="17" r="1.8"/>'
PLANE=SV%'<path d="M10.5 13.5L3 11l1.5-1.5 7 .5L16 5.5a1.8 1.8 0 012.5 2.5L14 12l.5 7L13 21z"/>'
ROAD=SV%'<path d="M8 3L4 21M16 3l4 18M12 4v3M12 11v3M12 18v3"/>'
sub('<span>Tours &amp; Services</span>','<span>Tours</span>')
sub('<span>Your Rabat Day</span>','<span>One Day</span>')
sub('<span>On Your Way</span>','<span>Getting There</span>')
sub('<li><a href="#rabat-day">','<li><a href="#stay">%s<span>Overnight Tours</span></a></li><li><a href="#rabat-day">'%MOON)
sub('<li><a href="#on-your-way">','<li><a href="#where-to-stay">%s<span>Where to Stay</span></a></li><li><a href="#on-your-way">'%BED)

# intro
rx(r'(id="rb-intro-title">).*?</p>\s*<p class="m-paras fs-why2">.*?</p>',lambda m:m[1]+'Rabat or Casablanca: Which One to Visit</h2>\n      <p class="m-paras">'+P(
 'Choose Rabat for a day of sights and a quiet night.',
 'It has a kasbah above the ocean, a Roman town inside medieval walls, and a royal tomb you can enter. A few minutes by car separate them. '+L('casablanca.html','Casablanca')+' has one star, the Hassan II Mosque, and half a day is enough for it.')+'</p>\n      <p class="m-paras fs-why2">'+P(
 'With one free day, see the mosque in the morning and sleep in Rabat.',
 'Rabat is calm, and some people find it too quiet. For crowded souks and craftsmen at work, keep two nights for '+L('fes.html','Fes')+'. Rabat then makes a good stop on the road there.')+'</p>')

# tours
rx(r'(<h2 id="rb-tours-title">).*?</p>',lambda m:m[1]+'Rabat Tours, Day Trips and Transfers</h2>\n        <p class="tg-lead m-paras">'+P('Two desert tours leave from your door in Rabat.','The other cards are for a day in the city, a trip to the Roman ruins, or a ride to your next stop. All are private. '+L('../contact.html','Tell us your dates')+' if you cannot choose.')+'</p>')
def card(title,new,img,badge,desc,meta=None,facts=None):
    def f(m):
        b=m[0]
        b=re.sub(r'<img [^>]*loading="lazy">',lambda _:'<img %s loading="lazy">'%img,b)
        if badge: b=re.sub(r'(<span class="htour__days"><svg.*?</svg>)[^<]*',lambda x:x[1]+badge,b,flags=re.S)
        b=b.replace('>%s<'%title,'>%s<'%new)
        b=re.sub(r'(htour__desc">)[^<]*',lambda x:x[1]+desc,b)
        if facts:
            i=iter(facts); b=re.sub(r'(<span class="htour__fact"><svg.*?</svg>)[^<]*',lambda x:x[1]+next(i),b,flags=re.S)
        return b
    rx(r'<li><article class="htour(?: htour--dt)?">(?:(?!</article>).)*?<h3 class="htour__title">%s</h3>.*?</article></li>'%re.escape(title),f)
card('3-Day Sahara Desert Tour from Rabat','3-Day Sahara Desert Tour from Rabat',pic('rabat-hassan-tower-columns.jpg','Rows of stone columns leading to the Hassan Tower in Rabat'),None,'Camel ride, a night in the dunes, and back to Rabat.')
card('3-Day Rabat to Merzouga Desert Tour','3-Day Rabat to Merzouga Desert Tour',pic('erg-chebbi-man-blue-gandoura.jpg','Man in a blue gandoura walking in the Erg Chebbi dunes near Merzouga'),None,'Dunes and gorges, with the last stop in Marrakech.')
card('Rabat City Tour','Rabat City Tour',pic('','Stork nest on the old minaret of Chellah in Rabat','rabat-chellah-ruins-card.webp'),None,'A driver and a local guide, from Rabat or Casablanca.')
card('Meknes &amp; Volubilis Day Trip','Meknes &amp; Volubilis Day Trip',pic('','Roman basilica of Volubilis with Moulay Idriss on the hill behind','volubilis-basilica-moulay-idriss-card.webp'),'Full day','Roman mosaics first, then the gates of Meknes.',None,['Volubilis: about 2 h 15 away','Meknes: about 1 h 45 away','Back in Rabat by evening'])
card('Rabat Stop on Your Way','Rabat Stop between Two Cities','src="/assets/images/rabat-hassan-tower-bouregreg.jpg" alt="Hassan Tower and royal mausoleum above the Bouregreg river" width="754" height="886"',None,'Change city and see the capital on the same day.',None,['Start: Casablanca or its airport','End: Fes, Chefchaouen or Tangier','Bags stay in the car'])
card('Rabat Airport Transfer','Rabat Airport Transfer','src="/assets/images/fleet-minivan.jpg" alt="Private minivan used for Rabat airport transfers" width="1000" height="750"',None,'Your driver waits at arrivals with your name.',None,['Rabat-Salé airport','To your hotel or riad','Return trip on request'])

# nights
one=re.search(r'<li><article class="htour"><a class="htour__link" href="\.\./tours/3-day-desert-tour-rabat-merzouga-rabat\.html">.*?</article></li>',h,re.S)[0]
def night(u,title,img,days,desc,n,s,e):
    b=one.replace(RR,u); b=re.sub(r'<img [^>]*>','<img %s loading="lazy">'%img,b)
    b=b.replace('3 Days</span>',days+' Days</span>').replace('3-Day Sahara Desert Tour from Rabat',title)
    b=re.sub(r'(htour__desc">)[^<]*',lambda x:x[1]+desc,b)
    i=iter(['<b>Night here:</b> '+n,'<b>Start:</b> '+s,'<b>End:</b> '+e])
    return re.sub(r'(<span class="htour__fact"><svg.*?</svg>).*?</span>',lambda x:x[1]+next(i)+'</span>',b,flags=re.S)
cards=[night(T8,'8-Day Morocco Tour from Casablanca',pic('','Tiled arches in Meknes, one of the four imperial cities','meknes-tiled-archway-card.webp'),'8','Four imperial cities and one night in the desert.','the first','Casablanca','Marrakech'),
 night(T10,'10-Day Morocco Itinerary from Casablanca',pic('merzouga-couple-orange.jpg','Two travellers on a dune near Merzouga in evening light'),'10','Rabat, blue Chefchaouen, Fes, then the big dunes.','the first','Casablanca','Marrakech'),
 night(T13,'13-Day Morocco Tour from Marrakech to Casablanca',pic('marrakech-caleche-square.webp','Horse carriage on a square in Marrakech'),'13','Essaouira, the Sahara and Fes, with a calm finish.','the last','Marrakech','Casablanca')]
nights='''  <section class="hub-led section dtl-list" id="stay" aria-labelledby="rb-stay-title">
    <div class="wrap">
      <div class="head-row"><div><h2 id="rb-stay-title">Morocco Tours with a Night in Rabat</h2><p class="m-paras hub-lead">%s</p></div></div>
      <ul class="htours__list dtl-grid">
        %s
      </ul>
    </div>
  </section>
'''%(P('A night here works best at the start or the end of a tour.','You land in Casablanca, see the mosque and sleep somewhere quiet. Or you slow down in Rabat before the flight home.'),'\n        '.join(cards))
sub('  <section class="section rb-day" id="rabat-day"',nights+'  <section class="section rb-day" id="rabat-day"')

# one day
rx(r'(id="rb-day-title">).*?</p>',lambda m:m[1]+'What to See in Rabat in One Day</h2>\n      <p class="m-paras">'+P('Four places fill a good day: Chellah, the Hassan Tower, the kasbah and the medina.','Together they need a little over four hours, so lunch is never rushed. Take a taxi between the first three. From the kasbah you walk into the medina.')+'</p>')
it2=iter([('Chellah','Start here, before the sun is high. A Roman street, a ruined mosque and stork nests share one walled garden. The ticket is 70 MAD.'),
 ('Hassan Tower &amp; Mausoleum','A minaret left unfinished in 1199, facing the tomb of two kings. Entry is free for everyone. Cover your shoulders and knees.'),
 ('Kasbah of the Udayas','Walk up through the great gate to the terrace. The river meets the Atlantic below you, with Salé on the other bank.'),
 ('The medina','Rue des Consuls sells rugs, leather and lamps. Sellers are relaxed here, so it is a good place to buy your first souvenir.')])
rx(r'(<div class="dt-prog__card"><span class="dt-prog__t">[^<]*</span>)<h3>.*?</p>',lambda m:(lambda x:m[1]+'<h3>%s</h3><p>%s</p>'%x)(next(it2)),4)
rx(r'<h3 id="rb-note-title">.*?</aside>','''<h3 id="rb-note-title">Shorter or Longer Visit</h3>
        <ul>
          <li><b>Half a day:</b> see the Hassan Tower and the kasbah.</li>
          <li><b>Two days:</b> add the Mohammed VI Museum, closed on Tuesday, and Salé across the river.</li>
          <li><b>City view:</b> the Mohammed VI Tower deck needs a ticket for a fixed time. It closes on Monday.</li>
        </ul>
        <p>More ideas are in our '''+L(BLOG,'guide to things to do in Rabat')+'''. To hear the stories behind the walls, go with a guide.</p>
        <a class="hdest__btn" href="../tours/rabat-private-city-tour.html">View the City Tour</a>
      </aside>''')

# where to stay
def area(ic,t,*p): return '''        <li><article class="happart-card">
          <span class="happart-card__ic">%s</span>
          <h3>%s</h3>
          <p class="m-paras">%s</p>
        </article></li>
'''%(ic,t,P(*p))
stay='''  <section class="hub-led happart mz-combos fs-days ag-days" id="where-to-stay" aria-labelledby="rb-where-title">
    <div class="wrap happart__in">
      <header class="hrev__head happart__head">
        <h2 id="rb-where-title">Where to Stay in Rabat</h2><p class="fs-days__lead">For one night, sleep in the medina or in Hassan. Both are close to the sights. Choose Agdal if you leave early by train.</p>
      </header>
      <ul class="happart__grid">
%s      </ul>
      <p class="sdh-note">Hay Riad is modern and green, but far from the old city. It suits a work trip better than a short visit. Not sure? %s and we suggest an area.</p>
    </div>
  </section>
'''%(area(ARCH,'Medina, for a Riad','Small riads stand on lanes near the kasbah.','You walk to the souks and the river. Cars cannot reach most doors, so ask where the driver stops.')
 +area(TOWER,'Hassan, for a Central Hotel','Hotels here have lifts and car access.','The Hassan Tower is close, and Rabat-Ville station and the tram are easy to reach.')
 +area(TRAIN,'Agdal, for Trains and Cafés','Fast trains to Casablanca and Tangier stop here.','Streets are lined with cafés and local restaurants. Take a taxi or the tram to the old city.'),L('../contact.html','Send us your plan'))
sub('  <section class="happart mz-doors tg-doors fs-getting" id="on-your-way"',stay+'  <section class="happart mz-doors tg-doors fs-getting" id="on-your-way"')

# reaching
rx(r'(<h2 id="rb-way-title">).*?</p>',lambda m:m[1]+'How to Reach Rabat from Casablanca, Fes or the Airport</h2>\n        <p class="m-paras tg-lead">'+P('Rabat is on the main road and rail line between Casablanca, Fes and Tangier.','The train is good for light bags. A private car lets you stop, and nobody carries suitcases through a station.')+'</p>')
sub('"note":"About 2 h 20"' if '"note":"About 2 h 20"' in h else '"note": "About 2 h 20"','"note":"About 2 h 30"')
def door(ic,t,p,*ls): return '''        <li><article class="happart-card">
          <span class="happart-card__ic">%s</span>
          <h3>%s</h3>
          <p>%s</p>
          <p class="mz-doors__links">%s</p>
        </article></li>
'''%(ic,t,p,' '.join(L(*x) for x in ls))
doors='      <ul class="happart__grid">\n'+door(CAR,'Casablanca to Rabat','90 km, or about 1 h 15 by car. From Casablanca airport, allow 1 h 25. Trains take about an hour from the city.',('casablanca.html','Casablanca guide'))+\
 door(PLANE,'Rabat-Salé Airport','About 10 km from the centre, or 20 minutes. Taxis wait outside, or your driver meets you at the door.',('../contact.html','Ask for a pick-up'))+\
 door(ROAD,'Rabat to Fes','200 km, or about 2 h 30. Leave in the morning and see Volubilis and Meknes before you arrive.',('fes.html','Fes guide'))+\
 door(ARCH,'Rabat to Tangier or Chefchaouen','Tangier is about 2 h 50 by road. Chefchaouen takes over 4 hours, so stay the night there.',('tangier.html','Tangier'),('chefchaouen.html','Chefchaouen'))+'      </ul>\n'
rx(r'(class="rmap__data">(?:(?!</figure>).)*</figure>\n)',lambda m:m[1]+doors)

# faq
Q=[('Is Rabat worth visiting, or is it dull?',['Yes, if you like history and fresh air more than noise.','It has fewer shops and shows than Marrakech. If you want a lively medina, book our '+L('../tours/fes-medina-guided-tour.html','Fes medina tour')+' and stop in Rabat on the way.']),
('How many days do you need in Rabat?',['One full day is right for most people.','Stay two if you enjoy museums or want a slow start after a long flight. With only a few hours, see the Hassan Tower and the kasbah.']),
('Is Rabat safe for tourists and solo women?',['Most visitors, women alone included, say they feel at ease here by day.','Some still meet unwanted comments. Keep walking and do not answer. After dark, take a taxi, even for a short ride.']),
('How do we avoid fake guides at the kasbah?',['Someone at the gate may say it is closed, or that you need a guide.','Neither is true. The lanes are free and easy to follow alone. A guide booked in advance never waits at the gate for clients.']),
('How do taxis work in Rabat?',['Small blue taxis have a meter. Check that it is on before you leave.','They stay inside Rabat, so they do not cross to Salé. For the airport or another town, take a large taxi and agree the price first.']),
('Which days are sights closed in Rabat?',['The Mohammed VI Museum closes on Tuesday, and the Mohammed VI Tower deck on Monday.','On Friday, some medina shops shut around midday. Ramadan should start around 8 February 2027. Many places then close earlier, so visit in the morning.']),
('Can non-Muslims enter the Mausoleum of Mohammed V?',['Yes. You look down on the tomb from a gallery above.','Wear a top with sleeves and trousers or a long skirt. The room is quiet, so keep your voice low.']),
('Does Rabat have a beach?',['There is a sandy one just below the kasbah.','It fills up on hot days, and the ocean has strong waves. For a beach holiday, choose '+L('agadir.html','Agadir')+' instead.']),
('What is the best time to visit Rabat?',['March to May, and October to November.','Afternoons reach about 20&nbsp;°C in March and 24&nbsp;°C in May. August stays near 28&nbsp;°C, much cooler than Marrakech. Most rain falls from October to April.']),
('Can we visit Rabat with our luggage?',['Yes, with a private car between two cities.','Your suitcases stay in the vehicle while you see the sights. Send us both cities and your hours, and we plan the stops.']),
('How do I book and pay for a tour from Rabat?',['Write to us with the form or on WhatsApp.','A bank transfer of 20–30% holds your date. You pay the balance when you arrive, by card or in cash (EUR, USD or MAD). You can cancel free of charge until 24 hours before.'])]
ic=re.search(r'<span class="hfaq-item__ic">.*?</span>',h,re.S)[0]
items='\n'.join('''          <details class="hfaq-item"%s>
            <summary><h3>%s</h3>%s</summary>
            <div class="hfaq-item__a"><p class="m-paras">%s</p></div>
          </details>'''%(' open' if i==0 else '',q,ic,P(*a)) for i,(q,a) in enumerate(Q))
rx(r'<div class="hfaq__list">.*?\n        </div>','<div class="hfaq__list">\n'+items+'\n        </div>')
sub('<h2 id="rb-faq-title">Rabat FAQ</h2>','<h2 id="rb-faq-title">Visiting Rabat FAQ</h2>')
plain=lambda s:re.sub(r'\s+',' ',html.unescape(re.sub(r'<[^>]+>','',s)).replace('\xa0',' ')).strip()
faq={"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":plain(q),"acceptedAnswer":{"@type":"Answer","text":plain(' '.join(a))}} for q,a in Q]}
S='https://moroccotourshub.com/'
lst=[(RR,'3-Day Sahara Desert Tour from Rabat'),(RM,'3-Day Rabat to Merzouga Desert Tour'),(CITY,'Rabat City Tour'),(T8,'8-Day Morocco Tour from Casablanca'),(T10,'10-Day Morocco Itinerary from Casablanca'),(T13,'13-Day Morocco Tour from Marrakech to Casablanca')]
col={"@context":"https://schema.org","@type":"CollectionPage","name":T,"description":M,"url":S+'destinations/rabat.html',"mainEntity":{"@type":"ItemList","name":"Rabat city tour, desert tours and tours with a night in Rabat","itemListElement":[{"@type":"ListItem","position":i+1,"url":S+u[3:],"name":n} for i,(u,n) in enumerate(lst)]}}
J=lambda o:'<script type="application/ld+json">'+json.dumps(o,ensure_ascii=False,separators=(',',':'))+'</script>'
rx(r'<script type="application/ld\+json">\{"@context":"https://schema.org","@type":"FAQPage".*?</script>',J(faq)+'\n'+J(col))

# closing blocks
rx(r'(<h2 id="dtl-comb">).*?</p>',lambda m:m[1]+'Put Rabat on Your Morocco Route</h2><p>Already have a tour in mind? We can add a stop or a night in Rabat, and move the other days to fit.</p>')
rx(r'(<img class="hcta__bg" )src="[^"]*" alt="[^"]*" width="\d+" height="\d+"',lambda m:m[1]+pic('','Ocean waves below the terrace of the Kasbah of the Udayas in Rabat','rabat-udayas-ocean.webp'))
rx(r'(<h2 id="hcta-title">).*?</p>',lambda m:m[1]+'Plan Your Day or Night in Rabat</h2>\n      <p class="hcta__sub">Send us your dates and your cities before and after. We reply with a clear plan and price.</p>')

for u in set(re.findall(r'href="(\.\./[^"#?]+|[a-z-]+\.html)"',h)):
    assert os.path.exists(os.path.normpath(os.path.join('destinations',u))),u
for s in re.findall(r'src="(/assets/images/[^"]+)"',h): assert os.path.exists('.'+s),s
for s in re.findall(r'ld\+json">(.*?)</script>',h,re.S): json.loads(s)
json.loads(re.search(r'rmap__data">(.*?)</script>',h,re.S)[1])
open(F,'w',encoding='utf8',newline='').write(h.replace('\n',nl))
c=open('assets/css/styles.css',encoding='utf8',newline='').read()
for tail in (' {',' p {',' .sdh-link {',' .sdh-link:hover {'):
    a='#getting-here[aria-labelledby="es-get"] .happart-card'+tail; assert c.count(a)==1,(a,c.count(a))
    c=c.replace(a,a[:-2]+', #where-to-stay .happart-card'+tail[:-2]+', #on-your-way[aria-labelledby="rb-way-title"] .happart-card'+tail)
open('assets/css/styles.css','w',encoding='utf8',newline='').write(c)
print('ok')
