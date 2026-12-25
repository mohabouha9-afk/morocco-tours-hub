# One-off build of blog/luxury-vs-standard-desert-camp.html (2026-12-25). Do not re-run on the finished page.
import re,json,os
from PIL import Image
I='assets/images/'
def img(src,dst,w,h,q=78):
    m=Image.open(I+src).convert('RGB'); r=w/h; W,H=m.size
    if W/H>r: n=int(H*r); m=m.crop(((W-n)//2,0,(W-n)//2+n,H))
    else: n=int(W/r); m=m.crop((0,(H-n)//2,W,(H-n)//2+n))
    m.resize((w,h),Image.LANCZOS).save(I+dst,'WEBP',quality=q,method=6); print(dst,os.path.getsize(I+dst)//1024,'KB')
HERO='luxury-camp-aerial-wide.webp'; BAN='luxury-camp-night-wide.webp'
img('luxury-camp-aerial.webp',HERO,1600,1067,72); img('luxury-camp-night.jpg',BAN,1600,1066,68)
img('luxury-camp-aerial.webp','luxury-camp-aerial-card.webp',900,600)
img('luxury-camp-bathtub.jpg','luxury-camp-bathtub-card.webp',900,600); img('desert-camp-firepit-sunset.jpg','desert-camp-firepit-card.webp',753,502)
src=open('.claude/tools/tour-build/route-guide-copy.py',encoding='utf8').read()
exec(src[src.index('def mp('):src.index("T3='tours")])   # shared helpers: mp p h2 h3 fig table a ext TOC
F='blog/luxury-vs-standard-desert-camp.html'; U='https://moroccotourshub.com/'; url=U+F
H1='Luxury vs Standard Desert Camp in Morocco'
TITLE=H1+': What You Get'
DESC='Luxury vs standard desert camp in Morocco: compare bathrooms, heating, power and prices in Merzouga, Zagora and Erg Chigaga, then pick your tent.'
ALT='Luxury vs standard desert camp in Morocco: tents in the Erg Chebbi dunes seen from the air'
TR='tours/merzouga-desert-camp-camel-ride.html';TL='tours/merzouga-luxury-desert-camp.html';TC='tours/erg-chigaga-luxury-desert-camp.html'
TA='tours/agafay-desert-camp-overnight.html';TK='tours/merzouga-camel-trek-2-nights.html';T3='tours/3-days-desert-tour-marrakech-to-merzouga.html'
TZ='tours/2-day-marrakech-to-zagora-desert-tour.html';TG='tours/3-day-marrakech-erg-chigaga-tour.html'
UL=lambda *x:'<ul class="article__ul">'+''.join(f'<li>{i}</li>' for i in x)+'</ul>'
B=[
mp('Choose a standard desert camp if you come for the dunes and need only a bed and a simple tent. Choose a luxury camp for more space, a heater in winter or air conditioning in summer.','The bathroom depends on the area. At our Merzouga camps, even the standard tent has its own.'),
p('We are a local agency, and we book these camps for our guests. Below you see what each level gives you, what it costs, and when the cheaper tent is the better choice.'),
h2('camps-compared','Standard, Deluxe and Luxury Camps Compared'),
p('These are the three levels we book in Merzouga, beside the Erg Chebbi dunes. On some of our tours, deluxe is called midrange.'),
table('',['Level','Your tent','Best for'],[
['Standard','Simple Berber tent with its own bathroom','One night, a careful budget'],
['Deluxe','Larger tent with its own bathroom','Families and friends who want space'],
['Luxury','About 34 m², with a toilet, hot shower, heater and night air conditioning','Honeymoons, winter and summer nights']]),
f'<p class="dt-acc__note">The camps are Erg Chebbi Sahara Camp (standard), Sandrock Luxury Camp (deluxe) and Desert Luxury Camp (luxury). If yours is full, we offer one of the same level and you decide.</p>',
mp('Look at the second name. Our deluxe camp has “luxury” in its name, and we still sell it as deluxe.','Camps choose their own names, so compare what is in the tent.'),
p(f'Many things do not change with the level. In Merzouga you get the camel ride at sunset, dinner, breakfast and sandboards at every price. The {a("blog/sleeping-in-a-sahara-desert-camp.html","night in a Sahara camp")} follows the same rhythm too.'),
h2('private-bathroom','Which Desert Camps Have a Private Bathroom?'),
p('All our Merzouga camps have one inside the tent. In Erg Chigaga and Zagora, the standard camp usually means a shared bathroom:'),
table('',['Area','Standard','Deluxe','Luxury'],[
['Merzouga','In your tent','In your tent','In your tent'],
['Erg Chigaga','Shared','In your tent','In your tent'],
['Zagora','Shared','We confirm it','We confirm it'],
['Agafay','Private','Private','Private']]),
p('A shared bathroom means a walk across the camp at night, with a torch and shoes. If you do not want that, sleep in Merzouga or go one level up.'),
p('Hot water can be limited in the desert. Shower before dinner and keep it short.'),
fig('luxury-camp-bathtub-card.webp','Bathtub inside a luxury desert tent with a view of the dunes'),
p('Do not expect a bathtub like this one everywhere, even in luxury. At our luxury camp in Merzouga, expect a hot shower.'),
h2('camp-prices','Desert Camp Prices per Person'),
p('A night in one of our Merzouga camps starts at €70 per person. The luxury night starts at €150. These are our starting prices for one private night:'),
table('',['Camp night','From','How you get there'],[
[a(TR,'Merzouga camp'),'€70','Camel. Return by camel or 4×4'],
[a(TL,'Merzouga luxury'),'€150','Camel or 4×4'],
[a(TC,'Erg Chigaga luxury'),'€190','4×4 from M’Hamid'],
[a(TA,'Agafay camp'),'€115','Car from Marrakech']]),
f'<p class="dt-acc__note">Prices per person, with dinner and breakfast. The Merzouga prices start in Merzouga, and the Erg Chigaga price starts in M’Hamid.</p>',
mp('In Merzouga, the difference between the two starting prices is €80 per person, or €160 for a couple.','You do not pay it for a private bathroom or for the camel, because the €70 night has both. You pay for a large tent with a heater, and with air conditioning on summer nights.'),
p('Online we saw basic camps from about €25 to €45 per person, and luxury camps from about €95 to €250 (December 2026). Before you compare, check three things. Is the price per person or per tent? Is dinner included? Is the way to the camp included?'),
h2('heating-electricity','Heating, Air Conditioning and Electricity'),
p('This is where a luxury camp helps most. The season tells you how much it matters:'),
UL('<strong>December to February:</strong> nights in Merzouga fall to about 3 to 5 °C, and sometimes to 0 °C. Our luxury camp has heaters. At the standard level you get thick blankets. If you want a heater, tell us before you book.',
'<strong>March, April, October and November:</strong> nights are cool, and blankets are enough for most people. This is the best time to save money on the tent.',
'<strong>June to August:</strong> nights stay near 24 to 28 °C. Our luxury camp has air conditioning at night. We confirm it in writing, with any extra cost.'),
p('Our luxury camp runs on solar power by day and has sockets in the tent. At simpler camps, power can stop at night. Ask, and bring a power bank and a small torch anyway.'),
p(f'Do not pay more for Wi-Fi. Our luxury camp in Merzouga has none. For the weather in your month, see the {a("blog/best-time-to-visit-sahara-desert.html","best time to visit the Sahara")}.'),
h2('standard-enough','When a Standard Camp Is Enough'),
p('You do not always need the bigger tent. Standard is the right choice if:'),
UL('<strong>You sleep there once.</strong> You arrive near sunset, eat, sit by the fire and get up before sunrise. You spend few waking hours in the tent.',
'<strong>You travel in spring or autumn.</strong> You need no heater and no air conditioning.',
'<strong>You would rather pay for time.</strong> One more night on the road gives you more than a bigger tent.'),
fig('desert-camp-firepit-card.webp','Fire pit and tents at a desert camp in Morocco at sunset').replace('width="900" height="600"','width="753" height="502"'),
p(f'Skip standard if you sleep badly in the cold and come in winter. Skip it in Zagora and Erg Chigaga too, if a shared bathroom is a problem for you.'),
p(f'There is something simpler still. On our {a(TK,"2-night camel trek")}, the second night is in Berber tents with mattresses and a shared toilet, and no shower. You go for the quiet, not for the tent.'),
h2('luxury-worth-it','When a Luxury Camp Is Worth the Money'),
p('Pay for luxury when the tent itself is part of the reason you come:'),
UL('<strong>A honeymoon or a birthday.</strong> You have space, and you can stay in the tent and enjoy it.',
'<strong>A winter or summer night.</strong> The heater or the air conditioning decides how you sleep.',
'<strong>Small children or older parents.</strong> They get a warm tent and a hot shower. A 4×4 can take them to the camp instead of a camel.',
f'<strong>Two nights in the same camp.</strong> You have a full day there, so you really use the tent.'),
p('Arrive early if you pay for luxury. If you reach Merzouga after dark, you pay for a tent you only sleep in. Aim to be in the village by mid-afternoon.'),
p(f'In Erg Chigaga, luxury makes more sense than anywhere else. The camp is far from any village, and the 4×4 ride is long. A hot shower and a real bed feel very good there. Our {a(TC,"Erg Chigaga luxury camp")} starts at €190 per person, with the 4×4 from M’Hamid.'),
h2('ask-before-booking','What to Ask Before You Book a Camp'),
p('Send these questions to any agency, ours included. Ask for the answers in writing:'),
UL('<strong>What is the exact name of the camp?</strong> Many have almost the same name. With the right one you can read its reviews.',
'<strong>Is the toilet and shower inside my tent?</strong> “Private” can also mean a cabin outside.',
'<strong>Is the camel or 4×4 to the camp included?</strong> Some travellers discover this cost on arrival. It is in the price of our Merzouga nights.',
'<strong>Where is the camp?</strong> Ask for the map location. Some camps stand close to a road. We send you ours before you pay a deposit.',
'<strong>How many tents are there, and when does the music stop?</strong> A big camp can be lively at night. Light sleepers should ask for a tent far from the fire.',
'<strong>What if the camp is full?</strong> The new camp should be the same level, and you should say yes first.'),
p(f'On a longer trip you choose the level when you book. The {a(T3,"3-day tour from Marrakech to Merzouga")} starts at €340 per person. The {a(TZ,"2-day Zagora tour")} starts at €235, and the {a(TG,"3-day Erg Chigaga tour")} at €365.'),
]
FAQ=[
('Is the food better in a luxury camp?','Not always. Dinner and breakfast are included at both levels in Merzouga, and dinner is Moroccan. If food matters to you, ask for the menu before you book. Tell us about allergies or a vegetarian diet early, so the cook can prepare.'),
('Is a luxury camp quieter at night?','Not automatically. The number of tents and the distance to the next camp matter more than the price. The fire and the drums are part of the evening at many camps. Tell us you want a quiet night, and we look for the right camp.'),
('Can we upgrade only the camp on a desert tour?','Yes. You can keep simple hotels on the road and take a luxury tent in the dunes. The extra cost depends on your date and group. We give you the price before you pay a deposit.'),
('Is a standard camp all right with children?','In Merzouga, yes, because the bathroom is inside the tent. In winter, ask us for a tent with a heater. In Zagora and Erg Chigaga, take a level with a private bathroom, so nobody crosses the camp in the dark.'),
('Is Agafay the same as a Sahara camp?','No. Agafay is a stone desert about 40 minutes from Marrakech, without sand dunes. Its camps are comfortable at every level, with heating and a pool. It suits you if you have only one night. For dunes, go to Merzouga or Erg Chigaga.'),
]
FH,FI='Desert Camp FAQ','desert-camp-faq'
faq=f'<section class="card faq" style="margin-top:36px">\n        <h2 class="sec-title" id="{FI}"><span class="bar"></span> {FH}</h2>\n        '+''.join(f'<details><summary>{q}<span class="plus"></span></summary><p>{x}</p></details>' for q,x in FAQ)+'\n      </section>'
TOC.append((FI,FH))

s=open(F,encoding='utf8',newline='').read(); nl='\r\n' if '\r\n' in s else '\n'; s=s.replace('\r\n','\n')
def sub(pat,rep,fl=0):
    global s
    s,n=re.subn(pat,rep,s,flags=fl); assert n==1,(pat,n)
art='<article class="detail__main article">\n      '+'\n      '.join(B)+'\n      '+faq+'\n    </article>'
for u in set(re.findall(r'href="\.\./([^"#]+)"',art)): assert os.path.exists(u),u
sub(r'<article class="detail__main article">.*?</article>',lambda m:art,re.S)
m=open('blog/best-things-to-do-in-merzouga.html',encoding='utf8').read().replace('\r\n','\n')
asd=re.search(r'<aside>.*?</aside>',m,re.S).group(0)
asd=re.sub(r'(<nav class="article__toc">).*?(</nav>)',lambda k:k[1]+''.join(f'<a href="#{i}">{t}</a>' for i,t in TOC)+k[2],asd,flags=re.S)
uls=re.findall(r'<ul class="article__related">.*?</ul>',asd,re.S)
def rel(old,items):
    ic=re.search(r'<svg.*?</svg>',old,re.S).group(0)
    return '<ul class="article__related">'+''.join(f'<li><a href="../{u}">{ic}<span>{t}</span></a></li>' for u,t in items)+'</ul>'
asd=asd.replace(uls[0],rel(uls[0],[(TR,'Overnight Camel Trek in Merzouga'),(TL,'Merzouga Luxury Desert Camp'),(TC,'Erg Chigaga Luxury Camp'),(T3,'3-Day Marrakech to Merzouga Desert Tour')]))
asd=asd.replace(uls[1],rel(uls[1],[('blog/sleeping-in-a-sahara-desert-camp.html','Sleeping in a Sahara Desert Camp'),('blog/merzouga-or-zagora.html','Merzouga or Zagora'),('blog/morocco-desert-tours-complete-guide.html','How to Choose a Morocco Desert Tour')]))
sub(r'<aside>.*?</aside>',lambda k:asd,re.S)
sub(r'<img src="/assets/images/luxury-camp-aerial\.webp"[^>]*>',f'<img src="/assets/images/{HERO}" alt="{ALT}" width="1600" height="1067" loading="eager" fetchpriority="high">')
sub(r'<img class="hcta__bg"[^>]*>',f'<img class="hcta__bg" src="/assets/images/{BAN}" alt="Lanterns and a red carpet between the tents of a desert camp at night" width="1600" height="1066" loading="lazy">')
sub(r'<h1>.*?</h1>',f'<h1>{H1}</h1>')
sub(r'(<p class="article__meta">.*?</svg>).*?</p>',lambda k:k[1]+' 31 August 2026 · Updated 25 December 2026 · Morocco Tours Hub team</p>',re.S)
sub(r'(<h2 id="hcta-title">).*?(</h2>)',lambda k:k[1]+'Book a Desert Camp Night'+k[2])
sub(r'(<p class="hcta__sub">).*?(</p>)',lambda k:k[1]+'Send us your date and your budget. We reply with the name of the camp, what is in the tent and the price.'+k[2],re.S)
sub(r'<title>.*?</title>',f'<title>{TITLE}</title>')
for k in ('name="description"','property="og:description"','name="twitter:description"'): sub(rf'(<meta {k} content=")[^"]*',lambda z:z[1]+DESC)
for k in ('property="og:title"','name="twitter:title"'): sub(rf'(<meta {k} content=")[^"]*',lambda z:z[1]+TITLE)
for k in ('property="og:image"','name="twitter:image"'): sub(rf'(<meta {k} content=")[^"]*',lambda z:z[1]+U+I+HERO)
sub(r'<meta property="og:type" content="website">','<meta property="og:type" content="article">')
sub(r'(<meta name="keywords" content=")[^"]*',lambda z:z[1]+'luxury vs standard desert camp morocco, luxury desert camp morocco, merzouga desert camp, desert camp with private bathroom, desert camp prices')
ld=lambda d:'<script type="application/ld+json">'+json.dumps(d,ensure_ascii=False,separators=(',',':'))+'</script>'
mb=json.loads(next(x for x in re.findall(r'<script type="application/ld\+json">(.*?)</script>',m,re.S) if '"BlogPosting"' in x))
mb.update(headline=H1,description=DESC,image=U+I+HERO,datePublished='2026-08-31',dateModified='2026-12-25',mainEntityOfPage=url if isinstance(mb.get('mainEntityOfPage'),str) else {**mb['mainEntityOfPage'],'@id':url})
print('schema:',{k:v for k,v in mb.items() if k not in('author','publisher')})
bc={"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":i+1,"name":n,"item":x} for i,(n,x) in enumerate([("Home",U),("Blog",U+"blog.html"),(H1,url)])]}
fq={"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":x}} for q,x in FAQ]}
sub(r'<script type="application/ld\+json">\{"@context":"https://schema.org","@type":"Article".*?</script>',lambda z:ld(mb)+'\n'+ld(bc)+'\n'+ld(fq))
out={F:s.replace('\n',nl)}
def edit(f,pairs):
    t=open(f,encoding='utf8',newline='').read()
    for o,n in pairs: assert t.count(o)==1,(f,o,t.count(o)); t=t.replace(o,n)
    out[f]=t
OLD='Luxury vs Standard Desert Camp in Morocco: Which to Choose?'
b=open('blog.html',encoding='utf8').read(); d=re.search(r'<p class="htour__desc">(Standard, comfort or luxury desert camp\?.*?)</p>',b)[1]
edit('blog.html',[(f'<img src="/assets/images/luxury-camp-aerial.webp" alt="{OLD}" width="1200" height="800"','<img src="/assets/images/luxury-camp-aerial-card.webp" alt="Desert camp in the Erg Chebbi dunes seen from the air" width="900" height="600"'),(f'<h3 class="htour__title">{OLD}</h3>',f'<h3 class="htour__title">{H1}</h3>'),(d,'Bathrooms, heating and prices at each camp level in Merzouga, Zagora and Erg Chigaga, and when the cheaper tent is enough.')])
edit('sitemap.xml',[(url+'</loc><lastmod>2026-11-09',url+'</loc><lastmod>2026-12-25')])
for f,t in out.items(): open(f,'w',encoding='utf8',newline='').write(t)
print('written',list(out))
