"""Tours from Errachidia page, full copy pass 2026-12-24. Ran once: never re-run on the finished page."""
import re, json, html, os
from PIL import Image
F='tours/morocco-tours-from-errachidia.html'; B='https://moroccotourshub.com/'; I='assets/images/'
r=open(F,'rb').read().decode('utf-8'); crlf='\r\n' in r; r=r.replace('\r\n','\n')
def sub(p,n,count=1,flags=re.S):
    global r
    r,c=re.subn(p,lambda m:n if isinstance(n,str) else n(m),r,flags=flags); assert c==count,(p[:70],c)
T='Morocco Tours from Errachidia | Desert Tours, 3 to 5 Days'
M='Private Morocco tours from Errachidia airport to the Merzouga dunes, two hours away. Take 3 to 5 days, then fly home or drive on to Marrakech.'
sub(r'<title>[^<]*</title>',f'<title>{T}</title>')
sub(r'(?<=<meta name="description" content=")[^"]*',M)
sub(r'(?<=<meta name="keywords" content=")[^"]*','Morocco tours from Errachidia, Errachidia desert tours, Sahara desert tour from Errachidia, 3 day desert tour from Errachidia, Errachidia airport')
for k in ('property="og:title"','name="twitter:title"'): sub(f'(?<=<meta {k} content=")[^"]*',T)
for k in ('property="og:description"','name="twitter:description"'): sub(f'(?<=<meta {k} content=")[^"]*',M)
sub(r'(<div class="page-hero__bg"><img [^>]*alt=")[^"]*',lambda m:m[1]+'Morocco tours from Errachidia: the carved gate of Rissani on the road to Merzouga')
sub(r'(<p style="max-width:600px[^>]*>)[^<]*',lambda m:m[1]+'Land in the morning and see the Sahara the same day. Your driver-guide is at the airport, and the dunes are two hours down the road.')
def paras(ps):
    return '\n'.join('      <p class="m-paras">'+(f'<b class="mk-fit__lead">{p[0]}:</b> ' if isinstance(p,tuple) else '')+' '.join(f'<span>{s}</span>' for s in (p[1] if isinstance(p,tuple) else p))+'</p>' for p in ps)
def block(i,h,ps):
    sub(rf'(<h2 class="cstart__title" id="{i}">).*?</h2>.*?(\n    </div>)',lambda m:m[1]+h+'</h2>\n'+paras(ps)+m[2])
A=lambda u,t:f'<a class="sdh-link" href="{u}">{t}</a>'
D3,D4,D5='3-day-errachidia-to-merzouga-desert-tour.html','4-day-errachidia-to-merzouga-desert-tour.html','5-day-errachidia-to-marrakech-desert-tour.html'
AG='5-day-desert-tour-agadir-merzouga-errachidia-airport.html'
block('er-intro-title','Private Tours from Errachidia Airport to the Sahara',[[
 'Our Morocco tours from Errachidia start in the arrivals hall, or at your hotel in town.',
 'The road follows the palm groves of the Ziz Valley, passes Erfoud, and ends at the Erg Chebbi dunes.',
 'The car and the driver-guide are only for you and the people you travel with.',
 f'Want to know the place first? Read our {A("../destinations/merzouga.html","Merzouga guide")}.']])
sub(r'<nav class="cat-nav".*?</nav>','<nav class="cat-nav" aria-label="Jump to a part of this page"><div class="wrap"><a href="#desert">Desert Tours</a><a href="#which-tour">Compare</a><a href="#flights">Flights</a><a href="#flying-home">Flying Home</a><a href="#faq">FAQ</a></div></nav>')
block('er-desert-title','Errachidia Desert Tours, 3 to 5 Days',[[
 'Every tour gives you two nights in Merzouga: the first in a hotel, the second in a desert camp.',
 'Between them you have a full day with a nomad family, Gnawa music in Khamlia and a camel ride at sunset.',
 'What changes is the road after the dunes. You can go straight back to the airport, sleep in the Todra Gorge, or cross the Atlas to Marrakech.']])
