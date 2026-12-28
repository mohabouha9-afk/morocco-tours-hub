# Private driver in Morocco (NEW post), 2026-12-28. Takes the seniors post as shell. Run once, never again. Page hand-edited after this script.
import re,json,os
from PIL import Image
F='blog/private-driver-in-morocco.html';SRC='blog/sahara-desert-tour-for-seniors.html'
U='https://moroccotourshub.com/';url=U+F;I='assets/images/'
HERO='morocco-open-road-hero.webp';HW,HH=1372,743  # temporary: blog.html uses it too
HALT='Open road through dry plains, the kind of long drive a private driver in Morocco does for you'
TITLE='Private Driver in Morocco: Real Prices and What to Ask'
H1='Private Driver in Morocco: Cost, What Is Included and How to Choose'
DESC='A private driver in Morocco costs about €75 a day in town and €130 to €300 for a 4×4 or minivan. See prices by route, and when a rental car is better.'
CM='tours/casablanca-to-marrakech-transfer.html';MT='tours/merzouga-transfers.html';ES='tours/marrakech-to-essaouira-day-trip.html';AB='tours/marrakech-to-ait-ben-haddou-day-trip.html'
D3='tours/3-days-desert-tour-marrakech-to-merzouga.html';FM='tours/fes-medina-guided-tour.html'
GA='blog/how-to-get-around-morocco.html';PG='blog/private-vs-group-tour-morocco.html';RG='blog/marrakech-to-merzouga-route-guide.html';DG='blog/morocco-desert-tours-complete-guide.html'
LAW='https://mtaess.gov.ma/wp-content/uploads/2022/04/Cahier-des-Charges-TTR-v-2014.pdf';GL='https://mtaess.gov.ma/wp-content/uploads/2022/04/dahir_guides_loi_05_12_bo_6088_fr.pdf'
TOC=[]
a=lambda u,t:f'<a href="../{u}">{t}</a>'
x=lambda u,t:f'<a href="{u}" target="_blank" rel="noopener">{t}</a>'
def h2(i,t):TOC.append((i,t));return f'<h2 class="article__h2" id="{i}">{t}</h2>'
def p(*s):return f'<p>{s[0]}</p>' if len(s)==1 else '<p class="m-paras">'+' '.join(f'<span>{z}</span>' for z in s)+'</p>'
UL=lambda *l:'<ul class="article__ul">'+''.join(f'<li>{z}</li>' for z in l)+'</ul>'
def T(head,rows):
    return '<div class="dt-acc-wrap"><table class="dt-acc sdh-table mz-months wk-table"><thead><tr>'+''.join(f'<th scope="col">{z}</th>' for z in head)+'</tr></thead><tbody>'+''.join(f'<tr><th scope="row">{r[0]}</th>'+''.join(f'<td>{z}</td>' for z in r[1:])+'</tr>' for r in rows)+'</tbody></table></div>'
