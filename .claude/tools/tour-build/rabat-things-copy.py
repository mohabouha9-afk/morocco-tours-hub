# Built blog/best-things-to-do-in-rabat.html on 2026-12-26 from the Casablanca post layout. Never re-run.
import re, json
SRC='blog/best-things-to-do-in-casablanca.html'; F='blog/best-things-to-do-in-rabat.html'
s=open(SRC,encoding='utf-8').read()
E=open('.claude/tools/tour-build/essaouira-things-copy.py',encoding='utf-8').read()
exec(E[E.index('def P('):E.index('def K(')])
T='Best Things to Do in Rabat, Morocco: 10 Sights, 5 Free'
M='Best things to do in Rabat, Morocco: the kasbah, Hassan Tower, Chellah, the medina and a boat to Salé, with fees, closing days and walking times.'
def K(a,b,c): return P(f'<strong>When:</strong> {a}. <strong>Allow:</strong> {b}. <strong>Cost:</strong> {c}.')
b=''
b+=P('The best things to do in Rabat are Chellah, the Hassan Tower, the Kasbah of the Udayas and the medina.','You can see all four in half a day, and only Chellah has a ticket.')
b+=P('On our half-day city tour we are at Chellah by 09:15, while the paths are still quiet.','We drive to the tower and the kasbah, then finish on foot in the medina.')
b+=H2('half-day-one-day','What to Do in Rabat in Half a Day, One Day or Two')
b+=TB(['Your time','What to do','How to do it'],[
 ['Half a day','Chellah, the Hassan Tower, the kasbah and the medina',f'About 4 h 30 with our {A("tours/rabat-private-city-tour.html","private Rabat city tour")}, from €65 per person'],
 ['One day','The same four, lunch in the medina, then a museum or the boat to Salé','On foot, with a taxi to Chellah'],
 ['Two days','Add the Mohammed VI Tower, the beach and a slow walk in Salé','Sleep near the medina']])
