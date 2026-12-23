# One-off: rewrote destinations/chefchaouen.html on 2026-12-23. Copy the idea, never re-run.
import re, json, html, os
from PIL import Image
F='destinations/chefchaouen.html'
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
def pic(src,alt,out=None,crop=None,width=900,cap=150):
    out=out or os.path.splitext(src)[0]+'-card.webp'
    if not os.path.exists(D+out):
        im=Image.open(D+src).convert('RGB')
        if crop: im=im.crop(crop)
        if im.width>width: im=im.resize((width,round(im.height*width/im.width)),Image.LANCZOS)
        for q in (80,74,68,62,55,48):
            im.save(D+out,'WEBP',quality=q,method=6)
            if os.path.getsize(D+out)<=cap*1024: break
    w,g=Image.open(D+out).size; print(out,w,g,os.path.getsize(D+out)//1024,'KB')
    return 'src="/assets/images/%s" alt="%s" width="%d" height="%d"'%(out,alt,w,g)
T3='../tours/3-day-fes-chefchaouen-volubilis-tour.html'; T4='../tours/4-day-fes-to-tangier-via-chefchaouen.html'
M7='../tours/7-day-marrakech-to-tangier-tour.html'; M8='../tours/8-day-marrakech-to-casablanca-tour.html'
DT='../tours/tangier-to-chefchaouen-day-trip.html'; DF='../tours/fes-to-chefchaouen-day-trip.html'

# head
T='Visit Chefchaouen, Morocco: Day Trip, Overnight or Tour'
M='Visit Chefchaouen, the blue city of the Rif, on a private day trip from Tangier or Fes, or stay a night. Drive times, sights and tours compared.'
sub('Visit Chefchaouen with a Local: Private Tours, Day Trips &amp; Tips',T,3)
rx(r'Visit Chefchaouen, the blue city of the Rif: private day trips[^"]*',M,3)
rx(r'<meta name="keywords" content="[^"]*">','<meta name="keywords" content="visit Chefchaouen, is Chefchaouen worth visiting, how many days in Chefchaouen, how to get to Chefchaouen, Marrakech to Chefchaouen, Chefchaouen tours">')

# hero
rx(r'(page-hero__bg"><img )[^>]*?( loading="eager")',lambda m:m[1]+'src="/assets/images/grand-chefchaouen-blue.webp" alt="Visit Chefchaouen: a blue courtyard with potted plants, steps and an old white door" width="1300" height="866"'+m[2])
rx(r'<h1>.*?</h1>','<h1>Visit Chefchaouen<span class="script">Day trips, overnight stays and private tours</span></h1>')
rx(r'(<p style="max-width:640px[^>]*>).*?</p>',lambda m:m[1]+'Walk the blue lanes of a small mountain town in the Rif. Come for the day from Tangier or Fes with your own driver. Or sleep here, and have the steps almost to yourself at breakfast time.</p>')
it=iter([('Stay 1 night','For sunset and a quiet morning.'),('Tangier 2 to 2.5 h','By road, past Tetouan.'),('Fes 3.5 h','By road, through Ouazzane.'),('Best in spring, autumn','March to May, September to November.')])
def tr(m): a,b=next(it); return '<b>%s</b><small>%s</small></div>'%(a,b)
rx(r'<b>[^<]*</b><small>[^<]*</small></div>',tr,4)

# worth visiting
rx(r'(id="cc-intro-title">).*?</div>\n  </div></section>',lambda m:m[1]+'Is Chefchaouen Worth Visiting?</h2>\n      <p class="m-paras">'+P(
 'Yes, above all if you can sleep here.',
 'Almost every wall, step and doorway in the old town is painted blue, with green mountains right behind it.',
 'It is small enough to walk without a map.')+'</p>\n      <p class="m-paras fs-why2">'+P(
 'Day visitors fill the main lanes from late morning. Go up at 8 am and you meet cats, bakers and children on their way to school.',
 'Looking for palaces and big markets? Give those days to <a href="fes.html">Fes</a> or <a href="marrakech.html">Marrakech</a>, and come here to slow down.')+'</p>\n    </div>\n  </div></section>')
sub('<span>How to Visit</span>','<span>How Many Days</span>'); sub('<span>In the Blue City</span>','<span>What to See</span>')

# how many days
rx(r'(<h2 id="cc-visit">).*?</p>',lambda m:m[1]+'How Many Days in Chefchaouen?</h2><p class="fs-days__lead">One night is right for most people. One day is enough from Tangier, and two nights add the waterfalls.</p>')
def card(title,body,sec):
    global h
    i=h.index(sec); j=h.index('</section>',i); s=h[i:j]
    s,c=re.subn(r'<h3>%s</h3>.*?</article>'%re.escape(title),lambda m:body+'\n        </article>',s,flags=re.S); assert c==1,(title,c)
    h=h[:i]+s+h[j:]
def day(t,ps,links): return '<h3>%s</h3>\n          <p class="m-paras">%s<span class="fs-days__links">%s</span></p>'%(t,P(*ps),''.join(L(u,x) for u,x in links))
V='id="how-to-visit"'
card('A Day Trip',day('One Day',['You walk the medina with a local guide, then have lunch and free time.','Count on about 5 hours in town from Tangier, and 4 to 5 from Fes.'],[(DT,'From Tangier'),(DF,'From Fes')]),V)
card('One Night',day('One Night',['You arrive in the afternoon and watch the sunset from the Spanish Mosque.','Next morning you take your photos before the first day trips pull in.'],[(T3,'3 days from Fes'),('#stay','More tours')]),V)
card('Two Nights',day('Two Nights',['Your bags stay in the riad and you spend a full day at the Akchour waterfalls.','Not a walker? Keep the day for the square, the shops and a long lunch.'],[(T4,'4 days, Fes to Tangier')]),V)
rx(r'<p class="sdh-note">Coming from Casablanca.*?</p>','<p class="sdh-note">Starting in Marrakech? Our <a href="%s">7-day tour to Tangier</a> and <a href="%s">8-day tour to Casablanca</a> both spend two nights here.</p>'%(M7,M8))

# day trips
rx(r'(<h2 id="cc-tours">).*?</p>',lambda m:m[1]+'Chefchaouen Day Trips from Tangier and Fes</h2><p class="m-paras hub-lead">'+P('Both are private, with a driver and a local guide in the medina.','Tangier is the shorter road. From Fes you leave at 08:00 and are back around 19:30.')+'</p>')
def tcard(slug,img,title,desc,facts=None,meta=None):
    global h
    i=h.index('href="../tours/%s.html">\n            <span class="htour__media">'%slug); j=h.index('</article>',i); s=h[i:j]
    if img: s,c=re.subn(r'<img [^>]*?( loading="lazy")',lambda m:'<img '+img+m[1],s); assert c==1
    s,c=re.subn(r'(htour__title">).*?</h3>',lambda m:m[1]+title+'</h3>',s); assert c==1
    s,c=re.subn(r'(htour__desc">).*?</p>',lambda m:m[1]+desc+'</p>',s); assert c==1
    if meta: s,c=re.subn(r'(htour__meta">.*?</svg>).*?</span>',lambda m:m[1]+meta+'</span>',s,flags=re.S); assert c==1
    if facts:
        k=iter(facts); s,c=re.subn(r'(htour__fact"><svg.*?</svg>).*?</span>',lambda m:m[1]+next(k)+'</span>',s,flags=re.S); assert c==3,c
    h=h[:i]+s+h[j:]
tcard('tangier-to-chefchaouen-day-trip',pic('chefchaouen-blue-alley-stairs.jpg','Blue doors and worn steps in a Chefchaouen lane','chefchaouen-blue-doors-card.webp',(225,90,805,560)),
 'Tangier to Chefchaouen Day Trip','A guided walk, then lunch and photos at your own pace.',['Hotel or port pick-up','2-hour guided walk','Back around 18:30'],'Tangier · about 10 hours')
tcard('fes-to-chefchaouen-day-trip',pic('chefchaouen-blue-steps.jpg','Wide stone steps between blue and white houses in Chefchaouen'),
 'Chefchaouen Day Trip from Fes','Over the hills by Ouazzane, with a coffee stop on the way.',['Riad or hotel pick-up','2-hour guided walk','Back around 19:30'],'Fes · about 11.5 hours')
rx(r'<p class="sdh-note">Staying in Tetouan.*?</p>','<p class="sdh-note">Staying in Tetouan or Asilah? We can pick you up there for the Tangier trip. See also all <a href="../tours/morocco-tours-from-tangier.html">tours from Tangier</a> and <a href="../tours/morocco-tours-from-fes.html">tours from Fes</a>.</p>')

# tours
rx(r'(<h2 id="cc-stay-title">).*?</p>',lambda m:m[1]+'Private Tours with a Night in Chefchaouen</h2><p class="m-paras hub-lead">'+P('Pick by your start city and the days you have.','The shortest is 3 days from Fes, the longest here is a 12-day loop from Agadir.')+'</p>')
tcard('3-day-fes-chefchaouen-volubilis-tour',pic('volubilis-arch-of-caracalla.jpg','The Roman Arch of Caracalla at Volubilis'),'3-Day Fes, Chefchaouen &amp; Volubilis Tour','Blue town, Roman mosaics and a guided day in Fes.')
tcard('5-day-tangier-chefchaouen-fes-tour',pic('chefchaouen-city.webp','A traveller in a Chefchaouen lane at sunset'),'5-Day Tangier, Chefchaouen &amp; Fes Tour','From the Strait to Fes, with Volubilis on the way.')
tcard('7-day-morocco-tour-from-casablanca',pic('casablanca-mosque-night.webp','The Hassan II Mosque in Casablanca lit up at night'),'7-Day Morocco Tour from Casablanca','Chefchaouen, Fes and the Sahara, all in one week.')
tcard('8-day-marrakech-to-casablanca-tour',pic('dades-valley-green.webp','Green gardens and red cliffs in the Dades Valley'),'8-Day Morocco Tour from Marrakech to Casablanca','Dunes first, then two nights to rest in the blue town.')
tcard('12-day-morocco-tour-from-agadir',pic('taroudant-ramparts.jpg','The earth ramparts of Taroudant'),'12-Day Morocco Tour from Agadir and Back','North, desert and coast, and home where you started.')
rx(r'<p class="sdh-note">Not sure which one fits\?.*?</p>','<p class="sdh-note">More tours stop here for a night or two. Browse those <a href="../tours/morocco-tours-from-casablanca.html">from Casablanca</a> and <a href="../tours/morocco-tours-from-marrakech.html">from Marrakech</a>, or <a href="../contact.html">ask us</a> which one fits.</p>')

# what to see
rx(r'(<h2 id="cc-city">).*?</p>',lambda m:m[1]+'What to See in Chefchaouen and Akchour</h2><p class="m-paras hub-lead">'+P('The town itself takes half a day on foot.','Akchour is a separate trip, by road and then along the river.')+'</p>')
C='id="blue-city"'
def see(old,new,txt): card(old,'<h3>%s</h3>\n          <p>%s</p>'%(new,txt),C)
see('The Blue Medina','The Blue Medina','The upper lanes are the bluest and the calmest. Ask before you photograph people. Our '+L('../tours/11-day-morocco-photography-tour-from-casablanca.html','Morocco photography tour')+' sleeps here, to be out with the first light.')
see('Uta el-Hammam &amp; the Kasbah','Uta el-Hammam and the Kasbah','The main square is lined with cafés, under the red walls of the old fortress. Entry to the Kasbah is 80 MAD. Inside are a garden, a small museum and a tower with a view.')
see('The Spanish Mosque','The Spanish Mosque','This is the classic view over the whole town. The walk up takes 20 to 30 minutes. Stay for sunset, but bring a light, because the path has no lamps.')
see('Ras El Maa','Ras El Maa','Cold spring water runs out of the mountain at the top of the medina. Local families sit by it on warm evenings. The path to the Spanish Mosque starts here.')
see('Local Crafts','Wool, Leather and Goat Cheese','Weavers sell wool blankets, and grocers sell the fresh goat cheese of the Rif. We take you to no shops unless you ask, so you browse in peace.')
see('Akchour Waterfalls','Akchour Waterfalls','About 50 minutes away by road. The easy path to the first waterfall takes 30 to 60 minutes each way. Best from May to October, with a full day on our '+L(T4,'4-day Fes to Tangier tour')+'.')
rx(r'<p class="sdh-note">Want the full list\?.*?</p>','<p class="sdh-note">For more ideas, read our <a href="../blog/best-things-to-do-in-chefchaouen.html">guide to things to do in Chefchaouen</a>, or find out <a href="../blog/chefchaouen-why-the-city-is-blue.html">why the city is blue</a>.</p>')

# getting here
rx(r'(<h2 id="cc-get">).*?</p>',lambda m:m[1]+'How to Get to Chefchaouen</h2>\n        <p class="m-paras tg-lead">'+P('You come by road, whichever way you travel. No train runs here, and flights land in Tangier or Fes.','With us a driver brings you to the medina gate nearest your riad.')+'</p>')
G='id="getting-here"'
def door(old,new,txt,links): card(old,'<h3>%s</h3>\n          <p>%s</p>\n          <p class="mz-doors__links">%s</p>'%(new,txt,' · '.join(L(u,x) for u,x in links)),G)
door('From Tangier','From Tangier','About 120 km by Tetouan, 2 to 2.5 hours. From the port of Tanger Med it is about 2 hours 10 minutes. This is the easiest road for a day trip.',[(DT,'Tangier day trip')])
door('From Fes','From Fes','About 200 km, with 3.5 hours of driving. Allow close to 4 hours with a coffee in Ouazzane. The last hour winds up through the hills.',[(DF,'Fes day trip'),(T3,'3-day tour')])
door('From Rabat or Casablanca','From Rabat, Casablanca or Marrakech','Rabat is 4 hours away or more, and Casablanca 5 or more. From Marrakech it is farther still. Come on a tour that breaks the road and sleeps here.',[('#stay','Tours with a night'),(M7,'Marrakech to Tangier')])

# FAQ
Q=[
('Is one day enough to see Chefchaouen?','Yes, for the medina, the square, the Kasbah and lunch. You miss the sunset and the empty lanes of early morning. If those matter to you, take the '+L(T3,'3-day tour from Fes')+', which stays a night.'),
('Is it better to come from Tangier or Fes?','For a day trip, choose Tangier: the drive is over an hour shorter each way. For an overnight stop, use both. You can come up from one city and leave to the other, with your bags in the car. Our '+L('../tours/5-day-tangier-chefchaouen-fes-tour.html','5-day Tangier to Fes tour')+' does this.'),
('Can I visit Chefchaouen from Marrakech?','Yes, but not in a day. It makes sense as part of a tour. Our '+L(M7,'7-day Marrakech to Tangier tour')+' crosses the desert and Fes first, then stays two nights here. You finish in Tangier, close to the ferries for Spain.'),
('Is there a train or an airport in Chefchaouen?','No. Trains stop in Tangier and in Fes. The airport of Tangier is a little over 2 hours away by car. CTM buses take about 2.5 hours from Tangier and 4 to 5 from Fes. A private car leaves when you want.'),
('Is Chefchaouen safe, also for women travelling alone?','It is a small and calm town. As anywhere, keep to the lanes with people at night. Someone may offer you hashish. It is illegal in Morocco, so say “no, thank you” and keep walking.'),
('Are there many stairs, and who carries the bags?','Yes, the old town climbs a hillside, with steps and cobbles. Cars stop at the gates, so bags go the last part on foot. Bring a small bag and shoes with grip. If steps are hard for you, tell us and we look for a riad near a gate.'),
('Is it a good stop with children?','Yes. There are no cars in the lanes, plenty of cats, and water to splash at Ras El Maa. Take a baby carrier, because a stroller is hard work on the steps. We bring child seats if you ask.'),
('Can we add the Akchour waterfalls?','On the '+L(DF,'day trip from Fes')+', you can swap part of your medina time for Akchour, from May to October. From Tangier, ask us when you book. To do both without hurry, stay two nights.'),
('Is it cold in winter, and does it snow?','Winter is cold and often wet, and snow sometimes covers the peaks around the town. Pack a warm layer and a rain jacket. For milder days, come in spring or autumn. Our '+L('../blog/best-time-to-visit-chefchaouen.html','guide to the seasons')+' compares them.'),
('How do I book and pay?','Fill in the enquiry form or message us on WhatsApp with your dates. A 20–30% deposit by bank transfer holds your booking. The rest is paid on arrival, in cash (EUR, USD or MAD) or by card. Cancellation is free up to 24 hours before.'),
]
ic=re.search(r'<span class="hfaq-item__ic">.*?</span></summary>',h,re.S)[0]
items='\n'.join('          <details class="hfaq-item"%s>\n            <summary><h3>%s</h3>%s\n            <div class="hfaq-item__a"><p>%s</p></div>\n          </details>'%(' open' if i==0 else '',q,ic,a) for i,(q,a) in enumerate(Q))
rx(r'(<div class="hfaq__list">\n).*?(\n        </div>\n        <div class="hdest__more)',lambda m:m[1]+items+m[2])
sub('<h2 id="cc-faq-title">Chefchaouen FAQ','<h2 id="cc-faq-title">Chefchaouen Travel FAQ')

# closing
rx(r'(<h2 id="dtl-comb">).*?</p>',lambda m:m[1]+'Add a Night in Chefchaouen to Your Tour</h2><p>Going between Fes and Tangier, or up from Casablanca? Tell us your route and we fit in a night here.</p>')
rx(r'<img class="hcta__bg"[^>]*>','<img class="hcta__bg" src="/assets/images/chefchaouen-sunset-panorama.jpg" alt="Sunset over the blue and white houses of Chefchaouen" width="1034" height="968" loading="lazy">')
rx(r'(<h2 id="hcta-title">).*?</p>',lambda m:m[1]+'Plan Your Visit to Chefchaouen</h2>\n      <p class="hcta__sub">Send us your dates and your start city. We tell you if a day, one night or two nights fits best.</p>')

# schema
B='https://moroccotourshub.com/'
plain=lambda s: html.unescape(re.sub('<[^>]+>','',s))
faq={"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":plain(q),"acceptedAnswer":{"@type":"Answer","text":plain(a)}} for q,a in Q]}
i=h.index('id="tours"'); cards=re.findall(r'htour__link" href="\.\./(tours/[^"]+)".*?htour__title">(.*?)</h3>',h[i:h.index('id="blue-city"')],re.S); assert len(cards)==7
col={"@context":"https://schema.org","@type":"CollectionPage","name":T,"description":M,"url":B+F,"mainEntity":{"@type":"ItemList","name":"Chefchaouen day trips and tours","itemListElement":[{"@type":"ListItem","position":n,"url":B+u,"name":plain(t)} for n,(u,t) in enumerate(cards,1)]}}
bc={"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":n,"name":a,"item":B+u} for n,(a,u) in enumerate([("Home",""),("Destinations","destinations/index.html"),("Chefchaouen",F)],1)]}
tag=lambda o:'<script type="application/ld+json">'+json.dumps(o,ensure_ascii=False,separators=(',',':'))+'</script>'
def ld(m):
    t=json.loads(m[1]).get('@type')
    return tag(faq) if t=='FAQPage' else tag(bc)+'\n'+tag(col) if t=='ItemList' else m[0]
rx(r'<script type="application/ld\+json">(.*?)</script>',ld,3)
open(F,'w',encoding='utf8',newline='').write(h.replace('\n',nl))
s=open('sitemap.xml',encoding='utf8',newline='').read()
s,c=re.subn(r'(destinations/chefchaouen\.html</loc><lastmod>)[\d-]+',r'\g<1>2026-12-23',s); assert c==1
open('sitemap.xml','w',encoding='utf8',newline='').write(s)
print('ok',len(T),len(M))
