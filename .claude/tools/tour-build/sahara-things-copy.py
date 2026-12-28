# Sahara things-to-do post, 2026-12-28. Takes the travel tips post as shell. Run once, never again after text fixes.
import re,json,os,sys
from PIL import Image
PH=sys.argv[1]
F='blog/things-to-do-sahara-desert-morocco.html';SRC='blog/morocco-travel-tips-first-time-visitors.html'
U='https://moroccotourshub.com/';url=U+F;I='assets/images/'
HERO='merzouga-orange-dunes-shadow-hero.webp';HALT='Things to do in the Sahara Desert in Morocco start here: orange dunes at Merzouga in low sun'
TITLE='Things to Do in the Sahara Desert, Morocco: What and Where'
H1='Things to Do in the Sahara Desert in Morocco'
DESC='Things to do in the Sahara Desert in Morocco: camel rides, dune walks, dark skies and oasis villages, with the best desert for each, times and prices.'
Z2='tours/2-day-marrakech-to-zagora-desert-tour.html';M3='tours/3-days-desert-tour-marrakech-to-merzouga.html';C3='tours/3-day-marrakech-erg-chigaga-tour.html';C4='tours/4-day-marrakech-erg-chigaga-tour.html';O6='tours/6-day-marrakech-zagora-ouzina-merzouga-tour.html';B7='tours/7-day-marrakech-erg-chigaga-merzouga-tour.html';F3='tours/3-day-fes-to-merzouga-desert-tour.html'
CC='tours/erg-chigaga-luxury-desert-camp.html';SR='tours/merzouga-sunset-camel-ride.html';QU='tours/merzouga-quad-biking.html';BG='tours/merzouga-buggy-tour.html';X4='tours/merzouga-4x4-desert-day-tour.html';MF='tours/merzouga-medfouna-cooking-class.html'
MZ='blog/best-things-to-do-in-merzouga.html';VS='blog/merzouga-or-zagora.html';SL='blog/sleeping-in-a-sahara-desert-camp.html';BT='blog/best-time-to-visit-sahara-desert.html';CT='blog/camel-trekking-in-merzouga.html';AG='destinations/agafay.html';HB='destinations/erg-chigaga-zagora.html'
NF='https://fr.hespress.com/468351-la-21e-edition-du-festival-international-des-nomades-souvre-a-mhamid-el-ghizlane.html';ZF='https://snrtnews.com/fr/article/festival-zamane-2026-mhamid-el-ghizlane-met-lahidous-a-lhonneur-du-3-au-6-decembre-161846';DF='https://lematin.ma/regions/erfoud-accueille-la-15e-edition-du-sidattes-du-28-octobre-au-1er-novembre/371239'
TOC=[]
a=lambda u,t:f'<a href="../{u}">{t}</a>'
x=lambda u,t:f'<a href="{u}" target="_blank" rel="noopener">{t}</a>'
def h2(i,t):TOC.append((i,t));return f'<h2 class="article__h2" id="{i}">{t}</h2>'
def p(*s):return f'<p>{s[0]}</p>' if len(s)==1 else '<p class="m-paras">'+' '.join(f'<span>{z}</span>' for z in s)+'</p>'
UL=lambda *l:'<ul class="article__ul">'+''.join(f'<li>{z}</li>' for z in l)+'</ul>'
def T(head,rows):
    return '<div class="dt-acc-wrap"><table class="dt-acc sdh-table mz-months wk-table"><thead><tr>'+''.join(f'<th scope="col">{z}</th>' for z in head)+'</tr></thead><tbody>'+''.join(f'<tr><th scope="row">{r[0]}</th>'+''.join(f'<td>{z}</td>' for z in r[1:])+'</tr>' for r in rows)+'</tbody></table></div>'
