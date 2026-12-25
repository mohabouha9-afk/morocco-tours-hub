# One-off build of blog/sleeping-in-a-sahara-desert-camp.html (2026-12-25). Do not re-run on the finished page.
import re,json,os
from PIL import Image
I='assets/images/'
def img(src,dst,w,h,q=78,top=.5):
    m=Image.open(I+src).convert('RGB'); r=w/h; W,H=m.size
    if W/H>r: n=int(H*r); m=m.crop(((W-n)//2,0,(W-n)//2+n,H))
    else: n=int(W/r); y=int((H-n)*top); m=m.crop((0,y,W,y+n))
    m.resize((w,h),Image.LANCZOS).save(I+dst,'WEBP',quality=q,method=6); print(dst,os.path.getsize(I+dst)//1024,'KB')
HERO='sahara-stars-dunes-wide.webp'; CARD='sahara-stars-dunes-card.webp'
img('cta-stars.jpg',HERO,1170,780,74,1); img('cta-stars.jpg',CARD,900,600,72,1)
img('desert-camp-night-dunes.jpg','desert-camp-night-dunes-card.webp',705,470,80,.95)
img('erg-chebbi-dune-walkers.jpg','erg-chebbi-dune-walkers-fig.webp',900,600)
src=open('.claude/tools/tour-build/route-guide-copy.py',encoding='utf8').read()
exec(src[src.index('def mp('):src.index("T3='tours")])
F='blog/sleeping-in-a-sahara-desert-camp.html'; U='https://moroccotourshub.com/'; url=U+F
H1='Sleeping in the Sahara Desert in Morocco'; TITLE=H1+': What to Expect'
DESC='What is a night in a Sahara desert camp like? See the evening hour by hour in Merzouga: sunset times, dinner, the cold, toilets, sunrise and what to pack.'
TR='tours/merzouga-desert-camp-camel-ride.html';TL='tours/merzouga-luxury-desert-camp.html';TK='tours/merzouga-camel-trek-2-nights.html'
TS='tours/merzouga-sunset-camel-ride.html';TA='tours/agafay-desert-camp-overnight.html';TG='tours/merzouga-stargazing-night.html';T3='tours/3-days-desert-tour-marrakech-to-merzouga.html'
BL='blog/luxury-vs-standard-desert-camp.html';BW='blog/best-time-to-visit-sahara-desert.html';BK='blog/sahara-desert-with-kids.html'
UL=lambda *x:'<ul class="article__ul">'+''.join(f'<li>{i}</li>' for i in x)+'</ul>'
B=[
mp('Sleeping in the Sahara Desert in Morocco starts with a camel ride at sunset. Then come dinner, drums by the fire and a bed in a tent between the dunes.','You get up in the dark for the sunrise, and you are back in the village at about 9:00.'),
p('We are a local agency, and we arrange these nights in Merzouga, beside the Erg Chebbi dunes. This page follows one real night, including the questions guests are shy to ask.'),
h2('hour-by-hour','A Night in a Merzouga Desert Camp, Hour by Hour'),
p('The evening starts earlier in winter, because the sun sets earlier. This is our usual programme:'),
table('',['When','What happens','Good to know'],[
['15:45 in winter, 18:00 in summer','You meet your camel guide in Merzouga','Big bags stay in the car'],
['Before sunset','About an hour by camel, with a stop on a ridge','A 4×4 is possible too'],
['Dusk','Mint tea, and you find your tent','Sandboards are there to try'],
['After dark','Dinner, then drums by the fire','Bring a jacket, even in spring'],
['30 minutes before sunrise','We wake you, and you climb a dune','Take water and a torch'],
['About 9:00','After breakfast, you are taken back to Merzouga','By camel or 4×4']]),
mp('Try to reach Merzouga by mid-afternoon. If you arrive after sunset, a 4×4 can take you to the camp in the dark, but you miss the best hour.','We often suggest a village hotel instead, and the camp on the next evening.'),
h2('sunset-sunrise-times','Sunset, Sunrise and Dark Sky Times'),
p('In Merzouga, the sun sets at about 17:35 in January and 19:20 in July. The stars are at their best about an hour and a half later, when the sky is fully dark:'),
table('',['Mid-month','Sunset','Full dark','Sunrise'],[
['January','17:35','19:00','07:15'],['April','18:45','20:10','05:50'],['July','19:20','20:55','05:25'],['October','17:45','19:05','06:20']]),
'<p class="dt-acc__note">Rounded times for 2027, in Moroccan time (GMT). High dunes hide the sun for a few minutes more.</p>',
mp('So the wake-up changes a lot. In January we wake you at about 6:45. In July it is before 5:00.','If you want both the sunrise and some sleep, winter and late autumn are kinder.'),
p(f'The moon matters as much as the month. A full moon lights the dunes, but it hides the faint stars. For the Milky Way, come near the new moon between June and September. Our {a(TG,"stargazing night in Merzouga")} lists the best dates for 2027.'),
h2('dinner-music','Dinner and Music at the Camp'),
p('Dinner is Moroccan: salads, a tagine and fruit. It is included, with mint tea and water. If you are vegetarian or have an allergy, tell us when you book. The shops are an hour away by camel, so the cook needs to know before.'),
p('After dinner the team lights the fire and plays Berber songs on drums. You can clap, try a drum or just listen. Nobody minds if you leave early.'),
p('Your tour is private, but a camp has other guests. On busy dates the fire is shared, and it can be loud. If you want a quiet evening, say so before you book. We look for a smaller camp, and we ask when the music stops.'),
h2('toilets-power','Toilets, Showers and Phone Charging at Night'),
p('At our Merzouga camps, the toilet and shower are inside your own tent, even at the standard level. You do not cross the sand at 3:00 to find them.'),
p(f'Other areas are different. In Erg Chigaga and Zagora, a standard camp often means a shared block. Our {a(BL,"comparison of standard and luxury camps")} shows the bathroom, the heating and the price at each level.'),
fig('desert-camp-night-dunes-card.webp','Lit tents of a Sahara desert camp between dark dunes at night').replace('width="900" height="600"','width="705" height="470"'),
p('Charge your phone in the car on the way to Merzouga. In simpler camps the power can go off during the night. Keep a small torch beside the bed, because a tent without a lamp is completely dark.'),
h2('cold-at-night','Is the Sahara Desert Cold at Night?'),
mp('In winter, yes. Merzouga nights average about 4 °C in January, and some fall to zero. In April the average is 15 °C, and in October 17 °C.','In July it is not cold at all. Nights stay near 28 °C, and the tent can feel hot.'),
p('Most people sleep warm and then freeze at sunrise. The coldest moment is outside, on top of a dune, before the sun is up. Dress for that half hour.'),
UL('<strong>In winter:</strong> sleep in dry socks and a hat. Put your jacket next to the bed. Ask for one more blanket at dinner, not at midnight.',
f'<strong>Always cold?</strong> Ask us for a tent with a heater. Our {a(TL,"luxury camp in Merzouga")} has one.',
f'<strong>In July and August:</strong> choose a tent with air conditioning, or move your trip. Our guide to the {a(BW,"best time for the Sahara")} compares all 12 months.'),
h2('safe-to-sleep','Is It Safe to Sleep in the Desert?'),
p('For most travellers, yes. You sleep in an organised camp with a team, not alone in the dunes. These are the real risks, and what to do about them:'),
UL('<strong>Losing your way.</strong> At night all dunes look the same. Stay where you can see the camp lights, and tell someone if you go for a walk.',
f'<strong>Scorpions.</strong> They are a summer risk. Morocco counted {ext("https://lematin.ma/societe/piqures-de-scorpions-plus-de-20500-cas-en-2025/353389","more than 20,500 stings in 2025")}, most of them in the warm months. Wear closed shoes after dark. Shake out shoes and clothes in the morning, and keep your bag closed.',
'<strong>Wind.</strong> A strong wind blows fine sand into the tent. Close the door and your bag, and keep a scarf near you.',
'<strong>Falling on the dunes.</strong> The sand is soft, but the legs get tired. Walk up slowly and use the crest.'),
p('If a scorpion stings you, wake the camp team at once. The Moroccan poison centre answers day and night on 0801 000 180. Merzouga has no hospital. The nearest towns are Rissani and Erfoud, so do not wait until morning.'),
p(f'Do you travel with children? We wrote a separate page about the {a(BK,"Sahara with kids")}, by age.'),
h2('sleeping-outside','Sleeping Outside Under the Stars'),
p('Some guests want to sleep on the sand, not in the tent. Ask us before you book. It depends on the camp, the wind and the season, so we check first.'),
p('There is a catch. The warm nights are also the scorpion months. Ask for a raised bed or a thick mattress on a carpet, and keep your tent as plan B. In winter, stay outside for the stars and sleep inside.'),
p(f'If the tent matters less to you than the silence, look at our {a(TK,"2-night camel trek")}. The second night is in a small nomad camp without electricity.'),
h2('who-should-skip','Who Should Skip the Camp Night'),
p('A camp night is not right for everyone. In these cases, we suggest something else:'),
UL(f'<strong>You sleep very lightly.</strong> Book a hotel in Merzouga village and take the {a(TS,"sunset camel ride")}. You see the dunes in the best light, and you sleep behind walls.',
f'<strong>You have only one night from Marrakech.</strong> Merzouga is too far. A {a(TA,"night in the Agafay desert")} is about 40 minutes away. It is stone desert, without high dunes.',
'<strong>You have back pain or you are pregnant.</strong> Leave the camel and go to the camp by 4×4. The night itself stays the same.',
'<strong>You cannot stand heat.</strong> Avoid June, July and August, or stay in an air-conditioned hotel.'),
fig('erg-chebbi-dune-walkers-fig.webp','Two people walking up an Erg Chebbi dune in soft morning light'),
h2('what-to-pack','What to Pack for One Night'),
p('Take one small bag. The camel carries you, not your suitcase, and the rest is safe to leave in the car. We put these things on the list:'),
UL('<strong>For the ride:</strong> long trousers, closed shoes, a scarf, sunglasses and sun cream.',
'<strong>For the night:</strong> a torch, a power bank, earplugs, a toothbrush and your medicine.',
'<strong>For the cold:</strong> a warm layer in spring and autumn. From December to February, add a thick jacket, a hat and gloves.',
'<strong>Always with you:</strong> passport, money and phone.'),
p('Put your phone or camera in a plastic bag when the wind blows. Fine sand gets into everything.'),
p(f'When you are ready, the {a(TR,"overnight camel trek in Merzouga")} starts at €70 per person. It includes the camel, the tent, dinner and breakfast. Are you coming from Marrakech? The {a(T3,"3-day desert tour to Merzouga")} includes the camp night too.'),
]
FAQ=[
('Will we hear other guests at night?','Perhaps a little. Tent walls are fabric, so voices and snoring can carry. Bring earplugs and ask for a tent at the edge of the camp, away from the fire.'),
('Is there Wi-Fi in a desert camp?','Do not count on it. Our luxury camp in Merzouga has none. Send your messages and save your maps in the village, and tell your family you may be offline until morning.'),
('Can we drink alcohol at the camp?','Our luxury camp in Merzouga does not sell it, but you may bring your own bottle. Buy it before you reach Merzouga. For another camp, ask us first.'),
('Can I sleep in a desert camp alone?','Yes. You have your own tent and your own camel guide, even if you book for one. If you are a woman travelling alone, tell us, and we ask for a tent close to the team or to a family.'),
('Is one night in the desert enough?','One night gives you a sunset, the stars and a sunrise. Two nights are better after a long drive, because you have a full day to rest or explore. It is also a second chance if clouds or wind spoil the first evening.'),
]
FH,FI='Sleeping in the Sahara: FAQ','desert-night-faq'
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
asd=asd.replace(uls[0],rel(uls[0],[(TR,'Overnight Camel Trek in Merzouga'),(TL,'Merzouga Luxury Desert Camp'),(TK,'2-Night Camel Trek in Merzouga'),(T3,'3-Day Marrakech to Merzouga Desert Tour')]))
asd=asd.replace(uls[1],rel(uls[1],[(BL,'Luxury vs Standard Desert Camp'),(BW,'Best Time to Visit the Sahara Desert'),(BK,'Sahara Desert with Kids')]))
sub(r'<aside>.*?</aside>',lambda k:asd,re.S)
sub(r'<img src="/assets/images/desert-camp\.webp"[^>]*>',f'<img src="/assets/images/{HERO}" alt="Sleeping in the Sahara Desert in Morocco: stars above the dunes at night" width="1170" height="780" loading="eager" fetchpriority="high">')
sub(r'<img class="hcta__bg"[^>]*>','<img class="hcta__bg" src="/assets/images/desert-camp.webp" alt="Lanterns in front of a large tent at a Sahara desert camp in the evening" width="2240" height="1260" loading="lazy">')
sub(r'<h1>.*?</h1>',f'<h1>{H1}</h1>')
sub(r'(<p class="article__meta">.*?</svg>).*?</p>',lambda k:k[1]+' 6 September 2026 · Updated 25 December 2026 · Morocco Tours Hub team</p>',re.S)
sub(r'(<h2 id="hcta-title">).*?(</h2>)',lambda k:k[1]+'Plan Your Night in the Sahara'+k[2])
sub(r'(<p class="hcta__sub">).*?(</p>)',lambda k:k[1]+'Send us your date and tell us how you sleep. We suggest a camp, and we tell you what the night will be like that week.'+k[2],re.S)
sub(r'<title>.*?</title>',f'<title>{TITLE}</title>')
for k in ('name="description"','property="og:description"','name="twitter:description"'): sub(rf'(<meta {k} content=")[^"]*',lambda z:z[1]+DESC)
for k in ('property="og:title"','name="twitter:title"'): sub(rf'(<meta {k} content=")[^"]*',lambda z:z[1]+TITLE)
for k in ('property="og:image"','name="twitter:image"'): sub(rf'(<meta {k} content=")[^"]*',lambda z:z[1]+U+I+HERO)
sub(r'<meta property="og:type" content="website">','<meta property="og:type" content="article">')
sub(r'(<meta name="keywords" content=")[^"]*',lambda z:z[1]+'sleeping in the sahara desert, sahara desert camp, overnight stay sahara desert morocco, sahara desert at night, night in merzouga desert camp')
ld=lambda d:'<script type="application/ld+json">'+json.dumps(d,ensure_ascii=False,separators=(',',':'))+'</script>'
mb=json.loads(next(x for x in re.findall(r'<script type="application/ld\+json">(.*?)</script>',m,re.S) if '"BlogPosting"' in x))
mb.update(headline=H1,description=DESC,image=U+I+HERO,datePublished='2026-09-06',dateModified='2026-12-25',mainEntityOfPage=url if isinstance(mb.get('mainEntityOfPage'),str) else {**mb['mainEntityOfPage'],'@id':url})
print('schema:',{k:v for k,v in mb.items() if k not in('author','publisher')})
bc={"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":i+1,"name":n,"item":x} for i,(n,x) in enumerate([("Home",U),("Blog",U+"blog.html"),(H1,url)])]}
fq={"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":x}} for q,x in FAQ]}
sub(r'<script type="application/ld\+json">\{"@context":"https://schema.org","@type":"Article".*?</script>',lambda z:ld(mb)+'\n'+ld(bc)+'\n'+ld(fq))
out={F:s.replace('\n',nl)}
def edit(f,pairs):
    t=open(f,encoding='utf8',newline='').read()
    for o,n in pairs: assert t.count(o)==1,(f,o,t.count(o)); t=t.replace(o,n)
    out[f]=t
OLD='What Is It Like to Sleep in a Sahara Desert Camp?'
b=open('blog.html',encoding='utf8').read(); d=re.search(r'<p class="htour__desc">(Everything a night in a Sahara desert camp.*?)</p>',b)[1]
edit('blog.html',[(f'<img src="/assets/images/desert-camp.webp" alt="{OLD}" width="1200" height="800"',f'<img src="/assets/images/{CARD}" alt="Stars above the Sahara dunes at night" width="900" height="600"'),(f'<h3 class="htour__title">{OLD}</h3>',f'<h3 class="htour__title">{H1}</h3>'),(d,'One night in a Merzouga camp, hour by hour: sunset and sunrise times, the cold, toilets, noise and what to pack.')])
edit('sitemap.xml',[(url+'</loc><lastmod>2026-11-09',url+'</loc><lastmod>2026-12-25')])
for f,t in out.items(): open(f,'w',encoding='utf8',newline='').write(t)
print('written',list(out))
