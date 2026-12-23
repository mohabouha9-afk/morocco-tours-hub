# One-off: rewrote destinations/agadir.html on 2026-12-23. Copy the idea, never re-run.
import re, json, html, os
from PIL import Image
F='destinations/agadir.html'
h=open(F,encoding='utf8',newline='').read()
nl='\r\n' if '\r\n' in h else '\n'
h=h.replace('\r\n','\n')
def sub(a,b,n=1):
    global h
    c=h.count(a); assert c==n,(c,a[:90]); h=h.replace(a,b)
def rx(p,b,n=1):
    global h
    h,c=re.subn(p,lambda m:b(m) if callable(b) else b,h,flags=re.S); assert c==n,(c,p[:90])
def P(*s): return ' '.join('<span>%s</span>'%x for x in s)
def L(u,t): return '<a class="sdh-link" href="%s">%s</a>'%(u,t)
D='assets/images/'
def img_tag(src,alt):
    base,ext=os.path.splitext(src); out=src
    if os.path.getsize(D+src)>150*1024 or ext=='.jpg':
        out=base+'-card.webp'
        if not os.path.exists(D+out):
            im=Image.open(D+src).convert('RGB')
            if im.width>900: im=im.resize((900,round(im.height*900/im.width)),Image.LANCZOS)
            for q in (80,74,68,62,55,48):
                im.save(D+out,'WEBP',quality=q,method=6)
                if os.path.getsize(D+out)<=150*1024: break
    w,g=Image.open(D+out).size
    print(out,w,g,os.path.getsize(D+out)//1024,'KB')
    return '<img src="/assets/images/%s" alt="%s" width="%d" height="%d" loading="lazy">'%(out,alt,w,g)
# head
T='Visit Agadir, Morocco: Day Trips, Beach &amp; Desert Tours'
M='Visit Agadir with a local team: private day trips to Paradise Valley and Taroudant, desert tours, how long to stay, airport pick-up and the best months.'
sub('Agadir, Morocco: Day Trips, Desert Tours &amp; Travel Tips',T,3)
sub('Agadir with a local operator: private day trips, desert tours from Agadir, the surf coast, how many days to stay, getting there and the weather month by month.',M,3)
# hero
sub('alt="Agadir bay and beach below the Oufella hill and its kasbah"','alt="Visit Agadir: the bay and the beach below the Oufella hill"')
rx(r'<h1>.*?</h1>','<h1>Visit Agadir<span class="script">Beach, day trips and desert tours</span></h1>')
sub('A wide Atlantic bay with mild winters, and your base for Paradise Valley, Taroudant, the surf coast and the Sahara.','Swim, walk by the sea and eat grilled fish in the winter sun. On the other days we drive you to the palm valleys, the surf villages or the Sahara.')
it=iter([('Four days or more','Beach time and two trips out.'),('45 minutes from the airport','We wait for you at Al Massira.'),('Sunny winters','About 21 °C by day in January.'),('3 hours to Marrakech','By motorway, in a private car.')])
rx(r'<b>[^<]*</b><small>[^<]*</small></div>',lambda m:'<b>%s</b><small>%s</small></div>'%next(it),4)
# intro
sub('id="ag-intro-title">Why Agadir?','id="ag-intro-title">Is Agadir a Good Holiday Destination?')
i=h.index('<p class="m-paras">',h.index('id="ag-intro-title"')); j=h.index('</div>',i)
h=h[:i]+'<p class="m-paras">'+P('Yes, if you want sun and sea first, and a taste of Morocco a short drive away.','People visit Agadir for its long sandy bay, its flat seafront walk and its warm days in winter.','The streets are modern, because the city was rebuilt after the 1960 earthquake.')+'</p>\n      <p class="m-paras fs-why2">'+P('The older Morocco begins just outside.','Taroudant still has its earth walls, 1 h 20 away. Paradise Valley hides its pools between palm trees, about an hour inland.','Sleep in one hotel and come back to the beach each evening, or take the road to the desert.')+'</p>\n    '+h[j:]
for a,b in [('Up the Coast','Coast'),('Things to Do','In Town'),('How Many Days','Stay'),('Getting Here','Arriving'),('Month by Month','Weather')]: sub('<span>%s</span></a></li>'%a,'<span>%s</span></a></li>'%b)
# leads
def lead(hid,title,paras,old=None):
    """new h2 text, then replace every <p> between the h2 and the end of its header"""
    global h
    h,c=re.subn(r'(id="%s">)[^<]*(</h2>)'%hid,lambda m:m[1]+title+m[2],h); assert c==1,hid
    i=h.index('id="%s"'%hid); i=h.index('</h2>',i)+5
    j=min(x for x in (h.find('</div>',i),h.find('</header>',i)) if x>0)
    blk=h[i:j]; ps=re.findall(r'<p class="[^"]*">',blk); assert len(ps)==len(paras),(hid,len(ps))
    k=iter(paras); blk=re.sub(r'(<p class="[^"]*">).*?</p>',lambda m:m[1]+next(k)+'</p>',blk,flags=re.S)
    h=h[:i]+blk+h[j:]
lead('ag-tours-title','Multi-Day Tours from Agadir',[
 P('The Sahara dunes at Merzouga are about 650 km from Agadir. That is 10 hours or more by road, so we split the way out over two days.','Three days is the shortest trip. With four, you spend less time in the car each day.','You sleep on the way in %s.'%L('../destinations/ouarzazate.html','Ouarzazate or at Aït Ben Haddou')),
 P('No desert this time? The 6-day tour follows the ocean to Essaouira and ends in Marrakech.','Every tour is private, and we collect you at your hotel or the airport. %s and we help you choose.'%L('../contact.html','Send us your dates'))])
lead('ag-trips-title','Private Day Trips from Agadir',[P('We pick you up at your hotel, and the car is only for your group.','You decide how long to stay at each place. We stop at argan shops only if you ask.')])
lead('ag-coast-title','Taghazout, Imsouane and Essaouira from Agadir',[
 P('One road runs north along the ocean and links these three places.','Taghazout takes an afternoon. Imsouane takes a day. %s deserves a night.'%L('../destinations/essaouira.html','Essaouira')),
 P('You can also go one way and not come back.','Our %s has two nights in Taghazout and one in Essaouira.'%L('../tours/6-day-morocco-tour-agadir-essaouira-marrakech.html','6-day tour to Marrakech'))])
lead('ag-todo-title','What to Do in Agadir',[P('The hilltop kasbah, the market and the seafront fill a relaxed day.','You can see all three without a tour. A short taxi ride is enough.')])
lead('ag-days-title','How Long to Stay in Agadir',[P('Four days is a good stay: two for the beach and the city, two for trips out.','On a week’s holiday, you also have time for the Sahara.')])
lead('ag-get-title','Agadir Airport, Cruise Port and Road Transfers',[P('Tell us your flight, ship or hotel, and your driver is there when you arrive.','There is no train to Agadir, so the last part of the trip is always by road.')])
lead('ag-months-title','Best Time to Visit Agadir',[P('For warm sea and clear days, come in September or October. For green valleys, come in March or April.','The ocean is fresh in every season. If you love warm water, book a hotel with a heated pool.')])
# cards
def card(anchor,img,alt,desc,title=None,facts=None):
    global h
    assert h.count(anchor)==1,(anchor,h.count(anchor))
    k=h.index(anchor); i=h.rindex('<li><article',0,k); j=h.index('</article></li>',k); c=h[i:j]
    if img: c,n=re.subn(r'<img [^>]*>',lambda m:img_tag(img,alt),c); assert n==1
    c,n=re.subn(r'(<p class="htour__desc">).*?(</p>)',lambda m:m[1]+desc+m[2],c,flags=re.S); assert n==1
    if title: c=re.sub(r'(<h3 class="htour__title">).*?(</h3>)',lambda m:m[1]+title+m[2],c)
    if facts:
        f=iter(facts); c,n=re.subn(r'(<span class="htour__fact"><svg.*?</svg>)[^<]*(</span>)',lambda m:m[1]+next(f)+m[2],c,flags=re.S); assert n==3,(anchor,n)
    h=h[:i]+c+h[j:]
    print(len(html.unescape(desc)),desc)
H='<h3 class="htour__title">%s</h3>'
card(H%'3-Day Desert Tour from Agadir to Merzouga','tinghir-oasis-kasbahs.jpg','Earth kasbahs above the palm oasis of Tinghir','One night in the dunes, when your time is short.')
card(H%'4-Day Agadir to Merzouga Desert Tour','desert-camp-aerial-circular.jpg','Desert camp seen from above in the dunes','Out by the Draa Valley and back by the gorges.')
card(H%'5-Day Agadir to Merzouga Desert Tour','rissani-spice-market.jpg','Spices for sale in the Rissani market','Two nights by the dunes, then home from Errachidia airport.')
card(H%'6-Day Agadir to Marrakech via Essaouira','taghazout-blue-boats-beach.webp','Blue fishing boats on the beach at Taghazout','Two nights in Taghazout, then Essaouira and Marrakech.')
card(H%'12-Day Morocco Tour from Agadir and Back','taroudant-ramparts.jpg','Earth ramparts of Taroudant','Desert, Fes, Chefchaouen and the coast, in one loop.')
card(H%'Paradise Valley Day Trip','paradise-valley-cliff-jump.webp','Rock pool between the cliffs of Paradise Valley near Agadir','Walk under the palms to the rock pools. Best in spring.',None,['About 1 h by car','Swimming when there is water','Short rocky walk'])
card(H%'Sand Dunes, Quad &amp; Sandboarding',None,None,'Small dunes above the ocean, for an active half day.',None,['Quad ride','Sandboarding','View over the Atlantic'])
card(H%'Taroudant &amp; Tiout Oasis Day Trip','taroudant-ramparts.jpg','Taroudant town walls under a blue sky','A walled market town, then a quiet palm grove.',None,['About 1 h 20 by car','Local souks','Tiout palm grove'])
card(H%'Souss-Massa 4x4 Day Trip','tiznit-coast-cliffs.webp','Atlantic coast and cliffs south of Agadir, near Tiznit','A river, a wild shore and birds in the national park.',None,['4x4 with driver','Birdwatching','Empty beaches'])
card(H%'Taghazout','taghazout-beach-cafes.jpg','Beach cafés above the sand at Taghazout','Watch the surfers from a café right above the sand.',None,['Surf village','Fishing boats','Good for sunset'])
card(H%'Imsouane','imsouane-surf-waves.webp','Long wave in the bay at Imsouane','A fishing bay with one very long, gentle wave.',None,['Full-day trip','Surf for beginners','Fresh fish'])
card(H%'Essaouira','essaouira-skala-sunset.jpg','Sea bastion of Essaouira at sunset','Old streets inside sea walls, best with a night there.',None,['Walled medina','Working port','Long windy beach'])
# in town
def block(old,new,*s):
    global h
    i=h.index('<h3>%s</h3>'%old); j=h.index('</p>',i)+4
    h=h[:i]+'<h3>%s</h3>\n          <p class="m-paras">%s</p>'%(new,P(*s))+h[j:]
block('The Hill and Its View','Agadir Oufella Kasbah and Cable Car','The old kasbah stands on the hill above the port, with the whole bay at your feet.','Go up by cable car or by road, in the afternoon when the mist is gone. In strong wind the cable car stops, and a taxi takes you up.')
block('Souk El Had','Souk El Had Market','Families from the city do their shopping here, among spices, olives, argan oil and leather.','It closes on Mondays. Bring small notes, and bargain for crafts but not for vegetables.')
block('Beach, Marina and Boats','Agadir Beach and Marina','The seafront path is flat and easy with a pushchair. It leads along the bay to the marina and its cafés.','Swim near the lifeguards and check the flag first. In the evening half the city walks here.')
block('Grey Days and Children','Hammam, Crocoparc and Cloudy Days','A cloudy morning is a good time for a hammam, a steam bath with a full body scrub.','Children like Crocoparc, a garden park with crocodiles just outside the city. It takes about half a day.')
# days
def days(old,new,txt):
    global h
    i=h.index('<h3>%s</h3>'%old); a=h.index('<p>',i)+3; b=h.index('<span class="fs-days__links">',i)
    h=h[:i]+'<h3>%s</h3>'%new+h[i+len('<h3>%s</h3>'%old):a]+txt+h[b:]
days('One or Two Days','One or Two Days','See the kasbah, the souk and the seafront first. On day two, choose Paradise Valley or Taroudant. Swap them if you start on a Monday.')
days('Three Days','Three or Four Days','Add a second trip, or an afternoon in Taghazout. You can also reach the Sahara in three days. You then end in Marrakech, so fly home from there.')
days('Five Days','Five Days to a Week','Rest by the sea, then take the 4-day tour to the dunes and Marrakech. Or give five days to the desert and fly from Errachidia.')
# arriving
def arr(t,new,txt):
    global h
    i=h.index('<h3>%s</h3>'%t,h.index('id="getting-here"')); a=h.index('<p>',i); b=h.index('</p>',a)+4
    h=h[:i]+'<h3>%s</h3>'%new+h[i+len('<h3>%s</h3>'%t):a]+'<p>'+txt+'</p>'+h[b:]
arr('By Plane','Agadir Airport','Al Massira airport is about 45 minutes from the beach. Your driver waits in the arrivals hall, so there is no taxi fare to discuss.')
arr('By Cruise Ship','Cruise Port','We meet you at the port. Send us your all-aboard time, and we plan the day backwards from it.')
arr('From Marrakech','From Marrakech','The motorway takes about 3 hours. With four days, come by Essaouira and Taghazout and see the coast on the way.')
arr('From Essaouira','From Essaouira','The drive takes about 3 hours, with the ocean on your right for long parts. Stop in Imsouane for fish by the water.')
# months
rows=[('March to May','Green valleys','About 23&nbsp;°C by day, 12–15&nbsp;°C at night. Sea 17–18&nbsp;°C.','Paradise Valley usually has water. Good weather for walking and for the desert.'),
('June to August','Busy beaches','25–27&nbsp;°C by day, with mist on many mornings. Sea 19–21&nbsp;°C.','Go inland early and swim after lunch. Book your hotel well ahead.'),
('September to November','Warmest sea','27&nbsp;°C in September, 24&nbsp;°C by November. Sea 19–22&nbsp;°C.','The easiest months to join beach days and a desert tour.'),
('December to February','Winter sun','21–22&nbsp;°C by day, 8–10&nbsp;°C at night. Sea 17–18&nbsp;°C.','Lunch outside, a jacket after sunset. Desert nights are cold, so pack warm layers.')]
i=h.index('<tbody>',h.index('id="month-by-month"')); j=h.index('</tbody>',i)
h=h[:i]+'<tbody>\n'+''.join('          <tr><th scope="row">%s<small>%s</small></th><td>%s</td><td>%s</td></tr>\n'%r for r in rows)+'        '+h[j:]
# faq
sub('id="ag-faq-title">Agadir FAQ','id="ag-faq-title">Agadir Holiday FAQ')
Q=[('Does Agadir have an old town?','No. The 1960 earthquake destroyed it, and only the kasbah walls on the hill recall the old city. For lanes, ramparts and craft souks, spend a day in Taroudant or a night in %s.'%L('essaouira.html','Essaouira')),
('Is Agadir safe for tourists and women travelling alone?','Most visits go without trouble. Beach sellers can insist, and women may hear comments. A short “no, thank you” and walking on works best. At night, stay on the lit seafront, take a taxi back and agree the fare first.'),
('Is there water in Paradise Valley all year?','No. The pools are fullest after winter rain, usually until about June. By late summer some can be very low or dry. Ask us the week before. If the water is gone, Taghazout or Taroudant makes a better day.'),
('Is Marrakech worth a day trip from Agadir?','It is possible, but you spend about six hours in the car. One night there is much better. You can also finish your holiday in Marrakech with our %s.'%L('../tours/4-day-desert-tour-agadir-merzouga-marrakech.html','4-day desert tour from Agadir')),
('Can we swim in the sea at Agadir?','Yes, when the flag allows it. The water is 17 to 22 °C, and currents can be strong even on a calm day. Stay close to the lifeguards. On a red flag day, use the hotel pool or let us take you inland.'),
('What can we see in Agadir on a cruise stop?','With a few hours, see the kasbah view, Souk El Had and the seafront. On a long stop, Paradise Valley or Taroudant is possible. The souk is closed on Mondays, so check which day your ship arrives.'),
('How much are the kasbah and the cable car?','Expect about 90 MAD to enter the kasbah and about 130 MAD for a return cable car ticket, per adult. Prices can change, so check them at the entrance. You can also go up by car and skip the cable car.'),
('Can we drink alcohol in Agadir?','Yes. Many hotels, bars and larger restaurants serve it. Small cafés and village restaurants do not, and people do not drink in the street. During Ramadan it is harder to find outside hotels.'),
('How do I book and pay?','Write to us with the enquiry form or on WhatsApp, and we agree the plan and the price. You pay a 20–30% deposit by bank transfer. The rest is due on arrival, in cash (EUR, USD or MAD) or by card. Cancellation is free up to 24 hours before.')]
i=h.index('<div class="hfaq__list">'); j=h.index('<div class="tg-enq"'); blk=h[i:j]
ic=re.search(r'<span class="hfaq-item__ic">.*?</svg></span>',blk,re.S)[0]
items=''.join('          <details class="hfaq-item"%s>\n            <summary><h3>%s</h3>%s</summary>\n            <div class="hfaq-item__a"><p>%s</p></div>\n          </details>\n'%(' open' if n==0 else '',q,ic,a) for n,(q,a) in enumerate(Q))
h=h[:i]+'<div class="hfaq__list">\n'+items+blk[blk.rindex('</details>')+len('</details>\n'):]+h[j:]
# strip + banner
sub('id="dtl-comb">Want Agadir in a longer tour?','id="dtl-comb">Add Beach Days in Agadir to a Tour')
sub('<p>Our tours from Agadir head to the Sahara and the imperial cities; we add your beach days before you set off.</p>','<p>Rest by the sea before or after the road. The %s starts and ends at your Agadir hotel, so extra nights are easy to add.</p>'%L('../tours/12-day-morocco-tour-from-agadir.html','12-day Morocco round trip'))
sub('id="hcta-title">Plan Your Days in Agadir','id="hcta-title">Plan Your Agadir Trip')
rx(r'<p class="hcta__sub">.*?</p>','<p class="hcta__sub">Send us your dates and the name of your hotel. We suggest the trips that fit, and leave you your beach days.</p>')
im=img_tag('taghazout-surfers-sunset.jpg','x'); print(im)
# slider bug: "#day-trips .dtl-grid" squashes it on laptops
sub('class="htours__list htours__list--slider dtl-grid" id="ag-trips-list"','class="htours__list htours__list--slider" id="ag-trips-list"')
# schema
txt=lambda a:html.unescape(re.sub(r'<[^>]+>','',a))
B='https://moroccotourshub.com/'
S=lambda o:'<script type="application/ld+json">'+json.dumps(o,ensure_ascii=False,separators=(',',':'))+'</script>'
IL=[("3-day-desert-tour-from-agadir","3-Day Desert Tour from Agadir to Merzouga"),("4-day-desert-tour-agadir-merzouga-marrakech","4-Day Agadir to Merzouga Desert Tour"),("5-day-desert-tour-agadir-merzouga-errachidia-airport","5-Day Agadir to Merzouga Desert Tour"),("6-day-morocco-tour-agadir-essaouira-marrakech","6-Day Agadir to Marrakech via Essaouira"),("12-day-morocco-tour-from-agadir","12-Day Morocco Tour from Agadir and Back")]
il=S({"@context":"https://schema.org","@type":"ItemList","name":"Private multi-day tours from Agadir","itemListElement":[{"@type":"ListItem","position":n+1,"url":B+"tours/"+u+".html","name":t} for n,(u,t) in enumerate(IL)]})
faq=S({"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":txt(a)}} for q,a in Q]})
rx(r'<script type="application/ld\+json">\s*\{\s*"@context":\s*"https://schema.org",\s*"@type":\s*"FAQPage".*?</script>',il+'\n'+faq)
open(F,'w',encoding='utf8',newline='').write(h.replace('\n',nl))
