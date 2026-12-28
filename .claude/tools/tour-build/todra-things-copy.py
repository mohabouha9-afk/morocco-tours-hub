# Built blog/best-things-to-do-in-todra-gorge.html on 2026-12-27 from the Ouarzazate post layout. Never re-run.
import re, json
SRC='blog/best-things-to-do-in-ouarzazate.html'; F='blog/best-things-to-do-in-todra-gorge.html'
s=open(SRC,encoding='utf-8').read()
E=open('.claude/tools/tour-build/essaouira-things-copy.py',encoding='utf-8').read()
exec(E[E.index('def P('):E.index('def K(')])
T='Best Things to Do in Todra Gorge: Walks, Climbs and Costs'
M='Best things to do in Todra Gorge, Morocco: the canyon walk, the loop hike, climbing and Tinghir oasis, with times, costs and what is closed now.'
def K(a,b,c): return P(f'<strong>Best hour:</strong> {a}. <strong>Allow:</strong> {b}. <strong>Cost:</strong> {c}.')
er='tours/4-day-errachidia-to-merzouga-desert-tour.html'; m3='tours/3-days-desert-tour-marrakech-to-merzouga.html'; fe='tours/3-day-marrakech-to-fes-desert-tour.html'; mk='tours/merzouga-to-marrakech-tour.html'
hes='https://www.hespress.com/%d9%85%d9%86%d8%aa%d8%b2%d9%87-%d9%85%d8%b6%d8%a7%d9%8a%d9%82-%d8%aa%d9%88%d8%af%d8%ba%d9%89-%d8%aa%d9%86%d8%ba%d9%8a%d8%b1-%d8%aa%d8%b1%d8%a7%d9%87%d9%86-%d8%b9%d9%84%d9%89-%d8%b3%d9%8a%d8%a7%d8%ad-1860505.html'
b=''
b+=P('The best things to do in Todra Gorge are the walk through the narrows, the loop hike above the cliffs and the palm oasis of Tinghir.','Climbers can stay for days.')
b+=P(f'The hour you come changes the visit. On our {A(er,"4-day desert tour from Errachidia")} we arrive in late afternoon and sleep in the gorge.','By then the day visitors have gone, and the narrows are quiet.')
b+=H2('how-long','What to Do in Todra Gorge in 30 Minutes, 2 Hours or Half a Day')
b+=P('Thirty minutes is enough to see the narrows. Half a day is enough to see them from above.')
b+=TB(['Your time','What to do','Good to know'],[
 ['30 minutes to 1 hour','Walk the narrows and come back','Flat and easy, also with children'],
 ['2 hours','The narrows, then the oasis viewpoint and the old ksar of Tinghir','You need a car or a taxi between them'],
 ['Half a day','The loop hike, or a walk in the palm grove','Start in the morning'],
 ['One night','The narrows at the end of the day and again at first light. Hike after breakfast','The best plan if you want quiet']])
