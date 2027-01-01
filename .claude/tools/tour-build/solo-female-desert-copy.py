# Solo female desert tour (NEW post), 2027-01-01. Shell: Sahara in July and August. Run once, never again.
# Usage, from the project root: python .claude/tools/tour-build/solo-female-desert-copy.py --len (lengths only), then without --len (build)
import re,json,os,sys
from PIL import Image
F='blog/solo-female-desert-tour-morocco.html';SRC='blog/sahara-desert-in-july-and-august.html'
U='https://moroccotourshub.com/';url=U+F;I='assets/images/'
HERO='solo-female-desert-tour-morocco-hero.webp';HW,HH=1200,800
HALT='High curved dune in sun and shade near Merzouga, on a solo female desert tour in Morocco'
TITLE='Solo Female Desert Tour in Morocco: Driver, Camp and Night'
H1='Solo Female Desert Tour in Morocco: The Driver, the Camp and the Night'
DESC='Solo female desert tour in Morocco: what to ask about the driver, the tent and the night, private or shared, and what to do if something feels wrong.'
CT='Ask Us About Your Solo Desert Tour'
CS='Send us your dates and your questions about the driver, the tent and the night. We answer them in writing before you pay anything.'
KW='solo female desert tour in morocco, morocco desert tour solo female, private desert tour morocco, solo female travel morocco, can a woman travel alone in morocco, desert camp alone'
CARD='The driver, the tent, private or shared, and what to do if something feels wrong. With the questions to send before you book.'
SH='tours/3-day-marrakech-merzouga-group-tour.html';PR='tours/3-days-desert-tour-marrakech-to-merzouga.html'
PD='blog/private-driver-in-morocco.html';SF='blog/is-morocco-safe-for-tourists.html';NC='blog/sleeping-in-a-sahara-desert-camp.html';PG='blog/private-vs-group-tour-morocco.html';ST='blog/morocco-travel-guide-solo-travelers.html';HC='blog/merzouga-hotel-or-camp.html'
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
p('Yes, you can take a desert tour in Morocco as a woman alone, and many women do. Two things decide how it feels: the company you choose, and what you settle in writing before you pay.'),
p('If hours in a car alone with a man you do not know worry you, take a shared tour. If you want quiet and your own dates, go private. At our Merzouga camps you have your own tent, with the toilet and shower inside it.'),
h2('is-it-safe','Is a Desert Tour in Morocco Safe for a Woman Alone?'),
p('For most women, yes. But we will not tell you that nothing ever happens. Travellers have reported drivers who flirt, and a few have reported much worse, also at camps. These reports come from private and shared tours.'),
p('Official advice says the same in calmer words. The '+X('https://www.gov.uk/foreign-travel-advice/morocco/safety-and-security','UK travel advice')+' warns of unwanted attention, above all when you are alone. '+X('https://travel.gc.ca/destinations/morocco','Canada')+' adds harassment and verbal abuse.'),
p('The desert itself is quieter than the cities. There are no crowded lanes, and fewer people trying to sell you something. Here the question is smaller: who are the few people around you, and who checks them?'),
p('So this post stays with the car, the camp and the company. For streets, taxis and medinas, read '+a(SF,'our page on safety in Morocco')+'.'),
h2('private-or-shared','Private or Shared Desert Tour for One Woman?'),
p('Take the shared tour if you want company and a lower price. Take the private one if you want to choose the date, the stops and the pace. Neither is safe by itself. A good company matters more.'),
T(['','Shared tour','Private tour'],[
['In the car','Driver and other travellers','You and the driver'],
['Price for one','About half','You pay for the whole car'],
['Hotel room','Your own, if you ask','Your own'],
['Tent','Your own, if you ask','Your own'],
['Stops','Set for the group','You decide'],
['Dates','Needs enough people','Your choice'],
['Best for','A first trip alone','Quiet, photos, fixed flights']]),
p('On our '+a(SH,'shared 3-day desert tour')+' you share a room or a tent only if you agree to it. You can add your own room and your own tent when you book. Ask for both in the same message.'),
p('The full price comparison is in '+a(PG,'private or group tour in Morocco')+'.'),
note('Not sure yet?','Mix the two. Take the shared tour for the desert, where the drive is longest. Then see Marrakech or Fes alone, with a guide for half a day.'),
h2('the-driver','Alone in the Car with the Driver'),
p('On a 3-day tour from Marrakech you spend 20 to 22 hours on the road. On a private tour, that is a long time with one person. So find out who he is before you get in.'),
UL('<strong>His name and the number plate.</strong> Ask for them the day before, and send them to someone at home.','<strong>The tourist sign.</strong> A 4x4 or minivan for tourists shows a “Transport Touristique” sign. Some large saloon cars have a yellow oval plate instead.','<strong>Your seat.</strong> Sit in the back if you prefer. You do not owe anyone a reason.','<strong>Where he sleeps.</strong> Ask this for the hotel and for the camp. A serious company is not surprised by the question.'),
p('There is more on permits and plates in '+a(PD,'how to choose a private driver')+'.'),
p('Most drivers talk about the road, their family and the next stop. “Are you married?” is a common question here, and often just small talk. A short answer is enough, and you can change the subject.'),
p('Comments about your body, a hand on your arm, or an invitation to his room are not small talk. You will find the steps to take further down.'),
p('Long silence is fine too. Bring headphones, and say on the first morning that you like to look out of the window.'),
h2('the-camp','The Night in the Desert Camp as a Solo Woman'),
p('You do not sleep alone in the dunes. You sleep in a camp with a team, and often with other guests. At our Merzouga camps the bathroom is inside your tent, even at the standard level. So you do not cross the camp at 3:00 in the morning.'),
fig('woman-alone-in-merzouga-dome-tent-fig.webp','Woman alone in a dome tent with a wide window over the desert'),
p('Camps in other areas can be different. In Zagora and Erg Chigaga, a standard camp often means shared toilets. Before you book any camp, ask these four things:'),
UL('Does the tent close from the inside, and how?','Is the bathroom in my tent?','Who stays at the camp all night, and where do they sleep?','Can my tent be near the team or near a family?'),
p('Tell us that you travel alone, and we ask the camp for a tent close to the team or to a family. When you arrive, look at the door while it is still light. If it does not close well, ask for another tent before dinner.'),
p('Do you want to walk on the dunes in the dark? Stay where you can see the camp lights, and tell the team first. Our guide to '+a(NC,'a night in a Sahara camp')+' covers the cold, the noise and the food.'),
note('Is the tent the part that worries you?','Then sleep in a hotel at the edge of the dunes. You have a real door with a key, and you can still ride a camel at sunset. Compare '+a(HC,'a hotel or a camp in Merzouga')+'.'),
h2('hour-by-hour','Three Days in the Desert, Hour by Hour'),
p('This is our '+a(PR,'private 3-day tour from Marrakech to Merzouga')+', seen from your seat. The shared tour follows the same road. Look at the last column: it shows who is around you at each moment.'),
T(['When','What happens','Who is there'],[
['Day 1, 08:00','We meet at your hotel, or at the gate nearest your riad','Your driver'],
['Midday','You walk up through Aït Ben Haddou, then have lunch','Driver, other visitors'],
['Evening','Dinner and your own room in the Dades Valley','Hotel staff, other guests'],
['Day 2, morning','A walk in the Todra Gorge','Driver, other visitors'],
['Before sunset','Camel ride of 45 minutes to 1 hour','Camel guide'],
['Night','Dinner, drums by the fire, your own tent','Camp team'],
['Day 3, sunrise','You climb the dune behind the camp','Camp team'],
['Daytime','9 to 10 hours on the road, with stops','Your driver'],
['19:00 to 20:00','Back at your hotel in Marrakech','Hotel staff']]),
fig('women-riding-camels-merzouga-solo-tour-fig.webp','Two travellers with headscarves riding camels in the orange dunes of Merzouga'),
p('Day 3 is the hardest one, because it is long and you are tired. Do you have one more day? Then ask us to add a night in Ouarzazate on the way back.'),
p('Also think about the signal. It is good in Merzouga village, weak between the dunes, and at some camps there is none. Before the camel ride, write home: “At the camp tonight, back online tomorrow morning.”'),
h2('group-turned-private','If Your Group Tour Becomes a Private Tour'),
p('This really happens. A shared tour needs enough people. When too few book, some companies offer you a private tour instead. One woman told a travel forum that the idea of so many hours alone with the driver then worried her.'),
p('You can say no. Nobody should change your tour without your clear yes. Before you pay any deposit, ask the company:'),
UL('How many people do you need for my date?','On which day will you tell me if it is not full?','If I do not want the private tour, do I get my money back?'),
p('On our shared tour the answer is simple. If not enough people book, you choose: another date, the private tour at its own price, or your deposit back.'),
h2('uncomfortable','What to Do If Someone Makes You Uncomfortable'),
p('Act early, while it is still small. You do not need proof, and you do not need to be polite. Start with the step that fits the moment:'),
UL('<strong>It is only awkward.</strong> Say it once, clearly: “Please do not talk about this.” Move to the back seat.','<strong>It does not stop.</strong> Write to the company, not only to the driver. Say what happened and at what time, and ask for another driver.','<strong>You feel unsafe.</strong> Go where people are: a hotel desk, a café, a petrol station, or the other guests at the camp. Stay there and call for help.','<strong>You are in danger, or someone touched you.</strong> Call the police, then your embassy.'),
T(['Who','Number','Where'],[
['Gendarmerie','177','On the road, in villages, in the desert'],
['Police','190','In towns and cities'],
['Ambulance','150','Illness or injury']]),
p('These are the numbers on the '+X('https://www.gov.uk/foreign-travel-advice/morocco/getting-help','UK help page for Morocco')+', checked on 1 January 2027. Save them before you leave, because the signal is weak in the dunes. The person who answers may not speak English, so ask someone at a hotel to help you call.'),
p('On our tours you can write to our team on WhatsApp, day and night, and not only to your driver. With any other company, ask for that second number before you leave.'),
h2('questions','Questions to Send Before You Book'),
p('Copy this list into WhatsApp. The answers matter, but the tone matters too. If a company laughs at your questions or does not answer them, book with another one.'),
UL('I am a woman travelling alone. Who will drive me, and when do I get his name?','Does the car have the tourist transport sign?','Where does the driver sleep at the hotel and at the camp?','What is the name of the camp, and is the bathroom inside my tent?','Will I have my own room and my own tent? Is there an extra cost?','Is the tour shared or private? Can that change?','Which number can I call at night, apart from the driver?','Are there any shopping stops?'),
p('Then read the newest reviews, and look for women who travelled alone. Read the bad ones first. One angry review can be bad luck. The same complaint twice is a reason to leave.'),
]
FAQ=[
('Will I be the only guest at the camp?','It can happen on a quiet night. Ask a few days before how many guests are booked. If you want company, take the shared tour, because your group comes with you.'),
('What should I wear on the desert tour?','Long loose trousers, a top that covers your shoulders, and a big scarf for the sun and sand. You do not need to cover your hair. In winter, add a warm jacket.'),
('Can I skip the camel ride?','Yes. Tell us before the trip, and a 4x4 takes you to the camp. You can still walk up the nearest dune for the sunset.'),
('Can I start in Fes instead of Marrakech?','Yes. We have private desert tours from Fes of 2, 3 and 4 days. Our shared 3-day tour starts and ends in Marrakech.'),
('Is one night in the desert enough for a first trip alone?','Yes. One night gives you the sunset, the stars and the sunrise. Would you like a slow day in the dunes too? Ask us to plan a second night.'),
]
FH,FI='Solo Female Desert Tour FAQ','solo-female-desert-faq'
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
asd=asd.replace(uls[0],rel(uls[0],[(SH,'Shared 3-Day Desert Tour from Marrakech'),(PR,'Private 3-Day Marrakech to Merzouga Tour'),('tours/merzouga-luxury-desert-camp.html','Merzouga Luxury Desert Camp')]))
asd=asd.replace(uls[1],rel(uls[1],[(NC,'Sleeping in a Sahara Desert Camp'),(SF,'Is Morocco Safe for Tourists?'),(PD,'Private Driver in Morocco')]))
sub(r'<aside>.*?</aside>',lambda k:asd,re.S)
sub(r'(<div class="page-hero__bg">)<img [^>]*>',lambda k:k[1]+f'<img src="/{I}{HERO}" alt="{HALT}" width="{HW}" height="{HH}" loading="eager" fetchpriority="high">')
sub(r'<h1>.*?</h1>',f'<h1>{H1}</h1>')
sub(r'(<p class="article__meta">.*?</svg> )[^<]*?( · )',lambda k:k[1]+'1 January 2027'+k[2],re.S)
sub(r'(<h2 id="hcta-title">).*?(</h2>)',lambda k:k[1]+CT+k[2])
sub(r'(<p class="hcta__sub">).*?(</p>)',lambda k:k[1]+CS+k[2],re.S)
i=s.index('</head>');head,body=s[:i],s[i:]
old=json.loads(next(z for z in re.findall(r'<script type="application/ld\+json">(.*?)</script>',head,re.S) if '"BlogPosting"' in z))
ot=re.search(r'<title>(.*?)</title>',head)[1];od=re.search(r'<meta name="description" content="([^"]*)"',head)[1]
head=head.replace(f'<title>{ot}</title>',f'<title>{TITLE}</title>').replace(f'content="{ot}"',f'content="{TITLE}"').replace(f'content="{od}"',f'content="{DESC}"')
head=re.sub(r'(<meta name="keywords" content=")[^"]*',lambda z:z[1]+KW,head)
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
r1('numberOfItems":86','numberOfItems":87');r1('These 86 guides','These 87 guides');r1('All articles</span><b>86</b>','All articles</span><b>87</b>');r1('Sahara Desert</span><b>18</b>','Sahara Desert</span><b>19</b>');r1('Search 86 articles','Search 87 articles')
li=re.search(r'\{[^{}]*"position":86,[^{}]*\}',b)[0]
r1(li,li+','+json.dumps({"@type":"ListItem","position":87,"name":H1,"url":url},ensure_ascii=False,separators=(',',':')))
k=b.index('id="sahara-desert-list">');i=b.index('<li>',k);j=b.index('</li>',i)+5
c=b[i:j]
c=re.sub(r'href="[^"]*"',f'href="{F}"',c,count=1)
c=re.sub(r'<img [^>]*>',f'<img src="/{I}{HERO}" alt="{H1}" width="{HW}" height="{HH}" loading="lazy">',c,count=1)
c=re.sub(r'(<h3 class="htour__title">).*?(</h3>)',lambda z:z[1]+H1+z[2],c)
c=re.sub(r'(<p class="htour__desc">).*?(</p>)',lambda z:z[1]+CARD+z[2],c)
b=b[:i]+c+'\n        '+b[i:]
m=rd('sitemap.xml');o='  <url><loc>https://moroccotourshub.com/'+SRC+'</loc><lastmod>2027-01-01</lastmod><changefreq>weekly</changefreq><priority>0.6</priority></url>'
assert m.count(o)==1;ml='\r\n' if '\r\n' in m else '\n'
m=m.replace(o,o+ml+o.replace(SRC,F))
L='<a href="../'+F+'">';W={}
for f,o,n in [
 (ST,'Joining a group for the desert leg is especially popular.</p>','Joining a group for the desert leg is especially popular. Are you a woman travelling alone? Read about '+L+'the driver, the camp and the night on a desert tour</a>.</p>'),
 (SF,'covers the cities that are easiest alone.</p>','covers the cities that are easiest alone. For the dunes, see '+L+'desert tours for a woman alone</a>.</p>'),
 (PG,'Tell us when you book, and we add your own room and tent for an extra cost.</p>','Tell us when you book, and we add your own room and tent for an extra cost. Women can also read '+L+'what to ask about the driver and the camp</a>.</p>'),
 (PD,'Compare private and group tours</a> first.</p>','Compare private and group tours</a> first. Women can also read our '+L+'solo female desert tour guide</a>.</p>')]:
    t=rd(f);assert t.count(o)==1,(f,t.count(o));W[f]=t.replace(o,n)
def box(src,dst,b,w,h,q):
    im=Image.open(I+src).convert('RGB').crop(b).resize((w,h),Image.LANCZOS);im.save(I+dst,'WEBP',quality=q,method=6);print(dst,os.path.getsize(I+dst)//1024,'KB')
box('merzouga-magic.webp',HERO,(0,200,1170,980),HW,HH,84)
box('dome-camp.jpg','woman-alone-in-merzouga-dome-tent-fig.webp',(0,520,1170,1300),900,600,74)
box('sahara-vibes.webp','women-riding-camels-merzouga-solo-tour-fig.webp',(0,400,1170,1180),900,600,76)
w=lambda f,t:open(f,'w',encoding='utf8',newline='').write(t)
w(F,s);w('blog.html',b.replace('\n',nl));w('sitemap.xml',m)
for f,t in W.items():w(f,t)
print('left:',re.findall(r'.{30}(?:July|August|summer).{30}',s[s.index('<h1>'):s.index('</article>')])[:8],re.findall(r'.{20}july-and-august.{20}',s)[:5])
