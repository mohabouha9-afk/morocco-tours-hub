# Get-around-Morocco post, 2026-12-28. Takes the what-to-pack post as shell. Run once, never again after text fixes.
import re,json,os,sys
from PIL import Image
PH=sys.argv[1]
F='blog/how-to-get-around-morocco.html';SRC='blog/what-to-pack-for-morocco.html'
U='https://moroccotourshub.com/';url=U+F;I='assets/images/'
HERO='marrakech-train-station-hero.webp';HALT='How to get around Morocco: the front of Marrakech train station'
TITLE='How to Get Around Morocco: Trains, Buses, Taxis or a Driver'
H1='How to Get Around Morocco: Train, Bus, Taxi, Car or Driver'
DESC='How to get around Morocco by train, bus, taxi, rental car or private driver: times and prices route by route, and which one to take for the desert.'
D3='tours/3-day-marrakech-to-fes-desert-tour.html';CT='tours/casablanca-to-marrakech-transfer.html';MT='tours/merzouga-transfers.html'
BU='blog/morocco-travel-budget.html';RG='blog/marrakech-to-merzouga-route-guide.html';PG='blog/private-vs-group-tour-morocco.html'
ON='https://www.oncf-voyages.ma/';IT='https://www.oncf.ma/fr/Voyageurs/Nouveautes/Info-travaux';SU='https://www.supratours.ma/'
GOV='https://www.gov.uk/foreign-travel-advice/morocco/safety-and-security';CA='https://travel.gc.ca/destinations/morocco'
TOC=[]
a=lambda u,t:f'<a href="../{u}">{t}</a>'
x=lambda u,t:f'<a href="{u}" target="_blank" rel="noopener">{t}</a>'
def h2(i,t):TOC.append((i,t));return f'<h2 class="article__h2" id="{i}">{t}</h2>'
def p(*s):return f'<p>{s[0]}</p>' if len(s)==1 else '<p class="m-paras">'+' '.join(f'<span>{z}</span>' for z in s)+'</p>'
UL=lambda *l:'<ul class="article__ul">'+''.join(f'<li>{z}</li>' for z in l)+'</ul>'
def T(head,rows):
    return '<div class="dt-acc-wrap"><table class="dt-acc sdh-table mz-months wk-table"><thead><tr>'+''.join(f'<th scope="col">{z}</th>' for z in head)+'</tr></thead><tbody>'+''.join(f'<tr><th scope="row">{r[0]}</th>'+''.join(f'<td>{z}</td>' for z in r[1:])+'</tr>' for r in rows)+'</tbody></table></div>'
