# Morocco with kids post, 2026-12-28. Takes the Sahara things-to-do post as shell. Run once, never again after text fixes.
import re,json,os
from PIL import Image
F='blog/morocco-travel-guide-families.html';SRC='blog/things-to-do-sahara-desert-morocco.html'
U='https://moroccotourshub.com/';url=U+F;I='assets/images/'
TITLE='Morocco with Kids: Best Places, Ages and Planning Advice'
H1='Morocco with Kids: A Family Travel Guide'
DESC='Morocco with kids: the best places by age, drives they can manage, food, rooms, car seats and health, from a local agency that plans private family trips.'
FT='tours/6-day-morocco-family-tour-marrakech-merzouga.html';D6='tours/6-day-marrakech-surroundings-tour.html';AO='tours/agafay-desert-camp-overnight.html';E3='tours/3-day-marrakech-essaouira-tour.html';CK='tours/marrakech-cooking-class.html';OZ='tours/marrakech-to-ouzoud-waterfalls-day-trip.html';HR='tours/marrakech-palmeraie-horse-riding.html'
SK='blog/sahara-desert-with-kids.html';SF='blog/is-morocco-safe-for-tourists.html';GA='blog/how-to-get-around-morocco.html';PK='blog/what-to-pack-for-morocco.html';W7='blog/ultimate-7-day-morocco-itinerary.html'
DEC='https://maroctl.com/routier/code-de-la-route/lois-et-reglements-de-code-de-la-route/decret-n-2-10-420-regles-de-la-circulation-routiere/';CDC='https://wwwnc.cdc.gov/travel/destinations/traveler/none/morocco';GOV='https://www.gov.uk/guidance/living-in-morocco';ONCF='https://www.oncf-voyages.ma/media/static/fr/images/Conditions-Generales-de-Vente-16.12.25-VF.pdf'
TOC=[]
a=lambda u,t:f'<a href="../{u}">{t}</a>'
x=lambda u,t:f'<a href="{u}" target="_blank" rel="noopener">{t}</a>'
def h2(i,t):TOC.append((i,t));return f'<h2 class="article__h2" id="{i}">{t}</h2>'
def p(*s):return f'<p>{s[0]}</p>' if len(s)==1 else '<p class="m-paras">'+' '.join(f'<span>{z}</span>' for z in s)+'</p>'
UL=lambda *l:'<ul class="article__ul">'+''.join(f'<li>{z}</li>' for z in l)+'</ul>'
def T(head,rows):
    return '<div class="dt-acc-wrap"><table class="dt-acc sdh-table mz-months wk-table"><thead><tr>'+''.join(f'<th scope="col">{z}</th>' for z in head)+'</tr></thead><tbody>'+''.join(f'<tr><th scope="row">{r[0]}</th>'+''.join(f'<td>{z}</td>' for z in r[1:])+'</tr>' for r in rows)+'</tbody></table></div>'
