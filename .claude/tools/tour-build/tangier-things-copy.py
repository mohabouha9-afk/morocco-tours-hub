# Built blog/best-things-to-do-in-tangier.html on 2026-12-27 from the Rabat post layout. Never re-run.
import re, json
SRC='blog/best-things-to-do-in-rabat.html'; F='blog/best-things-to-do-in-tangier.html'
s=open(SRC,encoding='utf-8').read()
E=open('.claude/tools/tour-build/essaouira-things-copy.py',encoding='utf-8').read()
exec(E[E.index('def P('):E.index('def K(')])
T='Best Things to Do in Tangier, Morocco: 7 on Foot, 3 by Car'
M='Best things to do in Tangier, Morocco: the Kasbah, medina, Café Hafa, Cap Spartel and the Caves of Hercules, with fees, closing days and walking times.'
def K(a,b,c): return P(f'<strong>Open:</strong> {a}. <strong>Allow:</strong> {b}. <strong>Cost:</strong> {c}.')
tar='tours/tangier-day-tour-from-tarifa.html'
b=''
b+=P('The best things to do in Tangier are the Kasbah, the medina, a mint tea at Café Hafa and the drive to Cap Spartel.','Seven of our ten sights are in the city, close enough to walk. The other three need a car.')
b+=P('When we meet guests off the Tarifa ferry, we walk first and drive after lunch.','The old town takes us about two hours. By 14:00 we are at the lighthouse.')
b+=H2('half-day-one-day','What to Do in Tangier in Half a Day or One Day')
b+=P('With half a day, stay in the old town. With a full day, add the coast in the afternoon.')
b+=TB(['Your time','What to do','How to do it'],[
 ['Two or three hours','The Kasbah, the medina and the Grand Socco','Taxi up to the Kasbah, then walk down'],
 ['Half a day','The same walk, then the tombs and Café Hafa','On foot, with a taxi back'],
 ['One day','The old town, lunch, Cap Spartel and the Caves of Hercules',f'By car after lunch, or with our {A(tar,"Tangier day trip from Tarifa")}']])
