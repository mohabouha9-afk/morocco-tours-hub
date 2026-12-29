# Marrakech to Fes: train or desert (NEW post), 2026-12-29. Shell: the Sahara worth it post. Run once, never again. Arg 1: the downloaded hero jpg.
import re,json,os,sys
from PIL import Image
F='blog/marrakech-to-fes-train-or-desert.html';SRC='blog/is-the-sahara-desert-worth-it.html'
U='https://moroccotourshub.com/';url=U+F;I='assets/images/'
HERO='dades-valley-road-boumalne-hero.webp';OH='merzouga-dunes-evening-light-hero.webp'
HALT='Road through the Dades Valley on the desert route from Marrakech to Fes'
TITLE='Marrakech to Fes: Train or Desert Route? Time and Cost'
H1='Marrakech to Fes: Train or Desert Route?'
DESC='The train from Marrakech to Fes takes about 7 hours and costs about 260 MAD. The desert route takes 3 to 5 days. Compare hours, price and luggage.'
T3='tours/3-day-marrakech-to-fes-desert-tour.html';T4='tours/4-day-marrakech-to-fes-desert-tour-via-merzouga.html';T5='tours/5-day-marrakech-to-fes-sahara-desert-tour.html'
R3='tours/3-day-fes-to-marrakech-desert-tour.html'
GA='blog/how-to-get-around-morocco.html';SW=SRC;FS='destinations/fes.html';PD='blog/private-driver-in-morocco.html'
ON='https://www.oncf-voyages.ma/';OC=ON+'media/static/en/images/Conditions-Generales-de-Vente-16.12.25-VF.pdf'
TOC=[]
a=lambda u,t:f'<a href="../{u}">{t}</a>'
x=lambda u,t:f'<a href="{u}" target="_blank" rel="noopener">{t}</a>'
def h2(i,t):TOC.append((i,t));return f'<h2 class="article__h2" id="{i}">{t}</h2>'
p=lambda t:f'<p>{t}</p>'
UL=lambda *l:'<ul class="article__ul">'+''.join(f'<li>{z}</li>' for z in l)+'</ul>'
def T(head,rows):
    return '<div class="dt-acc-wrap"><table class="dt-acc sdh-table mz-months wk-table"><thead><tr>'+''.join(f'<th scope="col">{z}</th>' for z in head)+'</tr></thead><tbody>'+''.join(f'<tr><th scope="row">{r[0]}</th>'+''.join(f'<td>{z}</td>' for z in r[1:])+'</tr>' for r in rows)+'</tbody></table></div>'
