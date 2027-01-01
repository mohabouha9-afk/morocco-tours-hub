# Vegetarian, vegan or gluten-free on a desert tour (NEW post), 2027-01-01. Shell: solo female desert tour. Run once, never again.
# Usage, from the project root: python .claude/tools/tour-build/diet-desert-tour-copy.py --len (lengths only), then without --len (build)
import re,json,os,sys
from PIL import Image
F='blog/vegetarian-vegan-gluten-free-morocco-desert-tour.html';SRC='blog/solo-female-desert-tour-morocco.html'
U='https://moroccotourshub.com/';url=U+F;I='assets/images/'
HERO='vegetarian-morocco-desert-tour-tagines-hero.webp';HW,HH=1200,800
HALT='Painted tagine pots in a Moroccan souk, the dish to order on a vegetarian Morocco desert tour'
TITLE='Vegetarian or Gluten-Free on a Morocco Desert Tour'
H1='Vegetarian, Vegan or Gluten-Free on a Morocco Desert Tour'
DESC='What vegetarians, vegans and coeliacs eat on a Morocco desert tour, meal by meal: road lunches, the camp dinner, breakfast, and what to ask for first.'
CT='Tell Us What You Cannot Eat'
CS='Send us your dates and your diet. We ask the hotel and the camp, and you have their answer before you pay anything.'
KW='vegetarian morocco desert tour, vegan morocco tour, gluten free morocco desert tour, vegetarian food in morocco, celiac morocco, coeliac morocco, is harira vegetarian'
CARD='What you eat on the road, at the hotel and at the camp. Which dishes hide meat broth, butter or wheat, and what to pack.'
CAMP='tours/merzouga-luxury-desert-camp.html';PR='tours/3-days-desert-tour-marrakech-to-merzouga.html';FS='tours/4-day-fes-desert-tour.html'
CK='tours/marrakech-cooking-class.html';BP='tours/merzouga-medfouna-cooking-class.html'
NC='blog/sleeping-in-a-sahara-desert-camp.html';HC='blog/merzouga-hotel-or-camp.html';FD='blog/moroccan-food-dishes-to-try.html';TW='blog/morocco-travel-tips-first-time-visitors.html'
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
p('A vegetarian eats well on a Morocco desert tour, with one question to ask: was it cooked with meat? Vegans and gluten-free guests can come too, but the camp cook must know before you arrive.'),
p('Coeliacs should also bring their own bread. Flour is part of every Moroccan kitchen, so nobody can honestly promise you a camp without a trace of it. And at our Merzouga camps the shops are an hour away by camel. What is missing at sunset stays missing.'),
h2('meal-by-meal','What You Eat on a Desert Tour, Meal by Meal'),
p('On our '+a(PR,'private 3-day tour from Marrakech')+' you have two dinners and two breakfasts included. One of each is at a hotel in the Dades Valley, and one of each is at the camp.'),
p('Lunch is different. You stop at a restaurant on the road, you choose, and you pay there. Count about €10 to 15 per person.'),
T(['','Vegetarian','Vegan','Gluten-free'],[
['Road lunch','Omelette, salads, vegetable tagine','Salads, vegetable tagine in oil','Plain omelette, salad, tagine, no bread'],
['Hotel dinner','Salads, vegetable tagine','The same, no butter','Salads and tagine, no couscous'],
['Camp dinner','Salads, vegetable tagine, fruit','The same, no butter','The same, with your own bread'],
['Breakfast','Bread, eggs, jam','Bread, jam, olives, fruit','Eggs, fruit, your own bread']]),
p('This shows what to expect and what to ask for. It is not a fixed menu, because each kitchen cooks what is fresh that day.'),
p('Two meals are weak. Breakfast is thin for vegans, and lunch on the road is the riskiest meal for coeliacs. Pack for those two, and the rest is easier.'),
h2('vegetarian','Vegetarian Food in the Sahara: Ask about the Broth'),
p('Vegetable tagine is the dish you will meet most. It is easy to cook without meat, and the camp can do it every night. The doubt is not on the plate. It is in the pot.'),
p('Take the famous '+X('https://tasteofmaroc.com/moroccan-couscous-with-seven-vegetables/','couscous with seven vegetables')+'. In the classic recipe, the vegetables cook in the same broth as the lamb, beef or chicken. A cook can lift the meat off your plate, but the broth is still meat broth.'),
fig('vegetable-tagine-morocco-desert-tour-fig.webp','Vegetable tagine with carrots, courgettes and peppers in a purple clay pot'),
p('So do not only ask “Is there meat?”. Ask “Was it cooked with meat?”. If that matters to you, write it when you book, and we ask the cook for a separate pot.'),
UL('<strong>Usually meat-free:</strong> zaalouk (aubergine and tomato), bissara (broad bean soup), cooked salads, omelettes.','<strong>Ask first:</strong> couscous, and white beans in sauce (loubia). Both are cooked with or without meat.','<strong>Normally with meat:</strong> medfouna, the stuffed bread of Rissani and Merzouga. Ask for a vegetable filling in advance.'),
p('By the third day you may be tired of vegetable tagine. Tell your driver. He can ask the next kitchen for eggs, beans or a plate of salads instead.'),
p('For the meaning of each dish name, keep '+a(FD,'our list of Moroccan dishes')+' on your phone.'),
h2('vegan','Vegan on a Desert Tour: Butter, Eggs and Honey'),
p('A vegan desert tour is possible, but the choice is smaller. You will live on vegetables, beans, olives, bread, fruit and nuts. The problem is what nobody thinks of telling you:'),
UL('<strong>Butter in the couscous.</strong> Cooks often work it into the grain after steaming.','<strong>Smen.</strong> This aged butter has a strong taste. Some cooks add a spoon to soup or broth.','<strong>Pancakes.</strong> Msemen is folded with butter and oil, then often served with honey.','<strong>Pastries.</strong> Many have butter or honey. Dates and fresh fruit are the simple dessert.'),
p('In small villages, the word “vegan” may mean nothing to the cook. Name the foods: no meat, no fish, no eggs, no milk, no butter, no honey. Ask for olive oil in the tagine.'),
p('Mint tea is safe, because Moroccans drink it with sugar and without milk.'),
note('Want one meal with real choice?','Cook it yourself before the desert. Our '+a(CK,'Marrakech cooking class')+' has a vegetarian menu. Tell us that you are vegan when you book.'),
h2('gluten-free','Gluten-Free and Coeliac in the Moroccan Desert'),
p('If you only avoid wheat, a tagine and salads solve most meals. If you have coeliac disease, the tagine is rarely the problem. The bread around it is.'),
T(['Dish','Gluten?','What to do'],[
['Bread (khobz)','Yes','Bring your own'],
['Couscous','Yes, wheat or barley','Ask for a tagine'],
['Harira soup','Often: flour or noodles','Skip it if the cook is not sure'],
['Msemen, baghrir, harcha','Yes','Eggs and fruit at breakfast'],
['Pastilla, pastries','Yes','Dates, fruit, plain nuts'],
['Medfouna','Yes, it is bread','Order something else'],
['Tagine','Usually no','Ask about flour and stock cubes'],
['Zaalouk, bissara','Usually no','Use a clean spoon, not bread']]),
p('Barley fools many people. It looks like a rustic choice without wheat, but '+X('https://www.coeliac.org.uk/grains/','Coeliac UK lists barley')+' as not gluten-free, next to couscous and semolina.'),
p('Then there is the way we eat. Moroccans often share one dish and use bread as a spoon, so crumbs fall into the sauce. Ask for your own plate, filled before anyone starts.'),
fig('moroccan-salads-bread-couscous-shared-table-fig.webp','Hand dipping bread into small salads on a shared table with a tagine and couscous'),
p('The camp is the hardest place, because it has one small kitchen and no shop next door. Bring enough sealed food for that dinner and that breakfast. Then a safe hot dish is a bonus, not your only hope.'),
note('Does a trace of flour make you ill?','Talk to your doctor before the trip. You can also sleep in a hotel in Merzouga village, with the car and your food bag close, and still ride a camel at sunset. Compare '+a(HC,'a hotel or a camp in Merzouga')+'.'),
h2('lunch-stops','Lunch Stops on the Road to the Desert'),
p('From Marrakech, the first lunch is near Aït Ben Haddou. On the way back we stop on the road through the Draa Valley. On '+a(FS,'our tours from Fes')+', lunch is often in Midelt.'),
p('Tell your driver what you need in the morning, not when the plates arrive. He knows the road, and he can speak to the kitchen in Arabic or Berber before you sit down.'),
UL('<strong>Vegetarian:</strong> a Berber omelette with tomato and onion, or a vegetable tagine.','<strong>Vegan:</strong> a vegetable tagine in oil, with two or three cooked salads.','<strong>Gluten-free:</strong> a plain omelette or grilled meat, with salad and your own bread. Skip the chips if the oil is shared with breaded food.'),
p('Fridays are special. It is couscous day in Morocco, and some kitchens cook little else at midday. If you travel on a Friday and do not eat couscous, say so at breakfast.'),
h2('tell-us','What to Tell Us When You Book'),
p('Send it when you book, not on the morning we leave. Then we can ask the hotel and the camp while there is time to shop. Copy this message and change what you need:'),
UL('We are two people, and our tour starts on 12 April.','One of us is vegetarian, vegan or coeliac (keep one word).','This person cannot eat: (name each food).','Meat broth is fine, or not fine.','A trace of flour makes this person ill: yes or no.','We bring our own bread: yes or no.'),
p('Ask us in the same message if a special meal costs extra. We tell you what the camp can do, and what it cannot. If the answer is not good enough for you, you know it before you pay a deposit.'),
p('Did you book with someone else? Send them the same lines, and ask for the name of the camp and a written answer. “No problem, my friend” is not an answer.'),
h2('what-to-pack','What Food to Pack for a Desert Tour'),
p('Pack one small food bag and keep it with you in the car. Your big suitcase stays in the car when you ride to the camp, so move the camp food into your night bag before the camels.'),
UL('<strong>Bread or crackers,</strong> sealed, for each gluten-free breakfast and dinner.','<strong>A spread.</strong> Nut butter makes a plain breakfast into a real one for vegans.','<strong>Snacks for the road.</strong> Nuts, dried fruit, bars. The last day has 9 to 10 hours of driving.','<strong>A diet card.</strong> Coeliacs can print '+X('https://www.celiactravel.com/cards/','free cards in French, Arabic and Darija')+'. Take one for the driver and one for the cook.','<strong>Three lines in French:</strong> “sans viande”, “sans bouillon de viande”, “sans gluten”. No meat, no meat broth, no gluten.'),
p('Buy these things at home or in Marrakech. Large supermarkets there may have a small gluten-free shelf. Do not count on one in Merzouga.'),
p('A bad stomach is another worry on the road. Our '+a(TW,'travel tips for a first visit')+' cover water, ice and hot food. For the rest of the evening in the dunes, read '+a(NC,'what a night in a Sahara camp is like')+'.'),
]
FAQ=[
('Is harira soup vegetarian?','Not always. Many families cook it with small pieces of meat, and some add smen. A version without meat is easy to make, so ask before you order.'),
('Is there corn couscous in Morocco?','Yes, and plain corn is gluten-free. But few restaurants cook it, and the grain can touch wheat at the mill. Coeliacs should look for a sealed, labelled pack.'),
('Is it rude to refuse food in Morocco?','No. Put your hand on your heart, smile and say “la, shukran”, which means “no, thank you”. Say that it is for your health. If you can, accept the tea.'),
('Can I join the Berber pizza class in Merzouga?','Vegetarians can, with a filling of vegetables, onion and herbs. Ask for it when you book. It does not suit a gluten-free diet, because the dough is wheat.'),
('Is there a supermarket on the way to the desert?','Yes. Ouarzazate has a large one, and you pass the town on day 1 from Marrakech. Ask your driver to stop. We have not checked its gluten-free shelf.'),
]
FH,FI='Vegetarian and Gluten-Free Desert Tour FAQ','vegetarian-gluten-free-desert-faq'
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
asd=asd.replace(uls[0],rel(uls[0],[(CAMP,'Merzouga Luxury Desert Camp'),(PR,'Private 3-Day Marrakech to Merzouga Tour'),(FS,'4-Day Desert Tour from Fes')]))
asd=asd.replace(uls[1],rel(uls[1],[(NC,'Sleeping in a Sahara Desert Camp'),(FD,'Moroccan Dishes You Should Try'),(HC,'Merzouga: Hotel or Camp')]))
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
r1('numberOfItems":87','numberOfItems":88');r1('These 87 guides','These 88 guides');r1('All articles</span><b>87</b>','All articles</span><b>88</b>');r1('Sahara Desert</span><b>19</b>','Sahara Desert</span><b>20</b>');r1('Search 87 articles','Search 88 articles')
li=re.search(r'\{[^{}]*"position":87,[^{}]*\}',b)[0]
r1(li,li+','+json.dumps({"@type":"ListItem","position":88,"name":H1,"url":url},ensure_ascii=False,separators=(',',':')))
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
for f,o,n,k in [
 (NC,'so the cook needs to know before.','so the cook needs to know before. See '+L+'vegetarian, vegan and gluten-free food on a desert tour</a>.',1),
 (FD,'vegetable tagines and salads are plentiful.','vegetable tagines and salads are plentiful. For the Sahara, read '+L+'what vegetarians and coeliacs eat on a desert tour</a>.',1),
 (CAMP,'and we pass it to the cook. Simple meals for children are possible too.</p>','and we pass it to the cook. Simple meals for children are possible too. See '+L+'each meal of a desert tour by diet</a>.</p>',1),
 (CAMP,'and we pass it to the cook. Simple meals for children are possible too."','and we pass it to the cook. Simple meals for children are possible too. See each meal of a desert tour by diet."',1)]:
    t=W.get(f) or rd(f);assert t.count(o)==k,(f,o[:40],t.count(o));W[f]=t.replace(o,n)
def box(src,dst,b,w,h,q):
    im=Image.open(I+src).convert('RGB').crop(b).resize((w,h),Image.LANCZOS);im.save(I+dst,'WEBP',quality=q,method=6);print(dst,os.path.getsize(I+dst)//1024,'KB')
box('souk-painted-tagines-doors.jpg',HERO,(0,335,941,962),HW,HH,84)
box('cooking-tagine-lid.jpg','vegetable-tagine-morocco-desert-tour-fig.webp',(480,240,1380,840),900,600,76)
box('cooking-shared-meal.jpg','moroccan-salads-bread-couscous-shared-table-fig.webp',(0,230,1000,897),900,600,76)
w=lambda f,t:open(f,'w',encoding='utf8',newline='').write(t)
w(F,s);w('blog.html',b.replace('\n',nl));w('sitemap.xml',m)
for f,t in W.items():w(f,t)
print('left:',re.findall(r'.{30}(?:solo|woman|women|female).{30}',s[s.index('<h1>'):s.index('</article>')],re.I)[:8],re.findall(r'.{20}solo-female.{20}',s)[:5])