b+=P('Our own day runs like this: old town at 10:15, lunch at 12:30, Cap Spartel at 14:00 and the caves at 14:45.')
b+=H2('on-foot','7 Things to Do in Tangier on Foot')
b+=P('Start with the Kasbah, because it is the highest point. Numbers 1 to 4 then go downhill. Fees were checked in December 2026.')
b+=H3('1. Stand at the sea gate of the Kasbah')
b+=K('the lanes always, the museum 10:00 to 18:00, closed on Tuesday','1 h 15 with the museum','lanes free, museum 30 MAD')
b+=P('The Kasbah is the walled quarter at the top of the old town. Cross its main square to the gate in the outer wall. The ground stops there, and the Strait opens in front of you.')
b+=P(f'The {X("https://www.fnm.ma/museums/28","Kasbah Museum")} fills the old governor’s palace.','Go in for the tiled courtyards as much as for the objects.')
b+=FIG('tangier-kasbah-walls-fig.webp','Stone walls of the Tangier Kasbah above the blue water of the Strait')
b+=H3('2. Walk down through the medina to the Petit Socco')
b+=K('all day','45 minutes','free')
b+=P('From the museum, the Petit Socco is about 6 minutes downhill. It is a small square with old cafés on every side.','Take a table outside and watch the whole medina pass by.')
b+=P('Lost? Keep going down. You come out near the port or near the Grand Socco.')
b+=H3('3. Rest at the Grand Socco and St Andrew’s Church')
b+=K('the square all day, the church mornings and afternoons, closed on Friday','40 minutes','free, with a donation at the church')
b+=P('The Grand Socco is the wide square between the old town and the new one. Look for women from the Rif hills in striped cloth and straw hats, selling herbs and fresh cheese.')
b+=P('St Andrew’s is an English church built in a Moroccan style. The Lord’s Prayer is carved in Arabic inside.')
b+=H3('4. Visit the American Legation')
b+=K('10:00 to 17:00 on weekdays, 10:00 to 15:00 at weekends','45 minutes','50 MAD')
b+=P(f'Morocco was one of the first countries to recognise the United States. This {X("https://legation.org/infovisitor","house in the medina")} was a gift from the sultan in 1821.','Inside are old maps, paintings and a room about the writer Paul Bowles.')
b+=P('It is 5 minutes on foot from the Grand Socco. It closes on Moroccan public holidays.')
b+=H3('5. Watch the ships from the Phoenician tombs')
b+=K('all the time','20 minutes','free')
b+=P('These graves are cut into the flat rock above the sea. Rain fills them like small baths. Local families come here to sit and look at the ships.')
b+=P('There is no railing at the edge and there can be litter.','Come for the view, and hold small children by the hand.')
b+=H3('6. Drink mint tea at Café Hafa')
b+=K('about 09:00 to 23:00','45 minutes','the price of a tea')
b+=P('Café Hafa opened in 1921. Its white terraces go down the cliff like stairs, and every table faces Spain.','From the tombs it is 6 minutes on foot. From the Kasbah it is 15.')
b+=P('Go one hour before sunset to find a table at the front. Bring cash.')
b+=H3('7. Walk the seafront to the city beach')
b+=K('all day','1 hour','free')
b+=P('The promenade starts by the marina, next to the ferry port, and follows the bay. It is flat, which your legs will like after the Kasbah.','Come at the end of the day, when Tangier families are out walking.')
b+=H2('by-car','3 Things to Do near Tangier by Car')
b+=P('These three are on one road going west, so do them in one trip. Cap Spartel is 14 km from the Kasbah, about 25 minutes. Ask your taxi to wait, and agree the full price before you leave.')
b+=H3('8. Breathe in the Perdicaris forest')
b+=K('the park in daylight, the villa 10:00 to 17:00, closed on Tuesday','1 hour','park free, villa 60 MAD')
b+=P('This is the green side of Tangier, with paths through eucalyptus and pine above the Strait. It is about 15 minutes from the Kasbah.')
b+=P('The old villa is now a small museum. Many visitors find it thin for the price, so we would keep the money and take the sea path.')
b+=H3('9. See Cap Spartel lighthouse')
b+=K('08:30 to 23:30','45 minutes','free from outside, 50 MAD to go in')
b+=P(f'You are on the north-west corner of Africa here. The {X("https://www.lecapspartel.com/en/horaire-et-tarifs","50 MAD ticket")} covers the garden, the museum and the lighthouse.')
b+=P('People say you can see the Atlantic meet the Mediterranean. Do not look for a line in the water. What you get is a huge view, and a lot of wind, so bring a jacket.')
b+=FIG('tangier-cap-spartel-fig.webp','Cap Spartel lighthouse and palm trees above the ocean, west of Tangier')
b+=H3('10. Find the map of Africa in the Caves of Hercules')
b+=K('about 09:00 to 18:00','30 minutes','80 MAD, or 40 MAD from 7 to 13 years')
b+=P('The cave opens to the sea through a hole shaped like Africa. That is the photo everyone wants. The floor is wet, so wear shoes that grip.')
b+=P('Is it worth 80 MAD? Yes, when you are already at Cap Spartel, 10 minutes away. We would not cross the city only for the cave.')
b+=P('Afterwards, walk on the long Atlantic beach next to it. Camels wait there, and you should agree the price before you get on.')
b+=FIG('tangier-beach-camels-fig.webp','Camels walking on the Atlantic beach near the Caves of Hercules, Tangier')
b+=H2('free-things','Free Things to Do in Tangier, and What the Rest Costs')
b+=P('You can fill a whole day for free: the Kasbah lanes, the medina, the Grand Socco, the tombs, the seafront and the forest.','Here is what the tickets add up to for one adult:')
b+=TB(['Your day','Tickets','Total'],[
 ['Free sights only','None','0 MAD'],
 ['Old town','Kasbah Museum and American Legation','80 MAD'],
 ['Coast','Cap Spartel lighthouse and the caves','130 MAD'],
 ['Both','All four','210 MAD']])
b+=P('Lunch is about €10 to €15 at the places our guides suggest. Short of time or money? Pay for the Kasbah Museum and leave the rest.')
b+=H2('tuesday-rain','Tangier on a Tuesday or a Rainy Day')
b+=P('Tuesday is the day to plan around, because the state museums close together.')
b+=TB(['Day','What is closed','Do this instead'],[
 ['Tuesday','The Kasbah Museum, the art museum in the old prison, Dar Niaba, Villa Harris and the Perdicaris villa','The American Legation, Cap Spartel and the caves'],
 ['Friday','St Andrew’s Church. Some medina shops stop around midday prayer','The Kasbah in the morning, then the coast'],
 ['Public holidays','The American Legation','The seafront and Café Hafa']])
