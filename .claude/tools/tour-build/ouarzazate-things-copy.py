# Built blog/best-things-to-do-in-ouarzazate.html on 2026-12-27 from the Tangier post layout. Never re-run.
import re, json
SRC='blog/best-things-to-do-in-tangier.html'; F='blog/best-things-to-do-in-ouarzazate.html'
s=open(SRC,encoding='utf-8').read()
E=open('.claude/tools/tour-build/essaouira-things-copy.py',encoding='utf-8').read()
exec(E[E.index('def P('):E.index('def K(')])
T='Best Things to Do in Ouarzazate: 8 Sights, Fees and Times'
M='Best things to do in Ouarzazate, Morocco: Taourirt Kasbah, Atlas Film Studios, Aït Ben Haddou and Fint oasis, with fees, times and what is open now.'
def K(a,b,c): return P(f'<strong>Open:</strong> {a}. <strong>Allow:</strong> {b}. <strong>Cost:</strong> {c}.')
day='tours/marrakech-to-ait-ben-haddou-day-trip.html'; two='tours/2-day-ouarzazate-to-merzouga-desert-tour.html'; hub='destinations/ouarzazate.html'
st='https://ouarzazatestudios.com/en/visit-experience/'
b=''
b+=P('The best things to do in Ouarzazate are the Atlas Film Studios, the Taourirt Kasbah and the clay village of Aït Ben Haddou.','Add the Fint oasis if you have a second day.')
b+=P('On our day trip from Marrakech, we reach the town at about 14:30, with time for one sight.','So choose before you come. Two of the famous ones are only partly open.')
b+=H2('half-day-one-day','What to Do in Ouarzazate in Half a Day, One Day or Two')
b+=P('With half a day, pick one sight in town and see Aït Ben Haddou on the road. With one night, you can see both without a rush.')
b+=TB(['Your time','What to do','How to do it'],[
 ['Half a day','Aït Ben Haddou, then the studios or Taourirt',f'By car, or with our {A(day,"Aït Ben Haddou day trip")}'],
 ['One full day','Studios early, Taourirt before lunch, Aït Ben Haddou for sunset','Sleep in town the night before'],
 ['Two days','The same, then Fint in the morning and Skoura on the way east','A good plan if you go on to the desert']])
