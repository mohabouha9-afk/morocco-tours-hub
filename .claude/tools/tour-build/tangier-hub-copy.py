# One-off: rewrote destinations/tangier.html on 2026-12-23. Copy the idea, never re-run.
import re, json, html, os
from PIL import Image
F='destinations/tangier.html'
h=open(F,encoding='utf8',newline='').read()
nl='\r\n' if '\r\n' in h else '\n'
h=h.replace('\r\n','\n')
def sub(a,b,n=1):
    global h
    c=h.count(a)
    assert c==n,(c,a[:90])
    h=h.replace(a,b)
def rx(p,b,n=1):
    global h
    h,c=re.subn(p,lambda m:b(m) if callable(b) else b,h,flags=re.S)
    assert c==n,(c,p[:90])
T='Visit Tangier, Morocco: Ferry Ports, Day Trips &amp; Tours'
M='Visit Tangier with a local team: which ferry port you need, cruise stops, day trips to Chefchaouen and Asilah, private tours, how long to stay and weather.'
sub('Tangier Travel Guide: Ports, Day Trips &amp; Private Tours',T,3)
sub('Plan your time in Tangier: how long to stay, Tanger Ville or Tanger Med port, being met on arrival, and a private day trip to Chefchaouen.',M,3)
sub('content="Tangier, Tangier travel guide, Tangier day trips, Tangier port, Tangier private tour"','content="visit Tangier, Tangier Morocco, Tangier ferry port, Tangier day trips, Tangier city tour"')
# hero
sub('<div class="page-hero__bg"><img src="/assets/images/tangier-hero.jpg" alt="Tangier kasbah walls and the lit seafront road at dusk"','<div class="page-hero__bg"><img src="/assets/images/tangier-hero.webp" alt="Visit Tangier: the Kasbah walls above the seafront road at dusk"')
rx(r'<h1>.*?</h1>','<h1>Visit Tangier<span class="script">Ferry arrivals, day trips and private tours</span></h1>')
sub('Arriving by ferry, cruise, flight or from Fes? See what fits your time in Tangier. All private with our local team, and the price agreed before you come.','Spain is one hour away by ferry, and blue Chefchaouen two hours by road. We meet you at the port, the airport or your hotel, and the day is yours alone.')
facts=[('One or two nights','The city first, then Chefchaouen.'),('Two ferry ports','Tanger Ville is the one in town.'),('Name sign on arrival','At the port, airport or station.'),('Best months','April to June, September, October.')]
it=iter(facts)
rx(r'<b>[^<]*</b><small>[^<]*</small></div>',lambda m:'<b>%s</b><small>%s</small></div>'%next(it),4)
# intro
sub('id="tg-intro-title">Why Tangier?</h2>','id="tg-intro-title">What Is Tangier Known For?</h2>')
rx(r'<p class="m-paras"><span>Spain on the horizon.*?</p>','<p class="m-paras"><span>Tangier is known for its Kasbah above the Strait, its old cafés and the short ferry from Spain. It was an international city until 1956, and Matisse and Paul Bowles both worked here.</span> <span>When you visit Tangier, you hear Arabic, French and Spanish on the same street. On a clear day you see Spain from the Kasbah walls.</span> <span>One day covers the old town and Cap Spartel. Stay a second night and you can add Chefchaouen.</span></p>')
for a,b in [('Getting Here','Arriving'),('Our Tours','Tours'),('Month by Month','Weather'),('Things to Do','Sights'),('Good to Know','Tips')]: sub('<span>%s</span></a></li>'%a,'<span>%s</span></a></li>'%b)
# arriving
sub('id="tg-come">How Are You Arriving?','id="tg-come">Tangier Ferry Ports, Airport and Train Station')
rx(r'<p class="m-paras tg-lead"><span>Most travellers reach.*?</p>','<p class="m-paras tg-lead"><span>Tangier has two ports, and mixing them up is the classic mistake. Tanger Ville is in town, below the medina. Tanger Med is about 40 km east, or 45 minutes by car.</span> <span>Look for the port name on your ticket and send it to us. Your driver waits at the right one, with your name on a sign.</span></p>')
sub('Tarifa boats dock in town; Algeciras boats at Tanger Med, about 50 km out. We meet you at either.','From Tarifa you land in town after about an hour. From Algeciras you land at Tanger Med.')
sub('Only a few hours ashore? We plan a private city tour around your ship’s times.','We start from your all-aboard time and plan the day backwards. Tell us which port your ship uses.')
sub('<h3>By Flight or Train</h3>','<h3>By Plane or Train</h3>')
sub('Your driver waits for you at the airport or station, so there is no taxi bargaining.','The airport is 15 to 30 minutes from the centre. Your car is booked before you land, so there is no fare to argue.')
sub('Come by private transfer, and stop in blue Chefchaouen on the way if you like.','The direct drive takes 4 to 5 hours. With more days, break it in Chefchaouen.')
# tours
sub('id="tg-tours">Our Tangier Tours','id="tg-tours">Chefchaouen, Fes and Sahara Tours from Tangier')
rx(r'<p class="m-paras tg-lead"><span>Our private Tangier tours are for.*?</p>','<p class="m-paras tg-lead"><span>From Tangier the road runs south: first Chefchaouen, then Fes, then the Sahara. With five days, choose the north or a fast desert route. With eight, you sleep two nights by the dunes.</span> <span>Each tour is private and can change. <a class="sdh-link" href="../contact.html">Tell us your dates</a> and we adapt it.</span></p>')
def card(href,title,img,alt,desc,oldtitle):
    global h
    i=h.index('<a class="htour__link" href="%s"'%href); j=h.index('</a></article></li>',i); c=h[i:j]
    c,a=re.subn(r'<img [^>]*>',lambda m:img_tag(img,alt),c); 
    c,b=re.subn(r'(<h3 class="htour__title">).*?(</h3>)',lambda m:m[1]+title+m[2],c)
    c,d=re.subn(r'(<p class="htour__desc">).*?(</p>)',lambda m:m[1]+desc+m[2],c,flags=re.S)
    assert (a,b,d)==(1,1,1),href
    h=h[:i]+c+h[j:]
