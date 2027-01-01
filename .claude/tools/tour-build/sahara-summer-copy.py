# Sahara desert in July and August (NEW post), 2027-01-01. Shell: Rabat to the Sahara. Run once, never again.
# Usage, from the project root: python .claude/tools/tour-build/sahara-summer-copy.py --len (lengths only), then without --len (build)
import re,json,os,sys
from PIL import Image
F='blog/sahara-desert-in-july-and-august.html';SRC='blog/rabat-to-sahara-desert.html'
U='https://moroccotourshub.com/';url=U+F;I='assets/images/'
HERO='sahara-desert-in-july-and-august-hero.webp';HW,HH=1500,1000
HALT='Pale sand dunes with a few shrubs under a hazy sky, Sahara desert in July and August'
TITLE='Sahara Desert in July and August: Heat by the Hour'
H1='Sahara Desert in July and August'
DESC='Merzouga averages 42 °C in July and 39 °C in late August. See the heat hour by hour, who can do one night in a camp, and who should choose the coast.'
LC='tours/merzouga-luxury-desert-camp.html';D4='tours/4-day-marrakech-to-merzouga-desert-tour.html';EA='tours/4-day-marrakech-essaouira-agadir-tour.html'
CO='tours/7-day-coastal-morocco-tour-from-marrakech.html';NO='tours/7-day-northern-morocco-tour.html';AG='tours/agafay-desert-camp-overnight.html'
IF='tours/fes-middle-atlas-ifrane-azrou-day-trip.html';AT='tours/marrakech-atlas-mountains-day-trip.html'
BT='blog/best-time-to-visit-sahara-desert.html';HC='blog/merzouga-hotel-or-camp.html';EC='blog/morocco-solar-eclipse-2027.html';JU='blog/morocco-in-june.html'
TOC=[]
a=lambda u,t:f'<a href="../{u}">{t}</a>'
def h2(i,t):TOC.append((i,t));return f'<h2 class="article__h2" id="{i}">{t}</h2>'
p=lambda t:f'<p>{t}</p>'
UL=lambda *l:'<ul class="article__ul">'+''.join(f'<li>{z}</li>' for z in l)+'</ul>'
note=lambda b,t:f'<div class="note-callout" role="note"><svg aria-hidden="true" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="9"/><path d="M12 11v5M12 8h.01"/></svg><div><b>{b}</b><p>{t}</p></div></div>'
def T(head,rows):
    return '<div class="dt-acc-wrap"><table class="dt-acc sdh-table mz-months wk-table"><thead><tr>'+''.join(f'<th scope="col">{z}</th>' for z in head)+'</tr></thead><tbody>'+''.join(f'<tr><th scope="row">{r[0]}</th>'+''.join(f'<td>{z}</td>' for z in r[1:])+'</tr>' for r in rows)+'</tbody></table></div>'