fig=lambda n,alt:f'<figure class="article__fig"><img src="/{I}{n}" alt="{alt}" width="900" height="600" loading="lazy"></figure>'
note=lambda b,t:f'<div class="note-callout" role="note"><svg aria-hidden="true" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="9"/><path d="M12 11v5M12 8h.01"/></svg><div><b>{b}</b><p>{t}</p></div></div>'
B=[
p('The best things to do in the Sahara Desert in Morocco are a sunset camel ride, a night in a dune camp, a climb for sunrise and a slow drive through the oasis villages. No single place is best for all of them.','Our 7-day desert route goes from the high dunes of Merzouga to the empty ones of Erg Chigaga, with Ouzina and Zagora between them. Here is what each place does best.'),
h2('which-place','Sahara Desert Activities: Which Place Is Best for Each'),
p('Merzouga has the most to do, Erg Chigaga is the quietest, and Zagora is the closest to Marrakech. Pick the activity you care about most, then go where it is best.'),
T(['Activity','Best place','Time','Cost'],[
['Sunset camel ride','Merzouga','2.5 hours',a(SR,'From €30')+' per person'],
['Climbing a high dune','Merzouga','1 to 2 hours','Free'],
['Quad or buggy','Merzouga','1 or 2 hours',a(QU,'Quad from €45')+', '+a(BG,'buggy from €80')],
['Gnawa music','Khamlia, near Merzouga','About 1 hour','A tip, or in our '+a(X4,'4×4 day')],
['Silence and dark sky','Erg Chigaga','1 or 2 nights',a(CC,'Camp from €190')+' per person'],
['Sandboarding','Merzouga or Erg Chigaga','30 to 60 minutes','Free at our camps'],
['Off-road crossing','Zagora to Ouzina','1 day','Part of our '+a(O6,'6-day tour')],
['Palm groves and clay villages','Zagora and the Draa Valley','Half a day','Free'],
['A dune walk with few people','Ouzina','1 to 2 hours','Free']]),
p('The prices are our own “From” prices. The camp price at Erg Chigaga includes the 4×4 from M’Hamid, the camel ride and dinner.'),
h2('erg-chebbi','What to Do in Erg Chebbi, Merzouga'),
p('Come to Erg Chebbi for height and choice. The dunes reach about 150 m, and the paved road goes right up to them.','Camels, quads, sandboards and music are all within a few kilometres of Merzouga village.'),
p('So the risk here is doing too much. We suggest one loud thing and one quiet thing a day: a quad in the morning, for example, and a dune on foot before sunset.'),
p('Our guide to the '+a(MZ,'best things to do in Merzouga')+' has 15 ideas, with the best hour and the cost of each.'),
h2('erg-chigaga','What to Do in Erg Chigaga'),
p('Come to Erg Chigaga for silence. The dunes start about 50 km after M’Hamid, where the paved road ends. A 4×4 needs 2 hours, or up to 3 when the sand is soft.','They are lower than at Merzouga, about 50 to 60 m. But the sand field is wider, and no village stands beside it.'),
UL('<strong>Ride a camel at sunset.</strong> It takes about an hour with your guide, with a stop on a high dune.',
'<strong>Take a sandboard</strong> to the slope next to the camp. Go before dinner, when the sand is cool.',
'<strong>Stay up for the stars.</strong> There are no street lights for many kilometres. Choose a date near the new moon.',
'<strong>Cross Lake Iriqui.</strong> It is a wide, cracked lake bed on the way out to Foum Zguid. It is usually dry, and it fills only after heavy rain.',
'<strong>Stop in M’Hamid on a Monday.</strong> That is market morning, and the last market before the sand.'),
p('Buy water, sunscreen and batteries in Zagora or M’Hamid. There is no shop in the dunes.'),
h2('zagora-draa','What to Do in Zagora and the Draa Valley'),
p('Come to Zagora for the oasis, not for high dunes. From Agdz the road follows the Draa river and its palm groves for almost two hours.'),
fig('draa-valley-palm-grove-road-fig.webp','Straight road through a large palm grove in the Draa Valley, with a bare mountain behind'),
UL('<strong>Walk under the palms in Amezrou,</strong> about 3 km south of Zagora. It has clay houses and an old Jewish quarter known for its silverwork.',
'<strong>See the green pottery of Tamegroute,</strong> 18 km south of Zagora. The village also keeps a library of old handwritten books. It opens when the keeper is there, and photos are not allowed inside.',
'<strong>Go to Zagora market</strong> on a Wednesday or Sunday morning.',
'<strong>Stop at the Tinfou dunes,</strong> about 28 km south. They are small, so see them as a photo stop on the road to M’Hamid.',
'<strong>Ride a camel to the camp.</strong> On our '+a(Z2,'2-day Zagora tour')+' it waits for you before sunset.'),
p('Not sure if this is enough desert for you? Compare '+a(VS,'Merzouga and Zagora')+' by dunes, hours and price.'),
h2('ouzina','What to Do in Ouzina'),
p('Come to Ouzina for a small village with ochre dunes behind it and few visitors. It lies south of Merzouga, on the old Paris–Dakar rally tracks.','Many tours drive past. We sleep here, in a guesthouse at the foot of the dunes.'),
p('The programme is short. Climb the dunes for sunset, look at the stars, and walk on the sand again in the cool of the morning.','On the way to Merzouga you can see old rock carvings near Taouz, then hear the Gnawa drums in Khamlia.'),
p('Ouzina also cuts a long day in two. From Zagora to Merzouga is about 230 km, most of it on tracks.','Do not drive it alone. Cafés are rare out there, so our driver carries the water and the snacks.'),
h2('without-camel','Things to Do in the Sahara Without a Camel Ride'),
p('You can enjoy every one of these deserts without sitting on a camel. Tell us before the trip, and we change the plan.'),
fig('sahara-high-dune-sunrise-fig.webp','High dune with rippled sand in the soft light of sunrise in the Moroccan Sahara'),
UL('<strong>Go to the camp by 4×4.</strong> In Merzouga we arrange the car for guests who do not ride. In Erg Chigaga the 4×4 takes you to the camp anyway.',
'<strong>Ride one way only.</strong> Take the camel in at sunset and the 4×4 out in the morning.',
'<strong>Walk beside the camels.</strong> They go at walking speed, and you see the same sunset.',
'<strong>Bake desert bread.</strong> In our '+a(MF,'medfouna class')+' you fill it, close it and eat it hot.',
'<strong>Drink tea with a nomad family</strong> on our '+a(X4,'4×4 day around Erg Chebbi')+'.'),
p('If your back or knees hurt, choose Merzouga, because the road is paved all the way. Erg Chigaga starts with two hours of bumps.','If you want to try, read '+a(CT,'how a camel ride feels')+' first.'),
h2('how-many-days','How Many Days You Need for Each Desert'),
p('From Marrakech, plan 2 days for Zagora, 3 for Merzouga or Erg Chigaga, and 6 or 7 to see more than one desert.'),
T(['From Marrakech','Desert nights','Time for','Price per person'],[
['2 days','1 near Zagora','Draa palms, camel ride, sunrise',a(Z2,'From €235')],
['3 days','1 in Merzouga','High dunes, camel ride, sunrise',a(M3,'From €340')],
['3 days','1 in Erg Chigaga','4×4 track, empty dunes, Lake Iriqui',a(C3,'From €365')],
['6 days','1 in Ouzina, 2 in Merzouga','Rally tracks, Khamlia, a full 4×4 day',a(O6,'From €775')],
['7 days','Merzouga and Erg Chigaga','Both big dune fields',a(B7,'From €995')]]),
p('Add a second night before you add a second desert. One night gives you an evening and a morning. The second gives you a whole day without the car.','Starting in Fes? Our '+a(F3,'3-day tour from Fes')+' has two nights by the Merzouga dunes.'),
p('The last day from Erg Chigaga is long, about 9 hours on the road. If you have one more day, the '+a(C4,'4-day tour')+' cuts it.'),
h2('what-to-skip','What to Skip in the Sahara'),
UL('<strong>A “nomad visit” that ends with a sale.</strong> Ask before you book who the family is and what is sold there. With us, you see a shop only if you ask for one.',
'<strong>Quads, if you came for silence.</strong> They are part of Merzouga. Choose Erg Chigaga or Ouzina instead.',
'<strong>Two deserts in four days.</strong> You would see mostly the road. Choose one and stay longer.',
'<strong>Erg Chigaga in a normal car.</strong> Leave it in M’Hamid. We pick you up there by 4×4.',
'<strong>Midday in summer.</strong> From June to August it can pass 40 °C. Come from October to April if you can. The '+a(BT,'best time to visit the Sahara')+' has every month.'),
p('For the camp itself, with the toilets, the cold and the dinner, read '+a(SL,'what a night in the desert is like')+'.'),
]
FAQ=[
('Is Agafay part of the Sahara Desert?','No. Agafay is a desert of bare, stony hills, 40 minutes from Marrakech, and it has no sand dunes. It is a good choice for one free evening, with a camel ride and dinner. For dunes, you need at least two days.'),
('Can you visit the Sahara in Morocco without a tour?','Yes, in part. A normal car or a bus takes you to Merzouga, Zagora and M’Hamid, and you can book a camp there. For Erg Chigaga, and for the tracks around Ouzina, you need a 4×4 and a driver who knows the way.'),
('Is it worth going to the Sahara for one night?','Yes, if you accept the drive. It is about 7 hours from Marrakech to Zagora, and 9 to 10 to Merzouga. On our 3-day tour we split the road to Merzouga over two days, so you are not tired when the sun goes down.'),
('Are there scorpions and snakes in the Moroccan desert?','Yes, both live here. Scorpions are mainly a risk in the warm months. Wear closed shoes after dark, carry a light, and shake your shoes in the morning. If one stings you, wake the camp team at once.'),
('Are there festivals in the Moroccan Sahara?','Yes. M’Hamid has the International Nomads Festival in spring and the Zamane music festival in December. Erfoud has its date fair around the end of October. We found no 2027 dates yet, so check before you book flights.'),
]
FH,FI='Things to Do in the Sahara Desert: FAQ','sahara-faq'
faq=f'<section class="card faq" style="margin-top:36px">\n        <h2 class="sec-title" id="{FI}"><span class="bar"></span> {FH}</h2>\n        '+''.join(f'<details><summary>{q}<span class="plus"></span></summary><p>{z}</p></details>' for q,z in FAQ)+f'\n        <p class="dt-acc__note">2026 dates: {x(NF,"Nomads Festival")}, 3 to 5 April; {x(ZF,"Zamane")}, 3 to 6 December; {x(DF,"Erfoud date fair")}, 28 October to 1 November.</p>\n      </section>'
TOC.append((FI,FH))
rd=lambda f:open(f,encoding='utf8',newline='').read()
s=rd(SRC).replace('\r\n','\n')
def sub(pat,rep,fl=0):
    global s
    s,n=re.subn(pat,rep,s,flags=fl);assert n==1,(pat,n)