fig=lambda n,alt:f'<figure class="article__fig"><img src="/{I}{n}" alt="{alt}" width="900" height="600" loading="lazy"></figure>'
CAT='Travel Tips'
B=[
p('A private driver in Morocco costs about €75 to €135 a day for a small car in town. For a 4×4 or a minivan on long roads, expect €130 to €300. The price is for the car, not for each person.'),
p('Pay for one in the Atlas and the desert. Between Casablanca, Rabat and Fes, take the train. When we drive guests from Merzouga to Marrakech, we leave at about 08:00 and need the whole day. That is the kind of road where a driver earns the money.'),
h2('cost','How Much Does a Private Driver Cost in Morocco?'),
p('Three things set the price: the size of the car, the hours on the road, and where the trip ends. We compared the prices of ten Moroccan companies and guides in December 2026.'),
T(['Car and day','Usual price for the car'],[
['Small car, in or near a city','€75 to €135 a day'],
['4×4 for up to 4 people','€130 to €255 a day'],
['Minivan for a family or friends','€150 to €300 a day']]),
p('Is your quote much lower? Ask what is missing. It is often the fuel, the kilometres or the driver’s room.'),
p('Some trips have one fixed price, so you do not have to count days. These are ours:'),
T(['Route','Time on the road','Price for the car'],[
[a(CM,'Casablanca to Marrakech'),'About 3 h','€130, up to 3 people'],
[a(MT,'Merzouga to Fes'),'About 8 h with stops','€280, up to 3 people'],
[a(MT,'Merzouga to Marrakech'),'9 to 10 h with stops','€280, up to 3 people'],
[a(ES,'Marrakech to Essaouira and back'),'2.5 to 3 h each way','€190 for two, €300 for four'],
[a(AB,'Marrakech to Aït Ben Haddou and back'),'3.5 to 4 h each way','€200 for two, €320 for four']]),
p('The two day trips also include a local guide. They are priced per person on their pages, so we did the sum for you here.'),
p('Share the car if you can. At €200 a day, two people pay €100 each, and four pay €50.'),
h2('included','What the Price Should Include'),
p('A good price covers the car, the fuel, the tolls, the parking and the insurance. On our transfers, fuel, parking and your stops are in the price. The motorway tolls from Casablanca are too.'),
p('These five points cause most of the surprises. Get an answer to each in writing:'),
UL('<strong>The driver’s room and food.</strong> On a trip of several days, some companies include them. Others add 200 to 400 MAD a night.',
'<strong>The way back.</strong> If you finish in another city, the car returns empty. Some companies charge for it.',
'<strong>Kilometres and hours.</strong> A day can mean 8 hours, or 100 km only.',
'<strong>Tax.</strong> A few websites show prices without it.',
'<strong>Your own costs.</strong> Lunch, tickets and city guides are normally extra. Tips are up to you.'),
h2('car-or-driver','Rent a Car or Hire a Driver?'),
p('A rental car is cheaper. A driver saves you the mountain bends, the police checks and the search for parking. Here is the same trip both ways: Marrakech to Merzouga and back, 3 days, two people, about 1,150 km.'),
T(['For two people','Rental car','Our private tour'],[
['Car for 3 days','€75 to €105','Included'],
['Petrol','About €105','Included'],
['Camp with dinner and camel ride','€140','Included'],
['Hotel and dinner in the Dades Valley','You book and pay','Included'],
['Driver-guide','No','Included'],
['Total','<strong>€320 to €350, plus the hotel</strong>','<strong>€680</strong>']]),
p('This is our own estimate for December 2026, with €1 at about 11 MAD. We counted a small car at 270 to 380 MAD a day, 7 litres per 100 km, and petrol at about 14 MAD a litre.'),
p('The rental company also blocks a deposit on your card, often 3,000 to 15,000 MAD. A scratch can cost you part of it, so film the car before you leave.'),
fig('dades-gorge-hairpins-private-car-fig.webp','Hairpin bends climbing the red rock of the Dades Gorge, a road many visitors prefer to leave to a driver'),
UL('<strong>Rent a car if</strong> you drive with confidence, watch your budget, and want to stay longer in small places in the south.',
'<strong>Hire a driver if</strong> you have three or four days only, travel with children or parents, or want to look out of the window.'),
p('Do you want to drive? Read '+a(RG,'the Marrakech to Merzouga route guide')+' first. It shows the slow parts, the fuel stops and the pass in winter.'),
h2('no-driver','When You Do Not Need a Driver'),
p('You do not need a car with a driver on every day of your trip. It often stands in a car park while you walk. Save the money on these days:'),
UL('<strong>City days.</strong> The medinas of Marrakech and Fes are for walking. Take a petit taxi for the rest.',
'<strong>Casablanca, Rabat, Tangier and Fes.</strong> The train is easy. Casablanca to Fes takes about 4 hours and costs 115 to 130 MAD.',
'<strong>Casablanca to Marrakech with light bags.</strong> The train costs 90 to 150 MAD each. The car makes sense at night, or with children and suitcases.'),
p('So plan it in blocks. Use the train in the north, then a driver from Fes to Marrakech through the desert. Our guide on '+a(GA,'how to get around Morocco')+' has the times and fares for each route.'),
h2('find-a-driver','How to Find a Private Driver You Can Trust'),
p('Book with a company that puts a name, a car and a full price in writing. A driver you meet in the street can be honest, but you have no proof and nobody to call.'),
p('First, check that the car may carry tourists. Moroccan rules ask the company for a permit, and for an authorisation card for each vehicle. You can see it from outside:'),
UL('a “Transport Touristique” sign on 4×4s, minivans and minibuses,','or a yellow oval plate at the front of a large saloon car.'),
p('This comes from the '+x(LAW,'tourist transport rules of the Ministry of Tourism')+' (in French, 2014). A cousin’s private car has neither. If there is an accident, its insurance may not cover paying guests.'),
p('Then check the people:'),
UL('<strong>Ask for the driver’s name and the number plate</strong> the day before. Send them to someone at home.',
'<strong>Read the bad reviews first.</strong> Look for the same complaint twice.',
'<strong>Pay a small part now.</strong> We ask for 20 to 30%, and the rest when you arrive. Our guide explains '+a(DG+'#deposit','how to pay a deposit safely')+'.'),
h2('driver-or-guide','What a Driver Can and Cannot Do'),
p('A driver takes you there, plans the stops and tells you about the road. Inside a medina or a monument, you need a guide with a state permit. That is '+x(GL,'law 05-12')+' (in French).'),
p('So do not expect your driver to walk you through Fes. Add a guide for that half day. Our '+a(FM,'guided tour of the Fes medina')+' starts at €45 each for two.'),
p('Two complaints come back in travellers’ reports. You can stop both early:'),
UL('<strong>Shop stops you did not ask for.</strong> Some drivers earn a commission. Write “no shopping stops” in your first message. We make none unless you ask.',
'<strong>Fast driving, or a phone in the hand.</strong> Say it on the first day, calmly and clearly. If nothing changes, write to the company at once, not after the trip.'),
fig('asni-road-sign-high-atlas-fig.webp','Road sign to Asni in Arabic and French, with the snowy High Atlas behind it'),
h2('questions','Questions to Send Before You Book'),
p('Copy this list into WhatsApp or an email. A serious company answers all of it in one message.'),
UL('Is the price for the car or for each person?','Are fuel, tolls, parking and tax included?','Who pays for the driver’s room and food?','Is there a fee if we finish in another city?','How many hours do we drive each day?','Which car is it, and does it have the tourist transport sign?','Does the driver speak English?','What happens if we cancel?'),
p('Look hard at the driving hours. The usual mistake is too much road in too few days. Marrakech to Merzouga is about 560 km each way, so give it three days.'),
p('For that road, our '+a(D3,'3-day Marrakech to Merzouga tour')+' has the car, the driver-guide, the hotel and the camp in one price: from €340 per person for two. Travelling alone? '+a(PG,'Compare private and group tours')+' first.'),
]
FAQ=[
('Can a private driver take us to the door of our riad?','Often not. Many medina lanes are too narrow for cars. On our trips the driver stops at the nearest gate, and we help you with the bags from there.'),
('Which car do four people with suitcases need?','A minivan. A 4×4 has four good seats, but little room for big bags. Send the number of suitcases with your first message, so the right car comes.'),
('Can we change the route during the trip?','Small changes, usually yes: a longer lunch, another viewpoint, a later start. A new city or an extra night changes the price, so agree on it in writing first.'),
('Do we pay the driver on days without driving?','Ask before you book. If the car waits for you in a city, many companies count that day. It can be cheaper to end the hire there and start again later.'),
('Can we book a private driver for one way only?','Yes. Airport and city transfers are made for this. From Merzouga, many guests go one way to Fes or Marrakech, and stop on the road for photos and lunch.'),
]
FH,FI='Private Driver in Morocco FAQ','private-driver-faq'
faq=f'<section class="card faq" style="margin-top:36px">\n        <h2 class="sec-title" id="{FI}"><span class="bar"></span> {FH}</h2>\n        '+''.join(f'<details><summary>{q}<span class="plus"></span></summary><p>{z}</p></details>' for q,z in FAQ)+'\n      </section>'
TOC.append((FI,FH))
assert not os.path.exists(F),'already built'
rd=lambda f:open(f,encoding='utf8',newline='').read()
s=rd(SRC).replace('\r\n','\n')
def sub(pat,rep,fl=0):
    global s
    s,n=re.subn(pat,rep,s,flags=fl);assert n==1,(pat,n)