b+=P(f'<strong>If it rains,</strong> stay in the old town. See the Kasbah Museum, then the {X("https://www.fnm.ma/museums/33","art museum in the old prison")} close by, at 30 MAD.',f'Walk down to {X("https://www.fnm.ma/museums/38","Dar Niaba")}, a small museum of paintings of Morocco, at 20 MAD. Finish at the Legation.')
b+=P('Leave the tombs and the forest for a dry day. The rock and the paths get slippery.')
b+=H2('at-night','Things to Do in Tangier at Night')
b+=P('Tangier stays awake later than most northern towns. Plan your evening around the sunset, then the seafront.')
b+=UL('<strong>Sunset:</strong> Café Hafa or the tombs. The sun sets at about 17:15 in late December and 19:45 in late June.','<strong>A film:</strong> Cinema Rif, the old cinema on the Grand Socco. Its café is a good stop even without a ticket.','<strong>A late view:</strong> Cap Spartel, open until 23:30. Keep your taxi waiting, because it is hard to find one there.','<strong>A walk:</strong> the marina and the promenade, both flat and lit.')
b+=P('Leave the Perdicaris forest before dark. There are cliffs and no lights.')
b+=H2('what-to-skip','What to Skip in Tangier')
b+=TB(['Skip','Why','Do this instead'],[
 ['The hop-on hop-off bus','It is reported suspended, but old guides still sell it','A taxi for the coast, your feet for the old town'],
 ['Going inside the Teatro Cervantes','The old Spanish theatre is still being restored','Look at the front, then go to Cinema Rif'],
 ['Walking up from the port with bags','The Kasbah is only 950 m away, but it is all uphill','Taxi up, walk down'],
 ['A long carpet shop visit on a day trip','It can eat an hour of a short day','Tell your guide “no shops” at the start']])
b+=P(f'For ferry ports, hotels and the weather, open our {A("destinations/tangier.html","Tangier travel page")}.',f'Going on to the mountains? See the {A("blog/best-things-to-do-in-chefchaouen.html","best things to do in Chefchaouen")}, about 2 hours away.')
FAQ=[('What can you do in Tangier with children?','Spend the morning in the Kasbah, then go to the caves and the beach beside them. The park at Villa Harris is good for running around. Keep the tombs for older children.'),
('Can you see Spain from Tangier?','Yes, on a clear day. The best places are the sea gate of the Kasbah and the terraces of Café Hafa. In haze you see only the ships.'),
('Can you swim in Tangier?','Yes, in summer. The city beach in the bay is the calmer one. The Atlantic side, near the caves, has bigger waves and strong currents. Stay where there is a lifeguard.'),
('What should we eat in Tangier?','Fish, because two seas are next door. Ask for the catch of the day, grilled. If the menu shows a price by weight, ask for the total first.'),
('Does Tangier have Uber?','Yes, since July 2026. It is useful when a taxi driver will not agree a fair price. You need mobile data, so check your plan before you cross from Spain.')]
toc.append(('tangier-faq','Things to Do in Tangier FAQ'))
b+='      <section class="card faq" style="margin-top:36px">\n        <h2 class="sec-title" id="tangier-faq"><span class="bar"></span> Things to Do in Tangier FAQ</h2>\n        '+''.join(f'<details><summary>{q}<span class="plus"></span></summary><p>{a}</p></details>' for q,a in FAQ)+'\n      </section>\n'

i=s.index('<article class="detail__main article">\n')+len('<article class="detail__main article">\n'); j=s.index('    </article>',i)
s=s[:i]+b+s[j:]
s=re.sub(r'(<nav class="article__toc">).*?(</nav>)',lambda m:m[1]+''.join(f'<a href="#{i}">{t}</a>' for i,t in toc)+m[2],s,flags=re.S)
uls=list(re.finditer(r'<ul class="article__related">.*?</ul>',s,re.S)); assert len(uls)==2
arrow=re.search(r'<svg.*?</svg>',uls[0][0],re.S)[0]
def rel(L): return '<ul class="article__related">'+''.join(f'<li><a href="../{u}">{arrow}<span>{t}</span></a></li>' for u,t in L)+'</ul>'
t=rel([(tar,'Tangier Day Trip from Tarifa'),('tours/tangier-to-chefchaouen-day-trip.html','Tangier to Chefchaouen Day Trip'),('tours/5-day-tangier-chefchaouen-fes-tour.html','Tangier, Chefchaouen and Fes in 5 Days'),('tours/morocco-tours-from-tangier.html','All Morocco Tours from Tangier')])
g=rel([('blog/best-things-to-do-in-chefchaouen.html','Best Things to Do in Chefchaouen'),('blog/best-things-to-do-in-rabat.html','Best Things to Do in Rabat'),('blog/best-things-to-do-in-fes.html','Best Things to Do in Fes'),('blog/tipping-in-morocco.html','Tipping in Morocco')])
g=g.replace('../blog/best-things-to-do-in-rabat.html','@@R@@')
s=s[:uls[0].start()]+t+s[uls[0].end():uls[1].start()]+g+s[uls[1].end():]
def R(a,c,n=1):
    global s
    assert s.count(a)>=n,(a,s.count(a)); s=s.replace(a,c)
