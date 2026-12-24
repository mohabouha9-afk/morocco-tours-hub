"""Tours from Tangier page, full copy pass 2026-12-23. Ran once: never re-run on the finished page."""
import re, json, html, os
from PIL import Image
F='tours/morocco-tours-from-tangier.html'; B='https://moroccotourshub.com/'; I='assets/images/'
r=open(F,'rb').read().decode('utf-8').replace('\r\n','\n')
# lighter card copies of each tour's own hero photo
for n in ('fes-guide','marrakech-medina-arch','atlas-snow-autumn','high-atlas-valley-aerial','el-badi-palace-storks','tangier-train','grand-tangier-lighthouse','desert-acacia-shade'):
    out=I+n+'-card.webp'
    if os.path.exists(out): continue
    im=Image.open(I+n+('.webp' if n=='desert-acacia-shade' else '.jpg')).convert('RGB'); im.thumbnail((900,1200),Image.LANCZOS)
    for q in (72,62,52,42):
        im.save(out,'WEBP',quality=q,method=4)
        if os.path.getsize(out)<=150*1024: break
def sub(p,n,count=1,flags=re.S):
    global r
    r,c=re.subn(p,lambda m:n if isinstance(n,str) else n(m),r,flags=flags); assert c==count,(p[:70],c)
T='Morocco Tours from Tangier | Ferry Pick-up, 1 to 21 Days'
M='Private Morocco tours from Tangier, 1 to 21 days, with pick-up at the ferry port. See Chefchaouen, Fes and the Sahara, then end in Marrakech or Fes.'
sub(r'<title>[^<]*</title>',f'<title>{T}</title>')
sub(r'(?<=<meta name="description" content=")[^"]*',M)
sub(r'(?<=<meta name="keywords" content=")[^"]*','Morocco tours from Tangier, private tours from Tangier, tours from Tangier to Marrakech, desert tours from Tangier, day trips from Tangier')
for k in ('property="og:title"','name="twitter:title"'): sub(f'(?<=<meta {k} content=")[^"]*',T)
for k in ('property="og:description"','name="twitter:description"'): sub(f'(?<=<meta {k} content=")[^"]*',M)
sub(r'(<div class="page-hero__bg"><img [^>]*alt=")[^"]*',lambda m:m[1]+'Morocco tours from Tangier: the Cap Spartel lighthouse above the sea')
sub(r'(<p style="max-width:600px[^>]*>)[^<]*',lambda m:m[1]+'You step off the ferry and Morocco begins. Two hours later you can be in blue Chefchaouen. A few days on, you watch the sun set from a Sahara dune.')
def paras(ps):
    return '\n'.join('      <p class="m-paras">'+(f'<b class="mk-fit__lead">{p[0]}:</b>' if isinstance(p,tuple) else '')+' '.join(f'<span>{s}</span>' for s in (p[1] if isinstance(p,tuple) else p))+'</p>' for p in ps)
def block(i,h,ps):
    sub(rf'(<h2 class="cstart__title" id="{i}">).*?</h2>.*?(\n    </div>)',lambda m:m[1]+h+'</h2>\n'+paras(ps)+m[2])
A=lambda u,t:f'<a class="sdh-link" href="{u}">{t}</a>'
D5,S5,D7,D8='5-day-morocco-tour-tangier-to-marrakech.html','5-day-morocco-student-tour-from-tangier.html','7-day-morocco-tour-tangier-to-marrakech.html','8-day-morocco-tour-from-tangier.html'
D10,D12,D13,D14,D17,D21='10-day-morocco-tour-from-tangier.html','12-days-grand-morocco.html','13-day-tangier-to-marrakech-tour.html','14-day-tangier-to-tangier-tour.html','17-day-tangier-to-marrakech-grand-tour.html','21-day-complete-morocco-tour.html'
N5,N7,I7,TA,CH='5-day-tangier-chefchaouen-fes-tour.html','7-day-northern-morocco-tour.html','7-day-tangier-to-marrakech-imperial-cities-tour.html','tangier-day-tour-from-tarifa.html','tangier-to-chefchaouen-day-trip.html'
block('tg-intro-title','Private Tours from Tangier by Ferry, Plane or Train',[[
 'Tangier is the closest Moroccan city to Spain, so many travellers start here.',
 'Our Morocco tours from Tangier last from one day to 21 days. The car and the driver-guide are only for your group.',
 'Have a free day in the city first? Our <a href="../destinations/tangier.html">Tangier guide</a> shows you how to use it.']])
