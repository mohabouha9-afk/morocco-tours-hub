"""Tours from Agadir page, full copy pass 2026-12-24. Ran once: never re-run on the finished page."""
import re, json, html, os
from PIL import Image
F='tours/morocco-tours-from-agadir.html'; B='https://moroccotourshub.com/'; I='assets/images/'
r=open(F,'rb').read().decode('utf-8'); crlf='\r\n' in r; r=r.replace('\r\n','\n')
def sub(p,n,count=1,flags=re.S):
    global r
    r,c=re.subn(p,lambda m:n if isinstance(n,str) else n(m),r,flags=flags); assert c==count,(p[:70],c)
T='Morocco Tours from Agadir | Sahara and Coast, 3 to 12 Days'
M='Private Morocco tours from Agadir, 3 to 12 days, with hotel or airport pick-up. Sleep by the Merzouga dunes or follow the coast road to Marrakech.'
sub(r'<title>[^<]*</title>',f'<title>{T}</title>')
sub(r'(?<=<meta name="description" content=")[^"]*',M)
sub(r'(?<=<meta name="keywords" content=")[^"]*','Morocco tours from Agadir, desert tours from Agadir, Sahara desert tours from Agadir, tours from Agadir to Marrakech, private tour from Agadir')
for k in ('property="og:title"','name="twitter:title"'): sub(f'(?<=<meta {k} content=")[^"]*',T)
for k in ('property="og:description"','name="twitter:description"'): sub(f'(?<=<meta {k} content=")[^"]*',M)
sub(r'(<div class="page-hero__bg"><img [^>]*alt=")[^"]*',lambda m:m[1]+'Morocco tours from Agadir: a traveller on a Sahara dune at sunset')
sub(r'(<p style="max-width:600px[^>]*>)[^<]*',lambda m:m[1]+'Wake up by the Atlantic. The next evening, watch the sun go down from a Sahara dune. Or stay by the ocean all the way to Essaouira.')
def paras(ps):
    return '\n'.join('      <p class="m-paras">'+(f'<b class="mk-fit__lead">{p[0]}:</b> ' if isinstance(p,tuple) else '')+' '.join(f'<span>{s}</span>' for s in (p[1] if isinstance(p,tuple) else p))+'</p>' for p in ps)
def block(i,h,ps):
    sub(rf'(<h2 class="cstart__title" id="{i}">).*?</h2>.*?(\n    </div>)',lambda m:m[1]+h+'</h2>\n'+paras(ps)+m[2])
A=lambda u,t:f'<a class="sdh-link" href="{u}">{t}</a>'
D3,D4,D5,D6,D12='3-day-desert-tour-from-agadir.html','4-day-desert-tour-agadir-merzouga-marrakech.html','5-day-desert-tour-agadir-merzouga-errachidia-airport.html','6-day-morocco-tour-agadir-essaouira-marrakech.html','12-day-morocco-tour-from-agadir.html'
HUB='../destinations/agadir.html'
block('ag-intro-title','Private Tours from Agadir, Taghazout and Tamraght',[[
 'Our Morocco tours from Agadir begin at your hotel door, on the bay or in the surf villages.',
 'You travel only with your own group, in your own vehicle, with an English-speaking driver-guide.',
 'Three tours go inland to the Merzouga dunes, one follows the ocean, and one circles the whole country.',
 f'Staying at the beach first? Our {A(HUB,"Agadir guide")} helps you plan those days.']])
sub(r'<nav class="cat-nav".*?</nav>','<nav class="cat-nav" aria-label="Jump to a part of this page"><div class="wrap"><a href="#desert">Desert Tours</a><a href="#grand">Coast &amp; Round Trip</a><a href="#return">Getting Back</a><a href="#day-trip">Sahara Day Trips</a><a href="#faq">FAQ</a></div></nav>')
block('ag-desert-title','Desert Tours from Agadir to Merzouga, 3 to 5 Days',[[
 'All three tours take the road by Taroudant and the saffron country of Taliouine.',
 'With 3 days you see the dunes the quickest way, and the last day is long.',
 'With 4 days you also cross the Draa Valley, and no day has more than about 7 hours of road.',
 'With 5 days you stay two nights by the dunes, then fly home from Errachidia.']])
block('ag-grand-title','Agadir to Marrakech by the Coast, or a 12-Day Round Trip',[[
 'The 6-day tour is the easy one, with about 3 hours of road on its longest days.',
 'You sleep in Taghazout, Essaouira and Marrakech.',
 'The 12-day tour visits the Sahara first, then Fes, Chefchaouen and Rabat.',
 'It ends where it began, at your Agadir hotel or the airport.']])