D='assets/images/'
def img_tag(src,alt):
    base,ext=os.path.splitext(src); out=src
    if os.path.getsize(D+src)>150*1024 or ext=='.jpg':
        out=base+'-card.webp'
        if not os.path.exists(D+out):
            im=Image.open(D+src).convert('RGB')
            if im.width>900: im=im.resize((900,round(im.height*900/im.width)),Image.LANCZOS)
            for q in (80,74,68,62,55):
                im.save(D+out,'WEBP',quality=q,method=6)
                if os.path.getsize(D+out)<=150*1024: break
    w,g=Image.open(D+out).size
    print(out,w,g,os.path.getsize(D+out)//1024,'KB')
    return '<img src="/assets/images/%s" alt="%s" width="%d" height="%d" loading="lazy">'%(out,alt,w,g)
W='https://wa.me/212621460083?text=Hello!%20I%20would%20like%20information%20about%20a%20'
card('../tours/5-day-tangier-chefchaouen-fes-tour.html','5-Day Tangier, Chefchaouen &amp; Fes Tour','chefchaouen-city.webp','Blue and white houses of Chefchaouen on the hillside','The north at an easy pace, with two nights in Fes.','')
card('../tours/5-day-morocco-tour-tangier-to-marrakech.html','5-Day Morocco Tour from Tangier to Marrakech','tangier-medina-rooftops.jpg','Rooftops of the Tangier medina','The quick way south, with one night in a desert camp.','')
card('../tours/8-day-morocco-tour-from-tangier.html','8-Day Morocco Tour from Tangier to Marrakech','grand-fes-blue-gate.jpg','The Blue Gate of Fes at the entrance to the medina','A full day in Fes and two nights by the Merzouga dunes.','')
card('../tours/14-day-tangier-to-tangier-tour.html','14-Day Morocco Tour from Tangier and Back','rabat-udayas-ocean.webp','Atlantic waves below the Kasbah of the Udayas in Rabat','South by the ocean, back by the Sahara and Fes.','')
# trips
sub('id="tg-trips">Tangier Day Trips','id="tg-trips">Tangier City Tour and Day Trips')
rx(r'<p class="m-paras tg-lead"><span>With one free day.*?</p>','<p class="m-paras tg-lead"><span>For a first day, take the city tour. For a second, Chefchaouen is the favourite, about two hours away. Asilah and Tetouan are closer, about an hour or less by road.</span> <span>We pick you up at your hotel or at the port. If you would rather sleep in the blue town, read our <a class="sdh-link" href="../destinations/chefchaouen.html">Chefchaouen page</a>.</span></p>')
card('../tours/tangier-to-chefchaouen-day-trip.html','Tangier to Chefchaouen Day Trip','grand-chefchaouen-blue.jpg','Blue houses of Chefchaouen below the Rif Mountains','Five hours in the blue town, partly with a local guide.','')
card(W+'private%20city%20tour%20from%20Tangier.','Private Tangier City Tour','tangier-kasbah-walls-sea.jpg','The Kasbah walls of Tangier above the sea','Kasbah, souks and sea views, timed to your ship or ferry.','')
card(W+'day%20trip%20to%20Asilah%20from%20Tangier.','Asilah Day Trip','asilah-blue-door.jpg','A blue door in a whitewashed wall in the Asilah medina','A small Atlantic town with murals and few hills.','')
card(W+'day%20trip%20to%20Tetouan%20from%20Tangier.','Tetouan Day Trip','tetouan-white-medina.jpg','White houses of Tetouan stacked up the hillside','A white medina with a Spanish-built quarter beside it.','')
card(W+'day%20trip%20to%20Akchour%20from%20Tangier.','Akchour Waterfalls Day Trip','akchour-waterfall.jpg','Waterfall and oleander flowers at Akchour in the Rif','A real walk in the Rif. For less walking, take Asilah.','')
# months
sub('id="tg-months-title">Tangier Month by Month','id="tg-months-title">When to Visit Tangier: Weather and Wind')
rx(r'<p class="m-paras tg-lead"><span>The best time to visit Tangier is.*?</p>','<p class="m-paras tg-lead"><span>Come from April to June, or in September and October. The days are mild and the light over the Strait is clear.</span> <span>Wind can blow at any time of year. On a windy day we do the medina first, where the lanes give shelter, and keep Cap Spartel for a calmer hour.</span></p>')
rx(r'<tbody>.*?</tbody>','''<tbody>
          <tr><th scope="row">April to June<small>Best time</small></th><td>Mild, then warm. Rain fades by June.</td><td>City walks, Chefchaouen and Akchour.</td></tr>
          <tr><th scope="row">July to August<small>Beach weather</small></th><td>Dry and sunny, about 29°C in August.</td><td>Sea in the afternoon, Kasbah early or late.</td></tr>
          <tr><th scope="row">September to October<small>Best time</small></th><td>The sea stays warm. Rain returns in October.</td><td>Asilah, Cap Spartel and a last swim.</td></tr>
          <tr><th scope="row">November to March<small>Wet season</small></th><td>About 16°C in January. November and December are wettest.</td><td>Medina, museums and cafés. Pack a rain jacket.</td></tr>
        </tbody>''')
# sights
sub('id="tg-todo-title">Things to Do in Tangier','id="tg-todo-title">Tangier Kasbah, Medina and Cap Spartel')
rx(r'<p class="m-paras"><span>Tangier gives you plenty.*?</p>','<p class="m-paras"><span>Start at the Grand Socco, walk through the medina and climb to the Kasbah gate that opens on the sea. Stop for mint tea at Café Hafa, on its terraces above the Strait.</span> <span>Cap Spartel is about 25 minutes west by car, where the Atlantic meets the Mediterranean. The Caves of Hercules are ten minutes further.</span></p>')
sub('>Read the Tangier Guide</a>','>Things to Do in Tangier</a>')
# tips
sub('id="tg-know-title">Good to Know','id="tg-know-title">Tangier Travel Tips')
tips=['Spain is 1 hour ahead of Morocco in winter and 2 hours in summer. Read ferry times in the local time of each port.',
'If someone offers to guide you, say “no, thank you” and keep walking. Agree the taxi fare before you get in.',
'The Kasbah Museum costs about 30 MAD and closes on Tuesdays. The Caves of Hercules cost 80 MAD.',
'The old town climbs all the way to the Kasbah. To save your legs, start at the top by car and walk down.',
'There is no dress code. Covered shoulders and knees draw less attention in the medina.',
'Ramadan is expected from about 8 February to 9 March 2027. Many cafés open only after sunset then.']
i=h.index('<section class="section tg-know"'); j=h.index('</section>',i); k=h[i:j]; it=iter(tips)
k,c=re.subn(r'<span>[^<]*</span></li>',lambda m:'<span>%s</span></li>'%next(it),k); assert c==6
h=h[:i]+k+h[j:]
# faq
sub('id="tg-faq-title">Tangier FAQ','id="tg-faq-title">Tangier Trip FAQ')
L=lambda u,t:'<a class="sdh-link" href="%s">%s</a>'%(u,t)
Q=[('Is Tangier worth a stop, or should we go straight to Chefchaouen?','Give it a day before you go on. Tangier has the sea, the Kasbah and a lively evening on the terraces. Chefchaouen is smaller, quieter and all about its blue lanes. The two work well together, so sleep one night in each.'),
('How many days should we spend in Tangier?','One full day covers the medina, the Kasbah and Cap Spartel. With two days, use the second for Chefchaouen, Asilah or Tetouan. Coming only for the day from Spain? Our %s follows the ferry times.'%L('../tours/tangier-day-tour-from-tarifa.html','day trip from Tarifa')),
('Is Tangier safe at night and for women travelling alone?','Most visits go without trouble. Women may hear comments in the street, and it is best to walk on without answering. After dark, keep to the busy seafront and main streets, and take a taxi back. With our guide you do not walk alone.'),
('What can we see in Tangier on a cruise stop?','A short stop gives you the medina, the Kasbah and a mint tea. With more hours we add Cap Spartel and the Caves of Hercules. From Tanger Ville you can reach the Grand Socco on foot in 10 to 15 minutes. From Tanger Med, allow 45 minutes by car each way.'),
('What happens if wind cancels the ferry?','Send us a WhatsApp message, day or night, and we move your pick-up to the new sailing. Going home by ferry? Keep a spare night before your flight. On our day trip from Tarifa, you change the date for free or get your deposit back.'),
('How do we travel from Tangier to Fes, Rabat or Casablanca?','The high-speed train reaches Rabat in about 1 h 20 and Casablanca in a little over 2 hours. For Fes, a private car takes 4 to 5 hours. Travelling the other way? Our %s stops in Chefchaouen.'%L('../tours/4-day-fes-to-tangier-via-chefchaouen.html','4-day tour from Fes')),
('Which area of Tangier should we stay in?','Choose the Kasbah or the medina for a small riad and a roof terrace. Cars stop at the gates, so pack light. Choose the seafront or the new town for a lift, a bigger room and pick-up at the door.'),
('Do we need dirhams, or are euros enough?','Carry some dirhams. Many shops near the port take euros, but often at a poor rate. Taxis, small cafés and museums want dirhams. You will find cash machines around the centre.'),
('How do I book and pay?','Send the enquiry form on this page, or write to us on WhatsApp. A 20–30% deposit by bank transfer confirms your booking. You pay the rest on arrival, in cash (EUR, USD or MAD) or by card. Cancellation is free up to 24 hours before.')]
i=h.index('<div class="hfaq__list">'); j=h.index('<div class="tg-enq"'); blk=h[i:j]
ic=re.search(r'<span class="hfaq-item__ic">.*?</svg></span>',blk,re.S)[0]
items=''.join('          <details class="hfaq-item"%s>\n            <summary><h3>%s</h3>%s</summary>\n            <div class="hfaq-item__a"><p>%s</p></div>\n          </details>\n'%(' open' if n==0 else '',q,ic,a) for n,(q,a) in enumerate(Q))
h=h[:i]+'<div class="hfaq__list">\n'+items+blk[blk.rindex('</details>')+len('</details>\n'):]+h[j:]
# strip + banner
sub('id="dtl-comb">Want Tangier in a longer tour?','id="dtl-comb">Tangier in a Longer Morocco Tour')
rx(r'<p>Our <a class="sdh-link" href="../tours/7-day-northern-morocco-tour.html">.*?</p>','<p>The <a class="sdh-link" href="../tours/7-day-northern-morocco-tour.html">7-day northern Morocco tour</a> gives you two nights in Tangier, then Chefchaouen and Fes. We can also add a Tangier day to any other route.</p>')
sub('id="hcta-title">Plan Your Days in Tangier','id="hcta-title">Plan Your Trip to Tangier')
rx(r'<p class="hcta__sub">.*?</p>','<p class="hcta__sub">Send us your dates and your ferry, ship or flight. We reply with a plan that fits your hours.</p>')
# schema
txt=lambda a:html.unescape(re.sub(r'<[^>]+>','',a))
B='https://moroccotourshub.com/'
S=lambda o:'<script type="application/ld+json">'+json.dumps(o,ensure_ascii=False,separators=(',',':'))+'</script>'
faq=S({"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":txt(a)}} for q,a in Q]})
bc=S({"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":n+1,"name":a,"item":B+u} for n,(a,u) in enumerate([("Home",""),("Destinations","destinations/index.html"),("Tangier","destinations/tangier.html")])]})
IL=[("5-day-tangier-chefchaouen-fes-tour","5-Day Tangier, Chefchaouen & Fes Tour"),("5-day-morocco-tour-tangier-to-marrakech","5-Day Morocco Tour from Tangier to Marrakech"),("8-day-morocco-tour-from-tangier","8-Day Morocco Tour from Tangier to Marrakech"),("14-day-tangier-to-tangier-tour","14-Day Morocco Tour from Tangier and Back"),("tangier-to-chefchaouen-day-trip","Tangier to Chefchaouen Day Trip"),("tangier-day-tour-from-tarifa","Tangier Day Trip from Tarifa")]
il=S({"@context":"https://schema.org","@type":"ItemList","name":"Private tours and day trips from Tangier","itemListElement":[{"@type":"ListItem","position":n+1,"url":B+"tours/"+u+".html","name":t} for n,(u,t) in enumerate(IL)]})
rx(r'<script type="application/ld\+json">\{"@context":"https://schema.org","@type":"FAQPage".*?</script>',bc+'\n'+il+'\n'+faq)
open(F,'w',encoding='utf8',newline='').write(h.replace('\n',nl))
