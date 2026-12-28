# Merzouga hotel or camp (NEW post), 2026-12-28. Takes the seniors post as shell. Run once, never again. Page hand-edited after this script.
import re,json,os,sys
from PIL import Image
F='blog/merzouga-hotel-or-camp.html';SRC='blog/sahara-desert-tour-for-seniors.html'
U='https://moroccotourshub.com/';url=U+F;I='assets/images/'
HERO='merzouga-camp-between-dunes-hero.webp';HALT='White tents of a desert camp between the Erg Chebbi dunes, for the choice of a Merzouga hotel or camp'
TITLE='Merzouga Hotel or Camp: Which to Choose for 1 or 2 Nights'
H1='Merzouga Hotel or Camp: Which Should You Choose?'
DESC='One night in Merzouga? Take the camp. Two nights? Camp first, then a hotel with a pool. Real costs for two, night temperatures and when to skip the tent.'
F3='tours/3-day-fes-to-merzouga-desert-tour.html';M4='tours/4-day-marrakech-to-fes-desert-tour-via-merzouga.html';E3='tours/3-day-errachidia-to-merzouga-desert-tour.html'
LC='tours/merzouga-luxury-desert-camp.html';CN='tours/merzouga-desert-camp-camel-ride.html';SR='tours/merzouga-sunset-camel-ride.html';TR='tours/merzouga-camel-trek-2-nights.html'
LV='blog/luxury-vs-standard-desert-camp.html';SL='blog/sleeping-in-a-sahara-desert-camp.html';BS='blog/best-time-to-visit-sahara-desert.html';SN='blog/sahara-desert-tour-for-seniors.html';D4='tours/merzouga-4x4-desert-day-tour.html'
TOC=[]
a=lambda u,t:f'<a href="../{u}">{t}</a>'
x=lambda u,t:f'<a href="{u}" target="_blank" rel="noopener">{t}</a>'
def h2(i,t):TOC.append((i,t));return f'<h2 class="article__h2" id="{i}">{t}</h2>'
def p(*s):return f'<p>{s[0]}</p>' if len(s)==1 else '<p class="m-paras">'+' '.join(f'<span>{z}</span>' for z in s)+'</p>'
UL=lambda *l:'<ul class="article__ul">'+''.join(f'<li>{z}</li>' for z in l)+'</ul>'
def T(head,rows):
    return '<div class="dt-acc-wrap"><table class="dt-acc sdh-table mz-months wk-table"><thead><tr>'+''.join(f'<th scope="col">{z}</th>' for z in head)+'</tr></thead><tbody>'+''.join(f'<tr><th scope="row">{r[0]}</th>'+''.join(f'<td>{z}</td>' for z in r[1:])+'</tr>' for r in rows)+'</tbody></table></div>'