fig=lambda n,alt:f'<figure class="article__fig"><img src="/{I}{n}" alt="{alt}" width="900" height="600" loading="lazy"></figure>'
B=[
p('Morocco with kids works well when you choose few places and keep the drives short. Under 5, stay around Marrakech, Agafay and Essaouira. From about 6, add the Sahara, on a trip of 4 days or more.','Most first plans we receive have too many cities in them. Often the best thing we do for a family is to take one out.'),
h2('good-for-families','Is Morocco Good for Families?'),
p('Yes. People here like children, and they show it. A waiter will talk to your baby, and nobody minds a noisy table.','There is also a lot to touch and watch: camels, donkeys, drums, bread ovens and sand.'),
p('Two things make a family trip hard: long hours in the car, and crowded old towns at midday. You can plan around both.'),
h2('best-places','Best Places in Morocco with Kids'),
p('Marrakech is the easiest base. Desert hills, mountains and the sea are all between 40 minutes and 3 hours away.'),
T(['Place','From Marrakech','Best for','Good to know'],[
['Marrakech','You are there','All ages','Storks at El Badi, drummers on the square. Go out early and late.'],
['Agafay','40 to 60 minutes','All ages, babies too','Camels and a camp night. Stony hills, no dunes.'],
['Ourika Valley','1 to 1.5 hours','Children who like to climb','The path to the waterfall is rocky. Small ones can stay by the river.'],
['Ouzoud Waterfalls','2.5 to 3 hours','Children who can manage steps','Wild monkeys, and several hundred steps back up.'],
['Essaouira','2.5 to 3 hours','All ages','No cars in the old town, and a wide beach. Often windy after lunch.'],
['Agadir','About 3 hours','All ages','Flat seafront for a pushchair, and Crocoparc.'],
['Merzouga','9 to 10 hours, over 2 days','From about 6. From 3 if you take 4 days or more','High dunes and a camp.']]),
p('Fes is worth a short morning for the donkeys and the bread ovens. It is steep and busy, so with very small children keep it for a second trip.'),
h2('things-to-do','Things to Do in Morocco with Kids, by Age'),
p('Pick one activity a day and leave the rest of the day free. This is what we suggest at each age.'),
UL('<strong>Under 3:</strong> the beach in Essaouira in the morning, a garden in Marrakech, and a night in '+a(AO,'an Agafay camp')+'.',
'<strong>3 to 5:</strong> a short camel ride with a parent, the storks at El Badi, and a picnic by the river in Ourika.',
'<strong>6 to 11:</strong> their own camel, a sandboard, and the macaques at '+a(OZ,'Ouzoud')+'. They can also knead bread in our '+a(CK,'cooking class')+' or '+a(HR,'ride a horse')+' led by a guide.',
'<strong>Teenagers:</strong> a surf lesson in Essaouira, a longer walk in the Atlas, or a quad in the desert. In Merzouga, quad drivers must be 16.'),
fig('palm-grove-camel-riders-fig.webp','Riders on camels in a sandy palm grove in Morocco'),
p('After the camels, children often talk about the donkeys. Rissani, near Merzouga, has a donkey park on market days. Farmers leave their animals there while they shop.'),
h2('days-and-driving','How Many Days, and How Much Driving?'),
p('Plan 3 or 4 days for Marrakech and one night away, or 6 to 7 days for a full family trip. Sleep two nights in a place whenever you can.'),
T(['Your plan','The driving','Price per person'],[
['Marrakech and one night in Agafay','40 to 60 minutes each way',a(AO,'Camp night from €115')],
['3 days, Marrakech and Essaouira','2.5 to 3 hours, twice',a(E3,'From €340')],
['6 days, one base in Marrakech','Day trips, back to the same bed',a(D6,'From €775')],
['6 days to the Sahara','2 to 5 hours on most days, then one long day',a(FT,'From €775')]]),
p('The '+a(FT,'6-day family tour')+' is the one we made for children. They get two nights in Merzouga and a hotel pool on day 5.','Its last day is 9 to 10 hours with stops. A night in Ouarzazate cuts that day in two, so ask us for it if your children are small.'),
p('We do not advise the 3-day Merzouga trip with young children. The dunes are the same, but the days in the car are too long.','Our page on '+a(SK,'the Sahara with kids')+' compares the desert trips by age.'),
h2('best-time','Best Time to Visit Morocco with Kids'),
p('March to May and September to November are the easiest months. Days are warm, and most children can be outside at noon.'),
UL('<strong>Easter:</strong> the best school break for a first trip, desert included. Book early.',
'<strong>Summer:</strong> choose the coast. Agadir has 25 to 27 °C by day, while the desert can pass 40 °C.',
'<strong>October half-term:</strong> warm days, and the sea in Agadir is still about 20 °C.',
'<strong>Christmas:</strong> often sunny in Marrakech, but cold at night. Ask for a heated room.',
'<strong>February half-term 2027:</strong> it falls in Ramadan, about 8 February to 9 March. The trip works, but some cafés close by day.'),
h2('where-to-stay','Where to Stay: Riads, Pools and Family Rooms'),
p('Riads are beautiful, but not all of them suit children. Many have steep stairs and an open pool in the courtyard. Some do not accept young guests.'),
fig('courtyard-plunge-pool-lanterns-fig.webp','Small open courtyard pool with lanterns, the kind to ask about when you book a riad with kids'),
p('Before you book, ask four questions. What is the minimum age? Is the pool fenced? Is there a family room? How many stairs lead to it?'),
p('For four or five people, we look for a family room or two connecting rooms. Many riads are small, so we book these rooms first and plan the route around them.'),
p('With a toddler, a hotel with a garden outside the medina is often easier. The car stops at the door, and there is space to run.'),
h2('food','Moroccan Food for Children'),
p('Even a careful eater will find something. If your child does not like tagine, we ask for grilled chicken or brochettes, chips, an omelette, bread and fruit.'),
fig('vegetable-tagine-open-lid-fig.webp','Open tagine with vegetables, a mild dish for children in Morocco'),
p('Tagine and couscous are mild, not hot. Give children bottled water, and choose food that is cooked fresh and served hot.','Dinner in a desert camp is around 20:00. Tell us, and we ask the camp to feed the children earlier.'),
h2('car-seats','Car Seats, Trains and Strollers in Morocco'),
UL('<strong>Child seats:</strong> we bring them on request, so send us the ages and weights. Do not count on finding one in a taxi.',
'<strong>Front seat:</strong> children under 10 may not sit in the front of a private car. See '+x(DEC,'article 8 of the traffic decree')+' (in French).',
'<strong>Car sickness:</strong> the Atlas pass has many bends. Ask your pharmacist for medicine before the trip, and ask the driver to stop when you need air.',
'<strong>Trains:</strong> a child under 4 travels free on your lap. From 4 to 15 there is a '+x(ONCF,'child fare')+' (in French).',
'<strong>Stroller:</strong> take a light one for Agadir and the airport. In the old towns, use a baby carrier.'),
p('For routes, times and prices, see '+a(GA,'how to get around Morocco')+'.'),
h2('safe','Is Morocco Safe with Kids?'),
p('Yes. For most families the real risks are ordinary ones: traffic, sun and an upset stomach.'),
UL('<strong>Scooters in the Marrakech medina.</strong> They pass very close. Hold hands, and keep the child on the wall side.',
'<strong>Street animals.</strong> Rabies exists here, and the '+x(CDC,'US health agency CDC')+' asks for care with dogs and monkeys. After a bite or scratch, wash it and see a doctor at once.',
'<strong>Monkeys and snakes on Jemaa el-Fna.</strong> Handlers may put one on a child and ask for money. Say no early and keep walking.',
'<strong>Heat.</strong> Go out before 11:00, rest at midday, and go out again in the late afternoon.',
'<strong>Waves.</strong> The Atlantic has strong currents. Stay in the main bays, close to the children, and ask locally before you swim.'),
p('Ask your doctor about vaccines some weeks before you fly. For emergency numbers and scams, read '+a(SF,'is Morocco safe for tourists')+'.'),
]
FAQ=[
('Can you take a toddler to Morocco?','Yes. Choose one or two places, such as Marrakech and Essaouira. Plan one outing in the morning, and keep the afternoon for sleep and the pool.'),
('Does a child travelling with one parent need a consent letter?','Carry one. The UK government says under-18s who leave Morocco without one or both parents need a letter of consent. It gives no format, so ask a Moroccan consulate.'),
('Can you buy nappies and baby formula in Morocco?','Nappies are sold in city supermarkets. For formula, bring your own brand, because you may not find the same one. Buy what you need before you drive to the desert.'),
('Can children eat during the day in Ramadan?','Yes. Young children do not fast, and nobody expects yours to. Hotels and many restaurants for visitors serve lunch. Keep snacks in the car.'),
('Do children pay at the sights?','It depends on the place. Majorelle Garden is free under 10, and Atlas Studios under 5. At Crocoparc in Agadir, ages 3 to 12 pay 70 MAD and adults 100.'),
]
FH,FI='Morocco with Kids FAQ','kids-faq'
faq=f'<section class="card faq" style="margin-top:36px">\n        <h2 class="sec-title" id="{FI}"><span class="bar"></span> {FH}</h2>\n        '+''.join(f'<details><summary>{q}<span class="plus"></span></summary><p>{z}</p></details>' for q,z in FAQ)+f'\n        <p class="dt-acc__note">Consent letter: {x(GOV,"UK government, Living in Morocco")}. Prices checked in December 2026.</p>\n      </section>'
TOC.append((FI,FH))
rd=lambda f:open(f,encoding='utf8',newline='').read()
s=rd(SRC).replace('\r\n','\n');cur=rd(F)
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
asd=asd.replace(uls[0],rel(uls[0],[(FT,'6-Day Morocco Family Tour'),(D6,'6 Days in Marrakech with Day Trips'),(AO,'Agafay Desert Overnight')]))
asd=asd.replace(uls[1],rel(uls[1],[(SK,'Sahara Desert with Kids'),(W7,'One Week in Morocco'),(PK,'What to Pack for Morocco')]))
sub(r'<aside>.*?</aside>',lambda k:asd,re.S)
OH='merzouga-orange-dunes-shadow-hero.webp';HERO='agafay-camel-caravan.jpg'
i0=s.index('<h1>');st=s.rindex(OH,0,i0)
assert 'Things to Do' in s[st:i0]
s=s[:st]+re.sub(r'(>\s*(?:›\s*)?)Things to Do(\s*<)',r'\1Travel Tips\2',s[st:i0])+s[i0:]
print('CRUMB',re.sub(r'<[^>]+>|\s+',' ',s[st:s.index('<h1>')])[-120:])
sub(r'<img src="/assets/images/'+re.escape(OH)+r'"[^>]*>',f'<img src="/{I}{HERO}" alt="Morocco with kids: a camel caravan crossing the stony Agafay desert near Marrakech" width="1600" height="1067" loading="eager" fetchpriority="high">')
bn=re.search(r'<img class="hcta__bg"[^>]*>',cur)[0]
sub(r'<img class="hcta__bg"[^>]*>',lambda k:bn)
sub(r'<h1>.*?</h1>',f'<h1>{H1}</h1>')
sub(r'(<p class="article__meta">.*?</svg>).*?</p>',lambda k:k[1]+' 18 May 2026 · Updated 28 December 2026 · Morocco Tours Hub team</p>',re.S)
sub(r'(<h2 id="hcta-title">).*?(</h2>)',lambda k:k[1]+'Plan Your Family Trip to Morocco'+k[2])
sub(r'(<p class="hcta__sub">).*?(</p>)',lambda k:k[1]+'Send us your dates and your children’s ages. We answer with a route, the hours in the car each day and a clear price.'+k[2],re.S)
i=s.index('</head>');head,body=s[:i],s[i:]
old=json.loads(next(z for z in re.findall(r'<script type="application/ld\+json">(.*?)</script>',head,re.S) if '"BlogPosting"' in z))
ot=re.search(r'<title>(.*?)</title>',head)[1];od=old['description']
head=head.replace(f'<title>{ot}</title>',f'<title>{TITLE}</title>').replace(f'content="{ot}"',f'content="{TITLE}"').replace(f'content="{od}"',f'content="{DESC}"')
head=re.sub(r'(<meta name="keywords" content=")[^"]*',lambda z:z[1]+'morocco with kids, best places in morocco with kids, things to do in morocco with kids, is morocco safe with kids, morocco with a toddler, family trip to morocco',head)
head=re.sub(r'<script type="application/ld\+json">\{"@context":"https://schema.org","@type":"(BlogPosting|BreadcrumbList|FAQPage)".*?</script>\n?','',head,flags=re.S)
old.update(headline=H1,description=DESC,image=U+I+HERO,datePublished='2026-05-18',dateModified='2026-12-28',mainEntityOfPage=url)
bc={"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":k+1,"name":n,"item":z} for k,(n,z) in enumerate([("Home",U),("Blog",U+"blog.html"),(H1,url)])]}
fq={"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":z}} for q,z in FAQ]}
head=head.rstrip()+'\n'+'\n'.join('<script type="application/ld+json">'+json.dumps(d,ensure_ascii=False,separators=(',',':'))+'</script>' for d in(old,bc,fq))+'\n'
head=head.replace(SRC,F).replace(OH,HERO)
s=head+body
for w in('things-to-do-sahara','Things to Do in the Sahara','merzouga-orange','2026-03-12',TITLE):print(w,s.count(w))
out={F:s}
b=rd('blog.html');k=b.index('href="'+F+'"');e=b.index('</article>',k);c=b[k:e]
c2=re.sub(r'(<h3 class="htour__title">)[^<]*',lambda m:m[1]+'Morocco with Kids: A Family Guide',c)
c2=re.sub(r'(<p class="htour__desc">)[^<]*',lambda m:m[1]+'The best places by age, how much driving children can manage, and what to ask about rooms, food and car seats.',c2)
c2=c2.replace('alt="Morocco Travel Guide for Families"','alt="Camel caravan in the stony Agafay desert"')
assert c2!=c;out['blog.html']=b[:k]+c2+b[e:]
m=rd('sitemap.xml');o=url+'</loc><lastmod>2026-11-09';assert m.count(o)==1;out['sitemap.xml']=m.replace(o,url+'</loc><lastmod>2026-12-28')
def crop(src,dst,w=900,h=600,cy=.5,q=80):
    assert not os.path.exists(I+dst),dst
    im=Image.open(I+src).convert('RGB');W,H=im.size;r=w/h
    if W/H>r:nw=int(H*r);im=im.crop(((W-nw)//2,0,(W-nw)//2+nw,H))
    else:nh=int(W/r);t=int((H-nh)*cy);im=im.crop((0,t,W,t+nh))
    im=im.resize((w,h),Image.LANCZOS)
    while 1:
        im.save(I+dst,'WEBP',quality=q,method=6)
        if os.path.getsize(I+dst)<145000:break
        q-=5
    print(dst,os.path.getsize(I+dst))
crop('palm-grove-camel-ride.jpg','palm-grove-camel-riders-fig.webp');crop('hammam-pool-lanterns.jpg','courtyard-plunge-pool-lanterns-fig.webp',cy=.75);crop('cooking-tagine-lid.jpg','vegetable-tagine-open-lid-fig.webp')
for f,t in out.items():open(f,'w',encoding='utf8',newline='').write(t)
print('written',len(TITLE),len(DESC))
