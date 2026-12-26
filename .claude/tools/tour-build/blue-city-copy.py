# Built blog/chefchaouen-why-the-city-is-blue.html on 2026-12-26 from the Chefchaouen things-to-do post layout. Never re-run.
import re, json
from PIL import Image
src=open('.claude/tools/tour-build/chefchaouen-things-copy.py',encoding='utf-8').read()
exec(src[src.index('def P(*a)'):src.index("\nb=''")])   # P, H2, H3, UL, FIG, TB, A, X
SRC='blog/best-things-to-do-in-chefchaouen.html'; F='blog/chefchaouen-why-the-city-is-blue.html'
s=open(SRC,encoding='utf-8').read()
im=Image.open('assets/images/chefchaouen-blue-alley-stairs.jpg').convert('RGB').crop((0,0,805,484)); im.save('assets/images/chefchaouen-blue-walls-hero.webp','WEBP',quality=84); HW,HH=im.size
Image.open('assets/images/chefchaouen-sunset-panorama.jpg').convert('RGB').crop((120,520,792,968)).resize((900,600)).save('assets/images/chefchaouen-blue-white-houses-fig.webp','WEBP',quality=72)

T='Why Is Chefchaouen Blue? Theories, History and the Paint'
M='Why is Chefchaouen blue? No record says who began it, and residents remember white walls. We check each theory, the paint and the spring repainting.'
LE='https://fr.le360.ma/societe/chefchaouen-bleue-ou-de-nouveau-blanche-apre-debat-sur-lindigo-de-ses-murs-199274/'
AW='https://fr.le360.ma/societe/a-la-nila-et-a-la-chaux-la-tradition-des-awachers-repeint-les-ruelles-de-chefchaouen_G45QFQYGWZB57HE5ETDQTGYQOU/'
HE='https://www.hespress.com/%D8%A7%D9%84%D9%87%D9%88%D9%8A%D8%A9-%D8%A7%D9%84%D8%A8%D8%B5%D8%B1%D9%8A%D8%A9-%D9%84%D8%B4%D9%81%D8%B4%D8%A7%D9%88%D9%86-%D8%AA%D8%AB%D9%8A%D8%B1-%D8%AC%D8%AF%D9%84%D8%A7-%D8%A3%D8%A8%D9%8A%D8%B6-518273.html'
MO='https://www.washington.edu/news/2022/02/04/mosquitoes-red'
b=''
b+=P('Why is Chefchaouen blue? Nobody wrote down who began it, or in which year.','The strong blue is probably not very old. In 2019, residents remembered white walls from at least 30 years earlier.')
b+=P('It most likely spread as visitors came and loved it. Our tours reach Chefchaouen from Fes and from Tangier.','We prefer to show you the evidence, not only the nicest legend.')
b+=H2('when-did-it-become-blue','When Did Chefchaouen Become Blue?')
b+=P('The town dates from 1471. Its deep blue seems to belong to the last decades of the 20th century.','No document gives a year. These are the best clues we found:')
b+=TB(['When','Who speaks','What we learn'],[
 ['1883','Charles de Foucauld, French explorer','He describes tiled roofs and streams, and says nothing of blue walls'],
 ['1888','Walter Harris, British writer','He notes red roofs and a Spanish look. He came by night, so he is a weak witness for colour'],
 ['Before about 1990','Residents, in the press in 2019','Walls were white lime with a little blue in it'],
 ['2019','The governor of the province','White is the original colour of the town']])
b+=P(f'That little blue had a job. It {X(LE,"softened the glare")} of the sun on the white walls.','Perhaps the dose simply grew over the years. This is our reading, not a proven fact.')
b+=P('In 2019 the colour even became a public debate. Some people wanted white again, and showed old photos and postcards.',f'Most voices defended the blue. The governor said there was {X(HE,"no conflict between the two colours")}.')
b+=H2('theories','Why Is Chefchaouen Painted Blue? The Theories')
b+=P('You will hear at least five explanations in the lanes and online. Here is what stands behind each one.')
b+=TB(['The story','What we found','Verdict'],[
 ['Jewish families brought the blue','Blue recalls the sky in Jewish tradition. Foucauld counted about ten Jewish families here in 1883. No old source we read links them to the paint','Possible, not proven'],
 ['It keeps mosquitoes away',f'In a {X(MO,"2022 laboratory study")}, one mosquito species ignored blue. It ignored green and purple too','Not proven'],
 ['It keeps the houses cool','We found no test that measured it','Not proven'],
 ['It stands for water or the sky','A nice image, without a source','Legend'],
 ['It attracts visitors','Blue made the town famous. Film crews and travellers followed','Best reason why it spread']])