b+=P('The narrows are 16 km from Tinghir, about 20 to 25 minutes by car. If you are driving from Marrakech to Merzouga, the detour adds about 40 minutes on the road.')
b+=H2('narrows','Walk the Narrows of Todra Gorge')
b+=K('before 10:00, or late afternoon','30 minutes to 1 hour','free')
b+=P('This is the famous part. For about 600 m, the cliffs close in to about 10 m apart and rise up to 300 m. A shallow stream runs beside the road.')
b+=P('Many tour groups arrive in late morning. Stalls line the walls, and cars pass through too.','Walk on past the last stall. The valley opens, and most of the crowd stays behind you.')
b+=P('The sun reaches the ground for only part of the day, so the shade is cold in winter. Bring a jacket, even when it is warm in Tinghir.')
b+=FIG('todra-gorge-narrows-road-fig.webp','Road and stream through the narrows of Todra Gorge, between high red cliffs')
b+=H2('loop-hike','The Todra Gorge Hike above the Cliffs')
b+=K('early morning','3 to 4 hours, up to 5 with stops','free, or about 200 to 300 MAD for a local guide')
b+=P('The loop is 9 to 10 km, with a climb of about 500 to 700 m. Coming from Tinghir, look for stone steps on the left, just after the narrows. The first part is the steepest.')
b+=P('The path climbs to a high, dry plateau where nomad families live. It comes down near the palm gardens of Tizgui. You then walk back along the road.')
b+=P('There are few signs, and paths cross on the plateau. A local guide solves that. The price above comes from one travel guide in December 2026, so agree yours before you start.')
b+=UL('<strong>Water:</strong> 2 to 3 litres each. There is none on the way, and no shade.','<strong>Shoes:</strong> closed, with a good grip. The way down has loose stones.','<strong>Small notes:</strong> if a family invites you for tea, leave something for it.','<strong>Start time:</strong> at sunrise in summer, and before noon in December, when it is dark by about 18:00.')
b+=P('Is that too much? Stay low and walk in the palm grove below the gorge. It is flat, green and has shade.')
b+=H2('climbing','Todra Gorge Climbing and the Via Ferrata')
b+=K('sunny walls in winter, shaded walls in summer','half a day or more','about 300 to 500 MAD for a beginner half day')
b+=P('Todra has several hundred bolted routes, from easy to very hard. The best months are March to May and September to November.')
b+=P('Never climbed before? Book a half day with an instructor. Ask what training they have and what the insurance covers. The price is from the same travel guide, so check it when you book.')
b+=P('There is also a via ferrata, a fixed cable route on the cliff. It takes 45 to 90 minutes. One visitor has questioned the cable bridge online.','So ask when it was last checked. No clear answer? Do the loop hike instead.')
b+=H2('tinghir','Tinghir Oasis and the Old Ksar')
b+=K('late afternoon, for the light on the clay walls','1 to 3 hours','free, with a donation at the old school')
b+=P('Tinghir is the town below the gorge, with a long palm grove beside it. Choose one or two of these:')
b+=UL('<strong>The viewpoint:</strong> on the road from Tinghir to the gorge. You look down on the palms and the clay villages.','<strong>The old ksar:</strong> a clay quarter where families still live. Part of it was the Jewish quarter.','<strong>Ikelane, the old Koranic school:</strong> in Ksar Afanour, about 2 km from the centre. It has a roof view over the palms. The hours change, so ask your hotel to call.','<strong>The palm grove:</strong> gardens and shade. The paths have no signs, so go with someone local.')
b+=FIG('tinghir-palm-grove-fig.webp','Tinghir oasis with its palm grove and clay houses below the mountains')
b+=P('The weekly market is on Monday. Some guides also give Saturday, so ask your hotel before you plan a day around it.')
b+=FIG('tinghir-old-ksar-fig.webp','Old clay houses and a white minaret in Tinghir, near Todra Gorge')
b+=H2('open-and-cost','What Is Open in Todra Gorge, and What It Costs')
b+=P(f'We checked this in December 2026. The gorge is open, but a visitor site called Todgha Canyon Park is being built there. The Moroccan press reports that {X(hes,"about 30% of the work is done")}.')
b+=TB(['Place','Open now?','Cost'],[
 ['The narrows','Yes, with works. Parking can change','Free'],
 ['Loop hike','Yes, in dry weather','Free, guide extra'],
 ['Climbing','Yes','Instructor extra'],
 ['Ikelane school, Tinghir','Ask first','Donation'],
 ['Shared taxi, Tinghir to the gorge','In the daytime','About 10 MAD a seat']])
b+=P('With the works, the easiest way is to park before the narrows and walk in. Keep some coins for the person who watches the cars.')
b+=P('Two hotels right under the cliff, Yasmina and Les Roches, are reported closed after a rockfall. Some websites still list them. Book a guesthouse lower down the valley.')
b+=H2('dades-or-todra','Dades Gorge or Todra Gorge')
b+=P('Todra is the one to walk. Dades is the one to drive. If you have time for only one stop on foot, choose Todra.')
b+=TB(['Compare','Todra Gorge','Dades Gorge'],[
 ['What you see','A short, very narrow canyon','A long red valley with a road of sharp bends'],
 ['Best way','On foot','By car, with photo stops'],
 ['Time','1 hour, or half a day with the hike','A few hours, or one night'],
 ['Good for','Walkers and climbers','Drivers and photographers']])
