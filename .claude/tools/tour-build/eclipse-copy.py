# Morocco solar eclipse 2027 (NEW post), 2026-12-28. Takes the June post as shell. Run once, never again.
import re,json,os
from PIL import Image
F='blog/morocco-solar-eclipse-2027.html';SRC='blog/morocco-in-june.html'
U='https://moroccotourshub.com/';url=U+F;I='assets/images/'
HERO='tetouan-white-town-eclipse-2027-hero.webp';HW,HH=1430,953
HALT='White houses of Tetouan under a clear sky, inside the path of the Morocco solar eclipse 2027'
TITLE='Morocco Solar Eclipse 2027: Best Towns, Times and Cloud'
H1='Morocco Solar Eclipse 2027: Where to Watch It'
DESC='On 2 August 2027 the eclipse is total in Tangier from 08:44 and in Chefchaouen from 08:45. Compare times, cloud odds and drive times for eight towns.'
T5='tours/5-day-tangier-chefchaouen-fes-tour.html';N7='tours/7-day-northern-morocco-tour.html';F4='tours/4-day-fes-to-tangier-via-chefchaouen.html';M7='tours/7-day-marrakech-to-tangier-tour.html'
TT='blog/best-things-to-do-in-tangier.html';CC='blog/best-things-to-do-in-chefchaouen.html';BM='blog/best-time-to-visit-morocco.html';GA='blog/how-to-get-around-morocco.html';TG='destinations/tangier.html';CH='destinations/chefchaouen.html'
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
p('The Morocco solar eclipse of 2027 is on Monday 2 August, in the morning. Tangier gets 4 minutes 50 seconds of darkness from 08:44. Chefchaouen gets 4 minutes 13 seconds and a better chance of clear sky.',
  'Four of our northern tours already sleep in Chefchaouen at the right moment, if you start on the right day. The dates are in the last table.'),
h2('time','What Time Is the 2027 Eclipse in Morocco?'),
p('The Moon starts to cover the Sun at about 07:40. The sky goes dark between 08:44 and 08:51, depending on the town. By 10:03 it is over everywhere in the north.'),
T(['Town','Total eclipse','It lasts'],[
['Tangier','08:44:44 to 08:49:34','4 min 50 s'],
['Tetouan','08:45:10 to 08:50:00','4 min 50 s'],
['Asilah','08:44:24 to 08:49:09','4 min 44 s'],
['Al Hoceima','08:47:02 to 08:51:27','4 min 25 s'],
['Larache','08:44:23 to 08:48:42','4 min 18 s'],
['Chefchaouen','08:45:29 to 08:49:42','4 min 13 s'],
['Ouezzane','08:45:48 to 08:48:23','2 min 35 s']]),
p('We calculated these times for each town centre from '+x('https://eclipse.gsfc.nasa.gov/SEbeselm/SEbeselm2001/SE2027Aug02Tbeselm.html','NASA eclipse data')+'. Allow a few seconds of difference where you stand.'),
p('Some websites still say 09:44 for Tangier. That is the old clock. Morocco '+x('https://www.newarab.com/news/morocco-turns-back-clock-permanent-return-gmt','went back to GMT on 20 September 2026')+'. If you follow the old time, you arrive when the total eclipse has ended.'),
h2('tangier-or-chefchaouen','Tangier or Chefchaouen for the Eclipse?'),
p('Choose Chefchaouen if clear sky matters most. You lose 37 seconds of darkness and gain a much better chance to see it. Choose Tangier if you want the sea, a bigger choice of hotels, or a ferry the next day.'),
p('<strong>In Chefchaouen,</strong> the Spanish Mosque hill is the known viewpoint. It is a 20 to 30 minute climb. Go up early, with water, because there is little shade.',
  'The Sun will be in the east, a bit less than halfway up the sky. Mountains stand on that side of the town. So go to your spot at 08:45 the day before, and check that the Sun is clear of them.'),