fig=lambda n,alt:f'<figure class="article__fig"><img src="/{I}{n}" alt="{alt}" width="900" height="600" loading="lazy"></figure>'
note=lambda b,t:f'<div class="note-callout" role="note"><svg aria-hidden="true" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="9"/><path d="M12 11v5M12 8h.01"/></svg><div><b>{b}</b><p>{t}</p></div></div>'
B=[
p('How to get around Morocco depends on the route. Take the train between the big cities, the bus to Essaouira and Chefchaouen, and a driver for the desert and the mountains.','Most guests need two of these, not one. A car waiting outside your riad in Fes is money lost, and no train goes near the dunes.'),
h2('between-cities','How to Travel between Cities in Morocco'),
p('Find your route first. The times and prices are one way, for one person. Train prices are for second class.'),
T(['Route','Take','Time','MAD'],[
['Casablanca to Marrakech','Train','About 3 h','90 to 150'],
['Casablanca to Fes','Train','About 4 h','115 to 130'],
['Rabat to Fes','Train','2.5 to 3 h','85 to 125'],
['Tangier to Casablanca','Fast train','2 h 10','150 to 300'],
['Marrakech to Fes','Train, or the desert road','6 to 7.5 h','200 to 320'],
['Marrakech to Essaouira','Bus','About 3 h','80 to 130'],
['Marrakech to Agadir','Bus','3 to 5 h','80 to 135'],
['Fes to Chefchaouen','Bus','4 to 5 h','75 to 140'],
['Tangier to Chefchaouen','Bus','2 to 3 h','45 to 100'],
['Marrakech to Merzouga','Driver, or day bus','12 h by bus','250 to 280'],
['Fes to Merzouga','Driver, or night bus','9 to 10 h by bus','190 to 290']]),
'<p class="dt-acc__note">Prices come from travel guides and bus company pages, checked in December 2026. They change with the date, so look at the real fare before you plan.</p>',
p('For what these fares do to a whole trip, see our '+a(BU,'Morocco travel budget')+'.'),
h2('by-train','Getting around Morocco by Train'),
p('The train is the best way to travel between Tangier, Rabat, Casablanca, Meknes, Fes and Marrakech. The stations are in the cities, and you do not sit in traffic.','No train goes to Chefchaouen, Essaouira, Agadir, Ouarzazate or Merzouga.'),
UL('<strong>Al Boraq</strong> is the fast train from Tangier to Rabat and Casablanca. Your ticket includes a seat number.',
'<strong>Al Atlas</strong> trains cover the long routes, such as Marrakech to Fes. These seats are numbered too.',
'<strong>The shuttle trains</strong> between Rabat and Casablanca have no reserved seats. Avoid the hours when people go to work.'),
p('First class costs more, but on Marrakech to Fes we would pay it. It is most of a day on board, and the carriages are calmer.'),
note('Two stations in Casablanca','For Marrakech, Fes or Tangier you need Casa Voyageurs, not Casa Port. The airport train stops there too, after about 40 minutes.'),
p('Morocco is building a new fast line to Marrakech, so the timetable changes more often than before. Look at the '+x(IT,'ONCF works page')+' the week before you travel.','And do not plan on the night train from Tangier to Marrakech. At the end of 2026 it is reported as suspended.'),
h2('by-bus','CTM and Supratours Buses'),
p('Where the train stops, take CTM or Supratours. Both sell a ticket for a fixed departure, and both are a better choice than the small buses that wait to fill up.','Supratours belongs to the railway company. Its Marrakech stop is beside the train station, so changing from train to bus is easy.'),
UL('<strong>Buy the ticket a day or two before.</strong> In August and on holiday weekends, buy it as soon as you know your date.',
'<strong>Come early with a big bag.</strong> It gets a tag and goes under the bus, for a small extra fee.',
'<strong>Keep a jacket with you.</strong> Your suitcase stays closed until you arrive.'),
h2('to-merzouga','Getting to Merzouga without a Car'),
p('Yes, a public bus goes all the way to Merzouga. Some guides still say there is none, but '+x(SU,'Supratours')+' sells the route from Marrakech and from Fes.'),
UL('<strong>From Marrakech:</strong> a day bus leaves at about 08:30 and arrives at about 20:30. It passes Aït Ben Haddou and the gorges without a visit.',
'<strong>From Fes:</strong> a night bus leaves at about 20:30 and arrives between 05:00 and 06:15.'),
p('The bus stops in Merzouga village, not at a desert camp. If you sleep in the dunes with us, tell us which bus you take and ask us to arrange the pick-up.','After the day bus, sleep in the village and ride the camel the next evening. By 20:30 you have already missed the sunset.'),
p('For the way out, a private car from Merzouga to Marrakech or Fes costs '+a(MT,'€280 for the car')+'. Shared between three people, that is about €93 each.','The stops on the road are in our '+a(RG,'Marrakech to Merzouga route guide')+'.'),
h2('taxis','Petit Taxis, Grand Taxis and Ride Apps'),
p('A petit taxi is for rides inside one city. A grand taxi goes from one town to another. They are different cars with different rules.'),
fig('marrakech-petit-taxi-fig.webp','Two yellow petit taxis on a street with red walls in Marrakech'),
UL('<strong>Petit taxi:</strong> up to three passengers. Each city has its own colour: yellow-brown in Marrakech, red in Fes and Casablanca, blue in Rabat. Ask for the “compteur”, the meter. Most short rides in Marrakech cost 10 to 35 MAD, and about half more at night.',
'<strong>Grand taxi:</strong> six people share the car, and it leaves when it is full. You can pay for two seats to have more space, or for all six and leave at once.',
'<strong>Ride apps:</strong> Uber works in Casablanca, Rabat, Marrakech, Agadir and Tangier. inDrive covers more towns, but there you agree the price with a private driver.'),
p('Are you four people? You are one too many for a petit taxi. Take two, or agree a price for a grand taxi before you get in.'),
p('Taxis at airports and big stations are the hardest to bargain with. Walk a little way to the main road, or book your car before you land.','After a long flight into Casablanca, our '+a(CT,'private transfer to Marrakech')+' costs €130 for the car.'),
h2('rent-a-car','Renting a Car in Morocco'),
p('Rent a car if you like to drive and want to stop often in the south. Do not rent one for Marrakech, Fes or Casablanca.'),
fig('morocco-road-town-gate-fig.webp','Road to a Moroccan town gate, with a 60 km/h sign and bare mountains behind'),
UL('<strong>Price:</strong> about 200 to 450 MAD a day for a small car. The company also blocks a deposit on your card, often 3,000 to 15,000 MAD.',
'<strong>Licence:</strong> UK drivers need the '+x(GOV,'1968 international driving permit')+' with their UK licence, and must buy it before they travel. From another country, ask the rental company in writing.',
'<strong>Speed:</strong> 60 km/h in towns, 100 on open roads and 120 on the motorway. Police checks are common, so keep your papers near you.',
'<strong>Alcohol:</strong> the limit is zero.'),
p('The hard part is not the motorway. It is the last kilometre, with scooters on both sides and an old town where cars cannot enter. Ask your riad where to park before you arrive.','In the mountains, stop before dark. '+x(CA,'Canada’s travel advice')+' says the same: avoid driving at night.'),
p('In winter, snow can close the Tizi n’Tichka pass for some hours. Keep one free day in your plan if you drive south.'),
h2('private-driver','When to Hire a Private Driver'),
p('A driver makes sense when the road itself is the visit. That means the Atlas passes, Aït Ben Haddou, the Dades and Todra gorges, and the dunes.'),
UL('<strong>Worth it:</strong> desert trips, children in the car, heavy bags, or three or more people who share the price.',
'<strong>Not worth it:</strong> one city, or a simple trip from Casablanca to Rabat. Take the train and save your money.'),
fig('high-atlas-road-snow-fig.webp','Road towards the High Atlas, with snow on the peaks and a village on the hill'),
p('The mistake we see most in travel plans is too many long drives in too few days. Marrakech to Merzouga looks short on a map. It is 560 km and 9 to 10 hours by car.','So give the desert three days, and do not add Chefchaouen to the same week without a good reason.'),
p('If you are alone and the price is too high, a shared tour can be the answer. We compare the two in '+a(PG,'private or group tour')+'.'),
h2('without-a-car','Morocco without a Car: Two Plans'),
p('<strong>Plan 1, only cities.</strong> Start in Tangier and take the fast train to Rabat, 1 hour 20 minutes. Continue to Fes, then finish with the long train to Marrakech.','You need about 7 days, and you never drive. You will not see the Sahara.'),
p('<strong>Plan 2, cities and desert.</strong> Take the train from Casablanca to Marrakech. Then cross the desert to Fes with a driver, and go back to Casablanca by train.','Our '+a(D3,'3-day tour from Marrakech to Fes')+' does the middle part, from €340 per person. You sleep in the Dades Valley, then in a camp in the dunes.'),
p('We like the second plan for a first trip. The three days on the road replace the long train ride, and you never go back the same way.','We arrive in Fes at around 19:00. Sleep there and take a morning train. If you must leave that evening, tell us, and we take you to the station.'),
]
FAQ=[
('How far ahead should I book trains in Morocco?','About a week ahead is good, and earlier for a holiday weekend. Tickets open around three months before. The cheapest seats are few, so they go first. For a short shuttle ride, buy the ticket at the station.'),
('What if the ONCF website refuses my foreign card?','It happens often. Try the ONCF app or a second card. If both fail, buy the ticket at any large station when you arrive in Morocco. Bring cash and your passport.'),
('Can I take a train on the day of my flight?','Yes, for an afternoon or evening flight. Choose a train that reaches the airport at least three hours before. For a morning flight, sleep in that city the night before, because trains can be late.'),
('Is Uber legal in Morocco?','Uber says it works with licensed transport companies. The law for other apps is not ready yet, and taxi drivers sometimes argue with app drivers. UK travel advice warns that many app cars may have no licence or insurance.'),
('Do I need a domestic flight in Morocco?','Rarely. It makes sense for the far south: Casablanca to Dakhla is about 2 hours 20 minutes by plane and more than a day by bus. Between the main cities, the train is simpler.'),
]
FH,FI='Getting around Morocco FAQ','transport-faq'
faq=f'<section class="card faq" style="margin-top:36px">\n        <h2 class="sec-title" id="{FI}"><span class="bar"></span> {FH}</h2>\n        '+''.join(f'<details><summary>{q}<span class="plus"></span></summary><p>{z}</p></details>' for q,z in FAQ)+'\n      </section>'
TOC.append((FI,FH))
rd=lambda f:open(f,encoding='utf8',newline='').read()
s=rd(SRC).replace('\r\n','\n')
def sub(pat,rep,fl=0):
    global s
    s,n=re.subn(pat,rep,s,flags=fl);assert n==1,(pat,n)