b+=FIG('dades-gorge-hairpin-road-fig.webp','Hairpin road in the Dades Gorge, west of Todra Gorge')
b+=P(f'You do not have to choose. Todra is about 1 h 20 from Boumalne Dades. On our {A(m3,"3-day tour from Marrakech to Merzouga")}, we sleep in the Dades Valley and walk in Todra the next morning.')
b+=P('A mountain road also joins the two valleys, by Msemrir and Tamtetoucht. Reports disagree on how much of it has tarmac. Ask locally on the day, and leave it after rain or snow.')
b+=H2('what-to-skip','What to Skip in Todra Gorge')
b+=TB(['Skip','Why','Do this instead'],[
 ['The narrows at 11:00','It is a busy hour, with groups and stalls','Come early or late, or sleep nearby'],
 ['A tour that will not say how long it stops','Some groups get only 30 minutes','Ask before you book, or travel in a private car'],
 ['A “free” walk with a man you met in the street','It can end in a carpet shop','Say no kindly, and book a guide through your guesthouse'],
 ['The loop hike on a July afternoon','It is about 37 °C in Tinghir, with no shade up there','Start at sunrise, or walk in the palm grove']])
b+=P(f'Driving on to the dunes? Our {A("blog/marrakech-to-merzouga-route-guide.html","Marrakech to Merzouga route guide")} shows every stop.',f'Coming back from the desert? We walk in the gorge on day 2 of our {A(mk,"3-day tour from Merzouga to Marrakech")}.')
FAQ=[('Is Todra Gorge worth visiting?','Yes, if you pass Tinghir on the way to the desert. From Marrakech it is about 7 hours of driving each way, so do not come for the gorge alone. Join it with the Dades Valley and Merzouga.'),
('Can you swim in Todra Gorge?','Not really. The stream is shallow and cold, but you can put your feet in it. Wear shoes with grip, because the stones are slippery.'),
('Can you hike Todra Gorge without a guide?','The narrows, yes. The loop too, if you are used to hiking and have an offline map. Tell your guesthouse when you leave and when you should be back.'),
('How do you get to Todra Gorge from Marrakech by bus?','Take a bus to Tinghir. It takes most of the day. Then take a shared taxi to the gorge. Check the times with Supratours or CTM, and plan a night there.'),
('Is Todra Gorge safe after rain?','Wait until the water is low and clear. Heavy rain in the mountains can bring a sudden flood, even under a blue sky. If the stream turns brown or rises, leave the riverbed at once.')]
toc.append(('todra-faq','Things to Do in Todra Gorge FAQ'))
b+='      <section class="card faq" style="margin-top:36px">\n        <h2 class="sec-title" id="todra-faq"><span class="bar"></span> Things to Do in Todra Gorge FAQ</h2>\n        '+''.join(f'<details><summary>{q}<span class="plus"></span></summary><p>{a}</p></details>' for q,a in FAQ)+'\n      </section>\n'

i=s.index('<article class="detail__main article">\n')+len('<article class="detail__main article">\n'); j=s.index('    </article>',i)
s=s[:i]+b+s[j:]
s=re.sub(r'(<nav class="article__toc">).*?(</nav>)',lambda m:m[1]+''.join(f'<a href="#{i}">{t}</a>' for i,t in toc)+m[2],s,flags=re.S)
uls=list(re.finditer(r'<ul class="article__related">.*?</ul>',s,re.S)); assert len(uls)==2
arrow=re.search(r'<svg.*?</svg>',uls[0][0],re.S)[0]
def rel(L): return '<ul class="article__related">'+''.join(f'<li><a href="../{u}">{arrow}<span>{t}</span></a></li>' for u,t in L)+'</ul>'
t=rel([(er,'4 Days from Errachidia with a Todra Night'),(m3,'3 Days from Marrakech to Merzouga'),(fe,'3 Days from Marrakech to Fes'),(mk,'3 Days from Merzouga to Marrakech')])
g=rel([('blog/marrakech-to-merzouga-route-guide.html','Marrakech to Merzouga Route Guide'),('blog/best-things-to-do-in-ouarzazate.html','Best Things to Do in Ouarzazate'),('blog/best-things-to-do-in-merzouga.html','Best Things to Do in Merzouga'),('blog/merzouga-or-zagora.html','Merzouga or Zagora')])
s=s[:uls[0].start()]+t+s[uls[0].end():uls[1].start()]+g+s[uls[1].end():]
def R(a,c,n=1):
    global s
    assert s.count(a)>=n,(a,s.count(a)); s=s.replace(a,c)
