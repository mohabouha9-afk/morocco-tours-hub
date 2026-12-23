# One-off: rewrote destinations/ouarzazate.html on 2026-12-23. Copy the idea, never re-run.
import re, json, html, os
from PIL import Image
F='destinations/ouarzazate.html'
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
DT=t%'marrakech-to-ait-ben-haddou-day-trip'; T2=t%'2-day-ouarzazate-to-merzouga-desert-tour'; T3=t%'3-days-desert-tour-marrakech-to-merzouga'
T4=t%'4-day-marrakech-to-merzouga-desert-tour'; TC=t%'4-day-marrakech-erg-chigaga-tour'; T7=t%'7-days-morocco-tour'
F5=t%'5-day-fes-to-marrakech-desert-tour'; A4=t%'4-day-desert-tour-agadir-merzouga-marrakech'

# head
T='Visit Ouarzazate, Morocco: Aït Ben Haddou, Kasbahs & Tours'
M='Visit Ouarzazate and Aït Ben Haddou on a private day trip, for a night, or on the way to the desert. Drive times, kasbahs, costs and tours compared.'
sub('Visit Ouarzazate &amp; Aït Ben Haddou: Private Tours, Day Trips &amp; Tips',T.replace('&','&amp;'),3)
rx(r'Visit Ouarzazate, Aït Ben Haddou and the Dades Valley with a local[^"]*',M,3)
rx(r'<meta name="keywords" content="[^"]*">','<meta name="keywords" content="visit Ouarzazate, is Ouarzazate worth it, how to visit Aït Ben Haddou, where to stay in Ouarzazate, Marrakech to Ouarzazate, movies filmed in Ouarzazate">')

# hero
rx(r'(page-hero__bg"><img )src="[^"]*" alt="[^"]*" width="\d+" height="\d+"',lambda m:m[1]+pic('ait-ben-haddou-kasbah.jpg','Visit Ouarzazate: the clay ksar of Aït Ben Haddou above its palm trees','ait-ben-haddou-kasbah.webp',1600,200))
rx(r'<h1>.*?</h1>','<h1>Visit Ouarzazate<span class="script">Aït Ben Haddou, kasbahs and desert tours</span></h1>')
rx(r'(<p style="max-width:640px[^>]*>).*?</p>',lambda m:m[1]+'Cross the High Atlas from Marrakech and the land turns red and dry. Clay towers stand over palm trees, and film crews build cities in the sand. Come for a day, sleep near the ksar of Aït Ben Haddou, or go on to the dunes.</p>')
it=iter([('Stay 1 night','Evening and morning at the ksar.'),('3.5 h from Marrakech','To Aït Ben Haddou, with stops.'),('Ksar: about 2 hours','The lanes and the climb to the top.'),('Best in spring or autumn','Warm days and cool nights.')])
def tr(m): a,b=next(it); return '<b>%s</b><small>%s</small></div>'%(a,b)
rx(r'<b>[^<]*</b><small>[^<]*</small></div>',tr,4)

# worth it
rx(r'(id="oz-intro-title">).*?</p>\s*<p class="m-paras fs-why2">.*?</p>',lambda m:m[1]+'Is Ouarzazate Worth It?</h2>\n      <p class="m-paras">'+P(
 'Yes, for one night, and above all for Aït Ben Haddou.',
 'This old clay village is on the UNESCO list and stands half an hour before the town. Ouarzazate itself is calm and modern, with film studios, a large kasbah and good hotels.')+'</p>\n      <p class="m-paras fs-why2">'+P(
 'It is also where the desert roads part. One goes east to the gorges and <a href="merzouga.html">Merzouga</a>, the other south to <a href="erg-chigaga-zagora.html">Zagora and Erg Chigaga</a>.',
 'Do you prefer a big old medina with souks? Give that time to <a href="fes.html">Fes</a>, and see the ksar on the way.')+'</p>')