C={D3:('tinghir-oasis-kasbahs-card.webp','Earthen kasbahs above the palm oasis of Tinghir','Aït Ben Haddou, then one camp night in the dunes.'),
D4:('desert-camp-aerial-circular-card.webp','White tents of a desert camp in the Merzouga dunes','Out by the Draa Valley, back by the Dades Gorge.'),
D5:('rissani-spice-market-card.webp','Travellers at a spice stall in the Rissani market','Two nights by the dunes and a full day by 4×4.'),
D6:('taghazout-blue-boats-beach-card.webp','Blue fishing boats on the beach at Taghazout','Surf village, Paradise Valley and a guided medina day.'),
D12:('taroudant-ramparts-card.webp','Earthen ramparts of Taroudant under a blue sky','Desert, four big cities, the blue town and the ocean.')}
L=[]
for u,(img,alt,d) in C.items():
    p=I+img; w,h=Image.open(p).size
    def f(m):
        s=m[0]
        s,a=re.subn(r'<img [^>]*>',f'<img src="/{p}" alt="{alt}" width="{w}" height="{h}" loading="lazy">',s)
        s,b=re.subn(r'(<p class="htour__desc">).*?</p>',lambda k:k[1]+d+'</p>',s); assert (a,b)==(1,1)
        L.append((u,html.unescape(re.search(r'htour__title">(.*?)</h3>',s)[1]))); return s
    sub(rf'<a class="htour__link" href="\.\./tours/{re.escape(u)}">.*?</article>',f)
sub('mk-tours mk-priv" id="why-private"','mk-tours mk-priv mk-intro mk-fit" id="return"')
sub('mk-tours mk-priv" id="why-us"','mk-tours mk-priv mk-intro mk-fit" id="day-trip"')
us=re.search(r'aria-labelledby="([^"]+)"',r[r.index('id="day-trip"'):])[1]
block('ag-priv-title','How to Get Back to Agadir After a Desert Tour',[
 ('After 3 or 4 days',['These tours end in Marrakech, because the dunes are more than 700 km from Agadir.','Sleep one night in Marrakech, and we can drive you to your beach hotel the next day. It takes about 3 hours.','We give you the price of that night and drive before you book.']),
 ('Flying home from Marrakech',['Then there is nothing to drive back for. Your driver can leave you at Marrakech airport.','If your flights are not booked yet, land in Agadir and leave from Marrakech.']),
 ('After 5 days',['Merzouga is only about 2 hours from Errachidia airport, so you fly out from there.','Flights leave on some days only, mostly to Casablanca. Check yours before you choose this tour.']),
 ('Return flight from Agadir',['The '+A(D12,'12-day round trip')+' brings you back by the coast road from Essaouira.','Less time? Take the '+A(D4,'4-day tour')+' and keep a free day for the way back.'])])
block(us,'Sahara Day Trips from Agadir: What You Really See',[
 ('On a day trip',['Tours sold as “Sahara” go to small dunes near the coast. They are good for an afternoon on a quad or a camel.','You are back at your hotel for dinner. See our '+A(HUB+'#day-trips','day trips from Agadir')+'.']),
 ('At Merzouga',['The Erg Chebbi dunes rise up to 150 metres, and you sleep among them.','You need at least 3 days for this. The '+A(D3,'3-day desert tour')+' is the one most guests take.']),
 ('No time for either',['Choose the ocean instead. The '+A(D6,'6-day coast tour')+' has short drives, a walk in Paradise Valley and two nights by the surf.'])])