b+=P('Only two hours between trains? Take a taxi to the kasbah, see the terrace and the garden, then walk back through the medina.')
b+=H2('top-10','Top 10 Things to Do in Rabat')
b+=P('Numbers 1 to 5 follow our half-day route. Prices are from December 2026.')
b+=H3('1. Walk down through Chellah')
b+=K('from about 09:00','1 h 15','70 MAD, or 50 MAD from 15 to 25 years')
b+=P('Two places share one walled garden here. First you pass the stones of a Roman town. Below them are the tombs and the ruined mosque of a medieval dynasty.')
b+=P('Look up at the old minaret to find the stork nest.','The path slopes and the stones are uneven, so wear flat shoes.')
b+=FIG('rabat-chellah-minaret-fig.webp','Stork nest on the old minaret of Chellah in Rabat, above the ruined walls')
b+=H3('2. See the Hassan Tower and the Mausoleum of Mohammed V')
b+=K('between 08:30 and 17:00','45 minutes','free')
b+=P('This was meant to be the minaret of a giant mosque. The work stopped in 1199, and rows of broken columns still mark the prayer hall.')
b+=P('The white building across the square is the royal tomb. You enter an upper gallery and look down on it. Shoulders and knees must be covered.')
b+=H3('3. Get lost in the Kasbah of the Udayas')
b+=K('late morning, or one hour before sunset','1 hour','free')
b+=P('People still live in this old fortress. Its lanes are painted blue and white, and most are too narrow for cars.','Keep going uphill and you reach a wide terrace, with the river on one side and the ocean on the other.')
b+=P('If the great carved gate is shut, use the smaller opening beside it.')
b+=FIG('rabat-oudaya-gate-arch-fig.webp','Carved stone arch of the great gate of the Kasbah of the Udayas in Rabat')
b+=H3('4. Drink mint tea by the Andalusian Garden')
b+=K('in the daytime','30 to 45 minutes','free, and you pay only for the tea')
b+=P(f'The {X("https://www.visitrabat.com/?p=2476","garden")} is inside the kasbah walls. The café next to it looks over the river to Salé.','Order mint tea and an almond pastry, and pay in cash.')
b+=P(f'The kasbah also has a {X("https://fnm.ma/museums/39","jewellery museum")}. It costs 60 MAD and is closed on Tuesday.')
b+=H3('5. Shop on Rue des Consuls')
b+=K('late morning or after 16:00','1 hour','free')
b+=P('This is the carpet street of the medina, a few steps from the kasbah. Foreign consuls once lived on it.','You will also find leather, lamps and brass.')
b+=P('Sellers here let you look in peace. If a big Marrakech souk worries you, buy your first rug here.')
b+=H3('6. Cross to Salé in a rowing boat')
b+=K('any time in daylight','10 minutes each way','about 5 MAD per person, each way')
b+=P(f'Small wooden {X("https://fr.le360.ma/societe/rabat-sale-la-flouka-resiste-au-temps-et-aux-mutations-de-la-mobilite-urbaine_7E6CVESQ3ZEVRCYAT5IXKTBHIM/","rowing boats")} still carry people over the river. They leave from the quay below the old town. Bring coins.')
b+=P('Sit facing the kasbah. From the middle of the water you see the whole fortress above you.')
b+=H3('7. Look at modern Moroccan art')
b+=K('10:00 to 18:00, closed on Tuesday','1 hour','60 MAD')
b+=P(f'The {X("https://fnm.ma/museums/31","Mohammed VI Museum")} shows paintings by Moroccan artists, and large exhibitions that change. It is about 10 minutes on foot from Rabat-Ville station.')
b+=H3('8. Meet Roman Morocco at the history museum')
b+=K('10:00 to 18:00, closed on Tuesday','45 minutes','20 MAD')
b+=P(f'The {X("https://fnm.ma/museums/27","Museum of History and Civilisations")} goes from stone tools to Islamic art, with ancient bronze and marble in between.','See it before Volubilis if the Roman site is on your route.')
b+=H3('9. Watch the surfers below the kasbah')
b+=K('late afternoon','30 minutes, or 2 hours with a lesson','free')
b+=P('A sandy beach lies just below the kasbah, at the river mouth. Surf schools here give lessons and rent boards.','The current is strong, so swim only where there are lifeguards.')
b+=H3('10. Go up the Mohammed VI Tower')
b+=K('10:00 to 21:00, closed on Monday','1 hour','250 MAD, or 80 MAD under 18')
b+=P(f'This is the glass tower you see from everywhere in Rabat. {X("https://ticketstower.ma/en/faq/","Tickets")} are sold online only, for a fixed time, and there is no refund.','Check the weather first and choose a clear day.')
b+=P('The tower stands on the Salé side of the river. Small blue Rabat taxis do not cross, so take the tram or a large taxi.')
b+=FIG('rabat-two-towers-fig.webp','The glass Mohammed VI Tower rising behind the old Hassan Tower in Rabat')
b+=H2('free-things','Free Things to Do in Rabat, and What the Rest Costs')
b+=P('Five of the ten cost nothing: the Hassan Tower with the Mausoleum, the kasbah, the Andalusian Garden, the medina and the beach.','This is what one day costs per adult, without a guide:')
b+=TB(['Your day','What you pay for','Total'],[
 ['Free sights only','Lunch at a grill in the medina','About 40 to 80 MAD'],
 ['The classic day','Lunch, Chellah and the boat both ways','About 120 to 160 MAD'],
 ['With the view','The classic day and the Mohammed VI Tower','About 370 to 410 MAD']])
b+=P('Add small change for tea and taxis. If you want to save, keep Chellah and drop the tower. The view from the kasbah terrace is free.')
b+=H2('monday-tuesday-rain','Rabat on a Monday, a Tuesday or a Rainy Day')
b+=P('Rabat never closes completely. Monday and Tuesday are the two days to plan around.')
b+=TB(['Day','What is closed','Do this instead'],[
 ['Monday','The Mohammed VI Tower and the botanical garden','The museums, and the kasbah terrace for the view'],
 ['Tuesday','All four state museums: modern art, history, jewellery and photography','Chellah, the boat and the medina'],
 ['Friday','Some medina shops, around the midday prayer','Chellah first, then couscous for lunch']])
b+=P('Ramadan is expected from about 8 February to 9 March 2027. Many sights then close earlier, so start at 09:00.')
b+=P('<strong>If it rains,</strong> leave Chellah for later, because the stones get slippery.','Do the modern art museum, then the history museum, then lunch. The Mausoleum is indoors too.')
b+=H2('at-night','Things to Do in Rabat at Night')
b+=P('Rabat is quiet at night. The best part of the evening is between sunset and dinner.')
b+=UL('<strong>Sunset:</strong> the kasbah terrace, facing the ocean. The sun sets at about 17:30 in late December and 18:40 in late March.','<strong>After dark:</strong> the city lights from the Mohammed VI Tower.','<strong>A show:</strong> the new Royal Theatre, the white building in our main photo. You go in with a ticket for a performance.','<strong>Dinner:</strong> fish by the river, about 150 to 350 MAD a person.')
b+=P('Take a taxi back to your hotel, even for a short ride.')
b+=H2('getting-around','Walking, Tram and Taxi Between the Sights')
b+=P('The old city and the river are good for walking. Chellah is the one sight that is too far.')
b+=TB(['From','To','On foot','Our advice'],[
 ['Hassan Tower','Kasbah','25 minutes','Walk, or taxi in the heat'],
 ['Kasbah','Central market','17 minutes','Walk through the medina'],
 ['Hassan Tower','Chellah','43 minutes','Taxi'],
 ['Kasbah','Chellah','53 minutes','Taxi']])
