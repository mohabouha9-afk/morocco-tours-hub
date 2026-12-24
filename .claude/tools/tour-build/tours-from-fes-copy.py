"""Tours from Fes page, full copy pass 2026-12-23. Ran once: never re-run on the finished page.
After it: 3 lines reworded, 2 card photos and 1 alt changed by hand."""
import re, json, html, os
from PIL import Image
F='tours/morocco-tours-from-fes.html'; B='https://moroccotourshub.com/'
im=Image.open('assets/images/fes.jpg').convert('RGB').crop((0,194,1170,1094)).resize((1000,769),Image.LANCZOS)
im.save('assets/images/fes-hero.webp','WEBP',quality=46,method=4)
r=open(F,'rb').read().decode('utf-8').replace('\r\n','\n')
def sub(p,n,count=1,flags=re.S):
    global r
    r,c=re.subn(p,lambda m:n if isinstance(n,str) else n(m),r,flags=flags); assert c==count,(p[:60],c)
T='Morocco Tours from Fes | Private Trips, 1 to 10 Days'
M='Private Morocco tours from Fes, 1 to 10 days: the Merzouga dunes, Chefchaouen and Volubilis. Return to Fes, or end your trip in Marrakech or Tangier.'
sub(r'<title>[^<]*</title>',f'<title>{T}</title>')
sub(r'(?<=<meta name="description" content=")[^"]*',M)
sub(r'(?<=<meta name="keywords" content=")[^"]*','Morocco tours from Fes, private tours from Fes, tours from Fes to Marrakech, tours from Fes to Chefchaouen, day trips from Fes')
for k in ('property="og:title"','name="twitter:title"'): sub(f'(?<=<meta {k} content=")[^"]*',T)
for k in ('property="og:description"','name="twitter:description"'): sub(f'(?<=<meta {k} content=")[^"]*',M)
# hero
sub(r'<div class="page-hero__bg"><img [^>]*></div>','<div class="page-hero__bg"><img src="/assets/images/fes-hero.webp" alt="Morocco tours from Fes: carved and painted cedar door of an old madrasa in the medina" width="1000" height="769" loading="eager" fetchpriority="high"></div>')
sub(r'(<p style="max-width:600px[^>]*>)[^<]*',lambda m:m[1]+'One road climbs through cedar forest and runs south to the Sahara. Another goes north to the blue lanes of Chefchaouen. Take one for a day, or travel for ten.')
def paras(ps):
    return '\n'.join('      <p class="m-paras">'+(f'<b class="mk-fit__lead">{p[0]}:</b>' if isinstance(p,tuple) else '')+' '.join(f'<span>{s}</span>' for s in (p[1] if isinstance(p,tuple) else p))+'</p>' for p in ps)
def block(i,h,ps):
    sub(rf'(<h2 class="cstart__title" id="{i}">).*?</h2>.*?(\n    </div>)',lambda m:m[1]+h+'</h2>\n'+paras(ps)+m[2])
A=lambda u,t:f'<a class="sdh-link" href="{u}">{t}</a>'
D3M,D3F,D2F,D2M,D4F,D4M,D5M='3-day-fes-to-marrakech-desert-tour.html','3-day-fes-to-merzouga-desert-tour.html','2-day-fes-to-merzouga-desert-tour.html','2-day-fes-to-marrakech-desert-tour.html','4-day-fes-desert-tour.html','4-day-fes-to-marrakech-desert-tour.html','5-day-fes-to-marrakech-desert-tour.html'
D10,N3,N4='10-day-merzouga-desert-nomad-experience.html','3-day-fes-chefchaouen-volubilis-tour.html','4-day-fes-to-tangier-via-chefchaouen.html'
block('fs-intro-title','Private Tours from Fes to the Sahara and the North',[[
 'Fes (Fez) lies between the desert and the green north, so you can go either way.',
 'Our Morocco tours from Fes last from one day to 10 days. You travel in your own car, with your own driver-guide.',
 'Still planning your days in the old city? Start with our <a href="../destinations/fes.html">Fes guide</a>.']])