art='<article class="detail__main article">\n      '+'\n      '.join(B)+'\n      '+faq+'\n    </article>'
for u in set(re.findall(r'href="\.\./([^"#]+)"',art)):assert os.path.exists(u),u
sub(r'<article class="detail__main article">.*?</article>',lambda m:art,re.S)
asd=re.search(r'<aside>.*?</aside>',s,re.S)[0]
asd=re.sub(r'(<nav class="article__toc">).*?(</nav>)',lambda k:k[1]+''.join(f'<a href="#{i}">{t}</a>' for i,t in TOC)+k[2],asd,flags=re.S)
uls=re.findall(r'<ul class="article__related">.*?</ul>',asd,re.S);assert len(uls)==2
def rel(old,items):
    ic=re.search(r'<svg.*?</svg>',old,re.S)[0]
    return '<ul class="article__related">'+''.join(f'<li><a href="../{u}">{ic}<span>{t}</span></a></li>' for u,t in items)+'</ul>'
asd=asd.replace(uls[0],rel(uls[0],[(D3,'3-Day Desert Tour, Marrakech to Fes'),(MT,'Merzouga Private Transfers'),(CT,'Casablanca to Marrakech Transfer')]))
asd=asd.replace(uls[1],rel(uls[1],[(BU,'Morocco Travel Budget'),(RG,'Marrakech to Merzouga Route Guide'),(PG,'Private vs Group Tour in Morocco')]))
sub(r'<aside>.*?</aside>',lambda k:asd,re.S)
OH='fes-leather-bags-stall-hero.webp'
sub(r'<img src="/assets/images/'+re.escape(OH)+r'"[^>]*>',f'<img src="/{I}{HERO}" alt="{HALT}" width="1500" height="1000" loading="eager" fetchpriority="high">')
sub(r'<img class="hcta__bg"[^>]*>',f'<img class="hcta__bg" src="/{I}morocco-straight-road-banner.webp" alt="Straight empty road under a wide sky in Morocco" width="1400" height="933" loading="lazy">')
sub(r'<h1>.*?</h1>',f'<h1>{H1}</h1>')
sub(r'(<p class="article__meta">.*?</svg>).*?</p>',lambda k:k[1]+' 9 April 2026 · Updated 28 December 2026 · Morocco Tours Hub team</p>',re.S)
sub(r'(<h2 id="hcta-title">).*?(</h2>)',lambda k:k[1]+'Book a Private Driver in Morocco'+k[2])
sub(r'(<p class="hcta__sub">).*?(</p>)',lambda k:k[1]+'Send us your dates and your cities. We tell you where the train is enough, and give you a clear price for the part that needs a car.'+k[2],re.S)
i=s.index('</head>');head,body=s[:i],s[i:]
old=json.loads(next(z for z in re.findall(r'<script type="application/ld\+json">(.*?)</script>',head,re.S) if '"BlogPosting"' in z))
ot=re.search(r'<title>(.*?)</title>',head)[1];od=old['description']
head=head.replace(f'<title>{ot}</title>',f'<title>{TITLE}</title>').replace(f'content="{ot}"',f'content="{TITLE}"').replace(f'content="{od}"',f'content="{DESC}"')
head=re.sub(r'(<meta name="keywords" content=")[^"]*',lambda z:z[1]+'how to get around morocco, getting around morocco by train, getting around morocco without a car, best way to get around in morocco, how to travel between cities in morocco',head)
head=re.sub(r'<script type="application/ld\+json">\{"@context":"https://schema.org","@type":"(BlogPosting|BreadcrumbList|FAQPage)".*?</script>\n?','',head,flags=re.S)
old.update(headline=H1,description=DESC,image=U+I+HERO,datePublished='2026-04-09',dateModified='2026-12-28',mainEntityOfPage=url)
bc={"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":k+1,"name":n,"item":z} for k,(n,z) in enumerate([("Home",U),("Blog",U+"blog.html"),(H1,url)])]}
fq={"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":z}} for q,z in FAQ]}
head=head.rstrip()+'\n'+'\n'.join('<script type="application/ld+json">'+json.dumps(d,ensure_ascii=False,separators=(',',':'))+'</script>' for d in(old,bc,fq))+'\n'
head=head.replace(SRC,F).replace(OH,HERO)
s=head+body
for w in('what-to-pack','to pack','leather','2026-03-29'):print(w,s.count(w))
out={F:s}
def edit(f,pairs):
    t=out.get(f) or rd(f)
    for o,n in pairs:assert t.count(o)==1,(f,o[:80],t.count(o));t=t.replace(o,n)
    out[f]=t