fig=lambda n,alt:f'<figure class="article__fig"><img src="/{I}{n}" alt="{alt}" width="900" height="600" loading="lazy"></figure>'
X=lambda u,t:f'<a href="{u}" target="_blank" rel="noopener">{t}</a>'
B=[
p('For most people, the Sahara is too hot in July and August. Merzouga averages 42 °C in July. One night can still work if you handle heat well, sleep with air conditioning and go out at sunrise.'),
p('Can you choose your dates? Come after 20 August. And ride your camel in the morning, not in the evening. In July, sunrise is about 13 degrees cooler than the usual sunset ride.'),
h2('too-hot','Is the Sahara Too Hot in July and August?'),
p('Yes, between about 09:00 and 21:00. But the two months are not equal. July and early August are the same. The real change comes in the last ten days of August:'),
T(['Merzouga','Average day / night','Days of 40 °C or more','Our advice'],[
['1 to 10 July','42 / 28 °C','About 9 in 10','Coast or mountains'],
['11 to 20 July','42 / 28 °C','About 9 in 10','Coast or mountains'],
['21 to 31 July','42 / 29 °C','Almost every day','Coast or mountains'],
['1 to 10 August','42 / 28 °C','About 9 in 10','Coast or mountains'],
['11 to 20 August','41 / 27 °C','About 3 in 4','One night, only if you love heat'],
['21 to 31 August','39 / 27 °C','About 1 in 2','One night, with air conditioning']]),
p('These are averages for 2016 to 2025, from '+X('https://open-meteo.com/en/docs/historical-weather-api','Open-Meteo weather data')+'. A bad day is hotter. In most of these summers, the hottest day reached 44 °C or more.'),
p('If July is your only month and the dunes are your dream, you can still go. Keep it to one night, and follow the plan below.'),
h2('hour-by-hour','How Hot Is Merzouga, Hour by Hour'),
p('You have about three good hours a day, from first light to breakfast. These are average temperatures outside, in the shade:'),
T(['Time','Mid-July','Late August','What to do'],[
['06:00','28 °C','27 °C','On the dunes, or on a camel'],
['08:00','33 °C','30 °C','Breakfast. Leave the sand now'],
['10:00','37 °C','35 °C','In the car, or in a cool room'],
['12:00','40 °C','38 °C','Lunch indoors'],
['16:00','42 °C','39 °C','Pool or nap. The hottest hours'],
['18:00','41 °C','38 °C','Still too hot for a long ride'],
['20:00','39 °C','36 °C','A short walk, then dinner outside'],
['22:00','36 °C','34 °C','Stars, then a cooled room'],
['02:00','32 °C','30 °C','Sleep. A tent without cooling is hard']]),
p('The sand is much hotter than the air in the afternoon. Wear closed shoes, even for a few steps from the car.'),
h2('camel-ride','Sunrise or Sunset Camel Ride in Summer'),
p('Choose sunrise. Everybody asks for the sunset, and in spring we agree. But in summer our evening camels leave at 18:00, and at that hour July is still at 41 °C.'),
p('So turn the plan around. Go to the camp by 4×4 at the end of the day, and watch the sunset from a dune close to your tent. Then come back by camel at sunrise. Ask us for this when you book.'),
T(['Date','Sunrise','Sunset','Wake up at about'],[
['1 July','05:15','19:24','04:30'],
['15 July','05:22','19:21','04:35'],
['1 August','05:33','19:11','04:50'],
['15 August','05:42','18:58','05:00'],
['31 August','05:52','18:39','05:10']]),
p('The morning is better for the camels too. They rest in the shade in the hot hours, and so should you.'),
h2('camp-or-hotel','Desert Camp or Hotel in July and August'),
p('A hotel is the safer choice. It has thick walls, and the good ones have a pool and air conditioning all day. You do not lose the dunes, because many hotels stand next to them.'),
p('A camp is possible if the tent is cooled. Our '+a(LC,'luxury camp in Merzouga')+' has air conditioning at night, from €150 per person. We confirm it in writing before you pay, with any extra cost.'),
p('Some camps close for a part of the summer, so the choice is smaller. With any camp, ask these four questions:'),
UL('Is the camp open on my date?','Is the air conditioning inside my tent, and does it run all night?','Does it cost extra?','Can I change to a hotel if the forecast is very bad?'),
p('Would you prefer a hotel on your tour with us? Tell us when you ask for a price. We can plan it on request, and you see the price before you book.'),
fig('merzouga-desert-camp-summer-from-above-fig.webp','Desert camp near Merzouga seen from above, with white tents between orange dunes and no shade around them'),
h2('drive','The Drive to Merzouga in Summer'),
p('The long road is the easy part in summer. You cross the hottest hours in a car with air conditioning. The stops need more care than the kilometres:'),
UL('<strong>Sleep in the Dades Valley on the way.</strong> Summer nights there are about 20 to 22 °C. In Merzouga they are 27 to 29 °C.',
'<strong>See Aït Ben Haddou in the morning.</strong> The climb to the top has very little shade. Ouarzazate, close by, averages 39 °C in July.',
'<strong>Keep the Todra Gorge for midday.</strong> The high walls give shade when the rest of the road has none.'),
p('Our '+a(D4,'4-day tour from Marrakech to Merzouga')+' follows this order, from €485 per person. You sleep in the Dades first, and you reach the dunes late on the second day.'),
p('With less time, do not try it in summer. Two days on the road for one hot night is a bad exchange. Sleep in the '+a(AG,'Agafay desert near Marrakech')+' instead, in a camp with a pool. Agafay is stony hills, not dunes.'),
h2('who-should-not-go','Who Should Not Go to the Sahara in Summer'),
p('Please do not plan a July or August night in the dunes if one of these is true for you:'),
UL('You travel with a baby or a small child.','You are over 65, or your parents are.','You have heart, lung or kidney disease, or diabetes.','You take medicine every day, and you have not asked your doctor about heat.','You already sleep badly on a hot night at home.'),
p('Older people, babies, children and people with these illnesses are at higher risk, says the '+X('https://www.who.int/news-room/fact-sheets/detail/climate-change-heat-and-health','World Health Organization')+'. For them, we suggest the coast now and the desert another year.'),
p('Everybody else should plan to drink 2 to 3 litres of water a day, in small amounts. If you feel dizzy or sick, or have a headache, stop and cool down. The '+X('https://www.nhs.uk/conditions/heat-exhaustion-heatstroke/','NHS heat page')+' says when to get help.'),
note('What if extreme heat is forecast?','We can change the plan before you leave: a hotel in place of the camp, and a 4×4 in place of the camel. You can also cancel free of charge up to 24 hours before the tour.'),
h2('where-instead','Where to Go Instead in July and August'),
p('Go to the Atlantic. Essaouira averages 25 to 27 °C in these months, about 15 degrees less than Merzouga. Here are the places we would choose, with their average days:'),
T(['Place','July and August','Best for','Our trip'],[
['Essaouira and Agadir','25 to 28 °C','Beach, fish, blue boats',a(EA,'4-day tour')+', from €485'],
['The whole coast','25 to 28 °C','One week by the sea',a(CO,'7-day coast tour')+', from €920'],
['Chefchaouen and the north','32 to 35 °C','Blue streets, early and late',a(NO,'7-day north tour')+', from €920'],
['Imlil, High Atlas','29 to 31 °C','Villages and walks',a(AT,'Day trip from Marrakech')],
['Ifrane, Middle Atlas','30 to 32 °C','Cedar forest, cooler air',a(IF,'Day trip from Fes')]]),
p('Essaouira is windy in summer, so it is better for walking and surfing than for lying on the sand. For a calm beach, choose Agadir or Taghazout.'),
fig('taghazout-beach-instead-of-sahara-in-august-fig.webp','Blue fishing boats and parasols on Taghazout beach, a cooler choice than the Sahara in August'),
p('Can you move the trip by some weeks? Late September and October change everything. See the '+a(BT,'best time to visit the Sahara desert')+', month by month.'),
h2('dates-2027','July and August 2027: Eclipse and Holidays'),
p('On Monday 2 August 2027, the moon covers about 86% of the sun in Merzouga. It starts at 07:40, and the maximum is at 08:48. You need eclipse glasses the whole time.'),
p('The total eclipse is only in the far north of Morocco. If you travel for it, do not go to the desert. Read our '+a(EC,'guide to the 2027 solar eclipse in Morocco')+' first.'),
p('Public holidays fall on 30 July and on 14, 20 and 21 August. Moroccan families also go to the sea in August. Book the coast early. The desert is in its low season.'),
]
FAQ=[
('Are there insects or scorpions in summer?','You may see flies and beetles near the lights at dinner. Scorpions live in the desert too. Use a torch at night and shake your shoes in the morning.'),
('Are there sandstorms in July and August?','Spring is the main season for them. Summer afternoons can still be windy, with sand in the air. It is one more reason to go out early.'),
('What should I wear in the dunes in summer?','Loose, light cotton with long sleeves, a hat or a scarf, and closed shoes. Leave the thick jacket at home. You need it from November to March.'),
('Is Zagora or Erg Chigaga cooler than Merzouga?','No. Zagora is about the same, and M’Hamid, the gate to Erg Chigaga, is a little hotter. Many camps at Erg Chigaga also close in summer.'),
('Is early September better than late August?','A little. The September average is 35 °C by day and 22 °C at night, and the second half is the better part.'),
]
FH,FI='Sahara Desert in Summer FAQ','sahara-summer-faq'
if '--len' in sys.argv:
    for z in re.findall(r'<(?:p|li|td)>(.*?)</(?:p|li|td)>',''.join(B)):
        t=re.sub('<[^>]+>','',z)
        if len(t)>185:print(len(t),t[:70])
    for q,z in FAQ:
        if len(z)>150:print('faq',len(z),q)
    print(len(TITLE),len(DESC));sys.exit()