b+=P('The order matters. Groups from Marrakech fill Aït Ben Haddou in late morning, then come to town after lunch. If you slept here, do the opposite.')
b+=H2('in-town','4 Things to Do in Ouarzazate Town')
b+=P('The first three are side by side on Avenue Mohammed V, so park once. The square is about 20 minutes away on foot.')
b+=H3('1. See the towers of the Taourirt Kasbah')
b+=K('partly, during restoration','45 minutes','small fee to go in, free from outside')
b+=P('This was the home of the Glaoui family, who controlled the roads over the Atlas. It is a small town of clay, with towers, stairs and tiny windows.')
b+=P('Many rooms were still closed in 2026. Ask at the door what you can see before you pay.','If the answer is “not much”, walk around the walls instead. The outside is the best part.')
b+=FIG('ouarzazate-taourirt-walls-fig.webp','High clay walls and small windows of the Taourirt Kasbah in Ouarzazate')
b+=H3('2. Look behind the scenes at the Cinema Museum')
b+=K('ask first, see below','30 to 45 minutes','small fee')
b+=P('It stands across the road from Taourirt, 3 minutes on foot. Inside are old cameras, props and pieces of film sets.')
b+=P(f'A fire damaged the museum in June 2024. It was {X("https://fr.allafrica.com/stories/202602240616.html","receiving visitors again")} in February 2026, but the hours change. Ask your hotel to call before you go.')
b+=H3('3. Compare carpets at the craft centre')
b+=K('daytime, usually closed on Sunday','30 minutes','free to look')
b+=P('The craft centre, called Complexe Artisanal, is also opposite Taourirt. Look for carpets from Tazenakht, the weaving town to the south-west, in warm yellow, red and orange.')
b+=P('Come here before you buy anywhere else. You learn what good work looks like, without a long sales talk.')
b+=H3('4. Join the evening walk at Al Mouahidine square')
b+=K('all day, best after sunset','1 hour','free')
b+=P('In the heat of the day this square is almost empty. After sunset, families come out, children play and the cafés fill up. Sit down with a mint tea and watch.')
b+=H2('by-car','4 Things to Do near Ouarzazate by Car')
b+=P('These four lie in different directions, so do not try them all in one day. Drive times are from the Taourirt Kasbah.')
b+=H3('5. Walk through the sets of the Atlas Film Studios')
b+=K('every day, from about 08:30 or 09:00 until sunset','1 h 30 to 2 hours','130 MAD, free under 5')
b+=P(f'The studios are 10 minutes away, on the Marrakech road. You go in with a studio guide, and {X(st,"no booking is needed")}. Older guides still say 80 MAD.')
b+=P('You walk from an Egyptian temple to a Roman street, then to a Tibetan temple built for Kundun.','The visit also covers the fortress from Kingdom of Heaven, at the CLA Studios nearby.')
b+=P('Some sets are worn, because they are plaster and wood. For film fans that is the fun.','You do not care about cinema? Give these two hours to Aït Ben Haddou.')
b+=FIG('ouarzazate-atlas-studios-egypt-fig.webp','Egyptian temple set with rows of ram statues at the Atlas Film Studios, Ouarzazate')
b+=H3('6. Climb the hill of Aït Ben Haddou')
b+=K('all day','2 hours','no ticket')
b+=P('If you see only one place, make it this one. The old clay village is about 30 minutes from town and is on the UNESCO list. In The Odyssey (2026), it plays the city of Troy.')
b+=P('Come in the last two hours of light, when the walls turn red and most groups have left. Restoration was still going on in 2026, so expect to see some workers.')
b+=P(f'For the entrance, the climb and the quiet hours, read {A(hub+"#ksar","how to visit Aït Ben Haddou")}.')
b+=FIG('ait-ben-haddou-hill-fig.webp','Clay houses of Aït Ben Haddou climbing the hill to the old granary')
b+=H3('7. Spend a slow morning in the Fint oasis')
b+=K('all day','half a day with the drive','free')
b+=P('Fint is a green line of palms between black, rocky hills, about 16 km south of the town. A small river runs through it, and people still farm the gardens.')
b+=P('Allow 30 to 45 minutes by car, because the last part is a stony track. A normal car can do it slowly in dry weather. After heavy rain, do not go: the track crosses water.')
b+=P(f'Bring water and a snack. On our {A(day,"day trip")} you can also ask for Fint instead of the studios.')
b+=H3('8. Go inside Kasbah Amridil in Skoura')
b+=K('every day','1 hour','20 to 40 MAD')
b+=P('This is our answer when Taourirt is closed. The kasbah was on the old 50-dirham note, and you can still see the kitchen, the stores and the old tools.')
b+=P(f'It is about 40 minutes east, in the palms of Skoura. That is the desert road, so see it when you leave. We stop here on our {A(two,"2-day tour from Ouarzazate to Merzouga")}.')
b+=FIG('skoura-kasbah-amridil-fig.webp','Decorated towers of Kasbah Amridil in the Skoura palm grove, east of Ouarzazate')
b+=H2('open-and-cost','What Is Open in Ouarzazate, and What It Costs')
b+=P('We checked this list in December 2026. The studio price comes from the studios. Local fees can change, so carry small notes.')
b+=TB(['Sight','Open now?','Cost'],[
 ['Taourirt Kasbah','Partly','Small fee'],
 ['Cinema Museum','Not sure, ask first','Small fee'],
 ['Craft centre','Yes, except Sunday','Free'],
 ['Atlas Film Studios','Yes. A film shoot can close some sets','130 MAD'],
 ['Aït Ben Haddou','Yes, with some works','No ticket'],
 ['Fint oasis','Yes, in dry weather','Free'],
 ['Kasbah Amridil','Yes','20 to 40 MAD']])