fig('chefchaouen-hillside-eclipse-view-fig.webp','Blue and white houses of Chefchaouen on the hillside, seen from above the town'),
p('<strong>In Tangier,</strong> stay on the bay side: the long beach, the seafront or a hotel roof that looks east. We would not choose Cap Spartel for this morning. It faces the Atlantic, where the low cloud comes from.'),
fig('tangier-kasbah-walls-fig.webp','Kasbah walls of Tangier above the sea, near the centre of the 2027 eclipse path'),
p('Tetouan is as long as Tangier but cloudier. Al Hoceima is far from our usual routes. For what to do on the other days, see our guides to '+a(TT,'Tangier')+' and '+a(CC,'Chefchaouen')+'.'),
h2('cloud','Cloud Odds in Early August, Town by Town'),
p('Rain is not the problem in August. Low cloud and sea mist are. We looked at 150 mornings at 08:00, from 26 July to 9 August, in the years 2017 to 2026:'),
T(['Town','Mostly clear','Overcast','From Tangier'],[
['Chefchaouen','85%','4%','About 2 h 15'],
['Ouezzane','73%','11%','Inland, past Chefchaouen'],
['Tangier','66%','9%','You are there'],
['Al Hoceima','66%','19%','Far to the east'],
['Asilah','60%','19%','About 1 h'],
['Tetouan','56%','20%','About 1 h'],
['Larache','54%','20%','South of Asilah']]),
p('“Mostly clear” means a quarter of the sky or less is covered. The numbers come from the '+x('https://open-meteo.com/en/docs/historical-weather-api','Open-Meteo weather archive')+'. It is a weather model, so read them as odds and not as a promise.'),
p('The eclipse weather expert Jay Anderson '+x('https://eclipsophile.com/tse2027/','gives the same picture')+'. Atlantic fog can sit around Asilah and Larache. Cloud can stay on the Mediterranean coast when the wind is from the east.'),
p('So keep one decision open. Look at the forecast on 31 July and again on 1 August at noon. If the coast looks grey, drive inland that afternoon. On the morning itself it is too late to move.'),
h2('fes-marrakech-sahara','Can You See the Eclipse from Fes, Marrakech or the Sahara?'),
p('Only a partial eclipse. The black Sun and the dark sky are seen in the far north only. These are the parts of the Sun that the Moon covers:'),
T(['Place','Sun covered','Best moment'],[
['Rabat','About 98%','08:45'],
['Fes','About 98%','08:47'],
['Meknes','About 98%','08:46'],
['Casablanca','About 97%','08:44'],
['Marrakech','About 89%','08:43'],
['Essaouira','About 89%','08:41'],
['Merzouga (Sahara)','About 86%','08:48'],
['Agadir','About 84%','08:41']]),
p('98% sounds close to total, but it is another event. The light turns strange and weak, but the sky does not go dark. You also need your eclipse glasses the whole time.'),
p('If you are in Fes, move. Chefchaouen is 4 to 5 hours away by road, so go on 1 August and sleep there. From Marrakech or the desert, plan at least two days to reach the north with stops.'),
h2('where-to-sleep','Where to Sleep and When to Drive'),
p('Sleep in the town where you will watch, on the night of 1 August. This is the most important advice on this page. A road that takes two hours on a normal day can take much longer that morning.'),
UL('<strong>31 July or earlier:</strong> arrive in the north. Friday 30 July is Throne Day, a public holiday, so many Moroccan families travel that weekend too.',
'<strong>1 August, before noon:</strong> make the drive to your viewing town. The afternoon is for finding your spot.',
'<strong>2 August, 07:15:</strong> be in place, with water, a hat and your glasses. The first bite is at about 07:40.',
'<strong>2 August, after 10:00:</strong> do not hurry. Have a long breakfast and leave after the first wave of cars.'),
p('Chefchaouen is a small town, so its rooms will go first. Ask for the price and the dates in writing. Book two nights or more, because many places prefer longer stays in a busy week.'),
p('Is Chefchaouen full? Tangier has far more beds. Ouezzane is a simple inland town with good odds of clear sky, but the total eclipse there is short.'),
p('On our side, cars and drivers in the north will be limited that week, so ask early. Hotels may also cost more than usual. We confirm the full price before you pay anything.'),
h2('glasses','Eclipse Glasses and Eye Safety'),
p('Bring certified glasses from home, one pair for each person. Look for the standard ISO 12312-2 on them. Normal sunglasses do not protect you, even very dark ones.'),
p('You may take them off only during the total eclipse, when no bright part of the Sun is left. Put them on again when the first light returns. In Fes, Marrakech and Merzouga you can never take them off.'),
p('Cameras, binoculars and telescopes need their own filter on the front. Do not look through them with eclipse glasses on. The '+x('https://eclipse.aas.org/eye-safety/safe-viewing','American Astronomical Society')+' explains it step by step.'),
h2('routes','Northern Morocco Routes for 2 August'),
p('These four private tours have a night in Chefchaouen. Start on the date in the table, and you wake up there on eclipse morning:'),
T(['Private tour','Start on','After the eclipse','From, per person'],[
[a(T5,'5 days, Tangier to Fes'),'31 July','Volubilis, Meknes and Fes','€630'],
[a(N7,'7 days, northern Morocco'),'30 July','River pools of Akchour','€920'],
[a(F4,'4 days, Fes to Tangier'),'31 July','River pools of Akchour','€485'],
[a(M7,'7 days, Marrakech to Tangier'),'28 July','A free day in Chefchaouen','€920']]),
p('These are our normal “From” prices. For the eclipse week we check the hotels first, then send you the exact price.'),
p('The first tour suits most people who come only for the eclipse. You see Tangier, then the blue town, and you finish in Fes. The last one is for you if you also want the Sahara. You sleep in the desert before the eclipse.'),
fig('volubilis-moulay-idriss-route-fig.webp','Roman ruins of Volubilis with the hill town of Moulay Idriss behind, on the road from Chefchaouen to Fes'),
p('Would you prefer to watch from Tangier? Start the 5-day or 7-day tour on 1 August. You see the eclipse from the bay on your second morning. On the 5-day tour, you then drive to Chefchaouen the same day.'),
]
FAQ=[
('Can we come from Spain just for the day?','We do not advise it. The ferry from Tarifa takes about an hour, and wind or queues can delay it. Cross on 31 July or 1 August. Spain is two hours ahead of Morocco in summer.'),
('How hot is it on eclipse morning?','About 24 °C in Tangier and 27 °C in Chefchaouen at 08:00. By afternoon, expect about 30 °C by the sea and 35 °C in Chefchaouen. Bring a hat and water.'),
('Is the eclipse safe for children?','Yes, with certified glasses and an adult next to them all the time. If a small child will not keep the glasses on, look at the light on the ground together.'),
('What happens if it is cloudy?','It still gets dark for about four minutes, but you do not see the black Sun. No agency can promise clear sky, so choose a route you would enjoy anyway.'),
('Can I take a photo with my phone?','Yes, during the total part, without a filter. Before and after it, a phone needs a solar filter too. Take one or two photos, then put it away and look up.'),
]
FH,FI='Morocco Eclipse 2027 FAQ','eclipse-faq'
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
for u,pr in((T5,630),(N7,920),(F4,485),(M7,920)):assert re.search(r'"price":\s*"?%d'%pr,rd(u)),(u,pr)
sub(r'<article class="detail__main article">.*?</article>',lambda m:art,re.S)
asd=re.search(r'<aside>.*?</aside>',s,re.S)[0]
asd=re.sub(r'(<nav class="article__toc">).*?(</nav>)',lambda k:k[1]+''.join(f'<a href="#{i}">{t}</a>' for i,t in TOC)+k[2],asd,flags=re.S)
uls=re.findall(r'<ul class="article__related">.*?</ul>',asd,re.S);assert len(uls)==2
def rel(old,items):
    ic=re.search(r'<svg.*?</svg>',old,re.S)[0]
    return '<ul class="article__related">'+''.join(f'<li><a href="../{u}">{ic}<span>{t}</span></a></li>' for u,t in items)+'</ul>'