faq=f'<section class="card faq" style="margin-top:36px">\n        <h2 class="sec-title" id="{FI}"><span class="bar"></span> {FH}</h2>\n        '+''.join(f'<details><summary>{q}<span class="plus"></span></summary><p>{z}</p></details>' for q,z in FAQ)+'\n      </section>'
TOC.append((FI,FH))
assert not os.path.exists(F),'already built'
rd=lambda f:open(f,encoding='utf8',newline='').read()
s=rd(SRC).replace('\r\n','\n')
OH=re.search(r'<div class="page-hero__bg"><img src="/assets/images/([^"]+)"',s)[1]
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
asd=asd.replace(uls[0],rel(uls[0],[(LC,'Merzouga Luxury Desert Camp'),(D4,'4-Day Marrakech to Merzouga Tour'),(EA,'4-Day Essaouira and Agadir Tour')]))
asd=asd.replace(uls[1],rel(uls[1],[(BT,'Best Time to Visit the Sahara'),(HC,'Merzouga: Hotel or Camp'),(JU,'Morocco in June')]))
sub(r'<aside>.*?</aside>',lambda k:asd,re.S)
sub(r'(<div class="page-hero__bg">)<img [^>]*>',lambda k:k[1]+f'<img src="/{I}{HERO}" alt="{HALT}" width="{HW}" height="{HH}" loading="eager" fetchpriority="high">')
sub(r'<h1>.*?</h1>',f'<h1>{H1}</h1>')
sub(r'(<h2 id="hcta-title">).*?(</h2>)',lambda k:k[1]+'Plan Your Summer Trip to Morocco'+k[2])
sub(r'(<p class="hcta__sub">).*?(</p>)',lambda k:k[1]+'Send us your dates and who travels with you. We tell you if the desert works, or which cooler route fits better.'+k[2],re.S)
i=s.index('</head>');head,body=s[:i],s[i:]
old=json.loads(next(z for z in re.findall(r'<script type="application/ld\+json">(.*?)</script>',head,re.S) if '"BlogPosting"' in z))
ot=re.search(r'<title>(.*?)</title>',head)[1];od=re.search(r'<meta name="description" content="([^"]*)"',head)[1]
head=head.replace(f'<title>{ot}</title>',f'<title>{TITLE}</title>').replace(f'content="{ot}"',f'content="{TITLE}"').replace(f'content="{od}"',f'content="{DESC}"')
head=re.sub(r'(<meta name="keywords" content=")[^"]*',lambda z:z[1]+'sahara desert in july, sahara desert in august, how hot is the sahara desert in august, merzouga in august, sahara desert in summer, morocco in july and august',head)
head=re.sub(r'<script type="application/ld\+json">\{"@context":"https://schema.org","@type":"(BlogPosting|BreadcrumbList|FAQPage)".*?</script>\n?','',head,flags=re.S)
old.update(headline=H1,description=DESC,image=U+I+HERO,datePublished='2027-01-01',mainEntityOfPage=url);old.pop('dateModified',None)
bc={"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":k+1,"name":n,"item":z} for k,(n,z) in enumerate([("Home",U),("Blog",U+"blog.html"),(H1,url)])]}
fq={"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":z}} for q,z in FAQ]}
head=head.rstrip()+'\n'+'\n'.join('<script type="application/ld+json">'+json.dumps(d,ensure_ascii=False,separators=(',',':'))+'</script>' for d in(old,bc,fq))+'\n'
head=head.replace(SRC,F).replace(OH,HERO)
head=re.sub(r'(<meta property="og:image" content=")[^"]*',lambda z:z[1]+U+I+HERO,head)
s=head+body
# blog list and sitemap: prepared before anything is written
b=rd('blog.html');nl='\r\n' if '\r\n' in b else '\n';b=b.replace('\r\n','\n')
def r1(o,n):
    global b
    assert b.count(o)==1,(o,b.count(o));b=b.replace(o,n)