fig=lambda n,alt:f'<figure class="article__fig"><img src="/{I}{n}" alt="{alt}" width="900" height="600" loading="lazy"></figure>'
B=[
p('From Marrakech to Fes, take the train if you only need to arrive. It is direct and takes about 7 hours. Take the desert route if you have three free days and want to sleep at the dunes.'),
p('The train is one day of transport. The desert route is a three-day trip that ends in Fes. On our tours you reach your riad there at about 19:00 on the last day.'),
h2('compared','Marrakech to Fes: Train and Desert Compared'),
p('Look at the days first, then at the price. The desert price also pays for your nights, breakfasts and dinners.'),
T(['Compare','Train','Desert, 3 days','Desert, 4 days'],[
['Time','About 7 h','3 days, 2 nights','4 days, 3 nights'],
['By car','None','19–22 h in all','19–22 h in all'],
['Price each','About 260 MAD (€24)','From €340','From €485'],
['Beds, dinners','Not included','Included','Included'],
['You see','Farmland and cities','Atlas, gorge, dunes','The same, plus a full desert day']]),
p('The train price is for second class, seen in November 2026. First class was 350 MAD. Our tour prices are per person for two people in 3★ hotels. They go down when your group is bigger.'),
h2('your-days','Which One Fits Your Days in Morocco?'),
p('Count only full days. Leave out the day you land and the day you fly home.'),
T(['Full days','Our advice','Why'],[
['Up to 4','Neither: stay in one city','The train alone takes one of your days'],
['5 or 6','The train','Two days or more in each city, and one day to travel'],
['7 to 9','Desert, 3 days','Two days in Marrakech and two or more in Fes'],
['10 or more','Desert, 4 days','A whole day at the dunes with almost no driving']]),
p('With 5 or 6 days, some people want the dunes more than Fes. Then go to the desert and leave Fes for next time. We explain that choice in '+a(SW,'is the Sahara worth it')+'.'),
p('Do not book flights in and out of Marrakech before you choose. You would have to come back from Fes, and you lose another day. Look for a flight home from Fes first.'),
h2('by-train','Marrakech to Fes by Train'),
p('Take a morning train. There is about one an hour, and one that leaves around 08:30 reaches Fes around 15:30. You find your riad in daylight, which matters in the medina.'),
fig('marrakech-train-station-front-fig.webp','Front of Marrakech train station, where the direct train to Fes leaves'),
UL('<strong>Choose first class.</strong> It costs about 90 MAD more for 7 hours. Travellers complain of full second-class cars.',
'<strong>Buy it a few days before.</strong> First class can sell out. If the '+x(ON,'ONCF website')+' refuses your card, buy at the station.',
'<strong>Bring food and water.</strong> A morning train keeps you on board through lunch.',
'<strong>Keep the evening free.</strong> Rail works around Casablanca are planned until the end of 2027, and trains can be late.'),
p('In Fes, take a red petit taxi from the station to the medina gate nearest your riad. Cars cannot go further, so ask the riad to send someone to meet you there.'),
p('Times and fares change with the works. Check your date with ONCF the week before. For other routes, see '+a(GA,'how to get around Morocco')+'.'),
h2('by-desert','Marrakech to Fes through the Desert, Day by Day'),
p('You cover about 1,060 km in three days. This is our '+a(T3,'3-day tour from Marrakech to Fes')+', with the hours in the car:'),
T(['Day','Road','What you do'],[
['Day 1','6–7 h','Tizi n’Tichka pass, Aït Ben Haddou, night in Dades'],
['Day 2','5–6 h','Todra Gorge, camel ride, night in a desert camp'],
['Day 3','8–9 h','Sunrise, Ziz Valley, Midelt, cedar forest, Fes']]),
fig('merzouga-paved-road-dunes-fig.webp','Paved road beside the high dunes in Merzouga, on the way from Marrakech to Fes'),
p('Day three is the one to think about. It is about 465 km. We cut it with a stop above the Ziz palms, lunch in Midelt, the monkeys near Azrou and a last break in Ifrane.'),
p('If 9 hours is too much, sleep in Midelt or Ifrane and reach Fes the next day. Ask for it before you book, because it adds a hotel night.'),
p('With one more day, the '+a(T4,'4-day tour')+' adds a full day in Merzouga. The '+a(T5,'5-day tour')+', from €630, also gives you a guided day in the Fes medina.'),
h2('luggage','What to Do with Your Suitcases'),
p('On the desert route, your suitcase stays in our car from Marrakech to Fes. For the night in the camp you take one small bag. You do not need to leave anything in Marrakech.'),
p('On the train, you carry and place your bags yourself. The '+x(OC,'ONCF rules')+' allow pieces up to 120 × 60 × 40 cm, free of charge. Space is limited, so be early on the platform.'),
p('If you travel with several big cases or small children, this can decide it. A driver takes the bags from your door. On the train, two medium cases are easier than one huge one.'),
h2('not-the-desert','When the Desert Route Is the Wrong Choice'),
p('We sell this route, and it does not suit everyone. Take the train if one of these is you:'),
UL('<strong>You have only two days.</strong> The dunes are too far to enjoy on the way. Give both days to Fes.',
'<strong>You get carsick.</strong> The Tichka pass has many bends. If the front seat and more stops do not help you, go by rail.',
'<strong>You have a fixed date in Fes.</strong> In winter, snow can close the road between Midelt and Azrou for a short time. Add a free day, or take the train.',
'<strong>You want to rest.</strong> Three days with early starts are not a rest. Spend them in one good riad.'),
fig('ifrane-house-snow-fig.webp','House with a steep roof in the snow in Ifrane, on the winter road to Fes'),
h2('other-ways','Flying, Bus or a Private Car'),
UL('<strong>Flying:</strong> Ryanair sells direct flights of about one hour, but not every day. With the two airports, it still takes about half a day.',
'<strong>Bus:</strong> it takes about 8 to 9 hours, more than the train. Keep it for days when the trains are full.',
'<strong>Private car:</strong> the direct road is about 530 km and takes 6 to 7 hours. It makes sense for a family with many bags. See '+a(PD,'what a private driver costs')+'.'),
p('For one direct day, we would take the train. A car is worth its price when you use it to stop on the way, and the desert route is made of stops.'),
]
FAQ=[
('Do I have to change trains in Casablanca?','No. The Al Atlas trains go from Marrakech to Fes without a change. They stop in Casablanca, Rabat and Meknes on the way. Look for “direct” when you buy.'),
('What time is the last train from Marrakech to Fes?','In the late afternoon, about 17:35 in November 2026. It arrives after midnight, so we do not advise it. Check your date with ONCF.'),
('Can I do the desert route from Fes to Marrakech?','Yes, the road works in both directions. Our <a href="../'+R3+'">3-day tour from Fes</a> has the dunes on the first night and ends in Marrakech.'),
('Can I go by desert and come back by train?','Yes, it is a good plan if you must fly from Marrakech. Go by desert first. Sleep in Fes, then take a morning train back.'),
('Can I fly from Fes on the evening the tour ends?','No. We arrive at about 19:00, and later if there is snow or traffic. Book your flight for the next day.'),
]
strip=lambda t:re.sub(r'<[^>]+>','',t)
FH,FI='FAQ: Marrakech to Fes','marrakech-fes-faq'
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
sub(r'<article class="detail__main article">.*?</article>',lambda m:art,re.S)
asd=re.search(r'<aside>.*?</aside>',s,re.S)[0]
asd=re.sub(r'(<nav class="article__toc">).*?(</nav>)',lambda k:k[1]+''.join(f'<a href="#{i}">{t}</a>' for i,t in TOC)+k[2],asd,flags=re.S)
uls=re.findall(r'<ul class="article__related">.*?</ul>',asd,re.S);assert len(uls)==2
def rel(old,items):
    ic=re.search(r'<svg.*?</svg>',old,re.S)[0]
    return '<ul class="article__related">'+''.join(f'<li><a href="../{u}">{ic}<span>{t}</span></a></li>' for u,t in items)+'</ul>'
