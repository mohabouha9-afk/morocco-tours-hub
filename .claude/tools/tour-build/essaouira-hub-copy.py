# One-off: rewrote destinations/essaouira.html on 2026-12-23. Copy the idea, never re-run.
import re, json, html, os
from PIL import Image
F='destinations/essaouira.html'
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
def pic(src,alt,width=900,cap=150):
    out=os.path.splitext(src)[0]+'-card.webp'
    if not os.path.exists(D+out):
        im=Image.open(D+src).convert('RGB')
        if im.width>width: im=im.resize((width,round(im.height*width/im.width)),Image.LANCZOS)
        for q in (80,74,68,62,55,48):
            im.save(D+out,'WEBP',quality=q,method=6)
            if os.path.getsize(D+out)<=cap*1024: break
    w,g=Image.open(D+out).size; print(out,w,g,os.path.getsize(D+out)//1024,'KB')
    return 'src="/assets/images/%s" alt="%s" width="%d" height="%d"'%(out,alt,w,g)
DT='../tours/marrakech-to-essaouira-day-trip.html'; T3='../tours/3-day-marrakech-essaouira-tour.html'
T4='../tours/4-day-marrakech-essaouira-agadir-tour.html'; T6='../tours/6-day-morocco-tour-agadir-essaouira-marrakech.html'
T7='../tours/7-day-coastal-morocco-tour-from-marrakech.html'; T12='../tours/12-day-marrakech-to-casablanca-tour.html'
T14='../tours/14-day-morocco-tour-from-marrakech.html'; T18='../tours/18-day-atlantic-morocco-tour-marrakech-to-dakhla.html'

# head
T='Visit Essaouira, Morocco: Day Trips, Nights & Coast Tours'; TE=T.replace('&','&amp;')
M='Visit Essaouira on a private day trip from Marrakech, or stay a night or two by the sea. Drive times, wind, sights and coast tours compared.'
sub('Visit Essaouira with a Local: Private Day Trips, Tours &amp; Tips',TE,3)
rx(r'Visit Essaouira, the walled port on the Atlantic: a private day trip[^"]*',M,3)
rx(r'<meta name="keywords" content="[^"]*">','<meta name="keywords" content="visit Essaouira, is Essaouira worth visiting, how many days in Essaouira, best time to visit Essaouira, how to get to Essaouira, Essaouira or Agadir">')

# hero
sub('alt="The Essaouira sea bastion at sunset with fishing boats"','alt="Visit Essaouira: blue fishing boats and the old port tower at sunset"')
rx(r'<h1>.*?</h1>','<h1>Visit Essaouira<span class="script">Day trips, nights by the sea and coast tours</span></h1>')
rx(r'(<p style="max-width:640px[^>]*>).*?</p>',lambda m:m[1]+'Leave the heat of Marrakech after breakfast and be by the Atlantic before lunch. Come for the day with your own driver. Or sleep behind the old sea walls and wake up to the sound of gulls.</p>')
it=iter([('Stay 1 or 2 nights','For the sunset and a slow morning.'),('Marrakech 2.5 to 3 h','By road, almost all flat.'),('Agadir about 3 h','By the coast road.'),('Best in autumn','Mild air and less wind.')])
def tr(m): a,b=next(it); return '<b>%s</b><small>%s</small></div>'%(a,b)
rx(r'<b>[^<]*</b><small>[^<]*</small></div>',tr,4)

# worth visiting
rx(r'(id="es-intro-title">).*?</p>\s*<p class="m-paras fs-why2">.*?</p>',lambda m:m[1]+'Is Essaouira Worth Visiting?</h2>\n      <p class="m-paras">'+P(
 'Yes, if you want sea air and a quiet old town after the noise of Marrakech.',
 'The medina is small, flat and closed to cars. Blue boats fill the port, and the beach starts just outside the walls.')+'</p>\n      <p class="m-paras fs-why2">'+P(
 'People come here to walk, eat fish and do very little. Sellers are calmer than in the big cities.',
 'Do you dream of lying on a warm beach all day? <a href="agadir.html">Agadir</a> has a more sheltered bay, and one tour can show you both.')+'</p>')
for a,b in [('How to Visit','Day or Night'),('Day Trip &amp; 3 Days','From Marrakech'),('Nights Here','Longer Tours'),('Things to Do','What to See')]: sub('<span>%s</span>'%a,'<span>%s</span>'%b)

# day, one night, two
def card(title,body,sec):
    global h
    i=h.index(sec); j=h.index('</section>',i); s=h[i:j]
    s,c=re.subn(r'<h3>%s</h3>.*?</article>'%re.escape(title),lambda m:body+'\n        </article>',s,flags=re.S); assert c==1,(title,c)
    h=h[:i]+s+h[j:]
def day(t,ps,links): return '<h3>%s</h3>\n          <p class="m-paras">%s<span class="fs-days__links">%s</span></p>'%(t,P(*ps),''.join(L(u,x) for u,x in links))
rx(r'(<h2 id="es-visit">).*?</p>',lambda m:m[1]+'Essaouira for a Day, One Night or Two</h2><p class="fs-days__lead">One night suits most people. A day works well if your hotel is in Marrakech, and two nights give you a day with no driving.</p>')
V='id="how-to-visit"'
card('A Day Trip',day('One Day',['We leave Marrakech at 08:00 and arrive before 11:00.','You have about 5 hours for the medina, the walls and lunch, and you are back around 19:00.'],[(DT,'The day trip')]),V)
card('One Night',day('One Night',['You see the sun go down over the ocean, then walk to dinner.','In the morning the lanes are quiet, because the day visitors are still on the road.'],[(T3,'3 days from Marrakech'),(T4,'4 days to Agadir')]),V)
card('Down the Coast',day('Two Nights',['One full day is yours.','Walk far along the beach, sit with the wood carvers or take a kitesurf lesson. Nobody asks you to be anywhere.'],[(T7,'7-day coast tour'),(T14,'14-day round trip')]),V)
rx(r'(id="how-to-visit".*?)<p class="sdh-note">.*?</p>',lambda m:m[1]+'<p class="sdh-note">Not sure how many nights fit your trip? '+L('#enquiry','Send us your dates')+' and we tell you what we would do.</p>')

# cards
rx(r'(<h2 id="es-tours">).*?</p>',lambda m:m[1]+'Essaouira Trips from Marrakech</h2><p class="m-paras hub-lead">'+P('Both trips start and end at your hotel in Marrakech, with a private car.','Take the day trip if your nights are already booked. Take the 3-day tour if you still can choose.')+'</p>')
rx(r'(<h2 id="es-stay-title">).*?</p>',lambda m:m[1]+'Tours with a Stay in Essaouira</h2><p class="m-paras hub-lead">'+P('These three tours sleep in Essaouira and go on along the coast.','Choose by the city where you land and the city you fly home from.')+'</p>')
def tour(i,img,desc):
    rx(r'(<li id="%s">.*?<img )src=.*?( loading="lazy".*?htour__desc">).*?</p>'%i,lambda m:m[1]+img+m[2]+desc+'</p>')
tour('es-day',pic('essaouira-skala-port.jpg','Port tower and turquoise fishing boats in Essaouira'),'Medina walk with a local guide, then lunch by the port.')
tour('es-3day',pic('essaouira-sea-walls-dusk.webp','Sea walls of Essaouira under a pink evening sky'),'A guided day in Marrakech, then a night by the ocean.')
tour('es-4day',pic('taghazout-porch-surf-view.jpg','View of the waves from a terrace in Taghazout'),'One way by the sea, with a night in Taghazout.')
tour('es-6day',pic('taghazout-blue-boats-beach.webp','Blue fishing boats on the sand in Taghazout'),'Land in Agadir, follow the coast, fly from Marrakech.')
tour('es-7day',pic('taghazout-surfers-sunset.jpg','Two surfers on the beach at sunset near Taghazout'),'A free day in Essaouira, then Imsouane and Taghazout.')
rx(r'(id="tours".*?)<p class="sdh-note">.*?</p>',lambda m:m[1]+'<p class="sdh-note">Too much driving for one day? The <a href="../tours/marrakech-ourika-valley-day-trip.html">Ourika Valley day trip</a> is only about an hour from Marrakech. See all our <a href="../day-trips.html">day trips</a>.</p>')
rx(r'(id="stay".*?)<p class="sdh-note">.*?(</p>|\n    </div>)',lambda m:m[1]+'<p class="sdh-note">Want the Sahara and the ocean in one trip? The <a href="%s">12-day Marrakech to Casablanca tour</a> and the <a href="%s">14-day tour from Marrakech</a> both give you two nights here. So does the <a href="%s">18-day Marrakech to Dakhla tour</a>, which follows the Atlantic south.</p>'%(T12,T14,T18)+('' if m[2]=='</p>' else m[2]))

# sights
rx(r'(<h2 id="es-city">).*?</p>',lambda m:m[1]+'Essaouira Medina, Port and Beach</h2><p class="m-paras hub-lead">'+P('Everything here is close together, so you can see it on foot.','Start at the port, because its tower closes first. Keep the town walls for the end of the day.')+'</p>')
C='id="in-town"'
for old,new,t in [
 ('The Medina','The Medina','White walls, blue shutters and straight lanes. The old town, once called Mogador, is a UNESCO site since 2001.'),
 ('The Skala Ramparts','The Town Walls','Old bronze cannons point at the ocean. Come before sunset and find a place on the wall.'),
 ('The Fishing Port','Port and Skala Tower','Climb the Skala du Port for the view over the boats. Entry is 60 MAD, until about 17:00.'),
 ('The Beach','The Beach','A wide bay of firm sand for long walks, kitesurfing and camel rides. Agree the ride price first.'),
 ('The Mellah &amp; Bayt Dakira','Mellah and Bayt Dakira','The old Jewish quarter, with a restored house and synagogue. It may close on Saturday.'),
 ('Crafts &amp; Gnawa Music','Thuya Wood and Gnawa','Carvers work the scented thuya wood in small workshops. In the evening, listen for Gnawa music.')]:
    card(old,'<h3>%s</h3>\n          <p>%s</p>'%(new,t),C)
rx(r'(id="in-town".*?)<p class="sdh-note">.*?</p>',lambda m:m[1]+'<p class="sdh-note">You may know the walls already: they were the city of Astapor in Game of Thrones. The next Gnaoua festival is on 24 to 26 June 2027, so book your riad early. For more ideas, read our guide to the '+L('../blog/best-things-to-do-in-essaouira.html','best things to do in Essaouira')+'.</p>')

# getting here
rx(r'(<h2 id="es-get">).*?</p>',lambda m:m[1]+'Getting to Essaouira by Road or Air</h2>\n        <p class="m-paras tg-lead">'+P('Most visitors come by road from Marrakech. Essaouira has no train station.','Cars stop at the medina gates. A porter with a cart can take your bags to the riad.')+'</p>')
G='id="getting-here"'
def door(old,new,t,u,x): card(old,'<h3>%s</h3>\n          <p>%s</p>\n          <p class="mz-doors__links">%s</p>'%(new,t,L(u,x)),G)
door('From Marrakech','From Marrakech','About 180 km, 2.5 to 3 hours with a coffee stop. The road is nearly flat, with few bends.',DT,'Day trip from Marrakech')
door('From Agadir','From Agadir','About 175 km by the coast, around 3 hours. You can stop in Taghazout and Imsouane on the way.',T6,'6 days from Agadir')
door('By Air','By Air','The airport is about 15 km from town. A few European cities, Rabat and Casablanca have direct flights. Check the days first.','#enquiry','Ask about a pick-up')
door('By Bus','By Bus','About 3 hours from Marrakech, for 100 to 125 MAD. Good if you stay a few nights and travel light.',T3,'Or 3 days by private car')

# faq
Q=[
('Is a day trip enough, or should we stay a night?','A day is enough for the port, the medina and a long lunch. You miss the sunset and the quiet morning. If those are what you come for, take our %s and sleep inside the walls.'%L(T3,'3-day Marrakech and Essaouira tour')),
('Should we visit Essaouira or Agadir?','Choose Essaouira for old streets, seafood and character. Choose Agadir for a beach holiday with big hotels. They are about 3 hours apart, and our %s sleeps in Essaouira and ends in Agadir.'%L(T4,'4-day coast tour')),
('Is there a train, or is the bus better than a private car?','There is no train. The bus is cheap and fine for a longer stay. For one day, it takes too much of your time: you follow its timetable and need a taxi at each end. With us, you leave from your hotel door.'),
('How windy is Essaouira, and can we swim?','It is windy on many days from April to September, mostly in the afternoon. Pack a light jacket, and go to the beach in the morning. The sea is 17 to 21 °C. Swim only in the main bay, on a calm day.'),
('When is the best time to visit Essaouira?','October and November are our favourite months, with mild days and less wind. Winter is calm too, at 18 to 19 °C by day. In summer the wind is strong, but it is much cooler here than in Marrakech. Tuesday to Thursday is quietest.'),
('Is Essaouira safe, also for women travelling alone?','It is a relaxed town, and most visits go well. Women may still hear a comment or two. Do not leave bags on the sand while you swim. Late at night, take the lanes with lights and people.'),
('How do we avoid paying too much for fish at the port?','Ask the price per kilo, and watch them weigh the fish. Agree the total, with salad and drinks, before anything goes on the grill. On our %s, your guide helps you with this.'%L(DT,'Essaouira day trip')),
('How do I book and pay?','Send the form on this page or write to us on WhatsApp. A 20–30% deposit by bank transfer confirms your dates. You pay the rest on arrival, in cash (EUR, USD or MAD) or by card. Cancellation is free up to 24 hours before.')]
ic=re.search(r'<span class="hfaq-item__ic">.*?</span>',h,re.S)[0]
items='\n'.join('          <details class="hfaq-item"%s>\n            <summary><h3>%s</h3>%s</summary>\n            <div class="hfaq-item__a"><p>%s</p></div>\n          </details>'%(' open' if i==0 else '',q,ic,a) for i,(q,a) in enumerate(Q))
rx(r'(<div class="hfaq__list">\n).*?(\n        </div>\n        <div class="hdest__more)',lambda m:m[1]+items+m[2])
sub('<h2 id="es-faq-title">Essaouira FAQ','<h2 id="es-faq-title">Essaouira Travel Tips and FAQ')

# closing
rx(r'(<h2 id="dtl-comb">).*?</p>',lambda m:m[1]+'Add Essaouira to a Longer Tour</h2><p>Does your route pass through Marrakech, Casablanca or Agadir? We can add a night or two by the ocean.</p>')
sub('alt="Blue fishing boats below the Skala du Port tower in Essaouira"','alt="Harbour of Essaouira full of blue boats, with the Skala du Port behind"')
rx(r'(<h2 id="hcta-title">).*?</p>',lambda m:m[1]+'Ask Us About Your Essaouira Trip</h2>\n      <p class="hcta__sub">Tell us when you travel and where you sleep before and after. We suggest a day, one night or two.</p>')

# schema
B='https://moroccotourshub.com/'
plain=lambda s: html.unescape(re.sub('<[^>]+>','',s))
faq={"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":plain(q),"acceptedAnswer":{"@type":"Answer","text":plain(a)}} for q,a in Q]}
i=h.index('id="tours"'); cards=re.findall(r'htour__link" href="\.\./(tours/[^"]+)".*?htour__title">(.*?)</h3>',h[i:h.index('id="in-town"')],re.S); assert len(cards)==5
col={"@context":"https://schema.org","@type":"CollectionPage","name":T,"description":M,"url":B+F,"mainEntity":{"@type":"ItemList","name":"Essaouira day trip and tours","itemListElement":[{"@type":"ListItem","position":n,"url":B+u,"name":plain(t)} for n,(u,t) in enumerate(cards,1)]}}
bc={"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":n,"name":a,"item":B+u} for n,(a,u) in enumerate([("Home",""),("Destinations","destinations/index.html"),("Essaouira",F)],1)]}
tag=lambda o:'<script type="application/ld+json">'+json.dumps(o,ensure_ascii=False,separators=(',',':'))+'</script>'
def ld(m):
    t=json.loads(m[1]).get('@type')
    return tag(faq) if t=='FAQPage' else tag(bc)+'\n'+tag(col) if t=='ItemList' else m[0]
rx(r'<script type="application/ld\+json">(.*?)</script>',ld,3)
open(F,'w',encoding='utf8',newline='').write(h.replace('\n',nl))
s=open('sitemap.xml',encoding='utf8',newline='').read()
s,c=re.subn(r'(destinations/essaouira\.html</loc><lastmod>)[\d-]+',r'\g<1>2026-12-23',s); assert c==1
open('sitemap.xml','w',encoding='utf8',newline='').write(s)
print('ok',len(T),len(M))