Q=[('How far is the Sahara Desert from Agadir?','Merzouga is about 650 km away, or 10 hours of driving without stops. We never do it in one day. You sleep on the way, at Aït Ben Haddou or Ouarzazate, and the road itself is full of kasbahs and valleys.'),
('How many days do we need for a desert tour from Agadir?','Three days are enough for one camp night, a sunset and a sunrise. Four days are more comfortable, with an extra night in the Dades Valley. Take five days if you want a whole day in the desert.'),
('How many hours a day are we in the car?','The 3-day tour has 7 to 8 hours on two days and 9 to 10 hours on the last. The '+A(D4,'4-day tour')+' has 5 to 7 hours a day. The 5-day tour starts with about 7.5 hours, then gets easier. We stop whenever you want to stretch, eat or take photos.'),
('Merzouga, Zagora or Erg Chigaga from Agadir?','Go to Merzouga for high dunes that you reach by a paved road. Zagora has only low dunes. Erg Chigaga is wilder and needs a 4×4 track. Our '+A('3-day-marrakech-erg-chigaga-tour.html','Erg Chigaga tour')+' starts in Marrakech, but we can plan one from Agadir for you.'),
('Can we leave from a beach hotel and take all our bags?','Yes. We come to any hotel or surf camp in Agadir, Taghazout or Tamraght, usually at 07:30 or 08:00. Your suitcases travel in the car. For the camp you only carry a small bag. Surfboards? Tell us, so we send the right vehicle.'),
('Why does one tour end at Errachidia airport?','It is the closest airport to the dunes. You skip a full day in the car and use it for the desert. If no flight fits your dates, the '+A(D5,'5-day tour')+' can end in Fes or Marrakech instead.'),
('When is the best time for a desert tour from Agadir?','March to May, and September to November. Around the end of October, saffron flowers open near Taliouine. In winter the days are bright but the camp is cold at night, so bring a warm layer. In summer we drive early and rest at midday.'),
('What is included in a private tour from Agadir?','Your vehicle, fuel, driver-guide, pick-up, nights and the meals named on each tour page. The desert tours also have a camel ride. Lunches, drinks and entrance fees are extra. We make no shopping stops unless you ask for one.'),
('How do I book and pay for a tour from Agadir?','Tell us your dates and your hotel, here or on WhatsApp. A 20 to 30% deposit by bank transfer keeps your place. The balance is paid on arrival, by card or in cash (EUR, USD or MAD). Plans change, so cancelling is free up to 24 hours before the start.')]
ic=re.search(r'<span class="hfaq-item__ic">.*?</span></summary>',r,re.S)[0]
fq='\n'.join(f'''            <details class="hfaq-item"{' open' if i==0 else ''}>
              <summary><h3>{q}</h3>{ic}
              <div class="hfaq-item__a"><p>{a}</p></div>
            </details>''' for i,(q,a) in enumerate(Q))
sub(r'(<div class="hfaq__list">\n).*?(\n          </div>)',lambda m:m[1]+fq+m[2])
plain=lambda s:html.unescape(re.sub(r'<[^>]+>','',s))
ld=lambda o:'<script type="application/ld+json">'+json.dumps(o,ensure_ascii=False,separators=(',',':'))+'</script>'
fa={"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":plain(a)}} for q,a in Q]}
co={"@context":"https://schema.org","@type":"CollectionPage","name":T,"description":M,"url":B+F,"mainEntity":{"@type":"ItemList","name":"Private Morocco tours from Agadir","itemListElement":[{"@type":"ListItem","position":i,"url":B+'tours/'+u,"name":t} for i,(u,t) in enumerate(L,1)]}}
bc={"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"Home","item":B},{"@type":"ListItem","position":2,"name":"Tours","item":B+"tours/index.html"},{"@type":"ListItem","position":3,"name":"From Agadir","item":B+F}]}
sub(r'<script type="application/ld\+json">\{"@context":"https://schema.org","@type":"FAQPage".*?</script>',ld(fa)+'\n'+ld(co)+'\n'+ld(bc))
sub(r'(id="cother-title">)[^<]*(</h2>\s*<p class="cother__sub">)[^<]*',lambda m:m[1]+'Start in Marrakech, Fes or Another City'+m[2]+'Not starting in Agadir? Pick your arrival city to see the private tours that leave from there.')
sub(r'<img class="hcta__bg"[^>]*>','<img class="hcta__bg" src="/assets/images/erg-chebbi-caravan-sunset-banner.webp" alt="Camel caravan crossing the Erg Chebbi dunes at sunset" width="1800" height="1200" loading="lazy">')
sub(r'(id="hcta-title">)[^<]*(</h2>\s*<p class="hcta__sub">)[^<]*',lambda m:m[1]+'Plan Your Private Tour from Agadir'+m[2]+'Tell us your hotel, your dates and the airport you fly home from. We reply with a day-by-day plan and one price.')
open(F,'wb').write((r.replace('\n','\r\n') if crlf else r).encode('utf-8'))
s=open('sitemap.xml','rb').read().decode('utf-8'); s,c=re.subn(r'(morocco-tours-from-agadir\.html</loc><lastmod>)[\d-]+',r'\g<1>2026-12-24',s); assert c==1
open('sitemap.xml','wb').write(s.encode('utf-8'))
print('cards',len(L),{i[0]:os.path.getsize(I+i[0])//1024 for i in C.values()},[len(i[2]) for i in C.values()])