for a,b in [('How to Visit','Ways to Visit'),('Tours &amp; Day Trips','Tours'),('Nights Here','Overnight Tours'),('Visiting the Ksar','Aït Ben Haddou'),('Kasbahs &amp; Valleys','Kasbahs &amp; Studios')]: sub('<span>%s</span>'%a,'<span>%s</span>'%b)

def card(old,body):
    rx(r'<h3>%s</h3>.*?\n        </article>'%re.escape(old),body+'\n        </article>')
def way(t,ps,links): return '<h3>%s</h3>\n          <p class="m-paras">%s<span class="fs-days__links">%s</span></p>'%(t,P(*ps),''.join(L(u,x) for u,x in links))
rx(r'(<h2 id="oz-visit">).*?</p>',lambda m:m[1]+'Day Trip, Overnight or Desert Tour Stop</h2><p class="fs-days__lead">Going to the Sahara? See the ksar on that tour. Not going? Choose the day trip, or stay a night if you can.</p>')
card('A Day Trip',way('Day Trip from Marrakech',['We leave at 07:30 and return around 19:30.','About 7 hours are on the road, and about 4 are for the ksar, lunch and one sight in Ouarzazate.'],[(DT,'See the day trip')]))
card('One Night',way('Overnight',['The day visitors leave, and the walls turn red at sunset.','Next morning you walk the lanes before the first groups come. The long drive is split in two.'],[('#stay','Tours that sleep here')]))
card('On Your Way to the Desert',way('Desert Tour Stop',['Our Marrakech desert tours already pass this way.','You see Aït Ben Haddou with your driver-guide, and you do not pay for a separate trip.'],[(T3,'3 days to Merzouga'),(TC,'4 days to Erg Chigaga')]))
rx(r'(id="how-to-visit".*?<p class="sdh-note">).*?</p>',lambda m:m[1]+'With two nights, spend the second one in the Dades Valley, past the palms of Skoura. '+L('../contact.html','Ask us for this route')+'.</p>')

# tour cards
def tour(href,img,desc,title=None):
    global h
    i=h.index('<a class="htour__link" href="%s">'%href); j=h.index('</article>',i); s=h[i:j]
    s,c=re.subn(r'src="[^"]*" alt="[^"]*" width="\d+" height="\d+"',lambda m:img,s,count=1); assert c==1
    s,c=re.subn(r'(<p class="htour__desc">).*?</p>',lambda m:m[1]+desc+'</p>',s); assert c==1
    s=s.replace('Haddou & Ouarzazate','Haddou &amp; Ouarzazate')
    print(len(desc),desc); h=h[:i]+s+h[j:]
rx(r'(<h2 id="oz-tours">).*?</p>',lambda m:m[1]+'Ouarzazate Tours and Day Trips</h2><p class="m-paras hub-lead">'+P('Two of these start in Marrakech.','The 2-day tour starts at your hotel in Ouarzazate, or at the airport.')+'</p>')
tour(DT,pic('ait-ben-haddou-ksar-palms.jpg','Palm trees in front of the ksar of Aït Ben Haddou in evening light'),'Two hours in the ksar with a guide, then Ouarzazate.')
tour(T2,pic('ouarzazate-taourirt.jpg','Clay walls and towers of the Taourirt Kasbah in Ouarzazate'),'Todra Gorge and a night in the dunes, then a new road back.')
tour(T3,pic('hero-desert-caravan.webp','Traveller watching a long camel caravan in the Merzouga dunes'),'The ksar on day one, then Dades and a desert camp.')
rx(r'(id="tours".*?<p class="sdh-note">).*?</p>',lambda m:m[1]+'Only have a day, and 7 hours of road is too much? The <a href="../tours/marrakech-atlas-mountains-day-trip.html">Atlas Mountains day trip</a> is 1.5 hours from Marrakech. For more desert routes, see our <a href="../sahara-desert-tours.html">Sahara desert tours</a>.</p>')

