# Fes to Chefchaouen, where to stop (NEW post), 2027-01-01. Shell: Casablanca cruise port. Run once, never again.
# Usage, from the project root: python .claude/tools/tour-build/fes-chefchaouen-stops-copy.py --len (lengths only), then without --len (build)
import re,json,os,sys
from PIL import Image
F='blog/fes-to-chefchaouen-where-to-stop.html';SRC='blog/casablanca-cruise-port.html'
U='https://moroccotourshub.com/';url=U+F;I='assets/images/'
HERO='fes-to-chefchaouen-moulay-idriss-hero.webp';HW,HH=1200,800
HALT='Moulay Idriss on its green hill, a stop on the road from Fes to Chefchaouen'
TITLE='Fes to Chefchaouen: Best Stops and the Time Each Adds'
H1='Fes to Chefchaouen: Where to Stop on the Way'
DESC='Driving from Fes to Chefchaouen? Compare Volubilis, Meknes, Moulay Idriss and Ouazzane by the time each adds, with day plans, bus and taxi advice.'
T3='tours/3-day-fes-chefchaouen-volubilis-tour.html';T4='tours/4-day-fes-to-tangier-via-chefchaouen.html'
DT='tours/fes-to-chefchaouen-day-trip.html';VM='tours/fes-volubilis-meknes-day-trip.html'
HUB='destinations/chefchaouen.html';BC='blog/best-things-to-do-in-chefchaouen.html';SC='blog/sahara-desert-or-chefchaouen.html';BF='blog/best-things-to-do-in-fes.html'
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
p('On the way from Fes to Chefchaouen, stop at Volubilis if you have time for one place. It adds about 1 hour of driving and 1.5 to 2 hours on site. In a hurry? Have a coffee in Ouazzane, which is already on your road.'),
p('Meknes surprises people. Once you go to Volubilis, Meknes adds almost no driving. But go there first, in the morning, because its best sight closes at midday.'),
h2('how-long','How Long Is the Drive from Fes to Chefchaouen?'),
p('The direct road is about 200 km and takes 3.5 hours. Count close to 4 hours with a coffee stop. With Meknes, Volubilis and Moulay Idriss, it becomes 4.5 to 5 hours of driving, plus your visits.'),
p('The first part crosses wheat fields and olive hills. After Ouazzane, the last hour climbs into the Rif Mountains on long bends. Do not plan to drive that hour in the dark if you do not know the road.'),
h2('where-to-stop','Where to Stop Between Fes and Chefchaouen'),
p('Look at two numbers for each stop: the extra driving, and the time on foot. The second one is what fills your day:'),
T(['Stop','Extra driving','Time there','Stop here if'],[
['Ouazzane','None','30 to 45 minutes','You want coffee or lunch, and an early arrival'],
['Volubilis','About 1 hour','1.5 to 2 hours','You like history. Our first choice'],
['Moulay Idriss','10 minutes after Volubilis','45 minutes to 1 hour','You want tea in a small hill town'],
['Meknes','Almost none with Volubilis','1 to 1.5 hours','You can leave Fes by 08:00']]),
p('The extra driving is compared with the direct road, from a route planner without traffic.'),
p('<strong>Volubilis</strong> is a Roman town in the wheat fields, with mosaics still on the floors of its houses. One hour is too short. Entry is '+X('https://e-services.minculture.gov.ma/en/tickets/site-archeologique-de-volubilis','100 MAD for adults and 50 MAD for children from 7 to 13')+'.'),
fig('volubilis-stop-fes-to-chefchaouen-fig.webp','Basilica ruins at Volubilis with the white town of Moulay Idriss on the hill behind'),
p('<strong>Moulay Idriss</strong> is the white town you see on the hill behind the ruins. The shrine is for Muslims only, but the lanes and viewpoints are open to everyone. The streets are steep, so wear good shoes.'),
p('<strong>Meknes</strong> has the great Bab Mansour gate and the Mausoleum of Moulay Ismail. The mausoleum is free. It usually closes from about 12:00 to 15:00, and on Friday until the afternoon.'),
p('<strong>Ouazzane</strong> is a holy town at the foot of the Rif. Most travellers only know its cafés. Stop to eat and stretch your legs before the bends, not for big monuments.'),
note('Not interested in ruins?','Then skip Volubilis, and do not feel bad about it. Leave Fes later, drive direct, and spend the two or three hours you save in the blue lanes. Here are the '+a(BC,'best things to do in Chefchaouen')+'.'),
p('In July and August, Volubilis often passes 35 °C and has very little shade. Leave Fes an hour earlier than in the plans below, or take the direct road.'),
h2('day-plans','One Stop or Three: Day Plans with Times'),
p('One good stop makes a pleasant day. Three stops make a full one. These plans use calm driving times, so you do not have to run:'),
T(['','Ouazzane only','Volubilis','Meknes, Volubilis and Moulay Idriss'],[
['Leave Fes','10:00','09:00','08:00'],
['Morning','On the road','Volubilis, 10:30 to 12:15','Meknes, 09:00 to 10:15. Volubilis, 10:50 to 12:20'],
['Lunch','Ouazzane, about 12:30','Ouazzane, about 14:15','Moulay Idriss, about 12:30'],
['Reach Chefchaouen','About 14:45','About 16:30','About 17:00']]),
p('With Volubilis only, lunch comes late. Take fruit or a sandwich from Fes, and eat it after the visit.'),
p('Now check the light. These are the sunset times in Chefchaouen:'),
T(['Date','Sunset','What it means for your stops'],[
['15 December','17:10','Two stops at most. Leave out Moulay Idriss'],
['15 March','18:28','All three work if you leave at 08:00'],
['15 June','19:36','Plenty of light, but the ruins are hot at midday'],
['15 September','18:28','All three work if you leave at 08:00']]),
p('Some websites show these times one hour later. Morocco '+X('https://www.newarab.com/news/morocco-turns-back-clock-permanent-return-gmt','went back to GMT in September 2026')+', so check that your source is new.'),
p('Did you leave Fes late? Drop Moulay Idriss first, then Meknes. Keep Volubilis only if you can be there by 12:00 in winter, or by 13:00 in spring.'),
h2('bags','Your Bags During the Stops'),
p('With a private car, your bags stay in the car while you visit. That is the main reason to do these stops with a driver. We found no place to leave a suitcase at Volubilis or at the Meknes station.'),
p('Keep your passport, money and medicine with you in a small bag. If you drive yourself, leave nothing on the seats.'),
p('In Chefchaouen, cars stop at the medina gates. The last part is on foot, with steps. Pack one small bag for the night, and ask your riad which gate is the closest.'),
h2('bus-taxi','Fes to Chefchaouen by Bus or Taxi'),
p('The bus is fine if you only want to arrive. It is the wrong choice for Volubilis, because it does not go there. This is how the three ways compare:'),
T(['','CTM bus','Shared grand taxi','Private car with driver'],[
['Time','4 to 5 hours','4 hours or more, with waiting','3.5 to 4 hours direct'],
['Stops','A short break, often in Ouazzane','You often change taxi in Ouazzane','Where you like'],
['Your bags','In the hold, for a small fee','In the boot, if there is room','In the car all day'],
['Good to know','No toilet on board','It leaves when it is full','Agree on the stops before you go']]),
p('There are several buses a day. Check the times on '+X('https://www.ctm.ma/','the CTM website')+' and buy your ticket a day or two before. Many blogs show old times and prices.'),
p('For a taxi, ask your riad what a seat costs this week, then agree on the price before you sit down. To stop at Volubilis, you need the whole car for the day, with the waiting time in the price.'),
p('With a one-way driver, ask one question: is the empty drive back to Fes included? Get the full price in writing.'),
note('Travelling by bus, but you want Volubilis?','See it one day earlier, from Fes, without your suitcase. Our '+a(VM,'Volubilis and Meknes day trip')+' brings you back to your riad. Then take the direct bus to Chefchaouen the next morning.'),
h2('winter-bends','The Road in Winter and Car Sickness'),
p('From November to March, rain can slow the last hour. In January 2026, a part of the road between Ouazzane and Chefchaouen '+X('https://medias24.com/2026/01/07/au-dela-des-intemperies-les-causes-de-laffaissement-dun-troncon-de-la-rn13-entre-chefchaouen-et-ouezzane-1608159/','sank after heavy rain')+'.'),
p('So after several days of rain, ask your riad or driver about the road that morning. Then leave early and keep one stop, not three.'),
p('Do bends make you sick? They come after Ouazzane, so this simple plan helps:'),
UL('Eat a light lunch in Ouazzane, not a big tagine.','Sit in the front seat for the last hour.','Take your usual tablet before Ouazzane, not when you already feel ill.','Ask the driver to stop. Five minutes of air is enough for most people.'),
h2('chefchaouen-to-fes','Chefchaouen to Fes: What Changes'),
p('The stops are the same, but the order works even better. You drive the bends first, when you are fresh. You reach Meknes after its midday break. And you arrive in a big city, where late is not a problem.'),
T(['Time','Chefchaouen to Fes, with three stops'],[
['08:00','Leave Chefchaouen. Coffee in Ouazzane'],
['11:30','Volubilis'],
['13:15','A short walk in Moulay Idriss'],
['14:15','Late lunch in Meknes'],
['15:15','Bab Mansour and the mausoleum'],
['17:45','Fes, by the motorway']]),
p('This is the order we use on our '+a(T3,'3-day tour from Fes to Chefchaouen and Volubilis')+'. We go up by the direct road, sleep in Chefchaouen, and keep the stops for the way back.'),
fig('chefchaouen-arrival-from-fes-fig.webp','Blue houses of Chefchaouen on the hillside at the end of the road from Fes'),
p('Are you not coming back to Fes? Then see the stops on the way north. Our '+a(T4,'4-day tour from Fes to Tangier')+' does it like this, with two nights in Chefchaouen.'),
note('Only one day, and back to Fes at night?','Then forget the stops. You already have about 7 hours of road. Our '+a(DT,'Chefchaouen day trip from Fes')+' goes direct, so you keep your time for the town.'),
]
FAQ=[
('Is there a train from Fes to Chefchaouen?','No. The railway does not reach Chefchaouen. Trains from Fes go to Meknes and Tangier, and from Tangier you still need a bus or a car.'),
('Do I need a guide at Volubilis?','Not to enter. But a guide helps you find the mosaics and understand the walls. Ask for an official guide at the gate, and agree on the price and the time first.'),
('Can I do these stops on a Friday?','Yes, but leave out Meknes on the way north. The mausoleum is usually closed on Friday morning. Volubilis and Moulay Idriss work well on that day.'),
('Can I go to Chefchaouen directly from Fes airport?','Yes. The airport is about 15 km south of the city. If you land before 09:00 in spring or summer, you have time for Volubilis. After that, drive direct.'),
('Can I continue to Tangier after Chefchaouen?','Yes. Tangier is about 120 km further, or 2 to 2.5 hours. Sleep in Chefchaouen first. Fes to Tangier with these stops is too long for one day.'),
]
FH,FI='Fes to Chefchaouen FAQ','fes-chefchaouen-faq'
if '--len' in sys.argv:
    for z in re.findall(r'<(?:p|li|td)>(.*?)</(?:p|li|td)>',''.join(B)):
        t=re.sub('<[^>]+>','',z)
        if len(t)>185:print(len(t),t[:70])
    for q,z in FAQ:
        if len(z)>165:print('faq',len(z),q)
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
asd=asd.replace(uls[0],rel(uls[0],[(T3,'3-Day Fes, Chefchaouen &amp; Volubilis Tour'),(T4,'4-Day Fes to Tangier via Chefchaouen'),(VM,'Volubilis &amp; Meknes Day Trip from Fes')]))
asd=asd.replace(uls[1],rel(uls[1],[(HUB,'Chefchaouen Travel Guide'),(SC,'Sahara Desert or Chefchaouen'),(BF,'Best Things to Do in Fes')]))
sub(r'<aside>.*?</aside>',lambda k:asd,re.S)
sub(r'(<div class="page-hero__bg">)<img [^>]*>',lambda k:k[1]+f'<img src="/{I}{HERO}" alt="{HALT}" width="{HW}" height="{HH}" loading="eager" fetchpriority="high">')
sub(r'<h1>.*?</h1>',f'<h1>{H1}</h1>')
sub(r'(<p class="article__meta">.*?</svg> )[^<]*?( · )',lambda k:k[1]+'1 January 2027'+k[2],re.S)
sub(r'(<h2 id="hcta-title">).*?(</h2>)',lambda k:k[1]+'Plan Your Trip from Fes to Chefchaouen'+k[2])
sub(r'(<p class="hcta__sub">).*?(</p>)',lambda k:k[1]+'Send us your date and the stops you like. We tell you what fits before dark, and plan the driver and the nights around it.'+k[2],re.S)
i=s.index('</head>');head,body=s[:i],s[i:]
old=json.loads(next(z for z in re.findall(r'<script type="application/ld\+json">(.*?)</script>',head,re.S) if '"BlogPosting"' in z))
ot=re.search(r'<title>(.*?)</title>',head)[1];od=re.search(r'<meta name="description" content="([^"]*)"',head)[1]
head=head.replace(f'<title>{ot}</title>',f'<title>{TITLE}</title>').replace(f'content="{ot}"',f'content="{TITLE}"').replace(f'content="{od}"',f'content="{DESC}"')
head=re.sub(r'(<meta name="keywords" content=")[^"]*',lambda z:z[1]+'fes to chefchaouen, where to stop between fes and chefchaouen, what to see between fes and chefchaouen, fes to chefchaouen by car, bus from fes to chefchaouen, chefchaouen to fes',head)
head=re.sub(r'<script type="application/ld\+json">\{"@context":"https://schema.org","@type":"(BlogPosting|BreadcrumbList|FAQPage)".*?</script>\n?','',head,flags=re.S)
old.update(headline=H1,description=DESC,image=U+I+HERO,datePublished='2027-01-01',mainEntityOfPage=url);old.pop('dateModified',None)
bc={"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":k+1,"name":n,"item":z} for k,(n,z) in enumerate([("Home",U),("Blog",U+"blog.html"),(H1,url)])]}
fq={"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":z}} for q,z in FAQ]}
head=head.rstrip()+'\n'+'\n'.join('<script type="application/ld+json">'+json.dumps(d,ensure_ascii=False,separators=(',',':'))+'</script>' for d in(old,bc,fq))+'\n'
head=head.replace(SRC,F).replace(OH,HERO)
head=re.sub(r'(<meta property="og:image" content=")[^"]*',lambda z:z[1]+U+I+HERO,head)
s=head+body
# blog list, sitemap and links in: prepared before anything is written
b=rd('blog.html');nl='\r\n' if '\r\n' in b else '\n';b=b.replace('\r\n','\n')
def r1(o,n):
    global b
    assert b.count(o)==1,(o,b.count(o));b=b.replace(o,n)
