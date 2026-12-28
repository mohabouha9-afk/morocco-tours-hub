# What-to-wear post, 2026-12-27. Takes the 8-day post as shell. Run once, never again after text fixes.
import re,json,os
F='blog/what-to-wear-in-morocco.html';SRC='blog/morocco-8-day-itinerary.html'
U='https://moroccotourshub.com/';url=U+F;I='assets/images/'
HERO='clothes-stall-blue-scarves-hero.webp';HALT='What to wear in Morocco: blue and orange scarves hanging at a stall between red earth walls'
TITLE='What to Wear in Morocco by Month: Women, Men and Desert'
H1='What to Wear in Morocco: Cities, Coast and Desert'
DESC='What to wear in Morocco by month and by place, for women and men: real temperatures, the mosque rule in Casablanca and clothes for a desert night.'
IMP='tours/8-day-morocco-imperial-cities-sahara-tour.html';HM='tours/hassan-ii-mosque-casablanca-city-tour.html';D3='tours/4-day-marrakech-to-merzouga-desert-tour.html';AT='tours/marrakech-atlas-mountains-day-trip.html'
CP='blog/sleeping-in-a-sahara-desert-camp.html';CM='blog/camel-trekking-in-merzouga.html';BT='blog/best-time-to-visit-morocco.html';PK='blog/what-to-pack-for-morocco.html';SF='blog/is-morocco-safe-for-tourists.html';ES='blog/best-things-to-do-in-essaouira.html'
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
p('What to wear in Morocco is simple: loose clothes that cover your shoulders and knees, closed shoes and one warm layer. Women do not need a headscarf.','The warm layer is the one to remember. In December, the same trip can bring a 21 °C lunch in Marrakech and a 5 °C night in the dunes.'),
h2('dress-code','Is There a Dress Code in Morocco for Tourists?'),
p('We know of no law that tells tourists what to wear, and the official travel advice we checked mentions none.','It asks for respect instead. The '+x('https://www.gov.uk/foreign-travel-advice/morocco/safety-and-security','UK advice')+' suggests that women consider loose clothes over the arms, legs and chest.'),
p('A few doors do have a rule. Everywhere else, it is good manners:'),
T(['Place','What to wear','Rule or manners?'],[
['Hassan II Mosque, Casablanca','Shoulders, upper body and knees covered. No shorts, no sleeveless tops','Rule, checked at the door'],
['Rick’s Café, Casablanca, at dinner','No shorts, sportswear or flip-flops','Rule'],
['Mausoleum of Mohammed V, Rabat','Shoulders and knees covered','Treat it as a rule'],
['Madrasas, medinas and villages','Shoulders and knees covered','Good manners'],
['Hotel pools and resort beaches','Normal swimwear','Your choice']]),
p('Some guides tell women to bring a headscarf for the Hassan II Mosque. The '+x('https://fmh2.ma/en/node/564','official visitor rules')+' do not ask for one.','You take your shoes off and carry them in a bag, so wear socks. Our '+a(HM,'Hassan II Mosque tour')+' explains the visit.'),
h2('by-month','What to Wear in Morocco by Month'),
p('Look at the night temperature first. It decides which jacket you bring.'),
T(['Months','Marrakech, day / night','Desert night','What to wear'],[
['December to February','20–22 / 6–7 °C','4–7 °C','Long trousers, a jumper, a warm jacket, a hat'],
['March and April','23–26 / 9–12 °C','11–15 °C','Light layers, a jacket for the evening'],
['May and June','30–34 / 15–18 °C','20–24 °C','Loose cotton or linen, a thin long-sleeved shirt'],
['July and August','39 / 21–22 °C','27–28 °C','The lightest loose clothes you own, a sun hat'],
['September and October','30–34 / 16–19 °C','17–22 °C','Summer clothes, one jumper for late October'],
['November','24 / 10 °C','10 °C','A T-shirt at noon, a real jacket after sunset']]),
p('These are averages, so one night can be colder. From November to March, add a waterproof jacket for Fes and Chefchaouen, where it rains more.','For the other regions, see our guide to the '+a(BT,'best time to visit Morocco')+'.'),
fig('wool-djellabas-square-fig.webp','Two people in hooded wool djellabas crossing a wide square in Morocco on a grey day'),
h2('women','What to Wear in Morocco as a Woman'),
p('Wear what you find comfortable, as long as it is loose and reaches the knee. These work everywhere:'),
UL('Wide trousers, or a skirt or dress below the knee',
'T-shirts, shirts and tunics that cover the shoulders',
'A light scarf in your bag, for sun, wind or a low neckline'),
p('What about shorts and sleeveless tops? Keep them for the pool, the beach and the camp. In a medina or a village, they bring more looks.','You will also see Moroccan women in jeans and short sleeves, above all in Casablanca, Rabat and the new part of Marrakech.'),
p('Clothes help, but they do not stop every comment. If someone bothers you, keep walking and do not answer.','Our post on '+a(SF,'safety in Morocco')+' has more advice for women who travel alone.'),
h2('men','What to Wear in Morocco as a Man'),
p('Light trousers and a T-shirt or a shirt are right in every town. In summer, choose linen or thin cotton.','You can wear shorts in Morocco. In the medinas, choose a pair that reaches the knee, and pack trousers for the mosque and for dinner.'),
p('Keep your shirt on when you leave the beach or the pool. Sleeveless sports tops also look out of place in the old towns.'),
fig('marrakech-clothing-stall-fig.webp','A stall with white and coloured clothes in the medina of Marrakech'),
h2('desert','What to Wear in the Desert, Day and Night'),
p('Dress for the camel first, then for the night. You ride around sunset, and the air cools soon after.'),
UL('<strong>On the camel:</strong> long trousers, because the saddle blanket scratches bare skin. Add closed shoes, sunglasses and a cotton scarf of about two metres.',
'<strong>At the camp, March to October:</strong> a thin jumper or a light jacket.',
'<strong>At the camp, November to February:</strong> a thick jacket, a hat, gloves and dry socks to sleep in.'),
note('Your suitcase stays in the car','The camel carries you, not your luggage. Before the ride, move your jacket, your night clothes and your scarf to one small bag. A warm coat locked in the car does not help at midnight.'),
p('This is the mistake to avoid: people see “Sahara” and pack only for heat. Read '+a(CP,'what a night in the camp is like')+' and '+a(CM,'how the camel ride works')+' before you choose your layers.'),
p('Keep that jacket on the back seat during the drive too. The Tizi n’Tichka pass, between Marrakech and the desert, is at 2,260 metres.','You can leave Marrakech in a T-shirt and want a coat at the first photo stop.'),
h2('beach-atlas','What to Wear on the Beach, at the Pool and in the Atlas'),
UL('<strong>Beach:</strong> a swimsuit or a bikini is normal in Agadir, Taghazout and Essaouira. Topless is not accepted. Canada’s '+x('https://travel.gc.ca/destinations/morocco','travel advice')+' warns women about harassment on public beaches, so choose a stretch near the hotels and cafés.',
'<strong>Off the sand:</strong> put on a dress, or a shirt and shorts, before you walk into town.',
'<strong>Riad pool:</strong> swimwear is fine. Cover up for breakfast and for the stairs, because other guests share the courtyard.',
'<strong>Essaouira:</strong> bring a windproof jacket, even in July. The '+a(ES,'afternoon wind')+' is strong.',
'<strong>Atlas villages:</strong> walking shoes and covered shoulders and knees. January days are about 12 °C, so wear a proper coat for our '+a(AT,'Atlas day trip')+'.'),
h2('shoes','Shoes for the Medina and the Dunes'),
p('Bring closed trainers that you have already worn. They work in the old towns, on the camel and on an easy Atlas path.','The lanes of Fes are steep and get slippery, so check that the soles still grip.'),
p('Sandals are good for the riad, the beach and a dry evening. In a medina they leave your toes open to dust, puddles and carts.','Leave the heels at home. Few old streets are flat.'),
fig('leather-babouches-wall-fig.webp','Rows of leather babouches in many colours on a shop wall'),
h2('buying','Buying Clothes in Morocco'),
p('Did you forget something? A scarf, a loose shirt or a pair of slippers is easy to find in any souk. Expect about these prices after bargaining:'),
T(['What','Price','Good to know'],[
['Cotton scarf','20 to 70 MAD','Buy it before the desert, and check that it is cotton'],
['Babouches (leather slippers)','80 to 150 MAD','For the riad, not for long walks'],
['Djellaba (long hooded robe)','300 to 1,200 MAD','Wool is warm in winter, cotton is for summer']]),
p('A good winter coat or walking boots in your size are harder to find in a souk. Bring those from home.','For everything that is not clothes, use our '+a(PK,'Morocco packing list')+'.'),
fig('todra-gorge-scarves-stall-fig.webp','Scarves and blankets for sale beside the road in the Todra Gorge'),
p('Do you want one trip that uses all of these clothes? Our '+a(IMP,'8-day tour from Casablanca')+' visits the mosque, Fes, the Sahara and Marrakech, from €1,065 per person.','Tell us your month, and we tell you which jacket to bring.'),
]
FAQ=[
('Can I wear jeans or leggings in Morocco?','Yes to both. Jeans are common, but heavy in summer and slow to dry. With leggings, wear a long shirt or a tunic that covers your hips, above all in medinas and villages.'),
('What do you wear in a Moroccan hammam?','In a public hammam, women keep their underwear bottoms on and men wear shorts or swim trunks. Bring a dry pair for afterwards. A spa hammam often gives you disposable underwear, or you can wear your swimwear.'),
('What should I wear in Morocco during Ramadan?','The same clothes, with a little more cover. Choose sleeves and long trousers or skirts in the day, also in the big cities. In 2027, Ramadan runs from about 8 February to 9 March, so bring a jacket for the evenings.'),
('Can tourists wear a djellaba or a kaftan?','Yes. Shopkeepers and hosts are usually pleased when you do. A djellaba is everyday clothing, so it suits a walk or a cold evening. A kaftan is for weddings and parties.'),
('Are riads cold in winter?','They can be. Many have thick walls and an open courtyard, so the rooms stay cool all day. Ask about heating before you book, and bring warm socks and a jumper for the evening.'),
]
FH,FI='What to Wear in Morocco FAQ','what-to-wear-faq'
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
asd=asd.replace(uls[0],rel(uls[0],[(IMP,'8-Day Tour from Casablanca'),(D3,'4-Day Desert Tour from Marrakech'),(HM,'Hassan II Mosque Tour'),(AT,'Atlas Mountains Day Trip')]))
asd=asd.replace(uls[1],rel(uls[1],[(PK,'What to Pack for Morocco'),(BT,'Best Time to Visit Morocco'),(CP,'Sleeping in a Sahara Desert Camp')]))
assert asd.count('Plan Your 8 Days')==1
asd=asd.replace('Plan Your 8 Days','Plan Your Morocco Trip')
sub(r'<aside>.*?</aside>',lambda k:asd,re.S)
sub(r'<img src="/assets/images/bahia-palace-courtyard-hero\.webp"[^>]*>',f'<img src="/{I}{HERO}" alt="{HALT}" width="1500" height="1000" loading="eager" fetchpriority="high">')
sub(r'<img class="hcta__bg"[^>]*>',f'<img class="hcta__bg" src="/{I}desert-camp-dunes.webp" alt="Desert camp between the dunes of the Sahara" width="1200" height="675" loading="lazy">')
sub(r'<h1>.*?</h1>',f'<h1>{H1}</h1>')
sub(r'(<p class="article__meta">.*?</svg>).*?</p>',lambda k:k[1]+' 3 April 2026 · Updated 27 December 2026 · Morocco Tours Hub team</p>',re.S)
sub(r'(<h2 id="hcta-title">).*?(</h2>)',lambda k:k[1]+'Plan Your Morocco Trip with Us'+k[2])
sub(r'(<p class="hcta__sub">).*?(</p>)',lambda k:k[1]+'Send us your dates and the places you want to see. We plan the route, give you a clear price and tell you what to wear that month.'+k[2],re.S)
i=s.index('</head>');head,body=s[:i],s[i:]
old=json.loads(next(z for z in re.findall(r'<script type="application/ld\+json">(.*?)</script>',head,re.S) if '"BlogPosting"' in z))
ot=re.search(r'<title>(.*?)</title>',head)[1];od=old['description']
head=head.replace(f'<title>{ot}</title>',f'<title>{TITLE}</title>').replace(f'content="{ot}"',f'content="{TITLE}"').replace(f'content="{od}"',f'content="{DESC}"')
head=re.sub(r'(<meta name="keywords" content=")[^"]*',lambda z:z[1]+'what to wear in morocco, morocco dress code for tourists, what to wear in morocco as a woman, what to wear in morocco in november, can you wear shorts in morocco',head)
head=re.sub(r'<script type="application/ld\+json">\{"@context":"https://schema.org","@type":"(BlogPosting|BreadcrumbList|FAQPage)".*?</script>\n?','',head,flags=re.S)
old.update(headline=H1,description=DESC,image=U+I+HERO,datePublished='2026-04-03',dateModified='2026-12-27',mainEntityOfPage=url)
bc={"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":k+1,"name":n,"item":z} for k,(n,z) in enumerate([("Home",U),("Blog",U+"blog.html"),(H1,url)])]}
fq={"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":z}} for q,z in FAQ]}
head=head.rstrip()+'\n'+'\n'.join('<script type="application/ld+json">'+json.dumps(d,ensure_ascii=False,separators=(',',':'))+'</script>' for d in(old,bc,fq))+'\n'
head=head.replace(SRC,F).replace('bahia-palace-courtyard-hero.webp',HERO)
s=head+body
for w in('8-day-itinerary','Bahia','bahia','8 Days in','volubilis'):print(w,s.count(w))
out={F:s}
def edit(f,pairs):
    t=out.get(f) or rd(f)
    for o,n in pairs:assert t.count(o)==1,(f,o[:80],t.count(o));t=t.replace(o,n)
    out[f]=t
O='What to Wear in Morocco: A Practical Dress Guide'
edit('blog.html',[(f'<img src="/assets/images/marrakech-souk-leather-bags.jpg" alt="{O}" width="1200" height="800"',f'<img src="/{I}{HERO}" alt="Blue and orange scarves at a stall between red earth walls" width="1500" height="1000"'),(f'<h3 class="htour__title">{O}</h3>',f'<h3 class="htour__title">{H1}</h3>'),('What to wear in Morocco as a tourist — the dress code for men and women, what to wear in the desert and by season, and whether you need to cover your head.','Clothes for each month, with real temperatures. Where a dress rule applies, and what to keep in your bag for the desert night.')])
edit('sitemap.xml',[(url+'</loc><lastmod>2026-11-09',url+'</loc><lastmod>2026-12-27')])
for f,t in out.items():open(f,'w',encoding='utf8',newline='').write(t)
print('written',list(out),len(TITLE),len(DESC))
for q,z in FAQ:print(len(z.split()),q)