R('alt="Best things to do in Rabat: the white Royal Theatre beside the river" width="1080" height="720"','alt="Best things to do in Tangier: the medina rooftops and the old clock tower" width="1200" height="800"')
R('rabat-royal-theatre-hero.webp','tangier-medina-rooftops-hero.webp')
R('12 February 2026 · Updated 26 December 2026','31 January 2026 · Updated 27 December 2026')
R('"datePublished":"2026-02-12","dateModified":"2026-12-26"','"datePublished":"2026-01-31","dateModified":"2026-12-27"')
R('src="/assets/images/rabat-udayas-ocean.webp" alt="Ocean and river mouth seen from the Kasbah of the Udayas in Rabat" width="1600" height="1200"','src="/assets/images/tangier-hero.webp" alt="Tangier Kasbah and the lit coast road in the evening" width="1600" height="1067"')
R('See Rabat with a Local Guide','See Tangier with a Local Guide')
R('Tell us your date and where you go next. Your bags can stay in the car while you visit.','Tell us your ferry, ship or flight time. We plan the day around it and send you a clear price.')
R('Plan Your Rabat Visit','Plan Your Tangier Visit')
R('Best Things to Do in Rabat, Morocco: 10 Sights, 5 Free',T,3)
R('Best things to do in Rabat, Morocco: the kasbah, Hassan Tower, Chellah, the medina and a boat to Salé, with fees, closing days and walking times.',M,4)
R('best things to do in rabat, things to do in rabat morocco, top 10 things to do in rabat, free things to do in rabat, things to do in rabat at night','best things to do in tangier, things to do in tangier morocco, top 10 things to do in tangier, free things to do in tangier, things to do in tangier at night')
R('best-things-to-do-in-rabat.html','best-things-to-do-in-tangier.html'); s=s.replace('@@R@@','../blog/best-things-to-do-in-rabat.html')
for x in ('<h1>%s</h1>','"headline":"%s"','"position":3,"name":"%s"'): R(x%'Best Things to Do in Rabat',x%'Best Things to Do in Tangier')
f={"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in FAQ]}
s=re.sub(r'<script type="application/ld\+json">\{"@context":"https://schema.org","@type":"FAQPage".*?</script>',lambda m:'<script type="application/ld+json">'+json.dumps(f,ensure_ascii=False,separators=(',',':'))+'</script>',s,flags=re.S)
B=open('blog.html',encoding='utf-8',newline='').read()
o1="Where the Atlantic meets the Mediterranean — the Kasbah, Cap Spartel, the Caves of Hercules and café culture. The best things to do in Tangier, Morocco's northern gateway."
o2='<img src="/assets/images/tangier.jpg" alt="Best Things to Do in Tangier" width="1200" height="800"'
assert B.count(o1)==1 and B.count(o2)==1
S=open('sitemap.xml',encoding='utf-8',newline='').read()
o='best-things-to-do-in-tangier.html</loc><lastmod>2026-11-09'; assert S.count(o)==1
open(F,'w',encoding='utf-8',newline='').write(s)
open('blog.html','w',encoding='utf-8',newline='').write(B.replace(o1,'Seven sights to walk and three by car, with fees, the Tuesday closures and what to skip.').replace(o2,'<img src="/assets/images/tangier-medina-rooftops-hero.webp" alt="Tangier medina rooftops and the old clock tower" width="1200" height="800"'))
open('sitemap.xml','w',encoding='utf-8',newline='').write(S.replace(o,o[:-10]+'2026-12-27'))
print('ok',len(T),len(M))