r1('numberOfItems":85','numberOfItems":86');r1('These 85 guides','These 86 guides');r1('All articles</span><b>85</b>','All articles</span><b>86</b>');r1('Planning &amp; Practical</span><b>20</b>','Planning &amp; Practical</span><b>21</b>');r1('Search 85 articles','Search 86 articles')
li=re.search(r'\{[^{}]*"position":85,[^{}]*\}',b)[0]
r1(li,li+','+json.dumps({"@type":"ListItem","position":86,"name":H1,"url":url},ensure_ascii=False,separators=(',',':')))
k=b.index('id="planning-list">');i=b.index('<li>',k);j=b.index('</li>',i)+5
c=b[i:j]
c=re.sub(r'href="[^"]*"',f'href="{F}"',c,count=1)
c=re.sub(r'<img [^>]*>',f'<img src="/{I}{HERO}" alt="{H1}" width="{HW}" height="{HH}" loading="lazy">',c,count=1)
c=re.sub(r'(<h3 class="htour__title">).*?(</h3>)',lambda z:z[1]+H1+z[2],c)
c=re.sub(r'(<p class="htour__desc">).*?(</p>)',lambda z:z[1]+'Volubilis, Meknes, Moulay Idriss and Ouazzane compared by time, with day plans that arrive before dark.'+z[2],c)
b=b[:i]+c+'\n        '+b[i:]
m=rd('sitemap.xml');o='  <url><loc>https://moroccotourshub.com/'+SRC+'</loc><lastmod>2026-12-31</lastmod><changefreq>weekly</changefreq><priority>0.6</priority></url>'
assert m.count(o)==1;ml='\r\n' if '\r\n' in m else '\n'
m=m.replace(o,o+ml+o.replace(SRC,F).replace('2026-12-31','2027-01-01'))
L='<a href="../'+F+'">';W={}
for f,o,n in [
 (HUB,'Allow close to 4 hours with a coffee in Ouazzane. The last hour winds up through the hills.','Allow close to 4 hours with a coffee in Ouazzane. The last hour winds up through the hills. Compare the '+L+'stops between Fes and Chefchaouen</a>.'),
 (SC,'We leave Chefchaouen after breakfast and stop at Roman Volubilis and Meknes on the way.','We leave Chefchaouen after breakfast and stop at Roman Volubilis and Meknes on the way. See '+L+'how much time each stop adds</a>.'),
 (BC,'On a day trip you have about 5 hours in town from Tangier, and 4 to 5 from Fes.</span>','On a day trip you have about 5 hours in town from Tangier, and 4 to 5 from Fes.</span> <span>Coming with your bags? See '+L+'where to stop on the road from Fes</a>.</span>'),
 (T3,'split by Volubilis, Moulay Idriss and lunch in Meknes. Day 3 is on foot in Fes.</span>','split by '+L+'Volubilis, Moulay Idriss and lunch in Meknes</a>. Day 3 is on foot in Fes.</span>')]:
    t=rd(f);assert t.count(o)==1,(f,t.count(o));W[f]=t.replace(o,n)
def box(src,dst,b,w,h,q):
    im=Image.open(I+src).convert('RGB').crop(b).resize((w,h),Image.LANCZOS);im.save(I+dst,'WEBP',quality=q,method=6);print(dst,os.path.getsize(I+dst)//1024,'KB')
box('moulay-idriss-zerhoun-town.jpg',HERO,(0,100,1200,900),HW,HH,78)
box('volubilis-basilica-moulay-idriss.jpg','volubilis-stop-fes-to-chefchaouen-fig.webp',(250,110,1600,1010),900,600,74)
box('chefchaouen-town-hillside-hero.webp','chefchaouen-arrival-from-fes-fig.webp',(200,130,1500,997),900,600,74)
w=lambda f,t:open(f,'w',encoding='utf8',newline='').write(t)
w(F,s);w('blog.html',b.replace('\n',nl));w('sitemap.xml',m)
for f,t in W.items():w(f,t)
print('left:',re.findall(r'.{30}(?:cruise|Casablanca|ship).{30}',s[s.index('<h1>'):s.index('</article>')])[:8],re.findall(r'.{20}casablanca-cruise.{20}',s)[:5])