asd=asd.replace(uls[0],rel(uls[0],[(T3,'3-Day Marrakech to Fes Desert Tour'),(T4,'4-Day Marrakech to Fes Desert Tour'),(T5,'5-Day Marrakech to Fes Desert Tour')]))
asd=asd.replace(uls[1],rel(uls[1],[(GA,'How to Get Around Morocco'),(SW,'Is the Sahara Desert Worth It?'),(FS,'Fes Travel Guide')]))
sub(r'<aside>.*?</aside>',lambda k:asd,re.S)
sub(r'(<div class="page-hero__bg">)<img [^>]*>',lambda k:k[1]+f'<img src="/{I}{HERO}" alt="{HALT}" width="1500" height="1000" loading="eager" fetchpriority="high">')
sub(r'<span>Desert</span></nav>','<span>Travel Tips</span></nav>')
sub(r'<span class="article__cat">Desert</span>','<span class="article__cat">Travel Tips</span>')
sub(r'<h1>.*?</h1>',f'<h1>{H1}</h1>')
sub(r'(<h2 id="hcta-title">).*?(</h2>)',lambda k:k[1]+'Plan Your Route from Marrakech to Fes'+k[2])
sub(r'(<p class="hcta__sub">).*?(</p>)',lambda k:k[1]+'Send us your dates and your flights. We tell you if the desert route fits, or if the train is the better choice for you.'+k[2],re.S)
i=s.index('</head>');head,body=s[:i],s[i:]
old=json.loads(next(z for z in re.findall(r'<script type="application/ld\+json">(.*?)</script>',head,re.S) if '"BlogPosting"' in z))
ot=re.search(r'<title>(.*?)</title>',head)[1];od=re.search(r'<meta name="description" content="([^"]*)"',head)[1]
head=head.replace(f'<title>{ot}</title>',f'<title>{TITLE}</title>').replace(f'content="{ot}"',f'content="{TITLE}"').replace(f'content="{od}"',f'content="{DESC}"')
head=re.sub(r'(<meta name="keywords" content=")[^"]*',lambda z:z[1]+'marrakech to fes train or desert, marrakech to fes train, marrakech to fes desert route, how to get from marrakech to fes, marrakech to fes 3 days',head)
head=re.sub(r'<script type="application/ld\+json">\{"@context":"https://schema.org","@type":"(BlogPosting|BreadcrumbList|FAQPage)".*?</script>\n?','',head,flags=re.S)
old.update(headline=H1,description=DESC,image=U+I+HERO,datePublished='2026-12-29',mainEntityOfPage=url);old.pop('dateModified',None)
bc={"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":k+1,"name":n,"item":z} for k,(n,z) in enumerate([("Home",U),("Blog",U+"blog.html"),(H1,url)])]}
fq={"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":strip(z)}} for q,z in FAQ]}
head=head.rstrip()+'\n'+'\n'.join('<script type="application/ld+json">'+json.dumps(d,ensure_ascii=False,separators=(',',':'))+'</script>' for d in(old,bc,fq))+'\n'
head=head.replace(SRC,F).replace(OH,HERO)
s=head+body
# blog list, sitemap and links in: prepared before anything is written
b=rd('blog.html');nl='\r\n' if '\r\n' in b else '\n';b=b.replace('\r\n','\n')
def r1(o,n):
    global b
    assert b.count(o)==1,(o,b.count(o));b=b.replace(o,n)