# overnight
rx(r'(<h2 id="oz-stay-title">).*?</p>',lambda m:m[1]+'Tours with a Night in Ouarzazate or Aït Ben Haddou</h2><p class="m-paras hub-lead">'+P('Two tours sleep in town and visit the ksar early on the last day.','The other two sleep beside the ksar, so you have the evening there as well.')+'</p>')
tour(T4,pic('erg-chebbi-camel-caravan-big-dune.jpg','Camel riders crossing the sand below the big dune of Erg Chebbi'),'Out by the gorges, back by the Draa and Ounila valleys.')
tour(TC,pic('desert-mesa.jpg','Flat-topped hill in the stony desert of southern Morocco'),'Zagora, a remote dune camp and the dry Lake Iriqui.')
tour(T7,pic('erg-chebbi-caravan-sunset.jpg','Camel caravan on a dune ridge under orange sunset clouds'),'Night one by the ksar, then the dunes and Fes.')
tour(F5,pic('todra-gorge-walk.jpg','Visitors on the road between the high walls of the Todra Gorge'),'Dunes first, then the ksar on your last evening.')
rx(r'(id="stay".*?<p class="sdh-note">).*?</p>',lambda m:m[1]+'Merzouga has higher dunes and an easier road. Erg Chigaga is quieter and needs a 4×4. Compare <a href="merzouga.html">Merzouga</a> with <a href="erg-chigaga-zagora.html">Erg Chigaga and Zagora</a>.</p>')

# ksar
rx(r'(<h2 id="oz-ksar-title">).*?</p>',lambda m:m[1]+'How to Visit Aït Ben Haddou</h2><p class="m-paras hub-lead">'+P('You walk in from the new village, across the Ounila river.','Two hours is enough for the lanes, the climb and a mint tea.')+'</p>')
def k(old,t,b): card(old,'<h3>%s</h3>\n          <p>%s</p>'%(t,b))
k('Getting In','Entry and Costs','There is no official ticket. A family may ask 10 to 20 MAD to show you their house. Going in is your choice.')
k('The Climb','The Granary','Uneven steps lead to the old granary. From the top you see the river, the palms and the bare hills.')
k('When to Go','Quiet Hours','Groups fill the lanes in late morning. Early and late are calmer, and there is more shade.')
k('On Screen','Film Scenes','Gladiator and Game of Thrones used these walls. In The Odyssey (2026), the ksar plays Troy.')
rx(r'(id="ksar".*?<p class="sdh-note">).*?</p>',lambda m:m[1]+'A local guide inside the ksar is part of our '+L(DT,'Aït Ben Haddou day trip')+', so you can ignore offers at the river.</p>')

# sights
rx(r'(<h2 id="oz-city">).*?</p>',lambda m:m[1]+'Kasbahs and Film Studios near Ouarzazate</h2><p class="m-paras">'+P('The studios and the Taourirt Kasbah are in and beside the town, and an hour is enough for each.','Skoura, the Valley of Roses and the Dades Gorge follow each other on the road east. Telouet is on the old road back to Marrakech.')+'</p>')
rx(r'<p>The studios cost about 80 MAD.*?</p>',lambda m:'<p>Atlas Film Studios cost 130 MAD, and children under 5 go free. The Taourirt Kasbah is only partly open during its restoration, so ask us before you come. We also check Telouet before your date. More ideas: '+L('../blog/best-things-to-do-in-ouarzazate.html','things to do in Ouarzazate')+' and '+L('../blog/best-things-to-do-in-dades-valley.html','the Dades Valley')+'.</p>')