asd=asd.replace(uls[0],rel(uls[0],[(T5,'5-Day Tangier, Chefchaouen and Fes Tour'),(N7,'7-Day Northern Morocco Tour'),(F4,'4-Day Fes to Tangier Tour')]))
asd=asd.replace(uls[1],rel(uls[1],[(TT,'Best Things to Do in Tangier'),(BM,'Best Time to Visit Morocco'),(GA,'How to Get Around Morocco')]))
sub(r'<aside>.*?</aside>',lambda k:asd,re.S)
OH='atlantic-coast-cliffs-june-hero.webp'
sub(r'(<div class="page-hero__bg">)<img [^>]*>',lambda k:k[1]+f'<img src="/{I}{HERO}" alt="{HALT}" width="{HW}" height="{HH}" loading="eager" fetchpriority="high">')
sub(r'<img class="hcta__bg"[^>]*>',f'<img class="hcta__bg" src="/{I}tangier-hero.webp" alt="Tangier and its seafront at dusk" width="1600" height="1067" loading="lazy">')
sub(r'<h1>.*?</h1>',f'<h1>{H1}</h1>')
sub(r'(<h2 id="hcta-title">).*?(</h2>)',lambda k:k[1]+'Plan Your 2027 Eclipse Trip to Morocco'+k[2])
sub(r'(<p class="hcta__sub">).*?(</p>)',lambda k:k[1]+'Tell us how many you are and how many days you have around 2 August. We check the rooms and the car first, then send a route with a clear price.'+k[2],re.S)
i=s.index('</head>');head,body=s[:i],s[i:]
old=json.loads(next(z for z in re.findall(r'<script type="application/ld\+json">(.*?)</script>',head,re.S) if '"BlogPosting"' in z))
ot=re.search(r'<title>(.*?)</title>',head)[1];od=re.search(r'<meta name="description" content="([^"]*)"',head)[1]
head=head.replace(f'<title>{ot}</title>',f'<title>{TITLE}</title>').replace(f'content="{ot}"',f'content="{TITLE}"').replace(f'content="{od}"',f'content="{DESC}"')
head=re.sub(r'(<meta name="keywords" content=")[^"]*',lambda z:z[1]+'morocco solar eclipse 2027, tangier solar eclipse 2027, solar eclipse 2027 path of totality morocco, solar eclipse 2027 time morocco, morocco solar eclipse 2027 tour',head)
head=re.sub(r'<script type="application/ld\+json">\{"@context":"https://schema.org","@type":"(BlogPosting|BreadcrumbList|FAQPage)".*?</script>\n?','',head,flags=re.S)
old.update(headline=H1,description=DESC,image=U+I+HERO,datePublished='2026-12-28',mainEntityOfPage=url);old.pop('dateModified',None)
bc={"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":k+1,"name":n,"item":z} for k,(n,z) in enumerate([("Home",U),("Blog",U+"blog.html"),(H1,url)])]}
fq={"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":z}} for q,z in FAQ]}
head=head.rstrip()+'\n'+'\n'.join('<script type="application/ld+json">'+json.dumps(d,ensure_ascii=False,separators=(',',':'))+'</script>' for d in(old,bc,fq))+'\n'
head=head.replace(SRC,F).replace(OH,HERO)
s=head+body
# every shared-file edit is prepared and asserted before anything is written
b=rd('blog.html');nl='\r\n' if '\r\n' in b else '\n';b=b.replace('\r\n','\n')
def r1(o,n):
    global b
    assert b.count(o)==1,(o,b.count(o));b=b.replace(o,n)