b+=P('For one adult, the studios and Amridil together cost 150 to 170 MAD. Want a free day? See Taourirt from outside, Aït Ben Haddou and the evening square.')
b+=H2('at-night','Things to Do in Ouarzazate at Night')
b+=P('Ouarzazate is a quiet town, and evenings end early. Come for the light and the stars, not for bars.')
b+=UL('<strong>Sunset:</strong> Taourirt from across the road, or Aït Ben Haddou. The sun sets at about 17:35 in late December and 19:35 in late June.','<strong>Dinner:</strong> around Al Mouahidine square, then a walk with the local families.','<strong>Stars:</strong> stay near Aït Ben Haddou, where there are fewer lights than in town.')
b+=P('Fint is not a good sunset plan. You would drive back on the stony track in the dark.')
b+=H2('heat-rain','Ouarzazate in the Heat or the Rain')
b+=P('In July and August it is about 38 °C in the afternoon. On rainy days, which are few, the clay lanes get slippery. Both are easy to plan around.')
b+=TB(['Weather','Do this','Leave this'],[
 ['Very hot','Studios at opening time, a long lunch in the shade, Aït Ben Haddou at the end of the day','The studios at midday. There is little shade'],
 ['Rain','The craft centre, the open rooms of Taourirt, and the museum if it is open','Fint, and the river crossing at Aït Ben Haddou if the water is high']])
b+=H2('what-to-skip','What to Skip in Ouarzazate')
b+=TB(['Skip','Why','Do this instead'],[
 ['A visit to the Noor solar plant','It is not open for normal visits','Look for its bright tower from the road'],
 ['A search for free film sets in the desert','The big fortress is part of the studio visit','Pay once at the Atlas Film Studios'],
 ['A detour to Telouet Kasbah without a call','Reports from 2026 disagree on what is open','Ask us or your hotel first, or see Amridil'],
 ['A third night in town','The sights fit in two days','Sleep in the Dades Valley or in the desert']])
b+=P(f'For hotels, buses and the mountain road, open our {A(hub,"Ouarzazate travel page")}.',f'Driving on to the dunes? Our {A("blog/marrakech-to-merzouga-route-guide.html","Marrakech to Merzouga route guide")} shows every stop.')
FAQ=[('Is Ouarzazate in the desert?','It is at the edge of it. Around the town you see dry, stony land and palm valleys, not sand dunes. The high dunes are in Merzouga, 8 to 9 hours east with stops on the way.'),
('Is Ouarzazate good for children?','Yes, for a day. Most children like the giant statues at the film studios, and under 5s go in free. Kasbahs have steep stairs and low doors, so a baby carrier works better than a stroller.'),
('Can you see Ouarzazate without a car?','The town, yes. Taourirt, the museum and the craft centre are together, and the square is a flat walk away. For the studios or Aït Ben Haddou, take a taxi and agree the price with waiting time.'),
('Can we see the studios and Aït Ben Haddou in one day?','Yes. They are both on the Marrakech side of the town. Allow about 5 hours with the drive and a lunch stop.'),
('Does it snow in Ouarzazate?','Very rarely in the town. In winter you often see snow on the High Atlas behind it. Days are sunny, but nights are close to freezing, so pack a warm jacket.')]
toc.append(('ouarzazate-faq','Things to Do in Ouarzazate FAQ'))
b+='      <section class="card faq" style="margin-top:36px">\n        <h2 class="sec-title" id="ouarzazate-faq"><span class="bar"></span> Things to Do in Ouarzazate FAQ</h2>\n        '+''.join(f'<details><summary>{q}<span class="plus"></span></summary><p>{a}</p></details>' for q,a in FAQ)+'\n      </section>\n'

i=s.index('<article class="detail__main article">\n')+len('<article class="detail__main article">\n'); j=s.index('    </article>',i)
s=s[:i]+b+s[j:]
s=re.sub(r'(<nav class="article__toc">).*?(</nav>)',lambda m:m[1]+''.join(f'<a href="#{i}">{t}</a>' for i,t in toc)+m[2],s,flags=re.S)
uls=list(re.finditer(r'<ul class="article__related">.*?</ul>',s,re.S)); assert len(uls)==2
arrow=re.search(r'<svg.*?</svg>',uls[0][0],re.S)[0]
def rel(L): return '<ul class="article__related">'+''.join(f'<li><a href="../{u}">{arrow}<span>{t}</span></a></li>' for u,t in L)+'</ul>'
t=rel([(day,'Aït Ben Haddou Day Trip from Marrakech'),(two,'2-Day Ouarzazate to Merzouga Tour'),('tours/3-days-desert-tour-marrakech-to-merzouga.html','3 Days from Marrakech to Merzouga'),('tours/4-day-marrakech-erg-chigaga-tour.html','4 Days from Marrakech to Erg Chigaga')])
g=rel([('blog/marrakech-to-merzouga-route-guide.html','Marrakech to Merzouga Route Guide'),('blog/merzouga-or-zagora.html','Merzouga or Zagora'),('blog/best-things-to-do-in-merzouga.html','Best Things to Do in Merzouga'),('blog/best-things-to-do-in-marrakech.html','Best Things to Do in Marrakech')])
s=s[:uls[0].start()]+t+s[uls[0].end():uls[1].start()]+g+s[uls[1].end():]
def R(a,c,n=1):
    global s
    assert s.count(a)>=n,(a,s.count(a)); s=s.replace(a,c)