# arriving
rx(r'(<h2 id="oz-get">).*?</p>',lambda m:m[1]+'Reaching Ouarzazate by Road, Bus or Plane</h2>\n        <p class="m-paras tg-lead">'+P('No train line crosses the High Atlas, so most people come by car.','Every road here is a good day out, if you give it time.')+'</p>')
def door(old,t,b):
    rx(r'<h3>%s</h3>\n(\s*)<p>.*?</p>'%re.escape(old),lambda m:'<h3>%s</h3>\n%s<p>%s</p>'%(t,m[1],b))
door('From Marrakech','Marrakech to Ouarzazate','It is 190 km to the ksar, then 30 minutes to town. The road crosses the Tizi n’Tichka at 2,260 m. In winter, your driver checks for snow before you leave.')
door('By Air','By Bus or Plane','The bus from Marrakech takes about 4.5 hours, with no photo stops. The airport is beside the town. Flights are few and change by season, so check them first.')
door('From Merzouga or Fes','Merzouga or Fes to Ouarzazate','From the dunes it is about 360 km, one full day by the gorges or the Draa Valley. From Fes, sleep in the desert on the way.')
door('From Agadir','Agadir to Ouarzazate','About 350 km, or 6 hours, past Taroudant and the saffron fields of Taliouine. Sleep here, then go on to the dunes the next day.')

# FAQ
Q=[('Is the day trip from Marrakech too long?','It is a full day, with 3.5 hours of driving each way. It suits you if you like mountain roads and have no free night. If you also want the Sahara, skip it. Our %s stops at the ksar on day one.'%L(T3,'3-day Merzouga tour')),
('Where is it better to stay, Ouarzazate or Aït Ben Haddou?','Stay in Aït Ben Haddou for the evening light and an early walk. Stay in Ouarzazate for more hotels, restaurants and the film studios. They are only 30 minutes apart, so you can see both.'),
('Do you pay to enter Aït Ben Haddou?','No. If someone at the river sells you a “ticket”, say no and walk on. The only small costs are inside, at the houses and towers you choose to enter. Carry a few 10 and 20 MAD notes.'),
('Atlas Film Studios or Taourirt Kasbah: which one?','Film fans and children enjoy the studios more, though some sets look worn. The kasbah is real history, but part of it is closed. Kasbah Amridil in Skoura is a good second choice, and it is on our %s.'%L(T2,'2-day tour from Ouarzazate')),
('Can children and older travellers climb to the top?','Most can, at a slow pace. The steps are uneven, and a stroller or wheelchair cannot pass. The lower lanes are easier, and a café terrace across the river has the full view.'),
('Which movies were filmed in Ouarzazate and Aït Ben Haddou?','Lawrence of Arabia, The Mummy, Gladiator and Kingdom of Heaven all used Aït Ben Haddou. So did Game of Thrones, and Christopher Nolan’s The Odyssey (2026). In Ouarzazate, the studio tour shows you old film sets.'),
('Is the Tizi n’Tichka road safe in winter?','Yes, it is a paved main road, but it has many bends. Snow can close it between December and February, mostly for a few hours. If that happens on your day trip, you choose a new date or a refund. Do you get car-sick? Sit in front, and ask for a stop at any time.'),
('When is the best time to visit Ouarzazate?','April, May and October are the easiest months, at about 26 to 30 °C by day. July and August reach about 38 °C, so we walk early. In January it is sunny, about 17 °C, but close to freezing at night. Pack a warm jacket.'),
('Can we start a desert tour in Ouarzazate?','Yes. The %s collects you at 07:30 from your hotel or the airport. It can also start in Skoura or Aït Ben Haddou. You sleep in a Merzouga camp and return by another road.'%L(T2,'2-day Merzouga tour')),
('How do I book and pay?','Tell us your dates in the form here, or on WhatsApp. You pay a 20–30% deposit by bank transfer, and we hold your dates. The rest is due when you arrive, by card or in cash (EUR, USD or MAD). You can cancel free up to 24 hours before.')]
ic=re.search(r'<span class="hfaq-item__ic">.*?</span>',h,re.S)[0]
items='\n'.join('          <details class="hfaq-item"%s>\n            <summary><h3>%s</h3>%s</summary>\n            <div class="hfaq-item__a"><p>%s</p></div>\n          </details>'%(' open' if i==0 else '',q,ic,a) for i,(q,a) in enumerate(Q))
rx(r'(<div class="hfaq__list">\n).*?(\n        </div>\n        <div class="hdest__more)',lambda m:m[1]+items+m[2])
sub('<h2 id="oz-faq-title">Ouarzazate FAQ','<h2 id="oz-faq-title">Ouarzazate and Aït Ben Haddou FAQ')