b+=P('The first story also has two different dates. Some tell it about 1492, others about the 1930s.','If someone gives you one single reason, enjoy it and keep a little doubt.')
b+=H2('who-paints','Who Paints Chefchaouen, and With What')
b+=P(f'The people who live there do. {X(AW,"Every spring, after the rains")}, neighbours clean their lanes and paint them again.','The custom is called Awachers. Women do much of the work, and young people join in.')
b+=P('In 2024 the town council and a heritage association helped to paint the El Haouta quarter.')
b+=P('The mix is simple: lime and nila, a blue pigment. More pigment gives a deeper blue.','That is why two neighbours rarely have the same shade.')
b+=P('Lime can leave marks. Do not lean on a fresh wall in dark clothes.')
b+=FIG('chefchaouen-blue-steps-fig.webp','Chefchaouen painted blue at street level, with white walls above the steps')
b+=H2('is-all-of-it-blue','Is All of Chefchaouen Blue?')
b+=P('No. The blue is mostly in the old town. The new districts are largely not blue, and the Kasbah has red-brown walls.','Even in the medina, many houses are blue at the bottom and white above.')
b+=FIG('chefchaouen-blue-white-houses-fig.webp','Blue houses and white houses side by side in Chefchaouen, seen from the hill')
b+=P('So the first view from the road can surprise you. The blue of the famous photos is inside the lanes.','From Uta el-Hammam square, walk uphill. The lanes up there are also the quietest.')
b+=H2('photos','Photos in the Blue Lanes')
b+=UL('<strong>Beat the groups.</strong> Our day trip from Tangier arrives at about 10:45, and the one from Fes at 11:30. For empty lanes, sleep in town and go out before breakfast.',
 '<strong>Ask the price first.</strong> Some families decorate a corner and ask for a few dirhams. The other lanes are free.',
 '<strong>Ask people too.</strong> Many residents do not want to be in your photo. Accept a no with a smile.',
 '<strong>Remember that people live here.</strong> A pretty blue door is the door of a home. Keep the step free and your voice low.')
b+=P(f'For a day, we drive you {A("tours/tangier-to-chefchaouen-day-trip.html","from Tangier")}, from €90, or {A("tours/fes-to-chefchaouen-day-trip.html","from Fes")}, from €100.',f'To wake up in the blue town, take our {A("tours/3-day-fes-chefchaouen-volubilis-tour.html","3-day tour from Fes")}, from €340. Prices are per person.')
b+=P(f'For the rest of your time there, read our guide to {A("blog/best-things-to-do-in-chefchaouen.html","things to do in Chefchaouen")}.',f'Roads, seasons and longer tours are on the {A("destinations/chefchaouen.html","Chefchaouen travel page")}.')
FAQ=[('Do residents have to paint their houses blue?','No. White is accepted as well. Most people in the old town keep the blue, because the town is now known for it.'),
('Can I skip mosquito repellent in the blue town?','No, do not count on the paint. Pack a repellent for warm evenings, as you would for any other town.'),
('What does the name Chefchaouen mean?','It comes from the Amazigh word for horns, after the two peaks above the town. You will also see Chaouen, and Xauen in Spanish.'),
('Why is Chefchaouen called the Blue Pearl?','It is a nickname for the blue old town on its green mountain. In Arabic, newspapers call it “the blue jewel”.'),
('Is Chefchaouen worth visiting beyond the blue?','Yes, if you like small mountain towns. There is a spring, a sunset walk and a river gorge nearby. If you only want one photo, the drive is long for it.')]
FH='Chefchaouen Blue City FAQ'
toc.append(('blue-city-faq',FH))
b+=f'      <section class="card faq" style="margin-top:36px">\n        <h2 class="sec-title" id="blue-city-faq"><span class="bar"></span> {FH}</h2>\n        '+''.join(f'<details><summary>{q}<span class="plus"></span></summary><p>{a}</p></details>' for q,a in FAQ)+'\n      </section>\n'

k='<article class="detail__main article">\n'; i=s.index(k)+len(k); j=s.index('    </article>',i)
s=s[:i]+b+s[j:]
s=re.sub(r'(<nav class="article__toc">).*?(</nav>)',lambda m:m[1]+''.join(f'<a href="#{i}">{t}</a>' for i,t in toc)+m[2],s,flags=re.S)
uls=list(re.finditer(r'<ul class="article__related">.*?</ul>',s,re.S)); assert len(uls)==2
o='<li><a href="../blog/chefchaouen-why-the-city-is-blue.html">'; assert uls[1][0].count(o)==1
g=uls[1][0].replace(o,'<li><a href="../blog/@@THINGS@@">').replace('Why Is Chefchaouen Blue?','Best Things to Do in Chefchaouen')
s=s[:uls[1].start()]+g+s[uls[1].end():]
def R(a,c,n=1):
    global s
    assert s.count(a)>=n,(a,s.count(a)); s=s.replace(a,c)