b+=UL('<strong>Small blue taxi:</strong> ask for the meter before you sit down. If the driver says no, wait for the next one.','<strong>Tram:</strong> 7 MAD a ride. It is the easy way to cross to Salé.')
b+=H2('what-to-skip','What to Skip in Rabat')
b+=TB(['Skip','Why','Do this instead'],[
 ['The old pottery village at Oulja, in Salé',f'It was pulled down in 2024. The potters work in a {X("https://fr.le360.ma/societe/a-sale-le-nouveau-complexe-dartisanat-doulja-livre-en-debut-dannee_DQUHL43QDVFKHL7WMOTJBWT2ZI/","temporary tent")} until the new one opens',f'Pottery in {A("blog/best-things-to-do-in-fes.html","Fes")}, if it is on your route'],
 ['The Bank Al-Maghrib museum',f'{X("https://fr.le360.ma/culture/le-musee-bank-al-maghrib-prepare-sa-mue-tout-savoir-sur-son-projet-de-renovation_CWEQEC5UGRHPTDBFZI47ORO3AI/","Renovation")} is planned until summer 2027','The history museum'],
 ['Anyone at the kasbah gate who says it is closed','It is a trick to sell you a walk','Smile, say no and go in'],
 ['Henna from a woman who takes your hand','The price comes after the drawing','Keep your hands closed and walk on']])
b+=P(f'For hotels, trains and the weather, open our {A("destinations/rabat.html","Rabat travel page")}.',f'Coming from Casablanca? See the {A("blog/best-things-to-do-in-casablanca.html","best things to do there")} first.')
FAQ=[('What can you do in Rabat with children?','Take the rowing boat, look for stork nests at Chellah and let them run on the kasbah beach. The zoo, outside the centre, is a good second-day plan.'),
('What should we eat in Rabat?','Grilled fish. On Rue Souika, in the medina, small grills serve simple meals. At the central market you can buy fish and have it cooked next door.'),
('Can you visit the Royal Palace in Rabat?','Only from outside. You can look at the gates, but visitors do not go in. On our full-day tour it is the choice for a Tuesday, when the museums are closed.'),
('Is Salé worth visiting from Rabat?','Yes, if you have a second day. Its medina is plain and local, with few visitors. On a one-day visit, take the boat across and come straight back.'),
('Do you need a guide in Rabat?','Not for the kasbah, the medina or the beach. A guide helps most at Chellah, where the stones say little without the story.')]
toc.append(('rabat-faq','Things to Do in Rabat FAQ'))
b+='      <section class="card faq" style="margin-top:36px">\n        <h2 class="sec-title" id="rabat-faq"><span class="bar"></span> Things to Do in Rabat FAQ</h2>\n        '+''.join(f'<details><summary>{q}<span class="plus"></span></summary><p>{a}</p></details>' for q,a in FAQ)+'\n      </section>\n'

i=s.index('<article class="detail__main article">\n')+len('<article class="detail__main article">\n'); j=s.index('    </article>',i)
s=s[:i]+b+s[j:]
s=re.sub(r'(<nav class="article__toc">).*?(</nav>)',lambda m:m[1]+''.join(f'<a href="#{i}">{t}</a>' for i,t in toc)+m[2],s,flags=re.S)
uls=list(re.finditer(r'<ul class="article__related">.*?</ul>',s,re.S)); assert len(uls)==2
arrow=re.search(r'<svg.*?</svg>',uls[0][0],re.S)[0]
def rel(L): return '<ul class="article__related">'+''.join(f'<li><a href="../{u}">{arrow}<span>{t}</span></a></li>' for u,t in L)+'</ul>'
t=rel([('tours/rabat-private-city-tour.html','Rabat City Tour'),('tours/hassan-ii-mosque-casablanca-city-tour.html','Hassan II Mosque and Casablanca City Tour'),('tours/3-day-desert-tour-rabat-merzouga-marrakech.html','3-Day Desert Tour from Rabat to Marrakech'),('tours/3-day-desert-tour-rabat-merzouga-rabat.html','3-Day Desert Tour from Rabat and Back')])
g=rel([('blog/best-things-to-do-in-casablanca.html','Best Things to Do in Casablanca'),('blog/best-things-to-do-in-fes.html','Best Things to Do in Fes'),('blog/best-things-to-do-in-chefchaouen.html','Best Things to Do in Chefchaouen'),('blog/tipping-in-morocco.html','Tipping in Morocco')])
s=s[:uls[0].start()]+t+s[uls[0].end():uls[1].start()]+g+s[uls[1].end():]
def R(a,c,n=1):
    global s
    assert s.count(a)>=n,(a,s.count(a)); s=s.replace(a,c)
