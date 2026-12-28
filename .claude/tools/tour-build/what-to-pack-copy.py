# What-to-pack post, 2026-12-27. Takes the what-to-wear post as shell. Run once, never again after text fixes.
import re,json,os
F='blog/what-to-pack-for-morocco.html';SRC='blog/what-to-wear-in-morocco.html'
U='https://moroccotourshub.com/';url=U+F;I='assets/images/'
HERO='fes-leather-bags-stall-hero.webp';HALT='What to pack for Morocco: a wall of coloured leather bags at a stall in Fes'
TITLE='What to Pack for Morocco: Packing List for City and Desert'
H1='What to Pack for Morocco: A Packing List for One Week or More'
DESC='What to pack for Morocco: one bag for the car, one for the camp. A packing list for a week or more, plus rules on drones, cash and power banks.'
D3='tours/3-day-marrakech-to-fes-desert-tour.html';D4='tours/4-day-marrakech-to-merzouga-desert-tour.html';I8='tours/8-day-morocco-imperial-cities-sahara-tour.html'
CP='blog/sleeping-in-a-sahara-desert-camp.html';WR='blog/what-to-wear-in-morocco.html';SF='blog/is-morocco-safe-for-tourists.html'
FCE='https://www.gov.uk/foreign-travel-advice/morocco/entry-requirements';FCS='https://www.gov.uk/foreign-travel-advice/morocco/safety-and-security';FCH='https://www.gov.uk/foreign-travel-advice/morocco/health'
USS='https://travel.state.gov/content/travel/en/international-travel/International-Travel-Country-Information-Pages/Morocco.html'
ICAO='https://www.icao.int/news/new-power-bank-restrictions-will-safeguard-international-aviation';ODC='https://www.oc.gov.ma/fr/faq/peut-exporter-des-dirhams';CDC='https://wwwnc.cdc.gov/travel/destinations/traveler/none/morocco'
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
p('What to pack for Morocco fits in one medium bag: a week of light clothes, one warm layer, closed shoes, a plug adapter and your own medicine.','Pack it by place. The big bag travels in the boot, a day bag stays on the back seat, and one small bag goes to the desert camp.'),
h2('packing-list','Morocco Packing List for 5, 7 and 10 Days'),
p('Ten days need almost the same bag as seven. You wash once on the way, so ask your riad about laundry when you arrive.'),
T(['Pack','5 days','7 days','10 days'],[
['T-shirts and shirts','4','5','6'],
['Trousers or skirts','2','3','3'],
['Underwear and socks','5','7','7 + a wash'],
['Warm layer','1','1','1'],
['Pairs of shoes','2','2','2'],
['Cotton scarf','1','1','1'],
['Swimwear','1','1','1']]),
p('Wear the heavier shoes and the warm layer on the plane. The second pair is for the riad and the evening.','Which jacket and which trousers depend on your month. See '+a(WR,'what to wear in Morocco by month')+'.'),
h2('suitcase-or-backpack','Suitcase or Backpack for Morocco?'),
p('Both work on a private tour, because your bag rides in the car. A soft, medium bag is the easiest: it fits in the boot and you can lift it up riad stairs.','The usual mistake is a suitcase that is too big.'),
UL('<strong>In the old towns:</strong> cars stop at the gates. A porter can take your bag from there to the riad.',
'<strong>In the car:</strong> count one medium suitcase and one small bag for each person. If you bring more, tell us before the tour, so we send the right vehicle.',
'<strong>By train or bus:</strong> choose a backpack or a small case. You carry it yourself, also on the steps.'),
fig('carved-leather-bag-souk-fig.webp','Carved leather shoulder bags hanging at a stall in a Moroccan souk'),
h2('desert-tour','What to Pack for a Morocco Desert Tour'),
p('Divide your things before you leave the city. Then nobody has to open a suitcase beside the camels.'),
T(['Bag','What goes in it'],[
['Suitcase, in the boot','Clothes for the other days, the second pair of shoes, liquids'],
['Day bag, on the back seat','Passport, cash, charger, jacket, sunglasses, sunscreen, tissues, water'],
['Small bag, to the camp','Warm layer, night clothes, toothbrush, medicine, power bank, torch']]),
p('The suitcase stays in the car while you sleep in the dunes. If you do not want to ride a camel, a 4×4 can take you and your bags to the camp.','For the night itself, read '+a(CP,'how a night in a Sahara camp works')+'.'),
fig('merzouga-4x4-dunes-dusk-fig.webp','White 4×4 on the dunes of Merzouga just after sunset'),
p('Does the mountain road make you sick? The Tizi n’Tichka pass has many bends. Put your tablets in the day bag, not in the suitcase, and ask for the front seat.'),
h2('plugs-power','Plugs, Chargers and Power Banks'),
p('Morocco uses the round two-pin plugs of France and Spain, types C and E, at about 220 volts.','Travellers from the UK, the US, Canada and Australia need an adapter. Bring two if you charge a phone and a camera at the same time.'),
p('Now read the label on your charger. “100–240 V” works with a simple adapter, and most phone and laptop chargers say this.','A hair dryer made only for 120 volts does not. Leave it at home and ask your riad for one.'),
note('Charge in the car','In simpler camps the power can stop at night. Charge your phone during the drive to Merzouga, and arrive with a full power bank.'),
p('Your power bank flies in your hand luggage, never in the suitcase. Since March 2026, the '+x(ICAO,'international flight rules')+' allow two per person, and you cannot recharge them on board.','A normal 20,000 mAh model is about 74 Wh, so it is under the usual 100 Wh limit. Some airlines are stricter: check yours.'),
fig('marrakech-road-from-car-fig.webp','Road through red hills near Marrakech, seen from the front seat of a car'),
h2('medicine-toiletries','Medicine and Toiletries to Bring'),
p('Bring enough of your own medicine for the whole trip and a few extra days. The '+x(FCH,'UK health advice')+' says some travellers could not find theirs in Morocco.','Keep it in the original box, with a copy of the prescription.'),
UL('<strong>For the stomach:</strong> diarrhoea tablets and rehydration salts. Drink sealed or filtered water.',
'<strong>For the sun:</strong> high-factor sunscreen and lip balm. The dunes have no shade.',
'<strong>For mosquitoes:</strong> a repellent with at least 20% DEET, as the '+x(CDC,'CDC')+' advises.',
'<strong>For your feet:</strong> blister plasters. A day in the Fes medina is a long walk.',
'<strong>For public toilets:</strong> tissues and hand gel, because paper and soap are often missing.'),
p('Shampoo, toothpaste and soap are easy to buy in any Moroccan town, so small bottles are enough.'),
h2('passport-cash','Passport, Cash and Cards'),
p('Check the date in your passport first. The UK government says it must be '+x(FCE,'valid for three months after you arrive')+'. The '+x(USS,'US State Department')+' asks Americans for six months.','Keep a photo of it on your phone, and the policy number of your travel insurance too.'),
p('Bring two bank cards and keep them in different bags. Take dirhams from an ATM when you land.','Before a desert tour, get cash in the city for lunches and small stops on the road. Ask for small notes, because a café cannot always change 200 MAD.'),
h2('can-i-bring-it','Can I Bring It to Morocco?'),
p('These are the five things travellers ask about most. We checked the rules in December 2026.'),
T(['Item','Allowed?','What to do'],[
['Drone','Only with a permit','Leave it at home. Without permission you '+x(FCS,'risk a fine and losing it')],
['Dirhams','Up to 2,000 MAD','The '+x(ODC,'limit')+' is the same in and out. Change the rest before you fly home'],
['Foreign money','Yes','Declare it from a value of '+x(FCE,'100,000 MAD')],
['Power bank','Yes, two','In your hand luggage only'],
['Prescription medicine','Usually','Rules differ by country. For strong medicine, ask the Moroccan embassy first']]),
h2('leave-at-home','What to Leave at Home'),
UL('<strong>Jewellery you would hate to lose.</strong> You will not need it here. Our post on '+a(SF,'safety in Morocco')+' explains how to keep the rest safe.',
'<strong>A sleeping bag.</strong> Camps have beds and blankets.',
'<strong>High heels.</strong> The old streets are uneven.',
'<strong>A full suitcase.</strong> Leave a quarter of it empty. Rugs, lamps and leather bags take more space than you think.'),
p('Do you want a trip where your bags follow you from city to city? On our '+a(D3,'3-day desert tour from Marrakech to Fes')+', the suitcase stays in the same car all the way.','It costs from €340 per person, with the camp night and the camel ride.'),
]
FAQ=[
('Can I travel to Morocco with only hand luggage?','Yes, for a week, if you wash a few things. Measure your bag first. The free bag on some low-cost airlines is only about 40 × 30 × 20 cm. Put liquids in small bottles, and buy sunscreen after you land.'),
('Do I need to bring a towel to Morocco?','Not for hotels and riads, which give you towels. Bring a thin one for the beach or a public hammam. If you sleep in a standard camp, ask us what is in the tent.'),
('What if I forget something?','Tell your driver early. We can stop in a town before the dunes, where there are shops and pharmacies. Near the camp there is very little to buy.'),
('Can I buy tampons and contact lens fluid in Morocco?','Large supermarkets in the big cities usually sell tampons. Small towns often have only pads. Bring enough for the trip, and a full bottle of lens fluid, because we cannot promise that you will find your brand.'),
]
FH,FI='Morocco Packing List FAQ','packing-faq'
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
asd=asd.replace(uls[0],rel(uls[0],[(D3,'3-Day Desert Tour, Marrakech to Fes'),(D4,'4-Day Desert Tour from Marrakech'),(I8,'8-Day Tour from Casablanca')]))
asd=asd.replace(uls[1],rel(uls[1],[(WR,'What to Wear in Morocco'),(CP,'Sleeping in a Sahara Desert Camp'),(SF,'Is Morocco Safe for Tourists?')]))
sub(r'<aside>.*?</aside>',lambda k:asd,re.S)
sub(r'<img src="/assets/images/clothes-stall-blue-scarves-hero\.webp"[^>]*>',f'<img src="/{I}{HERO}" alt="{HALT}" width="1500" height="1000" loading="eager" fetchpriority="high">')
sub(r'<img class="hcta__bg"[^>]*>',f'<img class="hcta__bg" src="/{I}merzouga-4x4-dunes-banner.webp" alt="4×4 parked on the dunes near Merzouga" width="1400" height="1000" loading="lazy">')
sub(r'<h1>.*?</h1>',f'<h1>{H1}</h1>')
sub(r'(<p class="article__meta">.*?</svg>).*?</p>',lambda k:k[1]+' 29 March 2026 · Updated 27 December 2026 · Morocco Tours Hub team</p>',re.S)
sub(r'(<h2 id="hcta-title">).*?(</h2>)',lambda k:k[1]+'Plan Your Morocco Trip with Us'+k[2])
sub(r'(<p class="hcta__sub">).*?(</p>)',lambda k:k[1]+'Send us your dates, your group size and how many bags you bring. We plan the route, choose the right car and give you a clear price.'+k[2],re.S)
i=s.index('</head>');head,body=s[:i],s[i:]
old=json.loads(next(z for z in re.findall(r'<script type="application/ld\+json">(.*?)</script>',head,re.S) if '"BlogPosting"' in z))
ot=re.search(r'<title>(.*?)</title>',head)[1];od=old['description']
head=head.replace(f'<title>{ot}</title>',f'<title>{TITLE}</title>').replace(f'content="{ot}"',f'content="{TITLE}"').replace(f'content="{od}"',f'content="{DESC}"')
head=re.sub(r'(<meta name="keywords" content=")[^"]*',lambda z:z[1]+'what to pack for morocco, morocco packing list, packing list for a week in morocco, morocco desert tour packing list, what to bring to morocco',head)
head=re.sub(r'<script type="application/ld\+json">\{"@context":"https://schema.org","@type":"(BlogPosting|BreadcrumbList|FAQPage)".*?</script>\n?','',head,flags=re.S)
old.update(headline=H1,description=DESC,image=U+I+HERO,datePublished='2026-03-29',dateModified='2026-12-27',mainEntityOfPage=url)
bc={"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":k+1,"name":n,"item":z} for k,(n,z) in enumerate([("Home",U),("Blog",U+"blog.html"),(H1,url)])]}
fq={"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":z}} for q,z in FAQ]}
head=head.rstrip()+'\n'+'\n'.join('<script type="application/ld+json">'+json.dumps(d,ensure_ascii=False,separators=(',',':'))+'</script>' for d in(old,bc,fq))+'\n'
head=head.replace(SRC,F).replace('clothes-stall-blue-scarves-hero.webp',HERO)
s=head+body
for w in('Travel Tips','what-to-wear-in','What to Wear','scarves'):print(w,s.count(w))
out={F:s}
def edit(f,pairs):
    t=out.get(f) or rd(f)
    for o,n in pairs:assert t.count(o)==1,(f,o[:80],t.count(o));t=t.replace(o,n)
    out[f]=t
O='What to Pack for Morocco: The Complete Packing List'
edit('blog.html',[(f'<img src="/assets/images/erg-chebbi-sunset-watching.jpg" alt="{O}" width="1200" height="800"',f'<img src="/{I}{HERO}" alt="Coloured leather bags at a stall in Fes" width="1500" height="1000"'),(f'<h3 class="htour__title">{O}</h3>',f'<h3 class="htour__title">{H1}</h3>'),('From medina heat to cold desert nights and mountain cool — a complete Morocco packing list covering clothing, desert essentials, toiletries, documents and what to leave at home.','How much to pack for 5, 7 or 10 days. What stays in the car, what goes to the camp, and the rules for drones, cash and power banks.')])
edit('sitemap.xml',[(url+'</loc><lastmod>2026-11-09',url+'</loc><lastmod>2026-12-27')])
for f,t in out.items():open(f,'w',encoding='utf8',newline='').write(t)
print('written',list(out),len(TITLE),len(DESC))
for q,z in FAQ:print(len(z.split()),q)