R('alt="Best things to do in Tangier: the medina rooftops and the old clock tower" width="1200" height="800"','alt="Best things to do in Ouarzazate: the orange clay towers of the Taourirt Kasbah" width="1600" height="1067"')
R('tangier-medina-rooftops-hero.webp','ouarzazate-taourirt-towers-hero.webp')
R('31 January 2026 · Updated 27 December 2026','25 February 2026 · Updated 27 December 2026')
R('"datePublished":"2026-01-31"','"datePublished":"2026-02-25"')
R('src="/assets/images/tangier-hero.webp" alt="Tangier Kasbah and the lit coast road in the evening" width="1600" height="1067"','src="/assets/images/ait-ben-haddou-kasbah.webp" alt="Aït Ben Haddou and its palm trees near Ouarzazate" width="1600" height="1066"')
R('See Tangier with a Local Guide','See Ouarzazate with a Local Driver-Guide')
R('Tell us your ferry, ship or flight time. We plan the day around it and send you a clear price.','Tell us your dates and where you go next. We check what is open and send you a clear price.')
R('Plan Your Tangier Visit','Plan Your Ouarzazate Visit')
R('Best Things to Do in Tangier, Morocco: 7 on Foot, 3 by Car',T,3)
R('Best things to do in Tangier, Morocco: the Kasbah, medina, Café Hafa, Cap Spartel and the Caves of Hercules, with fees, closing days and walking times.',M,4)
R('best things to do in tangier, things to do in tangier morocco, top 10 things to do in tangier, free things to do in tangier, things to do in tangier at night','best things to do in ouarzazate, things to do in ouarzazate morocco, what to see in ouarzazate, things to do near ouarzazate, things to do in ouarzazate at night')
R('best-things-to-do-in-tangier.html','best-things-to-do-in-ouarzazate.html')
for x in ('<h1>%s</h1>','"headline":"%s"','"position":3,"name":"%s"'): R(x%'Best Things to Do in Tangier',x%'Best Things to Do in Ouarzazate')
f={"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in FAQ]}
s=re.sub(r'<script type="application/ld\+json">\{"@context":"https://schema.org","@type":"FAQPage".*?</script>',lambda m:'<script type="application/ld+json">'+json.dumps(f,ensure_ascii=False,separators=(',',':'))+'</script>',s,flags=re.S)
B=open('blog.html',encoding='utf-8',newline='').read()
o1="The 'Gateway to the Sahara' and Morocco's film capital — Aït Ben Haddou, the Taourirt Kasbah, film studios and the Fint Oasis. The best things to do in Ouarzazate."
o2='<img src="/assets/images/ait-ben-haddou-river-crossing.jpg" alt="Best Things to Do in Ouarzazate" width="1200" height="800"'
assert B.count(o1)==1 and B.count(o2)==1,(B.count(o1),B.count(o2))
S=open('sitemap.xml',encoding='utf-8',newline='').read()
o='best-things-to-do-in-ouarzazate.html</loc><lastmod>2026-11-09'; assert S.count(o)==1
open(F,'w',encoding='utf-8',newline='').write(s)
open('blog.html','w',encoding='utf-8',newline='').write(B.replace(o1,'Four sights in town and four by car, with fees, visit times and what is open now.').replace(o2,'<img src="/assets/images/ouarzazate-taourirt-towers-hero.webp" alt="Clay towers of the Taourirt Kasbah in Ouarzazate" width="1600" height="1067"'))
open('sitemap.xml','w',encoding='utf-8',newline='').write(S.replace(o,o[:-10]+'2026-12-27'))
print('ok',len(T),len(M))