# closing
rx(r'(<h2 id="dtl-comb">).*?</p>',lambda m:m[1]+'Add Ouarzazate to Your Desert Tour</h2><p>Have you chosen a desert tour that only stops at the ksar? We can add a night here, and the next drive gets shorter.</p>')
rx(r'(<img class="hcta__bg" )src="[^"]*" alt="[^"]*" width="\d+" height="\d+"',lambda m:m[1]+pic('dades-road.jpg','Hairpin bends climbing the Dades Gorge, east of Ouarzazate','dades-road-banner.webp',1080,200))
rx(r'(<h2 id="hcta-title">).*?</p>',lambda m:m[1]+'Get a Plan for Your Ouarzazate Trip</h2>\n      <p class="hcta__sub">Send us your dates, your start city and your next stop. We reply with a route, the driving hours and a price.</p>')

# schema
B='https://moroccotourshub.com/'
plain=lambda s: html.unescape(re.sub('<[^>]+>','',s))
faq={"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":plain(q),"acceptedAnswer":{"@type":"Answer","text":plain(a)}} for q,a in Q]}
i=h.index('id="tours"'); cards=re.findall(r'htour__link" href="\.\./(tours/[^"]+)".*?htour__title">(.*?)</h3>',h[i:h.index('id="ksar"')],re.S); assert len(cards)==7
col={"@context":"https://schema.org","@type":"CollectionPage","name":T,"description":M,"url":B+F,"mainEntity":{"@type":"ItemList","name":"Ouarzazate day trip and desert tours","itemListElement":[{"@type":"ListItem","position":n,"url":B+u,"name":plain(x)} for n,(u,x) in enumerate(cards,1)]}}
bc={"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":n,"name":a,"item":B+u} for n,(a,u) in enumerate([("Home",""),("Destinations","destinations/index.html"),("Ouarzazate",F)],1)]}
tag=lambda o:'<script type="application/ld+json">'+json.dumps(o,ensure_ascii=False,separators=(',',':'))+'</script>'
def ld(m):
    y=json.loads(m[1]).get('@type')
    return tag(faq) if y=='FAQPage' else tag(bc)+'\n'+tag(col) if y=='ItemList' else m[0]
rx(r'<script type="application/ld\+json">(.*?)</script>',ld,3)
open(F,'w',encoding='utf8',newline='').write(h.replace('\n',nl))
s=open('sitemap.xml',encoding='utf8',newline='').read()
s,c=re.subn(r'(destinations/ouarzazate\.html</loc><lastmod>)[\d-]+',r'\g<1>2026-12-23',s); assert c==1
open('sitemap.xml','w',encoding='utf8',newline='').write(s)
# old studio price on two tours
for f,a,b in [('tours/11-day-morocco-photography-tour-from-casablanca.html','Atlas studios about 80 MAD','Atlas studios 130 MAD'),('tours/5-day-fes-to-marrakech-desert-tour.html','<b>Atlas film studios:</b> about 80 MAD','<b>Atlas film studios:</b> 130 MAD')]:
    r=open(f,encoding='utf8',newline='').read(); print(f,r.count(a)); assert r.count(a)>=1
    open(f,'w',encoding='utf8',newline='').write(r.replace(a,b))
print('ok',len(T),len(M))