O='How to Get Around Morocco: Transport Guide'
b=rd('blog.html');k=b.index('href="blog/how-to-get-around-morocco.html"');e=b.index('</article>',k);c=b[k:e]
c2=re.sub(r'<img src="/assets/images/dades-gorge-winding-tarmac\.jpg"[^>]*>',f'<img src="/{I}{HERO}" alt="Marrakech train station" width="1500" height="1000" loading="lazy">',c).replace(f'<h3 class="htour__title">{O}</h3>',f'<h3 class="htour__title">{H1}</h3>')
c2=re.sub(r'(<p class="htour__desc">)[^<]*(</p>)',lambda m:m[1]+'Times and prices for 11 routes between cities. Where the train is enough, where the bus goes, and when a driver is worth the money.'+m[2],c2)
assert HERO in c2 and H1 in c2;out['blog.html']=b[:k]+c2+b[e:]
edit('sitemap.xml',[(url+'</loc><lastmod>2026-11-09',url+'</loc><lastmod>2026-12-28'),(U+RG+'</loc><lastmod>2026-12-25',U+RG+'</loc><lastmod>2026-12-28')])
edit(RG,[('<td>12 to 16 h</td><td>None you choose</td><td>About 350 to 500 MAD with a change</td>','<td>About 12 h</td><td>None you choose</td><td>About 250 to 280 MAD, direct</td>'),
('Car, bus and flight costs are <a href="https://www.rome2rio.com/s/Marrakesh/Merzouga" target="_blank" rel="noopener">Rome2Rio</a> estimates, one way, December 2026. The others are our own prices.','Car and flight costs are <a href="https://www.rome2rio.com/s/Marrakesh/Merzouga" target="_blank" rel="noopener">Rome2Rio</a> estimates. The bus fare is for Supratours. All are one way, December 2026. The others are our own prices.'),
('<span>Check with <a href="https://www.supratours.ma/" target="_blank" rel="noopener">Supratours</a> before you plan around the bus. Some booking sites list a direct day bus of about 12 hours.</span> <span>Rome2Rio shows no direct bus, only a trip of about 16 hours with a change in Meknes.</span>','<span><a href="https://www.supratours.ma/" target="_blank" rel="noopener">Supratours</a> has a direct day bus. It leaves Marrakech at about 08:30 and reaches Merzouga village at about 20:30.</span> <span>Check the time when you buy the ticket. For trains, taxis and the other bus routes, see <a href="../blog/how-to-get-around-morocco.html">how to get around Morocco</a>.</span>'),
('Either way, you pass the gorges without stopping and arrive late.','You pass the gorges without a visit and arrive after dark.'),
('"dateModified":"2026-12-25"','"dateModified":"2026-12-28"')])
def crop(src,dst,w,h,cy=.5,q=80):
    im=Image.open(next(os.path.join(PH,f) for f in os.listdir(PH) if f.startswith(src))).convert('RGB')
    W,H=im.size;r=w/h
    if W/H>r:nw=int(H*r);im=im.crop(((W-nw)//2,0,(W-nw)//2+nw,H))
    else:nh=int(W/r);t=int((H-nh)*cy);im=im.crop((0,t,W,t+nh))
    im=im.resize((w,h),Image.LANCZOS)
    while 1:
        im.save(I+dst,'WEBP',quality=q,method=6)
        if os.path.getsize(I+dst)<(195000 if 'hero' in dst else 145000):break
        q-=5
    print(dst,os.path.getsize(I+dst),q)
crop('1675162648912',HERO,1500,1000,.55);crop('1775599326332','marrakech-petit-taxi-fig.webp',900,600);crop('1630107531564','morocco-road-town-gate-fig.webp',900,600);crop('1670554763986','high-atlas-road-snow-fig.webp',900,600);crop('1553259714','morocco-straight-road-banner.webp',1400,933)
for f,t in out.items():open(f,'w',encoding='utf8',newline='').write(t)
print('written',list(out),len(TITLE),len(DESC))
for q,z in FAQ:print(len(z.split()),q)