R('alt="Best things to do in Chefchaouen: sunset over the blue town and the Rif mountains" width="1034" height="968"',f'alt="Why is Chefchaouen blue: painted walls and doorways in the old town" width="{HW}" height="{HH}"')
R('chefchaouen-sunset-panorama.jpg','chefchaouen-blue-walls-hero.webp',3)
R('25 November 2025','11 September 2026'); R('"datePublished":"2025-11-25"','"datePublished":"2026-09-11"')
R('<span class="sep">›</span><span>Things to Do</span></nav>','<span class="sep">›</span><span>Culture</span></nav>')
R('<span class="article__cat">Things to Do</span>','<span class="article__cat">Culture</span>')
R('src="/assets/images/chefchaouen-city.webp" alt="Blue lane under a lamp in Chefchaouen in the evening" width="1300" height="732"','src="/assets/images/grand-chefchaouen-blue.webp" alt="Blue courtyard with plant pots and an old white door in Chefchaouen" width="1300" height="866"')
R('See Chefchaouen with a Local Guide','Visit the Blue City of Chefchaouen')
R('Tell us where you start and how many nights you have. We answer with a private plan and a clear price.','Send us your dates and your start city. We tell you if a day or a night fits better, with a clear price.')
R('Plan Your Chefchaouen Stay','Ask About Chefchaouen')
old=re.search('<title>(.*?)</title>',s)[1]; om=re.search('name="description" content="(.*?)"',s)[1]
R(old,T,3); R(om,M,4)
s=re.sub(r'(name="keywords" content=")[^"]*',r'\1why is chefchaouen blue, why is chefchaouen painted blue, when did chefchaouen become blue, who painted chefchaouen blue, is all of chefchaouen blue',s)
# page url only outside the article body
parts=s.split('../blog/best-things-to-do-in-chefchaouen.html'); s='@@KEEP@@'.join(parts)
R('best-things-to-do-in-chefchaouen.html','chefchaouen-why-the-city-is-blue.html',4)
s=s.replace('@@KEEP@@','../blog/best-things-to-do-in-chefchaouen.html').replace('@@THINGS@@','best-things-to-do-in-chefchaouen.html')
for x in ('<h1>%s</h1>','"headline":"%s"','"position":3,"name":"%s"'): R(x%'Best Things to Do in Chefchaouen',x%'Why Is Chefchaouen Blue?')
f={"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in FAQ]}
s=re.sub(r'<script type="application/ld\+json">\{"@context":"https://schema.org","@type":"FAQPage".*?</script>',lambda m:'<script type="application/ld+json">'+json.dumps(f,ensure_ascii=False,separators=(',',':'))+'</script>',s,flags=re.S)
def sub(p,pairs):
    t=open(p,encoding='utf-8',newline='').read()
    for a,c in pairs: assert t.count(a)==1,(p,a,t.count(a)); t=t.replace(a,c)
    return p,t
W=[sub('blog.html',[('<img src="/assets/images/chefchaouen-blue-alley-stairs.jpg" alt="Chefchaouen: Why the City is Blue" width="1200" height="800"',f'<img src="/assets/images/chefchaouen-blue-walls-hero.webp" alt="Painted walls and doorways in Chefchaouen" width="{HW}" height="{HH}"'),
 ('<h3 class="htour__title">Chefchaouen: Why the City is Blue</h3>','<h3 class="htour__title">Why Is Chefchaouen Blue?</h3>'),
 ("The story behind Morocco's Blue Pearl — the history, the theories behind the blue, and the best spots to explore its famous indigo lanes.",'When the town turned blue, what stands behind each theory, who paints the walls every spring, and which parts are not blue.')]),
 sub('blog/moroccan-food-dishes-to-try.html',[('<span>Chefchaouen: Why the City is Blue</span>','<span>Why Is Chefchaouen Blue?</span>')]),
 sub('sitemap.xml',[('chefchaouen-why-the-city-is-blue.html</loc><lastmod>2026-11-09','chefchaouen-why-the-city-is-blue.html</loc><lastmod>2026-12-26')])]
open(F,'w',encoding='utf-8',newline='').write(s)
for p,t in W: open(p,'w',encoding='utf-8',newline='').write(t)
print(len(T),len(M),HW,HH)