fig=lambda n,alt:f'<figure class="article__fig"><img src="/{I}{n}" alt="{alt}" width="900" height="600" loading="lazy"></figure>'
CAT='Desert'
B=[
p('One night in Merzouga? Take the camp. Two nights? Do both: the camp first, then a hotel. Choose only a hotel if you sleep very lightly, or if you come in July or August.'),
p('On our tours with two nights by the dunes, most guests get exactly this. They come back from the sand at about 9:00, and that evening they sleep in a real room.'),
h2('compared','Hotel and Desert Camp in Merzouga Compared'),
p('In a camp you sleep between the dunes. In a hotel you sleep beside them. Many hotels stand at the edge of the sand, in Merzouga or the next village, Hassilabied.'),
T(['What you compare','Desert camp','Hotel by the dunes'],[
['Where you wake up','In the sand, with dunes on all sides','At the foot of the dunes'],
['Bathroom','In your own tent, in our Merzouga camps','In your room'],
['Dinner','Included, by the fire if the wind allows','Often extra. Ask for half board'],
['Camel ride','Included with our camp nights','You book it separately'],
['Noise','Drums until about 23:00, later in summer','Usually quieter'],
['Pool','Rare','Common. Check for your dates'],
['Wi-Fi','None in our luxury camp','Usually yes']]),
fig('merzouga-paved-road-dunes-fig.webp','Hotel with earth-coloured towers at the foot of the Erg Chebbi dunes in Merzouga'),
p('Camps are not all the same. Our guide to '+a(LV,'standard and luxury desert camps')+' shows what is inside each tent.'),
h2('one-night','One Night in Merzouga: Choose the Camp'),
p('With one night, the camp gives you more of the desert. You get the sunset ride, the stars and the sunrise without going back to the village.'),
p('Your arrival time decides if it works. The camels leave at about 15:45 in winter and 18:00 in summer. Plan to be in Merzouga half an hour before.'),
UL('<strong>You arrive on time:</strong> ride to the camp. It takes about an hour.',
'<strong>You arrive after sunset:</strong> a 4×4 can still take you to the camp. We give you the price before you book.',
'<strong>You arrive late and tired:</strong> sleep in a hotel. Get up for the sunrise on the nearest dune.'),
p('Not sure how the evening goes? Read about '+a(SL,'a night in a Merzouga camp, hour by hour')+'.'),
h2('two-nights','Two Nights in Merzouga: Which Comes First?'),
p('Camp first, hotel second, if you arrive before the camel ride. This is the order on our tours from Marrakech and Fes. It has three advantages:'),
UL('<strong>You use your first sunset.</strong> If wind or cloud hides it, you have another one the next evening.',
'<strong>You rest on the full day.</strong> We leave the bags at the hotel and drive around the dunes by 4×4. In summer, midday is for the pool.',
'<strong>You start the long road fresh.</strong> We leave Merzouga at 08:00 for Fes. A shower and a quiet night help.'),
p('Turn the order around if you arrive late. The bus from Marrakech usually comes at 20:00 to 21:00, long after the camels. Take the hotel that night and the camp the next.'),
p('We do the same on '+a(E3,'our 3-day tour from Errachidia airport')+'. Guests sleep in a hotel first, and ride into the dunes on day two.'),
p('One practical point: you leave the camp early, but hotel rooms are often not ready before midday. Fill the morning with '+a(D4,'a 4×4 tour around Erg Chebbi')+' or a walk in the palm garden.'),
h2('cost','What a Hotel and a Camp Cost for Two'),
p('For two people, our camp night and a mid-price hotel cost almost the same. The hotel looks cheaper until you add the camels and dinner.'),
T(['For two people','Camp','Hotel by the dunes','Luxury camp'],[
['The night','2 × €70','€85 for a double room','2 × €150'],
['Sunset camel ride','Included','2 × €30','Included'],
['Dinner','Included','Extra','Included'],
['Total','<strong>€140</strong>','<strong>€145, plus dinner</strong>','<strong>€300</strong>']]),
p('Camp and camel prices are our “from” prices. The room is the price one hotel by the dunes showed on its website in December 2026. Simple guesthouses cost less.'),
p('Comparing other camps? Ask these questions before you pay:'),
UL('Is the price per person or per tent?','Are dinner and the camel ride in the price?','Is the 4×4 to the camp free, if we do not ride?','Does the air conditioning cost extra?'),
h2('month-by-month','Hotel or Camp, Month by Month'),
p('Choose by the night, not by the day. These are the average nights in Merzouga, and what we would book:'),
T(['Month','Average night','What to choose'],[
['December to February','4 to 7 °C','Camp with a heater, or a hotel with heating'],
['March','11 °C','Camp. Take a warm layer and a scarf for the wind'],
['April and May','15 to 20 °C','Camp. April is the easiest month of spring'],
['June','24 °C','Camp with air conditioning, or a hotel'],
['July and August','27 to 28 °C','Hotel with air conditioning and a pool'],
['September','22 °C','Camp, better in the second half'],
['October','17 °C','Camp. The nights are comfortable'],
['November','10 °C','Camp, with thick blankets']]),
p('In July and August the days pass 40 °C. If you still want a tent then, take our '+a(LC,'luxury camp in Merzouga')+'. It has air conditioning at night, and we confirm it in writing.'),
p('Some camps close for part of the summer. Ask for your exact dates. The nights in this table are averages for 2016 to 2025, from our guide to the '+a(BS,'best time for the Sahara')+'.'),
h2('wind-rain','Wind or Rain on Your Camp Night'),
p('Wind is the usual problem, mostly from March to May. Rain is rare. Bad weather changes the evening more often than it cancels the night.'),
UL('<strong>Strong wind before the ride:</strong> you go to the camp by 4×4, and dinner is inside.',
'<strong>The camel ride:</strong> it can move to the next morning.',
'<strong>The forecast looks bad two days before:</strong> write to us. You can cancel a camp night free of charge up to 24 hours before.'),
p('If you travel far for the dunes in spring, two nights are the best protection. One windy evening then costs you nothing.'),
h2('hotel-better','When a Hotel Is the Better Choice'),
p('Some travellers are happier in a hotel, even for one night. You are one of them if:'),
UL('<strong>You wake at every sound.</strong> Tent walls are thin. The wind and the neighbours come through.',
'<strong>You cannot stand heat or cold.</strong> Walls and a closed door keep a steady temperature better than canvas.',
'<strong>You need power all night,</strong> for a medical machine. In simpler camps it can go off.',
'<strong>You must work or call home.</strong> Our luxury camp has no Wi-Fi.'),
p('You do not lose the dunes. Take the '+a(SR,'sunset camel ride in Merzouga')+', from €30 per person. It lasts about 2.5 hours, starts at your hotel and brings you back for dinner.'),
fig('erg-chebbi-dune-walkers-fig.webp','Two people walking up an Erg Chebbi dune, close to the hotels of Merzouga'),
p('Travelling with parents or grandparents? Our guide to the '+a(SN,'Sahara for seniors')+' compares both nights for older guests.'),
p('Want one night of each without planning it? The '+a(F3,'3-day tour from Fes to Merzouga')+' does this, from €340 per person. From Marrakech, take the '+a(M4,'4-day desert tour to Fes')+', from €485.'),
]
FAQ=[
('Can you see the sunrise from a hotel in Merzouga?','Yes, if the hotel is at the edge of the dunes. Leave your room about 30 minutes before sunrise and walk up the first ridge. Check the place on a map before you book.'),
('Can I drive my own car to the camp?','No. A normal car gets stuck in the sand. Park free at our meeting point in Merzouga, then go by camel or 4×4.'),
('Where do I leave my luggage during the camp night?','In your locked car, or with your driver on a tour. Take one small bag with warm clothes, a torch, medicine, money and your passport.'),
('Can I shower before the long drive after the camp?','Yes. The tents in our Merzouga camps have their own bathroom, so shower before breakfast. If you prefer a hotel shower on the way, ask us before the trip.'),
('Can I stay two nights in the desert camp?','Yes, tell us before you book. For something wilder, our 2-night camel trek costs from €160 per person. Its second night is in a small nomad camp without electricity.'),
]
FH,FI='Merzouga Hotel or Camp FAQ','hotel-or-camp-faq'
faq=f'<section class="card faq" style="margin-top:36px">\n        <h2 class="sec-title" id="{FI}"><span class="bar"></span> {FH}</h2>\n        '+''.join(f'<details><summary>{q}<span class="plus"></span></summary><p>{z}</p></details>' for q,z in FAQ)+'\n      </section>'
TOC.append((FI,FH))
assert not os.path.exists(F),'already built'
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
asd=asd.replace(uls[0],rel(uls[0],[(F3,'3-Day Fes to Merzouga Tour'),(M4,'4-Day Marrakech to Fes Desert Tour'),(CN,'Merzouga Camp and Camel Ride')]))
asd=asd.replace(uls[1],rel(uls[1],[(SL,'Sleeping in a Desert Camp'),(LV,'Luxury vs Standard Camp'),(BS,'Best Time for the Sahara')]))
sub(r'<aside>.*?</aside>',lambda k:asd,re.S)
OH='morocco-straight-road-banner.webp'
sub(r'<img [^>]*'+re.escape(OH)+r'"[^>]*>',f'<img src="/{I}{HERO}" alt="{HALT}" width="1500" height="1000" loading="eager" fetchpriority="high">')
sub(r'<img class="hcta__bg"[^>]*>',f'<img class="hcta__bg" src="/{I}desert-camp-carpet-lanterns-banner.webp" alt="Desert camp at night with lanterns along a red carpet between the tents" width="1200" height="800" loading="lazy">')
assert s.count('Travel Tips</span>')==2;s=s.replace('Travel Tips</span>',CAT+'</span>')
sub(r'<h1>.*?</h1>',f'<h1>{H1}</h1>')
sub(r'(<p class="article__meta">.*?</svg>).*?</p>',lambda k:k[1]+' 28 December 2026 · Morocco Tours Hub team</p>',re.S)
sub(r'(<h2 id="hcta-title">).*?(</h2>)',lambda k:k[1]+'Book Your Nights in Merzouga'+k[2])
sub(r'(<p class="hcta__sub">).*?(</p>)',lambda k:k[1]+'Send us your dates and your arrival time. We tell you which night to put first, and give you one clear price for the camp, the hotel and the camels.'+k[2],re.S)
i=s.index('</head>');head,body=s[:i],s[i:]
old=json.loads(next(z for z in re.findall(r'<script type="application/ld\+json">(.*?)</script>',head,re.S) if '"BlogPosting"' in z))
ot=re.search(r'<title>(.*?)</title>',head)[1];od=re.search(r'<meta name="description" content="([^"]*)"',head)[1]
head=head.replace(f'<title>{ot}</title>',f'<title>{TITLE}</title>').replace(f'content="{ot}"',f'content="{TITLE}"').replace(f'content="{od}"',f'content="{DESC}"')
head=re.sub(r'(<meta name="keywords" content=")[^"]*',lambda z:z[1]+'merzouga hotel or camp, desert camp or hotel in merzouga, one or two nights in merzouga, where to stay in merzouga, merzouga hotel with pool',head)
head=re.sub(r'<script type="application/ld\+json">\{"@context":"https://schema.org","@type":"(BlogPosting|BreadcrumbList|FAQPage)".*?</script>\n?','',head,flags=re.S)
old.update(headline=H1,description=DESC,image=U+I+HERO,datePublished='2026-12-28',mainEntityOfPage=url);old.pop('dateModified',None)
bc={"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":k+1,"name":n,"item":z} for k,(n,z) in enumerate([("Home",U),("Blog",U+"blog.html"),(H1,url)])]}
fq={"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":z}} for q,z in FAQ]}
head=head.rstrip()+'\n'+'\n'.join('<script type="application/ld+json">'+json.dumps(d,ensure_ascii=False,separators=(',',':'))+'</script>' for d in(old,bc,fq))+'\n'
head=head.replace(SRC,F).replace(OH,HERO)
s=head+body
def crop(src,dst,w,h,cy=.5,q=80):
    im=Image.open(src).convert('RGB');W,H=im.size;r=w/h
    if W/H>r:nw=int(H*r);im=im.crop(((W-nw)//2,0,(W-nw)//2+nw,H))
    else:nh=int(W/r);t=int((H-nh)*cy);im=im.crop((0,t,W,t+nh))
    im=im.resize((w,h),Image.LANCZOS)
    while 1:
        im.save(I+dst,'WEBP',quality=q,method=6)
        if os.path.getsize(I+dst)<(195000 if 'hero' in dst else 145000):break
        q-=5
    print(dst,os.path.getsize(I+dst)//1024,'KB q',q)
im=Image.open(I+'luxury-camp-aerial.webp').crop((1050,980,3187,2405));im.save(sys.argv[1]);crop(sys.argv[1],HERO,1500,1000)
open(F,'w',encoding='utf8',newline='').write(s)
print(len(TITLE),len(DESC),'left:',re.findall(r'.{30}(?:enior|older).{20}',s)[:12])
