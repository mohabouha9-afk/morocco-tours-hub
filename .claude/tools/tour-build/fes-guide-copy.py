# Do you need a guide in Fes (NEW post), 2026-12-28. Takes the private driver post as shell. Argument: folder with the two Pexels originals. Run once, never again.
import re,json,os
from PIL import Image
F='blog/do-you-need-a-guide-in-fes.html';SRC='blog/private-driver-in-morocco.html'
U='https://moroccotourshub.com/';url=U+F;I='assets/images/'
HERO='fes-medina-basket-lane-hero.webp';HW,HH=1500,1000
HALT='Lane with straw baskets in the Fes medina, where first-time visitors ask if they need a guide'
TITLE='Do You Need a Guide in Fes? Who Does and Who Can Skip It'
H1='Do You Need a Guide in Fes?'
DESC='You can visit the Fes medina without a guide. See who should book one for the first half day, the official minimum rate and an easy route to walk alone.'
FM='tours/fes-medina-guided-tour.html';VM='tours/fes-volubilis-meknes-day-trip.html';TF='tours/morocco-tours-from-fes.html';FH0='destinations/fes.html'
BT='blog/best-things-to-do-in-fes.html';SF='blog/is-morocco-safe-for-tourists.html';TP='blog/tipping-in-morocco.html'
CRT='https://festourism.org/visite-guidees.php?lang=en';CIR='https://festourism.org/circuits-touristiques.php?lang=en'
LAW='https://mtaess.gov.ma/wp-content/uploads/2022/04/dahir_guides_loi_05_12_bo_6088_fr.pdf'
POL='https://fr.le360.ma/societe/la-dgsn-inaugure-le-nouveau-siege-de-la-brigade-de-police-touristique-a-fes_I2DQSZ3XL5AZFOAKWP2E4ALJIU/'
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
p('No, you do not need a guide in Fes. No rule asks for one, and you can walk into the medina alone. But if this is your first visit, or you have only one day, take a guide for the first half day.'),
p('After that, walk alone. Our guides teach one simple rule in the lanes: uphill leads back to the Blue Gate. Once you know it, a wrong turn is a small problem.'),
h2('who-needs-a-guide','Who Needs a Guide in the Fes Medina, and Who Does Not'),
p('It depends on your time, and on how you feel when you are lost. Find your line in the table.'),
T(['Your situation','Guide?','What to do'],[
['First visit, one day','Yes','Half day in the morning, then lunch and shops alone'],
['First visit, two days or more','Yes, once','A guide on the first morning, the rest alone'],
['With children','Yes','A private walk, so you can stop when they are tired'],
['Woman alone, first time','Yes, once','The first morning, to learn the busy lanes'],
['You cannot walk far','Yes','A short private route, planned before the day'],
['You know other old medinas','No','Our route below, from the Blue Gate down'],
['Small budget','No','The same route, or a free walking tour']]),
p('A free walking tour is not really free. The guide lives on tips, and often on shop commissions. Ask about shop stops before you join.'),
p('Some places never need a guide. The Al Batha Museum, the Jnan Sbil gardens and the Royal Palace doors are easy to reach by taxi. Our list of '+a(BT,'things to do in Fes')+' has the fees and the closing days.'),
h2('cost','How Much Does a Guide in Fes Cost?'),
p('Expect to pay 250 to 600 MAD for a half day with a guide you book yourself. The regional tourism council publishes '+x(CRT,'a minimum price')+'. We read it on 28 December 2026.'),
T(['Half day','Price','What to know'],[
['Official minimum, individual visit','250 MAD (about €23)','400 MAD for a full day'],
['Official minimum, group visit','600 MAD (about €55)','The same for a full day'],
['Prices on travel sites in 2026','250 to 600 MAD','Ask what is included'],
['Our private walk, for two people','€90 (€45 each)','Riad pick-up, car, guide and mint tea']]),
p('The council does not say how many people make a group. So ask for one total price for all of you.'),
p('Our walk costs more than a guide alone. You also get the car to the Royal Palace doors and the Blue Gate, and a route with no shop stops. If you only want someone to walk with you, a guide from your riad is cheaper.'),
p('Madrasa tickets are extra, at about 20 to 30 MAD each. Tips are up to you.'),
h2('official-guide','How to Check That a Guide Is Official'),
p('Ask to see the badge before you start. '+x(LAW,'Moroccan law 05-12')+' (in French) says a guide must carry a professional card and a badge. Both are personal, so the name must belong to the person in front of you.'),
UL('<strong>Compare the name</strong> with the one in your booking message.',
'<strong>Book before you walk in.</strong> Ask your riad, an agency or the guides’ association. Do not hire someone who stops you in the lane.',
'<strong>Agree on four things in writing:</strong> the total price, the hours, the places and the shops.',
'<strong>Do not pay the full price first.</strong> Pay at the end, or a small deposit if you book with a company.'),
p('A guide from the riad can still take a commission from shops. The badge shows that the guide is legal. It does not show the route.'),
h2('shop-stops','How to Avoid Shop Stops with a Guide'),
p('Say it before the day, not in front of the carpet shop. In our research, shop stops were the most common complaint about guides in Fes. Send this message when you book:'),
UL('“We want no carpet, leather, pottery or herb shops. Is the price still the same?”'),
p('The answer tells you a lot. Some guides ask for more money to skip the shops, because they lose a commission. That is better than two lost hours, and you know it before you start.'),
p('There is one exception. You see the Chouara tannery from the terrace of a leather shop, with or without a guide. You can leave without buying.'),
p('On our '+a(FM,'private walk through the Fes medina')+', we go into any other shop only if you ask.'),
fig('fes-medina-covered-lane-fig.webp','Two women walking down a covered lane in the Fes medina, past wooden shop doors'),
h2('without-a-guide','Fes Medina without a Guide: A Route to Walk Alone'),
p('Start at the Blue Gate, Bab Boujeloud, and walk down. It is about 2 km to the tannery, mostly downhill. Start at 09:00 and take about three hours with stops. Our guides walk these streets in the same order.'),
UL('<strong>1. Blue Gate to Bou Inania.</strong> The madrasa is just inside the gate. On a Friday it is usually closed.',
'<strong>2. Down Talaa Kebira.</strong> This is the main lane. When you hear “balak”, step aside for a donkey.',
'<strong>3. Nejjarine Square.</strong> Look for the tiled fountain. Then ask for Al-Attarine, a few lanes away.',
'<strong>4. Al-Attarine and the Qaraouiyine.</strong> Go into the madrasa. Only Muslims may enter the mosque, so look from the doors.',
'<strong>5. Seffarine Square.</strong> Listen for the hammers of the coppersmiths.',
'<strong>6. Chouara tannery.</strong> Choose a terrace yourself. Do not follow a stranger who offers one.'),
p('Do not climb back on tired legs. Walk to Bab Rcif, a few minutes from Seffarine, and take a petit taxi up to the Blue Gate. The map on our '+a(FM,'medina tour page')+' shows the way down.'),
p('Wear closed shoes. The lanes are steep in places, and slippery after rain.'),
h2('google-maps','Does Google Maps Work in the Fes Medina?'),
p('Only in part. The main lanes are on the map, but the blue dot can jump between high walls, and small alleys are missing. Use the phone to check your direction, not every turn.'),
UL('<strong>Lost by day?</strong> Walk uphill for the Blue Gate. Walk downhill for Seffarine and Bab Rcif.',
'<strong>Before you leave the riad,</strong> save its location, its phone number and a photo of its door.',
'<strong>Download the map of Fes</strong> to use it without a signal.',
'<strong>Follow the people.</strong> If a lane is empty and gets narrower, turn back to the last busy one.'),
p('The city also has '+x(CIR,'six marked walking circuits')+', with coloured signs. Visitors say some signs are hidden or gone, so do not depend on them.'),
h2('followed','What to Do If Someone Follows You or Says the Road Is Closed'),
p('Keep walking, and do not change direction. The road is usually open. The person hopes to lead you to a shop, or to ask for money at the end.'),
UL('<strong>Say no once,</strong> politely, and stop talking.',
'<strong>Go into a busy shop or a café</strong> and ask the owner for the way.',
'<strong>Did you follow someone already?</strong> Stop at a busy place and say goodbye there. Do not go into a small lane.'),
p('If a person scares you, call the police on 190. The '+x(POL,'tourist police opened a new office in Fes')+' in July 2026 (in French). Our page on '+a(SF,'safety in Morocco')+' explains the other tricks.'),
p('A guide beside you also helps here. Strangers have less reason to offer you the way.'),
]
FAQ=[
('Is a half day with a guide enough in Fes?','Yes, for most visitors. Three to four hours cover the main lane, two madrasas, the workshops and the tannery. Keep the afternoon free to go back to the place you liked most.'),
('Is the price of a guide per person or per group?','Ask, because both exist. A guide you book yourself often gives one price for your group. Tours sold online are often per person. Get the total in writing, with the number of people.'),
('Can I find a guide in Fes on the same day?','Try the reception of your riad or hotel. Ask in the evening for the next morning. If you need a language other than English or French, write a few days before you arrive.'),
('Do I need a guide in the Fes medina at night?','No, but do not explore small lanes after dark. Eat near the Blue Gate or in your riad. Ask the riad to send someone to meet you at the nearest gate.'),
('Can a guide help if I cannot walk far?','Yes. A private guide can shorten the route and use a car between the gates. The lanes have steps and slopes, so a wheelchair is very hard. Explain your limits before the day.'),
]
FH,FI='Guide in Fes FAQ','guide-in-fes-faq'
faq=f'<section class="card faq" style="margin-top:36px">\n        <h2 class="sec-title" id="{FI}"><span class="bar"></span> {FH}</h2>\n        '+''.join(f'<details><summary>{q}<span class="plus"></span></summary><p>{z}</p></details>' for q,z in FAQ)+'\n      </section>'
TOC.append((FI,FH))
assert not os.path.exists(F),'already built'
rd=lambda f:open(f,encoding='utf8',newline='').read()
for _f,_o in((FH0,'unless you ask for a shop.'),(BT,'A guide should tell you before you start if there are shops on the route.'),(SF,'A real guide carries an official badge.')):assert rd(_f).count(_o)==1,(_f,_o)
s=rd(SRC).replace('\r\n','\n')
def sub(pat,rep,fl=0):
    global s
    s,n=re.subn(pat,rep,s,flags=fl);assert n==1,(pat,n)