r1('numberOfItems":69','numberOfItems":70');r1('These 69 guides','These 70 guides');r1('All articles</span><b>69</b>','All articles</span><b>70</b>');r1('Search 69 articles','Search 70 articles')
m=re.search(r'(When to (?:Go|Visit)[^<]*</span><b>)(\d+)(</b>)',b);assert m and m[2]=='16';b=b[:m.start()]+m[1]+'17'+m[3]+b[m.end():]
li=re.search(r'\{[^{}]*"position":69,[^{}]*\}',b)[0]
r1(li,li+','+json.dumps({"@type":"ListItem","position":70,"name":H1,"url":url},ensure_ascii=False,separators=(',',':')))
k=b.index('href="'+SRC+'"',b.index('</head>'));i=b.rindex('<li>',0,k);j=b.index('</li>',k)+5
c=b[i:j].replace(SRC,F)
c=re.sub(r'<img [^>]*>',f'<img src="/{I}{HERO}" alt="White houses of Tetouan under a clear sky" width="{HW}" height="{HH}" loading="lazy">',c,count=1)
c=re.sub(r'(<h3 class="htour__title">).*?(</h3>)',lambda z:z[1]+H1+z[2],c)
c=re.sub(r'(<p class="htour__desc">).*?(</p>)',lambda z:z[1]+'Tangier or Chefchaouen on 2 August? Compare the exact times, the odds of clear sky and the dates that fit our tours.'+z[2],c)
b=b[:j]+'\n        '+c+b[j:]
sm=rd('sitemap.xml');ml='\r\n' if '\r\n' in sm else '\n'
o='  <url><loc>'+U+SRC+'</loc><lastmod>2026-12-28</lastmod><changefreq>weekly</changefreq><priority>0.6</priority></url>'
assert sm.count(o)==1
K=lambda t:f'<a class="sdh-link" href="../{F}">{t}</a>'
N='From November to March it rains more, and Chefchaouen nights get cold.';NE=' On 2 August 2027, a total solar eclipse crosses the north.'
L=[('tours/index.html','On 2 August 2027, a total solar eclipse crosses Tangier and Chefchaouen, so book the north early.</p>','On 2 August 2027, a '+K('total solar eclipse')+' crosses Tangier and Chefchaouen, so book the north early.</p>'),
(TG,'<td>Sea in the afternoon, Kasbah early or late.</td>','<td>Sea in the afternoon, Kasbah early or late. On 2 August 2027, the '+K('total solar eclipse')+'.</td>'),
(CH,'One day is enough from Tangier, and two nights add the waterfalls.','One day is enough from Tangier, and two nights add the waterfalls. For the '+K('solar eclipse of 2 August 2027')+', sleep here the night before.'),
('tours/morocco-tours-from-tangier.html','Morocco is one hour behind Spain in winter and two hours behind in summer.</span>','Morocco is one hour behind Spain in winter and two hours behind in summer. Coming for the '+K('eclipse on 2 August 2027')+'? Cross at least a day early.</span>'),
(N7,N+'</span>',N+NE.replace('total solar eclipse',K('total solar eclipse'))+'</span>'),
(N7,N+'"',N+NE+'"')]
W={}
for f,o1,n1 in L:
    t=W.get(f) or rd(f);assert t.count(o1)==1,(f,o1[:40],t.count(o1));W[f]=t.replace(o1,n1)