R('<img src="/assets/images/casablanca-hassan-ii-mosque-evening-hero.webp" alt="Best things to do in Casablanca: the Hassan II Mosque lit up beside the ocean" width="1600" height="1067"','<img src="/assets/images/rabat-royal-theatre-hero.webp" alt="Best things to do in Rabat: the white Royal Theatre beside the river" width="1080" height="720"')
R('casablanca-hassan-ii-mosque-evening-hero.webp','rabat-royal-theatre-hero.webp')
R('6 February 2026','12 February 2026'); R('"datePublished":"2026-02-06"','"datePublished":"2026-02-12"')
R('src="/assets/images/casablanca-hassan-ii-sunset-1600.webp" alt="Hassan II Mosque in Casablanca at sunset, seen from the rocks" width="1600" height="1200"','src="/assets/images/rabat-udayas-ocean.webp" alt="Ocean and river mouth seen from the Kasbah of the Udayas in Rabat" width="1600" height="1200"')
R('See Casablanca with a Local Guide','See Rabat with a Local Guide')
R('Tell us your date and your hotel, flight or ship. We answer with a private plan and a clear price.','Tell us your date and where you go next. Your bags can stay in the car while you visit.')
R('Plan Your Casablanca Visit','Plan Your Rabat Visit')
R('Best Things to Do in Casablanca: What Is Open and When',T,3)
R('Best things to do in Casablanca, with prices and opening days: Hassan II Mosque, Habous, Art Deco streets, the market, evenings and what to skip.',M,4)
R('best things to do in casablanca, things to do in casablanca, top 10 things to do in casablanca, things to do in casablanca for a day, things to do in casablanca at night','best things to do in rabat, things to do in rabat morocco, top 10 things to do in rabat, free things to do in rabat, things to do in rabat at night')
s=s.replace('../blog/best-things-to-do-in-casablanca.html','@@E@@'); R('best-things-to-do-in-casablanca.html','best-things-to-do-in-rabat.html'); s=s.replace('@@E@@','../blog/best-things-to-do-in-casablanca.html')
for x in ('<h1>%s</h1>','"headline":"%s"','"position":3,"name":"%s"'): R(x%'Best Things to Do in Casablanca',x%'Best Things to Do in Rabat')
f={"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in FAQ]}
s=re.sub(r'<script type="application/ld\+json">\{"@context":"https://schema.org","@type":"FAQPage".*?</script>',lambda m:'<script type="application/ld+json">'+json.dumps(f,ensure_ascii=False,separators=(',',':'))+'</script>',s,flags=re.S)
B=open('blog.html',encoding='utf-8',newline='').read()
o1="Morocco's elegant, relaxed capital — the Kasbah of the Udayas, the Hassan Tower, the Chellah ruins and a laid-back medina. The best things to do in Rabat."
o2='<img src="/assets/images/rabat-theatre.webp" alt="Best Things to Do in Rabat" width="1200" height="800"'
assert B.count(o1)==1 and B.count(o2)==1
S=open('sitemap.xml',encoding='utf-8',newline='').read()
o='best-things-to-do-in-rabat.html</loc><lastmod>2026-11-09'; assert S.count(o)==1
open(F,'w',encoding='utf-8',newline='').write(s)
open('blog.html','w',encoding='utf-8',newline='').write(B.replace(o1,'Five free sights and five with a ticket, the Monday and Tuesday closures, and which parts of the city to walk.').replace(o2,'<img src="/assets/images/rabat-royal-theatre-hero.webp" alt="White Royal Theatre beside the river in Rabat" width="1080" height="720"'))
open('sitemap.xml','w',encoding='utf-8',newline='').write(S.replace(o,o[:-10]+'2026-12-26'))
print('ok',len(T),len(M))