art='<article class="detail__main article">\n      '+'\n      '.join(B)+'\n      '+faq+'\n    </article>'
for u in set(re.findall(r'href="\.\./([^"#]+)',art)):assert os.path.exists(u),u
assert 'id="deposit"' in rd(DG)
sub(r'<article class="detail__main article">.*?</article>',lambda m:art,re.S)
asd=re.search(r'<aside>.*?</aside>',s,re.S)[0]
asd=re.sub(r'(<nav class="article__toc">).*?(</nav>)',lambda k:k[1]+''.join(f'<a href="#{i}">{t}</a>' for i,t in TOC)+k[2],asd,flags=re.S)
uls=re.findall(r'<ul class="article__related">.*?</ul>',asd,re.S);assert len(uls)==2
def rel(old,items):
    ic=re.search(r'<svg.*?</svg>',old,re.S)[0]
    return '<ul class="article__related">'+''.join(f'<li><a href="../{u}">{ic}<span>{t}</span></a></li>' for u,t in items)+'</ul>'
asd=asd.replace(uls[0],rel(uls[0],[(D3,'3-Day Marrakech to Merzouga Tour'),(MT,'Merzouga to Marrakech or Fes Transfer'),(CM,'Casablanca to Marrakech Transfer')]))
asd=asd.replace(uls[1],rel(uls[1],[(GA,'How to Get Around Morocco'),(PG,'Private vs Group Tour'),(RG,'Marrakech to Merzouga Route')]))
sub(r'<aside>.*?</aside>',lambda k:asd,re.S)
OH='morocco-straight-road-banner.webp'
sub(r'(<div class="page-hero__bg">)<img [^>]*>',lambda k:k[1]+f'<img src="/{I}{HERO}" alt="{HALT}" width="{HW}" height="{HH}" loading="eager" fetchpriority="high">')
sub(r'<img class="hcta__bg"[^>]*>',f'<img class="hcta__bg" src="/{I}dades-road-banner.webp" alt="Road through the Dades Valley in southern Morocco" width="1200" height="800" loading="lazy">')
sub(r'<h1>.*?</h1>',f'<h1>{H1}</h1>')
sub(r'(<p class="article__meta">.*?</svg>).*?</p>',lambda k:k[1]+' 28 December 2026 · Morocco Tours Hub team</p>',re.S)
sub(r'(<h2 id="hcta-title">).*?(</h2>)',lambda k:k[1]+'Get a Price for Your Private Driver'+k[2])
sub(r'(<p class="hcta__sub">).*?(</p>)',lambda k:k[1]+'Send us your dates, your cities and the number of travellers. We tell you which days need a car, and give you one clear price for them.'+k[2],re.S)
i=s.index('</head>');head,body=s[:i],s[i:]
old=json.loads(next(z for z in re.findall(r'<script type="application/ld\+json">(.*?)</script>',head,re.S) if '"BlogPosting"' in z))
ot=re.search(r'<title>(.*?)</title>',head)[1];od=re.search(r'<meta name="description" content="([^"]*)"',head)[1]
head=head.replace(f'<title>{ot}</title>',f'<title>{TITLE}</title>').replace(f'content="{ot}"',f'content="{TITLE}"').replace(f'content="{od}"',f'content="{DESC}"')
head=re.sub(r'(<meta name="keywords" content=")[^"]*',lambda z:z[1]+'private driver in morocco, private driver morocco cost, hire a private driver in morocco, how to find a private driver in morocco, car hire with driver morocco, rent a car or hire a driver in morocco',head)
head=re.sub(r'<script type="application/ld\+json">\{"@context":"https://schema.org","@type":"(BlogPosting|BreadcrumbList|FAQPage)".*?</script>\n?','',head,flags=re.S)
old.update(headline=H1,description=DESC,image=U+I+HERO,datePublished='2026-12-28',mainEntityOfPage=url);old.pop('dateModified',None)
bc={"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":k+1,"name":n,"item":z} for k,(n,z) in enumerate([("Home",U),("Blog",U+"blog.html"),(H1,url)])]}
fq={"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":z}} for q,z in FAQ]}
head=head.rstrip()+'\n'+'\n'.join('<script type="application/ld+json">'+json.dumps(d,ensure_ascii=False,separators=(',',':'))+'</script>' for d in(old,bc,fq))+'\n'
head=head.replace(SRC,F).replace(OH,HERO)
s=head+body
def crop(src,dst,cy):
    im=Image.open(I+src).convert('RGB');W,H=im.size;nh=int(W/1.5);t=int((H-nh)*cy)
    im.crop((0,t,W,t+nh)).resize((900,600),Image.LANCZOS).save(I+dst,'WEBP',quality=72,method=6);print(dst,os.path.getsize(I+dst)//1024,'KB')
crop('dades-gorge-winding-road.jpg','dades-gorge-hairpins-private-car-fig.webp',.72)
crop('asni-atlas-road-sign.jpg','asni-road-sign-high-atlas-fig.webp',.92)
open(F,'w',encoding='utf8',newline='').write(s)
print(len(TITLE),len(DESC),'left:',re.findall(r'.{30}(?:enior|older).{20}',s)[:12])
# blog list, sitemap
b=rd('blog.html');nl='\r\n' if '\r\n' in b else '\n';b=b.replace('\r\n','\n')
def r1(o,n,c=1):
    global b
    assert b.count(o)==c,(o,b.count(o));b=b.replace(o,n)
r1('numberOfItems":66','numberOfItems":67');r1('These 66 guides','These 67 guides');r1('All articles</span><b>66</b>','All articles</span><b>67</b>');r1('Planning &amp; Practical</span><b>11</b>','Planning &amp; Practical</span><b>12</b>');r1('Search 66 articles','Search 67 articles')
li=re.search(r'\{[^{}]*"position":66,[^{}]*\}',b)[0]
nw=li.replace('"position":66','"position":67').replace('Merzouga Hotel or Camp: Which Should You Choose?',H1).replace('blog/merzouga-hotel-or-camp.html',F);assert nw.count(F)==1
r1(li,li+','+nw)
k=b.index('id="planning-list">');i=b.index('<li>',k);j=b.index('</li>',i)+5
c=b[i:j]
c=re.sub(r'href="[^"]*"',f'href="{F}"',c,count=1)
c=re.sub(r'<img [^>]*>',f'<img src="/{I}{HERO}" alt="{H1}" width="{HW}" height="{HH}" loading="lazy">',c,count=1)
c=re.sub(r'(<h3 class="htour__title">).*?(</h3>)',lambda z:z[1]+'Private Driver in Morocco: Cost and How to Choose'+z[2],c)
c=re.sub(r'(<p class="htour__desc">).*?(</p>)',lambda z:z[1]+'Prices per car, what must be included, a rental car compared, and how to spot a legal tourist car.'+z[2],c)
b=b[:i]+c+'\n        '+b[i:]
open('blog.html','w',encoding='utf8',newline='').write(b.replace('\n',nl))
m=rd('sitemap.xml');o='  <url><loc>https://moroccotourshub.com/blog/merzouga-hotel-or-camp.html</loc><lastmod>2026-12-28</lastmod><changefreq>weekly</changefreq><priority>0.6</priority></url>'
assert m.count(o)==1;ml='\r\n' if '\r\n' in m else '\n'
open('sitemap.xml','w',encoding='utf8',newline='').write(m.replace(o,o+ml+o.replace('blog/merzouga-hotel-or-camp.html',F)))
# links in, one sentence each
def link(f,o,n):
    t=rd(f);assert t.count(o)==1,(f,o,t.count(o));open(f,'w',encoding='utf8',newline='').write(t.replace(o,n))
link(GA,'Take the train and save your money.</li></ul>','Take the train and save your money.</li></ul>\n      <p>Prices, the papers to check and a rental car compared are in our guide to hiring a <a href="../'+F+'">private driver in Morocco</a>.</p>')
link(RG,'or let a driver take the wheel.</span>','or let a driver take the wheel.</span> <span>We compare the two costs in our guide to a <a href="../'+F+'">private driver in Morocco</a>.</span>')