def crop(src,dst,w,h,cy,q):
    im=Image.open(I+src).convert('RGB');W0,H0=im.size;r=w/h
    if W0/H0>r:
        nw=int(H0*r);l=(W0-nw)//2;im=im.crop((l,0,l+nw,H0))
    else:
        nh=int(W0/r);t=int((H0-nh)*cy);im=im.crop((0,t,W0,t+nh))
    im.resize((w,h),Image.LANCZOS).save(I+dst,'WEBP',quality=q,method=6);print(dst,os.path.getsize(I+dst)//1024,'KB')
crop('tetouan-white-medina.jpg',HERO,HW,HH,.5,74)
crop('chefchaouen-sunset-panorama.jpg','chefchaouen-hillside-eclipse-view-fig.webp',900,600,1,74)
crop('volubilis-basilica-moulay-idriss.jpg','volubilis-moulay-idriss-route-fig.webp',900,600,.5,72)
wr=lambda f,t:open(f,'w',encoding='utf8',newline='').write(t)
wr(F,s);wr('blog.html',b.replace('\n',nl));wr('sitemap.xml',sm.replace(o,o+ml+o.replace(SRC,F)))
for f,t in W.items():wr(f,t)
print(len(TITLE),len(DESC),'left:',re.findall(r'.{30}\bJune\b.{20}',s)[:8])
print('long p:',[(len(q),q[:40]) for q in (re.sub('<[^>]*>','',z) for z in re.findall(r'<(?:span|p|li)>(.*?)</(?:span|p|li)>',art)) if len(q)>200])