C={D3:('nomad-tent-tea','Travellers drinking mint tea in a nomad tent near Merzouga','Two desert nights, then Rissani market on the way back.'),
D4:('khamlia-gnawa','Gnawa musicians playing in the village of Khamlia','The dunes, then a quiet night in the Todra Gorge.'),
D5:('dades-gorge-winding-road','Hairpin bends on the road up the Dades Gorge','Dunes, two gorges and Aït Ben Haddou before Marrakech.')}
L=[]
for u,(img,alt,d) in C.items():
    p=f'{I}{img}-card.webp'; assert not os.path.exists(p)
    im=Image.open(f'{I}{img}.jpg').convert('RGB'); im.thumbnail((900,1200),Image.LANCZOS); w,h=im.size
    for q in (80,74,68,62,56):
        im.save(p,'WEBP',quality=q,method=6)
        if os.path.getsize(p)<=150*1024: break
    def f(m):
        s=m[0]
        s,a=re.subn(r'<img [^>]*>',f'<img src="/{p}" alt="{alt}" width="{w}" height="{h}" loading="lazy">',s)
        s,b=re.subn(r'(<p class="htour__desc">).*?</p>',lambda k:k[1]+d+'</p>',s); assert (a,b)==(1,1)
        L.append((u,html.unescape(re.search(r'htour__title">(.*?)</h3>',s)[1]))); return s
    sub(rf'<a class="htour__link" href="\.\./tours/{re.escape(u)}">.*?</article>',f)
block('er-fit-title','3, 4 or 5 Days: Compare the Tours',[
 ('3 days',['Choose this one if the desert is the reason you came.','You drive about 2 hours on the first day and 2.5 hours on the last.','The '+A(D3,'3-day tour')+' ends where you landed.']),
 ('4 days',['Choose this one for rock and palm trees as well as sand.','Day 3 has about 4.5 hours of road, by the fossil village of Alnif.','On the '+A(D4,'4-day tour')+' you walk in the Todra Gorge after the day visitors leave.']),
 ('5 days',['Choose this one if Marrakech is your next stop.','The longest day has about 5.5 hours of road, and you never drive the same way twice.','The '+A(D5,'5-day tour')+' also takes you up the Dades Gorge and into the ksar of Aït Ben Haddou.']),
 ('Still between two',['Look at your flight home first. It often decides for you.','<a href="#enquiry">Send us your flight numbers</a> and we will tell you which tour fits.'])])
sub('mk-tours mk-priv" id="why-private"','mk-tours mk-priv mk-intro mk-fit" id="flights"')
sub('mk-tours mk-priv" id="why-us"','mk-tours mk-priv mk-intro mk-fit" id="flying-home"')
block('er-priv-title','Flights to Errachidia and Your First Night',[
 ('Late evening',['The daily Royal Air Maroc flight from Casablanca lands around 23:00.','We wait for you and drive to your hotel by the dunes. Too tired for the road? Sleep in Errachidia, and we leave after breakfast.']),
 ('Morning',['Royal Air Maroc also flies from Rabat on some mornings.','You see the Ziz Valley in daylight, stop in Erfoud for the fossils, and reach the dunes with the afternoon still ahead.']),
 ('Afternoon or early evening',['Ryanair comes from Marrakech on set days, and Vueling from Barcelona in winter.','You are at your hotel in time for dinner.']),
 ('Before you book a flight',['These are the times for winter 2026-27, and airlines change them.','Tell us the flight you are looking at. We check that it works with your tour.'])])
block('er-why','Flying Home from Errachidia, or Ending in Marrakech',[
 ('Afternoon or evening flight',['Both round trips work well. The 4-day tour reaches the airport in the early afternoon.','On the 3-day tour we set the last morning by your departure time.']),
 ('Morning flight',['The plane to Casablanca leaves around 06:15, so you sleep your last night in Errachidia.','The hotel is about 10 minutes from the airport. We agree the plan and the price with you before you book.']),
 ('Ending in Marrakech',['Fly in, then see the gorges and the High Atlas from the road.','We reach Marrakech in the early afternoon, in time for an evening flight.']),
 ('Starting somewhere else',['You can also use Errachidia only for the flight home.','Our '+A(AG,'5-day tour from Agadir')+' crosses the south, stays two nights by the dunes and finishes at this airport.'])])