art='<article class="detail__main article">\n      '+'\n      '.join(B)+'\n      '+faq+'\n    </article>'
for u in set(re.findall(r'href="\.\./([^"#]+)',art)):assert os.path.exists(u),u
sub(r'<article class="detail__main article">.*?</article>',lambda m:art,re.S)
asd=re.search(r'<aside>.*?</aside>',s,re.S)[0]
asd=re.sub(r'(<nav class="article__toc">).*?(</nav>)',lambda k:k[1]+''.join(f'<a href="#{i}">{t}</a>' for i,t in TOC)+k[2],asd,flags=re.S)
uls=re.findall(r'<ul class="article__related">.*?</ul>',asd,re.S);assert len(uls)==2
def rel(old,items):
    ic=re.search(r'<svg.*?</svg>',old,re.S)[0]
    return '<ul class="article__related">'+''.join(f'<li><a href="../{u}">{ic}<span>{t}</span></a></li>' for u,t in items)+'</ul>'
asd=asd.replace(uls[0],rel(uls[0],[(FM,'Fes Medina Guided Tour'),(VM,'Volubilis and Meknes Day Trip'),(TF,'Morocco Tours from Fes')]))
asd=asd.replace(uls[1],rel(uls[1],[(BT,'Best Things to Do in Fes'),(SF,'Is Morocco Safe for Tourists?'),(TP,'Tipping in Morocco')]))
sub(r'<aside>.*?</aside>',lambda k:asd,re.S)
OH='high-atlas-winding-road-hero.webp'
sub(r'(<div class="page-hero__bg">)<img [^>]*>',lambda k:k[1]+f'<img src="/{I}{HERO}" alt="{HALT}" width="{HW}" height="{HH}" loading="eager" fetchpriority="high">')
sub(r'<img class="hcta__bg"[^>]*>',f'<img class="hcta__bg" src="/{I}fes-royal-palace-gates.jpg" alt="Royal Palace doors on Place des Alaouites in Fes" width="1300" height="866" loading="lazy">')
sub(r'<h1>.*?</h1>',f'<h1>{H1}</h1>')
sub(r'(<p class="article__meta">.*?</svg>).*?</p>',lambda k:k[1]+' 28 December 2026 · Morocco Tours Hub team</p>',re.S)
sub(r'(<h2 id="hcta-title">).*?(</h2>)',lambda k:k[1]+'Book a Guide for Your First Morning in Fes'+k[2])
sub(r'(<p class="hcta__sub">).*?(</p>)',lambda k:k[1]+'Send us your date, your riad and the number of travellers. We meet you at the gate and walk down through the medina with you, with no shop stops.'+k[2],re.S)
i=s.index('</head>');head,body=s[:i],s[i:]
old=json.loads(next(z for z in re.findall(r'<script type="application/ld\+json">(.*?)</script>',head,re.S) if '"BlogPosting"' in z))
ot=re.search(r'<title>(.*?)</title>',head)[1];od=re.search(r'<meta name="description" content="([^"]*)"',head)[1]
head=head.replace(f'<title>{ot}</title>',f'<title>{TITLE}</title>').replace(f'content="{ot}"',f'content="{TITLE}"').replace(f'content="{od}"',f'content="{DESC}"')
head=re.sub(r'(<meta name="keywords" content=")[^"]*',lambda z:z[1]+'do you need a guide in fes, guide in fes medina, fes medina without a guide, how much does a guide in fes cost, does google maps work in fes medina, how to navigate fes medina',head)
head=re.sub(r'<script type="application/ld\+json">\{"@context":"https://schema.org","@type":"(BlogPosting|BreadcrumbList|FAQPage)".*?</script>\n?','',head,flags=re.S)
old.update(headline=H1,description=DESC,image=U+I+HERO,datePublished='2026-12-28',mainEntityOfPage=url);old.pop('dateModified',None)
bc={"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":k+1,"name":n,"item":z} for k,(n,z) in enumerate([("Home",U),("Blog",U+"blog.html"),(H1,url)])]}
fq={"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":z}} for q,z in FAQ]}
head=head.rstrip()+'\n'+'\n'.join('<script type="application/ld+json">'+json.dumps(d,ensure_ascii=False,separators=(',',':'))+'</script>' for d in(old,bc,fq))+'\n'
head=head.replace(SRC,F).replace(OH,HERO)
s=head+body
import sys
PH=sys.argv[1]
def crop(src,dst,top,w,h,q):
    im=Image.open(f'{PH}/{src}').convert('RGB');W,H=im.size;nh=int(W/1.5);t=int(H*top)
    im.crop((0,t,W,t+nh)).resize((w,h),Image.LANCZOS).save(I+dst,'WEBP',quality=q,method=6);print(dst,os.path.getsize(I+dst)//1024,'KB')
crop('38786723.jpg',HERO,.135,1500,1000,74)
crop('36782886.jpg','fes-medina-covered-lane-fig.webp',.385,900,600,72)
open(F,'w',encoding='utf8',newline='').write(s)
print(len(TITLE),len(DESC),'left:',re.findall(r'.{30}(?:rivate driver|rivate Driver|rivate-driver).{20}',s)[:12])
# blog list, sitemap
b=rd('blog.html');nl='\r\n' if '\r\n' in b else '\n';b=b.replace('\r\n','\n')
def r1(o,n,c=1):
    global b
    assert b.count(o)==c,(o,b.count(o));b=b.replace(o,n)
r1('numberOfItems":68','numberOfItems":69');r1('These 68 guides','These 69 guides');r1('All articles</span><b>68</b>','All articles</span><b>69</b>');r1('Planning &amp; Practical</span><b>12</b>','Planning &amp; Practical</span><b>13</b>');r1('Search 68 articles','Search 69 articles')
li=re.search(r'\{[^{}]*"position":68,[^{}]*\}',b)[0]
nw=li.replace('"position":68','"position":69').replace('Morocco in June: Heat by Week and Where to Go',H1).replace('blog/morocco-in-june.html',F);assert nw.count(F)==1
r1(li,li+','+nw)
k=b.index('id="planning-list">');i=b.index('<li>',k);j=b.index('</li>',i)+5
c=b[i:j]
c=re.sub(r'href="[^"]*"',f'href="{F}"',c,count=1)
c=re.sub(r'<img [^>]*>',f'<img src="/{I}{HERO}" alt="{H1}" width="{HW}" height="{HH}" loading="lazy">',c,count=1)
c=re.sub(r'(<h3 class="htour__title">).*?(</h3>)',lambda z:z[1]+'Do You Need a Guide in Fes?'+z[2],c)
c=re.sub(r'(<p class="htour__desc">).*?(</p>)',lambda z:z[1]+'Who should book a guide, the official minimum price, and a route to walk the medina alone.'+z[2],c)
b=b[:i]+c+'\n        '+b[i:]
open('blog.html','w',encoding='utf8',newline='').write(b.replace('\n',nl))
m=rd('sitemap.xml');o='  <url><loc>https://moroccotourshub.com/blog/morocco-in-june.html</loc><lastmod>2026-12-28</lastmod><changefreq>weekly</changefreq><priority>0.6</priority></url>'
assert m.count(o)==1;ml='\r\n' if '\r\n' in m else '\n'
open('sitemap.xml','w',encoding='utf8',newline='').write(m.replace(o,o+ml+o.replace('blog/morocco-in-june.html',F)))
# links in, one sentence each
def link(f,o,n):
    t=rd(f);assert t.count(o)==1,(f,o,t.count(o));open(f,'w',encoding='utf8',newline='').write(t.replace(o,n))
link(FH0,'unless you ask for a shop.','unless you ask for a shop. Not sure yet? Read <a href="../'+F+'">who needs a guide in Fes</a> and who does not.')
link(BT,'A guide should tell you before you start if there are shops on the route.','A guide should tell you before you start if there are shops on the route. We compare walking alone and hiring help in <a href="../'+F+'">do you need a guide in Fes</a>.')
link(SF,'A real guide carries an official badge.','A real guide carries an official badge. See <a href="../'+F+'">who needs a guide in Fes</a>, and the normal price.')