art='<article class="detail__main article">\n      '+'\n      '.join(B)+'\n      '+faq+'\n    </article>'
for u in set(re.findall(r'href="\.\./([^"#]+)"',art)):assert os.path.exists(u),u
sub(r'<article class="detail__main article">.*?</article>',lambda m:art,re.S)
asd=re.search(r'<aside>.*?</aside>',s,re.S)[0]
asd=re.sub(r'(<nav class="article__toc">).*?(</nav>)',lambda k:k[1]+''.join(f'<a href="#{i}">{t}</a>' for i,t in TOC)+k[2],asd,flags=re.S)
uls=re.findall(r'<ul class="article__related">.*?</ul>',asd,re.S);assert len(uls)==2
def rel(old,items):
    ic=re.search(r'<svg.*?</svg>',old,re.S)[0]
    return '<ul class="article__related">'+''.join(f'<li><a href="../{u}">{ic}<span>{t}</span></a></li>' for u,t in items)+'</ul>'
asd=asd.replace(uls[0],rel(uls[0],[(M3,'3-Day Tour to Merzouga'),(C3,'3-Day Tour to Erg Chigaga'),(O6,'6-Day Zagora, Ouzina and Merzouga')]))
asd=asd.replace(uls[1],rel(uls[1],[(MZ,'Best Things to Do in Merzouga'),(VS,'Merzouga or Zagora?'),(SL,'Sleeping in a Desert Camp')]))
sub(r'<aside>.*?</aside>',lambda k:asd,re.S)
OH='marrakech-medina-gate-hero.webp'
sub(r'<img src="/assets/images/'+re.escape(OH)+r'"[^>]*>',f'<img src="/{I}{HERO}" alt="{HALT}" width="1500" height="1000" loading="eager" fetchpriority="high">')
sub(r'<img class="hcta__bg"[^>]*>',f'<img class="hcta__bg" src="/{I}moroccan-desert-dunes-shrubs-banner.webp" alt="Pale sand dunes with green shrubs in the Moroccan desert" width="1400" height="933" loading="lazy">')
sub(r'<h1>.*?</h1>',f'<h1>{H1}</h1>')
sub(r'(<p class="article__meta">.*?</svg>).*?</p>',lambda k:k[1]+' 12 March 2026 · Updated 28 December 2026 · Morocco Tours Hub team</p>',re.S)
sub(r'(<h2 id="hcta-title">).*?(</h2>)',lambda k:k[1]+'Plan Your Sahara Desert Trip'+k[2])
sub(r'(<p class="hcta__sub">).*?(</p>)',lambda k:k[1]+'Tell us how many days you have and what you want to do most. We answer with the right desert, the hours on the road and a clear price.'+k[2],re.S)
i=s.index('</head>');head,body=s[:i],s[i:]
old=json.loads(next(z for z in re.findall(r'<script type="application/ld\+json">(.*?)</script>',head,re.S) if '"BlogPosting"' in z))
ot=re.search(r'<title>(.*?)</title>',head)[1];od=old['description']
head=head.replace(f'<title>{ot}</title>',f'<title>{TITLE}</title>').replace(f'content="{ot}"',f'content="{TITLE}"').replace(f'content="{od}"',f'content="{DESC}"')
head=re.sub(r'(<meta name="keywords" content=")[^"]*',lambda z:z[1]+'things to do in the sahara desert morocco, what to do in the sahara desert, sahara desert activities, erg chigaga, zagora, ouzina, merzouga',head)
head=re.sub(r'<script type="application/ld\+json">\{"@context":"https://schema.org","@type":"(BlogPosting|BreadcrumbList|FAQPage)".*?</script>\n?','',head,flags=re.S)
old.update(headline=H1,description=DESC,image=U+I+HERO,datePublished='2026-03-12',dateModified='2026-12-28',mainEntityOfPage=url)
bc={"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":k+1,"name":n,"item":z} for k,(n,z) in enumerate([("Home",U),("Blog",U+"blog.html"),(H1,url)])]}
fq={"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":z}} for q,z in FAQ]}
head=head.rstrip()+'\n'+'\n'.join('<script type="application/ld+json">'+json.dumps(d,ensure_ascii=False,separators=(',',':'))+'</script>' for d in(old,bc,fq))+'\n'
head=head.replace(SRC,F).replace(OH,HERO)
s=head+body
for w in('travel-tips','Travel Tips','medina-gate','2026-04-18','Travel tips','First Trip'):print(w,s.count(w))
out={F:s}
b=rd('blog.html');k=b.index('href="'+F+'"');e=b.index('</article>',k);c=b[k:e]
c2=re.sub(r'<img src="/assets/images/horse-ride-sahara-dunes\.jpg"[^>]*>',f'<img src="/{I}{HERO}" alt="Orange dunes at Merzouga in low sun" width="1500" height="1000" loading="lazy">',c)
c2=re.sub(r'(<p class="htour__desc">)[^<]*(</p>)',lambda m:m[1]+'Which desert is best for a camel ride, dark skies, palm groves or a quiet dune, with times, prices and the days you need.'+m[2],c2)
assert HERO in c2 and 'quiet dune' in c2;out['blog.html']=b[:k]+c2+b[e:]
m=rd('sitemap.xml');o=url+'</loc><lastmod>2026-11-09';assert m.count(o)==1;out['sitemap.xml']=m.replace(o,url+'</loc><lastmod>2026-12-28')
def crop(src,dst,w,h,cy=.5,q=80):
    im=Image.open(next(os.path.join(PH,f) for f in os.listdir(PH) if f.startswith(src))).convert('RGB')
    W,H=im.size;r=w/h
    if W/H>r:nw=int(H*r);im=im.crop(((W-nw)//2,0,(W-nw)//2+nw,H))
    else:nh=int(W/r);t=int((H-nh)*cy);im=im.crop((0,t,W,t+nh))
    im=im.resize((w,h),Image.LANCZOS)
    while 1:
        im.save(I+dst,'WEBP',quality=q,method=6)
        if os.path.getsize(I+dst)<(195000 if 'hero' in dst else 145000):break
        q-=5
    print(dst,os.path.getsize(I+dst),q)
for d in (HERO,'draa-valley-palm-grove-road-fig.webp','sahara-high-dune-sunrise-fig.webp','moroccan-desert-dunes-shrubs-banner.webp'):assert not os.path.exists(I+d),d
crop('1650709137023',HERO,1500,1000);crop('1520585811532','draa-valley-palm-grove-road-fig.webp',900,600);crop('1706804198752','sahara-high-dune-sunrise-fig.webp',900,600);crop('1689026424136','moroccan-desert-dunes-shrubs-banner.webp',1400,933)
for f,t in out.items():open(f,'w',encoding='utf8',newline='').write(t)
print('written',list(out),len(TITLE),len(DESC))
for q,z in FAQ:print(len(z.split()),q)