Q=[('How far is Merzouga from Errachidia airport?','About 125 km, or two hours on a paved road. Merzouga has no airport, and Errachidia is the closest one. Only need the ride? See our '+A('merzouga-transfers.html','private Merzouga transfers')+'.'),
('Are 2 days enough for a desert tour from Errachidia?','Two days give you one night, and after a late flight much of it is already gone. We recommend three. You sleep first, spend a whole day in the desert, and still wake up in the camp for sunrise.'),
('Will someone be at the airport if my flight is late?','Yes. We follow your flight, so a delay changes nothing. Your driver-guide stands in the arrivals hall with your name on a sign. You do not need to look for a taxi or agree a fare at midnight.'),
('Which airlines fly to Errachidia?','Royal Air Maroc flies from Casablanca and Rabat, and Ryanair from Marrakech. In winter there are also flights from Paris-Orly with Transavia and from Barcelona with Vueling. Most routes run on a few days a week, so choose your flight before your tour dates.'),
('Is it better to fly to Errachidia or drive to the desert?','Fly if you have less than a week. The drive to Merzouga takes about 9 hours from Marrakech and 8 from Fes. Drive if you love the road, with nights on the way. See our '+A('../desert-tours-from-marrakech.html','desert tours from Marrakech')+' and '+A('../desert-tours-from-fes.html','from Fes')+'.'),
('Can a tour from Errachidia end in Fes?','Yes. After the camp we can drive you north through the cedar forests of the Middle Atlas. It takes about 8 hours, so we can add a night on the way. Ask us for this when you send your dates.'),
('What is there to see near Errachidia?','The best view is the Ziz Valley, where palm trees fill the canyon floor. Erfoud has fossil workshops. Rissani market is busiest on Sunday, Tuesday and Thursday. We pass there on day 3, so start on a Friday, Sunday or Tuesday to catch it.'),
('How much does a desert tour from Errachidia cost?','From €340 per person for 3 days, €485 for 4 days and €630 for 5 days. This covers the car, fuel, driver-guide, airport pick-up, nights, camel ride and the meals named on the tour page. Flights, lunches, drinks and entrance fees are extra.'),
('How do I book and pay?','Send your flight details here or on WhatsApp. When you agree with the plan, a deposit of 20 to 30% by bank transfer confirms it. You pay the rest when you arrive, in cash (EUR, USD or MAD) or by card. You can cancel free up to 24 hours before.')]
ic=re.search(r'<span class="hfaq-item__ic">.*?</span></summary>',r,re.S)[0]
fq='\n'.join(f'''            <details class="hfaq-item"{' open' if i==0 else ''}>
              <summary><h3>{q}</h3>{ic}
              <div class="hfaq-item__a"><p>{a}</p></div>
            </details>''' for i,(q,a) in enumerate(Q))
sub(r'(<div class="hfaq__list">\n).*?(\n          </div>)',lambda m:m[1]+fq+m[2])
sub(r'(id="er2-faq-title">)[^<]*',lambda m:m[1]+'Tours from Errachidia FAQ')
plain=lambda s:html.unescape(re.sub(r'<[^>]+>','',s))
ld=lambda o:'<script type="application/ld+json">'+json.dumps(o,ensure_ascii=False,separators=(',',':'))+'</script>'
fa={"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":plain(a)}} for q,a in Q]}
co={"@context":"https://schema.org","@type":"CollectionPage","name":T,"description":M,"url":B+F,"mainEntity":{"@type":"ItemList","name":"Private Morocco tours from Errachidia","itemListElement":[{"@type":"ListItem","position":i,"url":B+'tours/'+u,"name":t} for i,(u,t) in enumerate(L,1)]}}
bc={"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"Home","item":B},{"@type":"ListItem","position":2,"name":"Tours","item":B+"tours/index.html"},{"@type":"ListItem","position":3,"name":"From Errachidia","item":B+F}]}
sub(r'<script type="application/ld\+json">\{"@context":"https://schema.org","@type":"FAQPage".*?</script>',ld(fa)+'\n'+ld(co)+'\n'+ld(bc))
sub(r'(id="cother-title">)[^<]*(</h2>\s*<p class="cother__sub">)[^<]*',lambda m:m[1]+'Start in Fes, Marrakech or Another City'+m[2]+'No flight to Errachidia on your dates? These cities have more flights, and most of their tours reach the desert too.')
sub(r'<img class="hcta__bg"[^>]*>','<img class="hcta__bg" src="/assets/images/erg-chebbi-caravan-sunset-banner.webp" alt="Camel caravan crossing the Erg Chebbi dunes at sunset" width="1800" height="1200" loading="lazy">')
sub(r'(id="hcta-title">)[^<]*(</h2>\s*<p class="hcta__sub">)[^<]*',lambda m:m[1]+'Plan Your Tour from Errachidia'+m[2]+'Send us your flight in and your flight out. We build the days between them and give you one clear price.')
open(F,'wb').write((r.replace('\n','\r\n') if crlf else r).encode('utf-8'))
s=open('sitemap.xml','rb').read().decode('utf-8'); s,c=re.subn(r'(morocco-tours-from-errachidia\.html</loc><lastmod>)[\d-]+',r'\g<1>2026-12-24',s); assert c==1
open('sitemap.xml','wb').write(s.encode('utf-8'))
print('cards',len(L),{i[0]:os.path.getsize(f'{I}{i[0]}-card.webp')//1024 for i in C.values()},[len(i[2]) for i in C.values()])