sub(r'<nav class="cat-nav".*?</nav>','<nav class="cat-nav" aria-label="Jump to a type of tour"><div class="wrap"><a href="#desert">Merzouga &amp; Marrakech</a><a href="#north">Chefchaouen &amp; Tangier</a><a href="#day-trips">Day Trips</a><a href="#which-tour">Which Tour?</a></div></nav>')
block('fs-desert-title','Fes to Merzouga and Marrakech, 2 to 10 Days',[[
 'Every tour here takes you to the Merzouga dunes, with a sunset camel ride and a night in a desert camp.',
 'Three of them bring you back to Fes. Five continue west to Marrakech, by Aït Ben Haddou and the High Atlas.',
 'For more about the road and the camps, see our <a class="sdh-link" href="../desert-tours-from-fes.html">desert tours from Fes</a>.']])
# split north / day trips
marker='        <li><article class="htour htour--dt"><a class="htour__link" href="../tours/fes-to-chefchaouen-day-trip.html">'
assert r.count(marker)==1
r=r.replace(marker,'''    </ul>
  </div></section>
  <section class="section cstart mz-intro mk-tours mk-student" id="day-trips" aria-labelledby="fs-day-title"><div class="wrap">
    <div class="cstart__intro">
      <h2 class="cstart__title" id="fs-day-title">x</h2>
      <p>x</p>
    </div>
    <ul class="htours__list">
'''+marker)
r=r.replace('mk-tours mk-trips" id="north"','mk-tours cs-day" id="north"')
block('fs-north-title','Tours from Fes to Chefchaouen and Tangier',[[
 'The north is greener than the desert, and the days on the road are shorter.',
 'Both tours sleep in Chefchaouen and visit the Roman city of Volubilis.',
 'The first one returns to Fes. The second ends in Tangier, where the ferries leave for Spain.']])
block('fs-day-title','Day Trips from Fes, Medina Tour and Airport Transfer',[[
 'You can also keep your room in Fes and go out for the day.',
 'The cedar forest is the easiest trip, a little over an hour away. Chefchaouen is the longest, about 3.5 hours each way.',
 'Is it your first day in the city? Take the medina tour before the others.']])
# cards
C={D2F:('merzouga-camel-ride-dunes.jpg','Camel ride in the Merzouga dunes','One night in the dunes, and back in Fes on day two.'),
D2M:('sahara-caravan-ridge-golden-card.webp','Camel caravan on a dune ridge in golden light','The fastest way to Marrakech with a night in the desert.'),
D3F:('rissani-market-street-card.webp','Market street in Rissani, near Merzouga','Two nights by the dunes, with a full day to explore.'),
D3M:('desert-camp-dunes-card.webp','Desert camp at the foot of the dunes','Dunes on the first night, then gorges and kasbahs.'),
D4F:('sahara-fossils-guide-card.webp','Guide showing fossils in the Sahara','A full desert day, then the Todra Gorge before Fes.'),
D4M:('dades-valley-villages-card.webp','Villages and green fields in the Dades Valley','The road of the 3-day tour, plus a day in Marrakech.'),
D5M:('todra-gorge-walk-card.webp','Walkers between the cliffs of the Todra Gorge','Two Sahara nights, then easy drives to Marrakech.'),
D10:('nomad-tent-erg-chebbi.webp','Nomad tent near the Erg Chebbi dunes','Sleep at a nomad family’s camp, then end in Marrakech.'),
N3:('volubilis-arch-of-caracalla-card.webp','Arch of Caracalla in the Roman city of Volubilis','A night in the blue city, and a guided day in Fes.'),
N4:('chefchaouen-blue-hour-card.webp','Chefchaouen at blue hour, below the Rif Mountains','Two nights in Chefchaouen, with a day at Akchour.'),
'fes-to-chefchaouen-day-trip.html':('chefchaouen-blue-steps-card.webp','Blue steps in the Chefchaouen medina','Walk the blue lanes with a local guide, then have lunch.'),
'fes-volubilis-meknes-day-trip.html':('volubilis-basilica-moulay-idriss-card.webp','Volubilis basilica with Moulay Idriss on the hill behind','Roman mosaics, a holy hill town and the gates of Meknes.'),
'fes-middle-atlas-ifrane-azrou-day-trip.html':('dayet-aoua-lake-ifrane-card.webp','Dayet Aoua lake near Ifrane in the Middle Atlas','Cedar forest, wild macaques and a stroll around Ifrane.'),
'fes-medina-guided-tour.html':('fes-alley-bou-inania-minaret-card.webp','Fes medina lane with the Bou Inania minaret','Madrasas, souks and the tannery with a local guide.'),
'fes-airport-transfer.html':('fes-medina-card.webp','The Fes medina near Bab Boujeloud','A driver with your name, and a walk to your riad door.')}
L=[]
for u,(img,alt,d) in C.items():
    p='assets/images/'+img; w,h=Image.open(p).size
    def f(m):
        s=m[0]
        s,a=re.subn(r'<img [^>]*>',f'<img src="/{p}" alt="{alt}" width="{w}" height="{h}" loading="lazy">',s)
        s,b=re.subn(r'(<p class="htour__desc">).*?</p>',lambda k:k[1]+d+'</p>',s); assert (a,b)==(1,1)
        s=re.sub(r'(<h3 class="htour__title">)(.*?)</h3>',lambda k:k[1]+re.sub(r'&(?!amp;)','&amp;',k[2])+'</h3>',s)
        L.append((m.start(),u,html.unescape(re.search(r'htour__title">(.*?)</h3>',s)[1]))); return s
    sub(rf'<a class="htour__link" href="\.\./tours/{re.escape(u)}">.*?</article>',f)