sub(r'<nav class="cat-nav".*?</nav>','<nav class="cat-nav" aria-label="Jump to a type of tour"><div class="wrap"><a href="#desert">Sahara Tours</a><a href="#grand">10 to 21 Days</a><a href="#north">North &amp; Cities</a><a href="#day-tours">Day Trips</a><a href="#ports">Ferry Ports</a></div></nav>')
block('tg-desert-title','Tangier to the Sahara Desert, 5 to 8 Days',[[
 'The Merzouga dunes are about 850 km from Tangier on our route. We share that road over several days, with Chefchaouen and Fes on the way.',
 'In 5 days you sleep one night in a desert camp.',
 'With 7 or 8 days you add a second night, in a hotel beside the dunes.']])
g=re.search(r'aria-labelledby="([^"]+)"',r[r.index('id="grand"'):])[1]; n=re.search(r'aria-labelledby="([^"]+)"',r[r.index('id="north"'):])[1]
block(g,'Tangier to Marrakech and Round Trips, 10 to 21 Days',[[
 'More days mean fewer long drives and more second nights in the same bed.',
 'The 13 and 17-day tours continue to Ouzina, a quiet oasis past Merzouga. The 21-day tour adds the wild dunes of Erg Chigaga.',
 'Five of these tours end in Marrakech. The 14-day tour is a loop back to Tangier.']])
block(n,'Northern Morocco and Imperial Cities from Tangier',[[
 'These three tours leave the desert for another trip and give the time to towns, coast and mountains.',
 'Two of them stay in the north and end in Fes.',
 'The third visits Fes, Meknes, Rabat and Marrakech, the four old capitals.']])
block('tg-day-title','Chefchaouen Day Trip and Tangier Tour from Tarifa',[[
 'Do you have only one day? Pick the city or the mountains.',
 'If you sleep in Spain, stay in Tangier. We meet your boat and bring you back for the return sailing.',
 'If you sleep in Tangier, go to Chefchaouen. The drive is about two hours each way.']])
C={D5:('tangier-medina-rooftops-card.webp','White and coloured houses of the Tangier medina','Chefchaouen, Fes and one night in the Merzouga dunes.',None),
S5:('tangier-train-card.webp','Two travellers at the signpost of the two seas near Tangier','For groups: from the ferry to the Sahara and back.',None),
D7:('fes-guide-card.webp','Travellers at the golden doors of the Royal Palace in Fes','Two nights in Fes and two in Merzouga, in one week.',None),
D8:('grand-fes-blue-gate-card.webp','The blue gate of the Fes medina, Bab Boujeloud','The 7-day route, plus a guided morning in Marrakech.',None),
D10:('ait-ben-haddou-walk-card.webp','Traveller leaving the earthen gate of Aït Ben Haddou','Asilah by the sea, then two nights in Chefchaouen.',None),
D12:('marrakech-medina-arch-card.webp','Traveller under an arch in the Marrakech medina','Desert and ocean, with a last night in Essaouira.',None),
D13:('atlas-snow-autumn-card.webp','Snow on the High Atlas above autumn trees','By 4×4 from the Ouzina dunes to Zagora and its palms.','13-Day Morocco Tour from Tangier to Marrakech'),
D14:('rabat-udayas-ocean-card.webp','Atlantic waves below the Kasbah of the Udayas in Rabat','Down the Atlantic coast, and back by the Sahara.',None),
D17:('desert-acacia-shade-card.webp','Camels under an acacia tree on a desert plain','Ouzina and Essaouira, with only one very long drive.',None),
D21:('high-atlas-valley-aerial-card.webp','Green valley in the High Atlas, seen from above','Three weeks, two deserts, the ocean and the High Atlas.',None),
N5:('chefchaouen-city-card.webp','Traveller in a blue lane of Chefchaouen in the evening','One night in the blue city and two in the Fes medina.',None),
N7:('asilah-blue-door-card.webp','Blue door on a white house in Asilah','Asilah, Larache and the Akchour valley, at an easy pace.',None),
I7:('el-badi-palace-storks-card.webp','Storks on the walls of El Badi Palace in Marrakech','Four royal cities and the great mosque of Casablanca.','7-Day Imperial Cities Tour from Tangier'),
TA:('grand-tangier-lighthouse-card.webp','The Cap Spartel lighthouse among palm trees near Tangier','Medina, Kasbah and sea caves between two ferries.',None),
CH:('grand-chefchaouen-blue-card.webp','Blue courtyard with plant pots in the Chefchaouen medina','A two-hour walk with a local guide, then free time.',None)}
L=[]
for u,(img,alt,d,t) in C.items():
    p=I+img; w,h=Image.open(p).size
    def f(m):
        s=m[0]
        s,a=re.subn(r'<img [^>]*>',f'<img src="/{p}" alt="{alt}" width="{w}" height="{h}" loading="lazy">',s)
        s,b=re.subn(r'(<p class="htour__desc">).*?</p>',lambda k:k[1]+d+'</p>',s); assert (a,b)==(1,1)
        s=re.sub(r'(<h3 class="htour__title">)(.*?)</h3>',lambda k:k[1]+re.sub(r'&(?!amp;)','&amp;',t or k[2])+'</h3>',s)
        L.append((u,html.unescape(re.search(r'htour__title">(.*?)</h3>',s)[1]))); return s
    sub(rf'<a class="htour__link" href="\.\./tours/{re.escape(u)}">.*?</article>',f)