R('alt="Best things to do in Ouarzazate: the orange clay towers of the Taourirt Kasbah"','alt="Best things to do in Todra Gorge: the stream between the high cliffs of the narrows"')
R('ouarzazate-taourirt-towers-hero.webp','todra-gorge-stream-hero.webp')
R('25 February 2026 · Updated 27 December 2026','8 March 2026 · Updated 27 December 2026')
R('"datePublished":"2026-02-25"','"datePublished":"2026-03-08"')
R('src="/assets/images/ait-ben-haddou-kasbah.webp" alt="Aït Ben Haddou and its palm trees near Ouarzazate" width="1600" height="1066"','src="/assets/images/tinghir-oasis.webp" alt="Palm grove and clay houses of Tinghir, near Todra Gorge" width="1400" height="933"')
R('See Ouarzazate with a Local Driver-Guide','See Todra Gorge with a Local Driver-Guide')
R('Tell us your dates and where you go next. We check what is open and send you a clear price.','Tell us your dates, and if you want the hike or a night in the gorge. We send you a plan and a clear price.')
R('Plan Your Ouarzazate Visit','Plan Your Todra Gorge Visit')
R('Best Things to Do in Ouarzazate: 8 Sights, Fees and Times',T,3)
R('Best things to do in Ouarzazate, Morocco: Taourirt Kasbah, Atlas Film Studios, Aït Ben Haddou and Fint oasis, with fees, times and what is open now.',M,4)
R('best things to do in ouarzazate, things to do in ouarzazate morocco, what to see in ouarzazate, things to do near ouarzazate, things to do in ouarzazate at night','things to do in todra gorge, todra gorge hike, todra gorge climbing, dades gorge or todra gorge, tinghir oasis')
for x in ('<h1>%s</h1>','"headline":"%s"','"position":3,"name":"%s"'): R(x%'Best Things to Do in Ouarzazate',x%'Best Things to Do in Todra Gorge')
u='moroccotourshub.com/blog/best-things-to-do-in-ouarzazate.html'; R(u,u.replace('ouarzazate','todra-gorge'))
f={"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in FAQ]}
s=re.sub(r'<script type="application/ld\+json">\{"@context":"https://schema.org","@type":"FAQPage".*?</script>',lambda m:'<script type="application/ld+json">'+json.dumps(f,ensure_ascii=False,separators=(',',':'))+'</script>',s,flags=re.S)
B=open('blog.html',encoding='utf-8',newline='').read()
k=B.index('href="blog/best-things-to-do-in-todra-gorge.html"'); e=B.index('</article>',k); c=B[k:e]
c2=c.replace('<img src="/assets/images/todra-gorge-sunset-sky.jpg" alt="Best Things to Do at the Todra Gorge" width="1200" height="800"','<img src="/assets/images/todra-gorge-stream-hero.webp" alt="Stream between the cliffs of Todra Gorge" width="1600" height="1067"')
assert c2!=c
c2=c2.replace('Best Things to Do at the Todra Gorge','Best Things to Do in Todra Gorge')
c3=re.sub(r'<p([^>]*)>.*?</p>',lambda m:f'<p{m[1]}>The canyon walk, the loop hike, climbing and Tinghir oasis, with times, costs and what is closed now.</p>',c2,count=1,flags=re.S); assert c3!=c2,c2
S=open('sitemap.xml',encoding='utf-8',newline='').read()
o='best-things-to-do-in-todra-gorge.html</loc><lastmod>2026-11-09'; assert S.count(o)==1
open(F,'w',encoding='utf-8',newline='').write(s)
open('blog.html','w',encoding='utf-8',newline='').write(B[:k]+c3+B[e:])
open('sitemap.xml','w',encoding='utf-8',newline='').write(S.replace(o,o[:-10]+'2026-12-27'))
print('ok',len(T),len(M))