r1('numberOfItems":84','numberOfItems":85');r1('These 84 guides','These 85 guides');r1('All articles</span><b>84</b>','All articles</span><b>85</b>');r1('Sahara Desert</span><b>17</b>','Sahara Desert</span><b>18</b>');r1('Search 84 articles','Search 85 articles')
li=re.search(r'\{[^{}]*"position":84,[^{}]*\}',b)[0]
r1(li,li+','+json.dumps({"@type":"ListItem","position":85,"name":H1,"url":url},ensure_ascii=False,separators=(',',':')))
k=b.index('id="sahara-desert-list">');i=b.index('<li>',k);j=b.index('</li>',i)+5
c=b[i:j]
c=re.sub(r'href="[^"]*"',f'href="{F}"',c,count=1)
c=re.sub(r'<img [^>]*>',f'<img src="/{I}{HERO}" alt="{H1}" width="{HW}" height="{HH}" loading="lazy">',c,count=1)
c=re.sub(r'(<h3 class="htour__title">).*?(</h3>)',lambda z:z[1]+H1+z[2],c)
c=re.sub(r'(<p class="htour__desc">).*?(</p>)',lambda z:z[1]+'The heat hour by hour, camp or hotel, the better days in August, and where to go instead.'+z[2],c)
b=b[:i]+c+'\n        '+b[i:]
m=rd('sitemap.xml');o='  <url><loc>https://moroccotourshub.com/'+SRC+'</loc><lastmod>2026-12-31</lastmod><changefreq>weekly</changefreq><priority>0.6</priority></url>'
assert m.count(o)==1;ml='\r\n' if '\r\n' in m else '\n'
m=m.replace(o,o+ml+o.replace(SRC,F).replace('2026-12-31','2027-01-01'))
def box(src,dst,b,w,h,q):
    im=Image.open(I+src).convert('RGB').crop(b).resize((w,h),Image.LANCZOS);im.save(I+dst,'WEBP',quality=q,method=6);print(dst,os.path.getsize(I+dst)//1024,'KB')
box('moroccan-desert-dunes-shrubs-banner.webp',HERO,(0,0,1400,933),HW,HH,80)
box('luxury-camp-aerial.webp','merzouga-desert-camp-summer-from-above-fig.webp',(900,700,3000,2100),900,600,70)
box('taghazout-blue-boats-beach.webp','taghazout-beach-instead-of-sahara-in-august-fig.webp',(150,100,1500,1000),900,600,74)
w=lambda f,t:open(f,'w',encoding='utf8',newline='').write(t)
w(F,s);w('blog.html',b.replace('\n',nl));w('sitemap.xml',m)
print('left:',re.findall(r'.{30}(?:Rabat|Errachidia|flight).{30}',s[s.index('<h1>'):s.index('</article>')])[:8],re.findall(r'.{20}rabat-to-sahara.{20}',s)[:5])