sub('mk-tours mk-priv" id="why-private"','mk-tours mk-priv mk-intro mk-fit" id="tour-end"')
sub('mk-tours mk-priv" id="why-us"','mk-tours mk-priv mk-intro mk-fit" id="ports"')
block('tg-priv-title','Where Your Tour from Tangier Can End',[
 ('In Marrakech',['Good if you fly home from there, and you never drive the same road back. The '+A(D5,'5-day tour')+' is the shortest way.','Do you want to see the city too? The '+A(D8,'8-day tour')+' has a guided morning there.']),
 ('In Fes',['Choose Fes if you want the north without the desert. The '+A(N5,'5-day tour')+' has short drives.','The '+A(N7,'7-day tour')+' adds the Atlantic coast and the mountains at Akchour.']),
 ('Back in Tangier',['The '+A(D14,'14-day loop')+' brings you back for your boat or flight, and no road is driven twice.','For school and university groups, the '+A(S5,'5-day student trip')+' also starts and ends at the port.']),
 ('By the ocean',['The '+A(D17,'17-day tour')+' finishes with two nights in Essaouira. We take you to the airport there, or to the one in Marrakech.']),
 ('In Casablanca',['The '+A(D10,'10-day tour')+' can end there if your flight does. Tell us before you book.'])])
block('tg-why','Tanger Ville or Tanger Med: Where We Meet You',[
 ('Tanger Ville',['Ferries from Tarifa dock here, in the city, after about one hour at sea.','It is the easy choice if you cross on foot. The medina is just above the port.']),
 ('Tanger Med',['Ferries from Algeciras dock here, on the coast east of Tangier. The city is about 45 minutes away by road.','We meet you at this port too, so you do not need a taxi.']),
 ('Airport, station or hotel',['Flying in, or coming by train? We can start there as well.','In the medina, your driver waits at the gate nearest your riad.']),
 ('Before you cross',['Send us the name of the port and your sailing time. Your driver-guide stands at the exit with your name on a sign.','Check the clock too. Morocco is one hour behind Spain in winter and two hours behind in summer.'])])
