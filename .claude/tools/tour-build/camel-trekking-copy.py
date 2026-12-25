# One-off build of blog/camel-trekking-in-merzouga.html (2026-12-25). Do not re-run on the finished page.
import re,json,os
from PIL import Image
I='assets/images/'
def img(src,dst,w,h,q=80,top=.5):
    m=Image.open(I+src).convert('RGB'); W,H=m.size; n=int(W*h/w); y=int((H-n)*top)
    m.crop((0,y,W,y+n)).resize((w,h),Image.LANCZOS).save(I+dst,'WEBP',quality=q,method=6); print(dst,os.path.getsize(I+dst)//1024,'KB')
img('camel-caravan-dune-slope.jpg','camel-caravan-dune-slope-fig.webp',660,440,82,.74)
src=open('.claude/tools/tour-build/route-guide-copy.py',encoding='utf8').read()
exec(src[src.index('def mp('):src.index("T3='tours")])
F='blog/camel-trekking-in-merzouga.html'; U='https://moroccotourshub.com/'; url=U+F; HERO='camel-ride-full-moon.jpg'
H1='Camel Trekking in Merzouga: Rides, Comfort and Safety'; TITLE='Camel Trekking in Merzouga: Which Ride, Comfort and Safety'
DESC='Camel trekking in Merzouga, explained by a local agency: which ride to choose, how it feels, what to wear, who should skip it and how to check the camels.'
TS='tours/merzouga-sunset-camel-ride.html';TR='tours/merzouga-desert-camp-camel-ride.html';TK='tours/merzouga-camel-trek-2-nights.html';T3='tours/3-days-desert-tour-marrakech-to-merzouga.html'
BN='blog/sleeping-in-a-sahara-desert-camp.html';BK='blog/sahara-desert-with-kids.html';BW='blog/best-time-to-visit-sahara-desert.html';BD='blog/best-things-to-do-in-merzouga.html'
ABTA='https://www.abta.com/sustainability/animal-welfare/abta-animal-welfare-guidelines-basic-welfare-requirements-and'
PETA='https://www.peta.org/news/camel-rides-morocco-unethical/'
RSPCA='https://kb.rspca.org.au/knowledge-base/what-is-the-rspcas-view-on-camel-tour-rides/'
CDC='https://www.cdc.gov/yellow-book/hcp/family-travel/pregnant-travelers.html'
WHO='https://www.who.int/news-room/fact-sheets/detail/middle-east-respiratory-syndrome-coronavirus-(MERS-CoV)'
UL=lambda *x:'<ul class="article__ul">'+''.join(f'<li>{i}</li>' for i in x)+'</ul>'
note=lambda b,x:'<div class="note-callout" role="note"><svg aria-hidden="true" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="9"/><path d="M12 11v5M12 8h.01"/></svg><div><b>'+b+'</b><p>'+x+'</p></div></div>'
B=[
mp('Camel trekking in Merzouga can take 1.5 hours or three days. For a first ride, we suggest one hour to a desert camp and one hour back the next morning.','It is long enough to leave the village behind, and short enough for your legs.'),
p('We are a local agency, and we arrange these rides in the Erg Chebbi dunes. Here is how to pick yours, what it does to your body, and how to see if a camel is well treated.'),
h2('which-ride','Which Merzouga Camel Ride Should You Choose?'),
p('Choose by the hours in the saddle first, then by price. These are our three private rides:'),
table('',['Ride','In the saddle','Good for','From, per person'],[
[a(TS,'Sunset ride'),'45 minutes each way','You sleep in a hotel, or you are not sure you will like it','€30'],
[a(TR,'Overnight trek'),'About 1 hour each way','A first visit, with a night in a camp','€70'],
[a(TK,'2-night trek'),'1.5 hours, then 3 hours, then 1.5 to 2 hours','You love slow travel and want to go deeper into the dunes','€160']]),
mp('Are you between two choices? Take the shorter one.','You can always climb a dune on foot afterwards, and your legs will still work the next day.'),
p(f'If you come from Marrakech, you may not need a separate booking. The {a(T3,"3-day desert tour to Merzouga")} already has a camel ride and a night in a camp.'),
h2('uncomfortable','Is a Camel Ride Uncomfortable?'),
p('A little, yes. A camel sways from side to side, and its back is wide. Your inner thighs and your seat work the most.'),
p('It differs a lot between people. Some travellers feel their legs after ten minutes. Others feel nothing until the next morning. These things help:'),
UL('<strong>Move with the camel.</strong> Keep your back loose. If you sit stiff, every step hits you.',
'<strong>Change your legs.</strong> Many saddles have no stirrups, so your feet hang. Bend your knees from time to time.',
'<strong>Ask for another blanket.</strong> Do it before you leave, because the padding is fixed on the ground.',
'<strong>Walk for ten minutes.</strong> Tell the guide, and he stops the line. It is the best cure for sore legs.'),
fig('camel-caravan-dune-slope-fig.webp','Saddled camels with thick woven blankets walking down an Erg Chebbi dune').replace('width="900" height="600"','width="660" height="440"'),
h2('safe','Is Camel Riding Safe?'),
p('For most healthy people, yes. The camels walk, and a guide leads them on foot. But the saddle is high, so a fall can hurt you. Two moments need your attention:'),
UL('<strong>Getting up.</strong> The camel lifts its back legs first, and you tip forward. Hold the handle with both hands and keep your weight back.',
'<strong>Getting down.</strong> The front legs fold first, so you tip forward again. Stay in the saddle until the guide tells you to move.'),
p('Going down a steep dune feels the same, in slow motion. Keep one hand on the handle, even when you take a photo. Never walk close behind a camel, because it can kick.'),
mp(f'Wash your hands after you touch a camel, and do not drink raw camel milk. The {ext(WHO,"World Health Organization")} gives this advice because of the MERS virus.','It also tells people at higher risk of severe illness to avoid camels. If you are not sure, ask your doctor.'),
h2('who-should-not-ride','Who Should Not Ride a Camel?'),
p('You can visit the dunes without a saddle. We suggest another way in these cases:'),
UL(f'<strong>You are pregnant.</strong> The {ext(CDC,"US health agency CDC")} warns that riding animals brings a risk of falls and injury to the belly. Go to the camp by 4×4.',
'<strong>You have a bad back, hip or knee.</strong> The swaying and the first big tilt can hurt. Take the 4×4, or walk beside the camels on the sunset ride.',
'<strong>You are a heavier rider.</strong> Tell us your weight before you book. We ask the camel team for a strong animal, and we say so honestly if there is none.',
f'<strong>Your child is small.</strong> Many families put a young child in front of a parent. The travel association ABTA prefers one rider per camel. If you do too, one parent can go by 4×4 with the child. Our page about the {a(BK,"Sahara with kids")} helps you choose by age.'),
note('Not sure about the ride?','Tell us before the trip, not at the saddle. We can plan a 4×4 to the camp and give you the price before you book.'),
h2('ethical','Is Camel Riding in Morocco Ethical?'),
p('People disagree, and you should know both sides.'),
UL(f'<strong>Against:</strong> {ext(PETA,"PETA")} says it is never acceptable to ride a camel. Its report describes beaten and chained animals in Morocco, and it names Merzouga among the places with rides.',
f'<strong>With conditions:</strong> {ext(ABTA,"ABTA, the British travel association")}, accepts rides under strict rules. It asks for one rider per camel and no riding before the age of four. It also asks for shade, water, an hour of rest between rides and no work in the hottest hours.'),
p('We arrange rides, so we are not neutral. We work with camel teams we know. Their animals rest between rides and are never made to run. Still, look for yourself before you get on:'),
UL('<strong>Skin:</strong> no open wounds, and no raw or bald patches near the saddle.',
'<strong>Body:</strong> no sharp bones under the skin, and no limp.',
'<strong>Eyes and mood:</strong> clear eyes and a calm animal, often chewing.',
f'<strong>Rope:</strong> a halter around the head is kinder than a peg through the nose. {ext(RSPCA,"RSPCA Australia")} calls nose pegs painful and not justified.',
'<strong>Place:</strong> shade and water where the camels wait.'),
p('If something looks wrong, do not ride that camel. Tell the guide, or message us from the spot, and we look for another solution with you.'),
p('Do you prefer not to ride at all? We respect that. You still have the dunes, the stars and the '+a(BD,'other things to do in Merzouga')+'.'),
h2('what-to-wear','What to Wear on a Camel Ride'),
p('Think about your legs first. The wool blanket scratches bare skin, and the sun reaches you from the sand too.'),
UL('<strong>Trousers:</strong> long, soft and without a thick seam on the inside. Tight jeans are the worst choice.',
'<strong>Shoes:</strong> closed trainers. Sandals slip off when your feet hang.',
'<strong>Scarf:</strong> about two metres of cotton. Your guide can show you how to tie it around your head.',
'<strong>Sun:</strong> sunglasses and sun cream, also on the back of your hands.',
'<strong>Evening:</strong> a jacket on your back or tied to the saddle, because you ride at sunset.'),
mp('Leave loose hats, big cameras and heavy bags in the car.',f'Are you staying the night? Our page about {a(BN,"sleeping in a desert camp")} has the full packing list. For the weather in your month, see the {a(BW,"best time to visit the Sahara")}.'),
]
FAQ=[
('Do I need riding experience for a camel trek?','No. The guide holds the rope and leads the camels, tied in a line. You do not steer. If you can climb onto a high bench, you can usually get into the saddle while the camel is on its knees.'),
('Are they camels or dromedaries?','They are dromedaries, the camels with one hump. In Morocco everybody calls them camels in English. The saddle sits around the hump, and the thick blankets make it flat.'),
('Can we take photos while we ride?','Yes, with a phone on a wrist strap or a small camera on a cord. Keep one hand on the saddle. For better pictures, give your phone to the guide at the sunset stop.'),
('Does travel insurance cover camel riding?','Not always. Some policies exclude it or limit the cover. Look for “camel” or “animal riding” in your policy, and ask the insurer to confirm by email before you travel.'),
('Can we reach the desert camp without riding?','Yes. A 4×4 can take you to the camp while your friends ride. You meet again there. Ask us when you book, so the car is ready and you know the price.'),
]
FH,FI='FAQ: Camel Trekking in the Merzouga Dunes','camel-trekking-faq'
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
asd=asd.replace(uls[0],rel(uls[0],[(TS,'Merzouga Sunset Camel Ride'),(TR,'Overnight Camel Trek in Merzouga'),(TK,'2-Night Camel Trek in Merzouga'),(T3,'3-Day Marrakech to Merzouga Desert Tour')]))
asd=asd.replace(uls[1],rel(uls[1],[(BN,'Sleeping in the Sahara Desert'),(BD,'Best Things to Do in Merzouga'),(BK,'Sahara Desert with Kids')]))
sub(r'<aside>.*?</aside>',lambda k:asd,re.S)
sub(r'<img src="/assets/images/camel-ride-full-moon\.jpg"[^>]*>',f'<img src="/assets/images/{HERO}" alt="Camel trekking in Merzouga: three riders and a guide under a full moon" width="940" height="943" loading="eager" fetchpriority="high">')
sub(r'<img class="hcta__bg"[^>]*>','<img class="hcta__bg" src="/assets/images/merzouga-caravan-sunset.jpg" alt="Camel caravan in the Merzouga dunes at sunset" width="1600" height="1066" loading="lazy">')
sub(r'<h1>.*?</h1>',f'<h1>{H1}</h1>')
sub(r'(<p class="article__meta">.*?</svg>).*?</p>',lambda k:k[1]+' 26 August 2026 · Updated 25 December 2026 · Morocco Tours Hub team</p>',re.S)
sub(r'(<h2 id="hcta-title">).*?(</h2>)',lambda k:k[1]+'Plan Your Camel Ride in Merzouga'+k[2])
sub(r'(<p class="hcta__sub">).*?(</p>)',lambda k:k[1]+'Send us your date, the number of riders and any worry about the saddle. We suggest the ride that fits you.'+k[2],re.S)
sub(r'<title>.*?</title>',f'<title>{TITLE}</title>')
for k in ('name="description"','property="og:description"','name="twitter:description"'): sub(rf'(<meta {k} content=")[^"]*',lambda z:z[1]+DESC)
for k in ('property="og:title"','name="twitter:title"'): sub(rf'(<meta {k} content=")[^"]*',lambda z:z[1]+TITLE)
sub(r'<meta property="og:type" content="website">','<meta property="og:type" content="article">')
sub(r'(<meta name="keywords" content=")[^"]*',lambda z:z[1]+'camel trekking in merzouga, camel ride in merzouga, camel trekking morocco, is camel riding ethical in morocco, what to wear on a camel ride')
ld=lambda d:'<script type="application/ld+json">'+json.dumps(d,ensure_ascii=False,separators=(',',':'))+'</script>'
mb=json.loads(next(x for x in re.findall(r'<script type="application/ld\+json">(.*?)</script>',m,re.S) if '"BlogPosting"' in x))
mb.update(headline=H1,description=DESC,image=U+I+HERO,datePublished='2026-08-26',dateModified='2026-12-25',mainEntityOfPage=url if isinstance(mb.get('mainEntityOfPage'),str) else {**mb['mainEntityOfPage'],'@id':url})
print('schema:',{k:v for k,v in mb.items() if k not in('author','publisher')})
bc={"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":i+1,"name":n,"item":x} for i,(n,x) in enumerate([("Home",U),("Blog",U+"blog.html"),(H1,url)])]}
fq={"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":x}} for q,x in FAQ]}
sub(r'<script type="application/ld\+json">\{"@context":"https://schema.org","@type":"Article".*?</script>',lambda z:ld(mb)+'\n'+ld(bc)+'\n'+ld(fq))
out={F:s.replace('\n',nl)}
def edit(f,pairs):
    t=open(f,encoding='utf8',newline='').read()
    for o,n in pairs: assert t.count(o)==1,(f,o,t.count(o)); t=t.replace(o,n)
    out[f]=t
OLD='Camel Trekking in Merzouga: Everything You Need to Know'
b=open('blog.html',encoding='utf8').read(); d=re.search(r'<p class="htour__desc">(What a Merzouga camel trek is really like.*?)</p>',b)[1]
edit('blog.html',[(f'{HERO}" alt="{OLD}" width="1200" height="800"',f'{HERO}" alt="Three camel riders and a guide under a full moon" width="940" height="943"'),(f'<h3 class="htour__title">{OLD}</h3>',f'<h3 class="htour__title">{H1}</h3>'),(d,'Three Merzouga rides compared by hours in the saddle, plus comfort, safety, animal welfare and what to wear.')])
edit('sitemap.xml',[(url+'</loc><lastmod>2026-11-09',url+'</loc><lastmod>2026-12-25')])
for f,t in out.items(): open(f,'w',encoding='utf8',newline='').write(t)
print('written',list(out))