r1('numberOfItems":71','numberOfItems":72');r1('These 71 guides','These 72 guides');r1('All articles</span><b>71</b>','All articles</span><b>72</b>');r1('Planning &amp; Practical</span><b>13</b>','Planning &amp; Practical</span><b>14</b>');r1('Search 71 articles','Search 72 articles')
li=re.search(r'\{[^{}]*"position":71,[^{}]*\}',b)[0]
nw=li.replace('"position":71','"position":72').replace('Is the Sahara Desert Worth It?',H1).replace(SRC,F);assert F in nw and H1 in nw
r1(li,li+','+nw)
k=b.index('id="planning-list"');i=b.index('<li>',k);j=b.index('</li>',i)+5
c=b[i:j]
c=re.sub(r'href="[^"]*"',f'href="{F}"',c,count=1)
c=re.sub(r'<img [^>]*>',f'<img src="/{I}{HERO}" alt="{H1}" width="1500" height="1000" loading="lazy">',c,count=1)
c=re.sub(r'(<h3 class="htour__title">).*?(</h3>)',lambda z:z[1]+H1+z[2],c)
c=re.sub(r'(<p class="htour__desc">).*?(</p>)',lambda z:z[1]+'Hours, price and luggage side by side, and which one fits the days you have.'+z[2],c)
b=b[:i]+c+'\n        '+b[i:]
out={}
m=rd('sitemap.xml');o='  <url><loc>'+U+SRC+'</loc><lastmod>2026-12-29</lastmod><changefreq>weekly</changefreq><priority>0.6</priority></url>'
assert m.count(o)==1;ml='\r\n' if '\r\n' in m else '\n'
out['sitemap.xml']=m.replace(o,o+ml+o.replace(SRC,F))
def link(f,o,n):
    t=out.get(f) or rd(f);assert t.count(o)==1,(f,t.count(o),o[:40]);out[f]=t.replace(o,n)
link(GA,'You sit there for 6 to 7 hours, so we would pay it.</p>','You sit there for 6 to 7 hours, so we would pay it. If you have three free days, compare <a href="marrakech-to-fes-train-or-desert.html">the train and the desert route</a> first.</p>')
link(SW,'Fly home from Fes, and you never repeat the same road.</p>','Fly home from Fes, and you never repeat the same road. No time for that? See <a href="marrakech-to-fes-train-or-desert.html">the train to Fes</a>.</p>')
link(FS,'<a class="sdh-link" href="../'+T3+'">3 days from Marrakech</a></p>','<a class="sdh-link" href="../'+T3+'">3 days from Marrakech</a><a class="sdh-link" href="../'+F+'">Train or desert?</a></p>')
link(T3,'choose the <a href="4-day-marrakech-to-fes-desert-tour-via-merzouga.html">4-day tour</a>.</p>','choose the <a href="4-day-marrakech-to-fes-desert-tour-via-merzouga.html">4-day tour</a>. With fewer than three, compare <a href="../'+F+'">the train</a>.</p>')
link(T3,'If you can add one, choose the 4-day tour."','If you can add one, choose the 4-day tour. With fewer than three, compare the train."')
def crop(src,dst,w,h,q):
    im=Image.open(src).convert('RGB');W,H=im.size;nh=min(H,int(W/1.5));nw=min(W,int(nh*1.5));t=(H-nh)//2;l=(W-nw)//2
    im.crop((l,t,l+nw,t+nh)).resize((w,h),Image.LANCZOS).save(I+dst,'WEBP',quality=q,method=6);print(dst,os.path.getsize(I+dst)//1024,'KB')
crop(sys.argv[1],HERO,1500,1000,66)
crop(I+'marrakech-train-station-hero.webp','marrakech-train-station-front-fig.webp',900,600,74)
w=lambda f,t:open(f,'w',encoding='utf8',newline='').write(t)
w(F,s);w('blog.html',b.replace('\n',nl))
for f,t in out.items():w(f,t)
print(len(TITLE),len(DESC),'old name left:',re.findall(r'.{30}worth-it.{20}',s))