sub('Fes · 20 to 25 minutes','Fes · 20 to 35 minutes')
block('fs-fit-title','Which Tour from Fes Is Right for You?',[
 ('Flying home from Fes',['Take a round trip. The '+A(D3F,'3-day tour to Merzouga and back')+' gives you a whole day at the dunes. The '+A(D4F,'4-day tour')+' adds the Todra Gorge.','Only two days? The '+A(D2F,'2-day tour')+' works, but you drive about 8 hours each day.']),
 ('Going on to Marrakech',['The direct train takes about 7 hours and misses the desert. The '+A(D3M,'3-day tour')+' brings you there by the dunes and the gorges.','Take '+A(D4M,'4 days')+' for time in Marrakech, or '+A(D5M,'5 days')+' for a second Sahara night. The '+A(D2M,'2-day tour')+' is for tight dates: day two is about 10 hours on the road.']),
 ('Leaving from Tangier',['The '+A(N4,'4-day tour by Chefchaouen')+' ends there.','You also get a guided day in Fes before you leave.']),
 ('Ten days free',['The '+A(D10,'10-day tour')+' includes a guided day in Fes, a night with a nomad family and three nights in Marrakech.']),
 ('Tired of long drives',['Go north with the '+A(N3,'3-day Chefchaouen and Volubilis tour')+', or see the forest on our '+A('fes-middle-atlas-ifrane-azrou-day-trip.html','Middle Atlas day trip')+'.']),
 ('Still not sure',[A('#enquiry','Send us your dates')+' and your flight cities. We will suggest one tour and tell you why.'])])
block('fs-priv-title','Travel from Fes with Your Own Driver-Guide',[
 ['Merzouga is about 470 km away. In your own car, the road is part of the trip.','Watch the macaques, drink a coffee in Ifrane, or sleep while the plains go by.'],
 ['Your driver-guide speaks English and stays with you until the last day.','When a local guide joins you, as in the Fes medina, the tour page says so.'],
 ['Our team knows the desert from living there, not from a map.','We make no shopping stops unless you ask, and the price we agree is the price you pay.']])