Q=[('Which tour from Tangier is best for a first visit?','Take the '+A(D7,'7-day tour to Marrakech')+', the one most guests choose. You see Chefchaouen, Fes, the dunes and Aït Ben Haddou in one week. With three more days, the '+A(D10,'10-day tour')+' gives you a full free day in Chefchaouen.'),
('How many days do we need for the Sahara from Tangier?','Five days is the minimum, and it is an active trip. Seven days is better, because you get a whole day at the dunes. If you only have three or four days, stay in the north and keep the desert for next time.'),
('How many hours a day are we in the car?','Most days have 2.5 to 6 hours on the road, with stops. The long one is Fes to Merzouga, about 8 hours. The '+A(D17,'17-day tour')+' splits that road over three days. On other tours, ask us to add a night in Midelt.'),
('What if our ferry is late or cancelled?','If it is late, your driver follows the crossing and waits. Strong wind can also stop the Tarifa boats for a day. Write to us on WhatsApp, at any hour, and we plan the first days again with you. A morning sailing is the safest choice.'),
('Should we sleep in Tangier before the tour?','Yes, if you land in the evening or take a late ferry. The 12, 17 and 21-day tours already begin with a night in Tangier, and so do the two northern tours to Fes. For the others, we can add one.'),
('Can we go back to Spain by ferry at the end?','Yes. The '+A(D14,'14-day loop')+' is made for that, and its last drive is only about 2.5 hours. If the wind stops the Tarifa boats that day, we drive you to Tanger Med for the bigger Algeciras ships.'),
('Is the train from Tangier to Marrakech a better idea?','For the two cities alone, yes. It takes a little over 5 hours at best, with a change in Casablanca. But no train goes to Chefchaouen or the desert. Those places are the reason to go by car.'),
('What is included in the price?','You get a private vehicle with fuel, an English-speaking driver-guide and pick-up in Tangier. Tours of several days include your nights and the meals named on each page. Ferry tickets, most lunches, drinks and entrance fees are extra.'),
('How can we book, and when do we pay?','Write to us here or on WhatsApp with your dates. You confirm a longer tour with a 20 to 30% deposit by bank transfer. The rest is due when you arrive, by card or in cash (EUR, USD or MAD). Up to 24 hours before the start, you can cancel for free.')]
ic=re.search(r'<span class="hfaq-item__ic">.*?</span></summary>',r,re.S)[0]
fq='\n'.join(f'''            <details class="hfaq-item"{' open' if i==0 else ''}>
              <summary><h3>{q}</h3>{ic}
              <div class="hfaq-item__a"><p>{a}</p></div>
            </details>''' for i,(q,a) in enumerate(Q))
sub(r'(<div class="hfaq__list">\n).*?(\n          </div>)',lambda m:m[1]+fq+m[2])
plain=lambda s:html.unescape(re.sub(r'<[^>]+>','',s))
ld=lambda o:'<script type="application/ld+json">'+json.dumps(o,ensure_ascii=False,separators=(',',':'))+'</script>'
fa={"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":plain(a)}} for q,a in Q]}
L.sort(key=lambda x:r.index(f'htour__link" href="../tours/{x[0]}"'))
co={"@context":"https://schema.org","@type":"CollectionPage","name":T,"description":M,"url":B+F,"mainEntity":{"@type":"ItemList","name":"Private Morocco tours from Tangier","itemListElement":[{"@type":"ListItem","position":i,"url":B+'tours/'+u,"name":t} for i,(u,t) in enumerate(L,1)]}}
bc={"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"Home","item":B},{"@type":"ListItem","position":2,"name":"Tours","item":B+"tours/index.html"},{"@type":"ListItem","position":3,"name":"From Tangier","item":B+F}]}
sub(r'<script type="application/ld\+json">\{"@context":"https://schema.org","@type":"FAQPage".*?</script>',ld(fa)+'\n'+ld(co)+'\n'+ld(bc))
sub(r'(id="cother-title">)[^<]*(</h2>\s*<p class="cother__sub">)[^<]*',lambda m:m[1]+'Tours from Fes, Marrakech and Other Cities'+m[2]+'Not coming by Tangier after all? Each of these cities has its own page of private tours.')
sub(r'<img class="hcta__bg"[^>]*>','<img class="hcta__bg" src="/assets/images/erg-chebbi-caravan-sunset-banner.webp" alt="Camel caravan crossing the Erg Chebbi dunes at sunset" width="1800" height="1200" loading="lazy">')
sub(r'(id="hcta-title">)[^<]*(</h2>\s*<p class="hcta__sub">)[^<]*',lambda m:m[1]+'Plan a Private Tour from Tangier'+m[2]+'Send us your ferry or flight time and the number of days you have. We answer with a route and a clear price.')
open(F,'wb').write(r.encode('utf-8'))
s=open('sitemap.xml','rb').read().decode('utf-8'); s,c=re.subn(r'(morocco-tours-from-tangier\.html</loc><lastmod>)[\d-]+',r'\g<1>2026-12-23',s); assert c==1
open('sitemap.xml','wb').write(s.encode('utf-8'))
print('cards',len(L),{i[0]:os.path.getsize(I+i[0])//1024 for i in C.values()})