# FAQ
Q=[('Which tour from Fes is best for a first visit?','Take the '+A(D3M,'3-day tour to Marrakech')+', our most popular one. You sleep in the dunes on the first night. Then you see the Todra Gorge, the Dades Valley and Aït Ben Haddou. Need to be back in Fes? Choose the 3-day round trip.'),
('Should we return to Fes or end in Marrakech?','Look at your flight home. If it leaves from Marrakech, end there and save the long drive back. No ticket yet? Fly into Fes and home from Marrakech.'),
('How many hours are we in the car?','Fes to Merzouga takes 8 to 9 hours with stops. On the 3-day tour to Marrakech, the next days take about 5 hours, then 6 to 7. The tours to the north stay at about 5 hours a day or less.'),
('How long should we stay in Fes before the tour?','Two nights are a good plan. You get one full day for the medina, and you leave rested the next morning. Add a third night for a day trip to Chefchaouen or Volubilis.'),
('Where do you pick us up in the medina, and what about our bags?','Cars cannot enter the old city, so your driver waits at the gate nearest your riad. A porter can help with the bags. For the camp night you take a small bag, and the rest stays in the car. We also meet you at Fes airport.'),
('Can snow close the road to the desert?','Yes, for short periods in winter, mostly between Azrou and Midelt. Your driver checks the road before you leave. If it is closed, we wait or change the plan. We agree the price of any extra night with you first.'),
('Can we see Chefchaouen and the Sahara in one trip?','Yes, in 6 days. Take the '+A(N3,'3-day Chefchaouen tour')+', which returns to Fes. The next morning, start a 3-day desert tour. We plan both as one trip, with one price.'),
('What is included in the price?','Your car, fuel, an English-speaking driver-guide and pick-up in Fes. Longer tours also include the nights and the meals listed on their page. You pay for lunches, drinks and entrance fees on the way.'),
('How do we book and pay?','Send us your dates here or on WhatsApp. For a tour of several days, a deposit of 20 to 30% by bank transfer confirms it. You pay the rest on arrival, in cash (EUR, USD or MAD) or by card. You can cancel free of charge up to 24 hours before.')]
ic=re.search(r'<span class="hfaq-item__ic">.*?</span></summary>',r,re.S)[0]
fq='\n'.join(f'''            <details class="hfaq-item"{' open' if i==0 else ''}>
              <summary><h3>{q}</h3>{ic}
              <div class="hfaq-item__a"><p>{a}</p></div>
            </details>''' for i,(q,a) in enumerate(Q))
sub(r'(<div class="hfaq__list">\n).*?(\n          </div>)',lambda m:m[1]+fq+m[2])
plain=lambda s:html.unescape(re.sub(r'<[^>]+>','',s))
ld=lambda o:'<script type="application/ld+json">'+json.dumps(o,ensure_ascii=False,separators=(',',':'))+'</script>'
fa={"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":plain(a)}} for q,a in Q]}
L=sorted((r.index(f'htour__link" href="../tours/{u}"'),u,t) for _,u,t in L)
co={"@context":"https://schema.org","@type":"CollectionPage","name":T,"description":M,"url":B+F,"mainEntity":{"@type":"ItemList","name":"Private Morocco tours from Fes","itemListElement":[{"@type":"ListItem","position":i,"url":B+'tours/'+u,"name":t} for i,(_,u,t) in enumerate(L,1)]}}
bc={"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"Home","item":B},{"@type":"ListItem","position":2,"name":"Tours","item":B+"tours/index.html"},{"@type":"ListItem","position":3,"name":"From Fes","item":B+F}]}
sub(r'<script type="application/ld\+json">\{"@context":"https://schema.org","@type":"FAQPage".*?</script>',ld(fa)+'\n'+ld(co)+'\n'+ld(bc))
sub(r'(id="cother-title">)[^<]*(</h2>\s*<p class="cother__sub">)[^<]*',lambda m:m[1]+'Tours from Marrakech, Casablanca and Other Cities'+m[2]+'Does your flight land somewhere else? Choose your city and see the tours that begin there.')
sub(r'<img class="hcta__bg"[^>]*>','<img class="hcta__bg" src="/assets/images/erg-chebbi-caravan-sunset-banner.webp" alt="Camel caravan crossing the Erg Chebbi dunes at sunset" width="1800" height="1200" loading="lazy">')
sub(r'(id="hcta-title">)[^<]*(</h2>\s*<p class="hcta__sub">)[^<]*',lambda m:m[1]+'Ask for a Private Tour from Fes'+m[2]+'Tell us when you arrive in Fes and which city you fly home from. We will send you a plan and a price.')
open(F,'wb').write(r.encode('utf-8'))
s=open('sitemap.xml','rb').read().decode('utf-8'); s,c=re.subn(r'(morocco-tours-from-fes\.html</loc><lastmod>)[\d-]+',r'\g<1>2026-12-23',s); assert c==1
open('sitemap.xml','wb').write(s.encode('utf-8'))
print('hero KB',os.path.getsize('assets/images/fes-hero.webp')//1024,'cards',len(L))
