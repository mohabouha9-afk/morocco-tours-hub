# One-off copy pass for tours/2-day-marrakech-to-merzouga-desert-tour.html (2026-12-25). Never re-run.
import re,json,html,sys
from PIL import Image
sys.stdout.reconfigure(encoding='utf8')
F='tours/2-day-marrakech-to-merzouga-desert-tour.html'
s=open(F,encoding='utf8',newline='').read()
crlf='\r\n' in s; s=s.replace('\r\n','\n')
def rx(p,b,n0=1):
    global s
    s,n=re.subn(p,lambda m:b,s,flags=re.S); assert n==n0,(n,p[:90])
def seq(a,z,pat,new):
    global s
    i=s.index(a); j=s.index(z,i); it=iter(new)
    b,n=re.subn(pat,lambda m:m.group(1)+next(it)+m.group(3),s[i:j],flags=re.S); assert n==len(new),(n,len(new),a)
    s=s[:i]+b+s[j:]
def items(a,z,new):
    "rewrite a list of <li><svg/><span>..</span></li>, any length, reusing each icon (the last one repeats)"
    global s
    i=s.index(a); u=s.index('<li',i); j=s.index(z,u)
    old=re.findall(r'<li[^>]*><svg[^>]*>.*?</svg><span>',s[u:j],re.S); assert old,a
    s=s[:u]+''.join(old[min(k,len(old)-1)]+x+'</span></li>' for k,x in enumerate(new))+s[j:]
def lead(anchor,text):
    global s
    i=s.index(anchor); k=s.index('<p class="dt-lead">',i); j=s.index('</p>',k)
    s=s[:k]+'<p class="dt-lead">'+text+s[j:]
L=lambda f,t:f'<a href="{f}">{t}</a>'
P=lambda x:' '.join(f'<span>{y}</span>' for y in x)

# head
H='2-Day Marrakech to Merzouga Desert Tour'
T='2-Day Desert Tour from Marrakech to Merzouga | Private'
D='Private 2-day desert tour from Marrakech to Merzouga: cross the High Atlas, ride a camel and sleep in an Erg Chebbi camp. Own driver-guide. From €235.'
rx('<title>.*?</title>',f'<title>{T}</title>')
for k in('property="og:title"','name="twitter:title"','name="description"','property="og:description"','name="twitter:description"'):
    rx(f'<meta {k} content="[^"]*"',f'<meta {k} content="{T if "title" in k else D}"')
rx('<meta name="keywords" content="[^"]*">','<meta name="keywords" content="2 day desert tour from Marrakech to Merzouga, 2 day Sahara desert tour from Marrakech, Marrakech desert tour 2 days, 2 day tour from Marrakech to Merzouga">')

# hero
rx('alt="Walking along a dune ridge in the Erg Chebbi dunes at Merzouga"','alt="Traveller walking up a dune in Erg Chebbi on a 2-day desert tour from Marrakech to Merzouga"')
rx('<h1>.*?</h1>',f'<h1>{H}<span class="script">One Night in the Erg Chebbi Dunes</span></h1>')

# overview
rx(r'(?<=id="dt-ov">).*?(?=</h2>)','2-Day Sahara Desert Tour from Marrakech')
i=s.index('id="dt-ov"'); j=s.index('<p class="dt-route"',i); k=s.index('<p class="dt-lead">',i)
s=s[:k]+'''<p class="dt-lead">Only two days free, but you want the big dunes? This private 2-day desert tour from Marrakech to Merzouga goes straight to Erg Chebbi. You wake up in the city and fall asleep in the Sahara the same day.</p>
        <p class="dt-lead">Your camel takes you into the sand, and dinner waits at the camp. In the morning you see the sun rise over the dunes. The car and the driver-guide are only for you, so you choose the music, the lunch and the coffee stops.</p>
        '''+s[j:]
seq('<dl class="dt-glance">','</dl>',r'(</svg>)(<dt>.*?</dd>)(</div>)',[
 '<dt>Pick-up</dt><dd>06:00, or 05:00 in winter</dd>','<dt>Return</dt><dd>Day 2, 20:00–21:00</dd>','<dt>Desert night</dt><dd><a href="#stay">Camp in Erg Chebbi</a></dd>',
 '<dt>Camel ride</dt><dd>45 min to 1 h</dd>','<dt>Payment</dt><dd>Small deposit to book</dd>','<dt>Cancellation</dt><dd>Free up to 24 h before</dd>'])
rx(r'(?<=id="dt-hi">)Highlights(?=</h2>)','Tour Highlights')
hi=['The High Atlas from the Tizi n’Tichka pass','A photo stop at Aït Ben Haddou','Red kasbahs along the Dades Valley','The palm grove of Tinghir from the road','A camel ride into the Erg Chebbi dunes','Dinner and Berber music at the camp','Sunrise and sandboarding on the dunes']
i=s.index('<div class="dt-card dt-high">'); u=s.index('<li',i); j=s.index('<li class="dt-high__more">',u)
one=re.match(r'<li><svg[^>]*>.*?</svg><span>',s[u:j],re.S)[0]
s=s[:u]+''.join(one+x+'</span></li>' for x in hi)+s[j:]

# gallery
rx(r'(?<=id="dt-ga">).*?(?=</h2>)','Photos: Dades Valley, Tinghir and Erg Chebbi')
def fig(f,a):
    w,h=Image.open('assets/images/'+f).size
    return f'<figure><img src="/assets/images/{f}" alt="{a}" width="{w}" height="{h}" loading="lazy"></figure>'
rx(r'<div class="dt-gal dt-gal--6">.*?</div>','<div class="dt-gal dt-gal--6">'+''.join(fig(*x) for x in [
 ('dades-red-valley-card.webp','Red hills and green gardens in the Dades Valley'),
 ('tinghir-oasis-kasbahs.jpg','The old earth town of Tinghir behind its palm trees'),
 ('sahara-camel-pink-sunset.jpg','A traveller leading a camel across the sand under a pink sky'),
 ('desert-camp-dunes.jpg','White tents in two rows at a camp in the Erg Chebbi dunes'),
 ('sahara-camp-night.webp','Lanterns and torches lit at a desert camp in the evening'),
 ('4x4-dune-drive.jpg','A black 4x4 crossing a sand dune')])+'</div>')

# itinerary
rx(r'(?<=id="dt-it">).*?(?=</h2>)','Marrakech Desert Tour Itinerary, 2 Days')
days=[
 (['We pick you up at 06:00, or at 05:00 from November to February. The streets are still empty. You can sleep a little, then have a coffee as the road climbs into the High Atlas. The top is the Tizi n’Tichka pass, at 2,260 m.',
   'On the other side we stop to photograph Aït Ben Haddou across its river. Then we follow the long valley road by Ouarzazate, the Dades and the palm grove of Tinghir. Lunch is on the way, where you like.',
   'In the late afternoon the dunes of Erg Chebbi come into view. Take a small bag and climb on your camel. The ride into the sand lasts 45 minutes to 1 hour. At the camp we have dinner, then Berber music.'],['About 10 hours on the road','Night: desert camp']),
 (['Set your alarm, because the sunrise is worth it. Walk up a dune near your tent and watch the shadows move across the sand. Then take a sandboard down, and have breakfast at the camp. You go back to the car by camel or 4×4.',
   'We leave Merzouga at about 08:30 and take the southern road, by Alnif and N’Kob. After lunch we reach the Draa Valley and its long line of date palms. Ouarzazate is the next place to stretch your legs.',
   'Then we cross the High Atlas again, this time in the evening. We take breaks whenever you want one. You are back at your hotel, or at the closest medina gate, between 20:00 and 21:00.'],['10 to 11 hours on the road'])]
seq('<ol class="dt-prog','</ol>',r'(<p class="m-paras">)(.*?)(</p>)',[P(d[0]) for d in days])
seq('<ol class="dt-prog','</ol>',r'(<li><svg[^>]*>(?:(?!</svg>).)*</svg><span>)([^<]*)(</span></li>)',[x for d in days for x in d[1]])

# included
rx(r'(?<=id="dt-in">).*?(?=</h2>)','What’s Included in the Tour')
items('dt-inc__box--yes"><h3>Included','</ul>',['Private A/C 4×4 or minivan ('+L('../index.html#fleet','see our fleet')+')','English-speaking driver-guide for both days','Hotel pick-up and drop-off','1 night in a desert camp, in a private tent','1 dinner and 1 breakfast','Camel ride','Sandboarding','Fuel'])
items('dt-inc__box--no"><h3>Not','</ul>',['Lunches and drinks','Tips','Travel insurance'])
items('dt-inc__box--info"><h3>Good to know','</ul>',['This is a suggestion: tell us your preferences','Ask your riad for a breakfast box the evening before','A neck pillow helps you sleep in the car','Pack one small bag for the camp; the rest stays in the car','From November to March, bring a hat and a thick jacket','If snow closes the pass, we adapt the plan with you','Carry some cash for lunch and coffee'])
rx(r'Marrakech to the Sahara and back, about 1,120 km in 2 days\.','About 1,110 km in 2 days: out by the Dades Valley, back by the Draa Valley.')

# stay
rx(r'(?<=id="dt-st">).*?(?=</h2>)','Your Desert Camp in Merzouga')
lead('id="dt-st"','You spend the night among the Erg Chebbi dunes, in a tent with a real bed and a private bathroom. There are three comfort levels:')
rx(r'Or similar, depending on availability\. Prefer another camp\? Tell us when you book\.','Or similar, depending on availability. Have you seen another camp you like? Ask us about it.')
items('dt-inc__box--yes"><h3>Great for','</ul>',['Short holidays in Marrakech with two free days','Travellers who want high sand dunes, not stone desert','Couples and friends who enjoy a road trip'])
items('<h3>Think twice if','</ul>',[
 'Do you prefer shorter drives? The '+L('3-days-desert-tour-marrakech-to-merzouga.html','3-day Merzouga tour')+' adds a night in the Dades Valley',
 'Is Fes your next stop? The '+L('3-day-marrakech-to-fes-desert-tour.html','3-day Marrakech to Fes tour')+' crosses the desert and ends there',
 'Do you want two days with less road? The '+L('2-day-marrakech-to-zagora-desert-tour.html','2-day Zagora tour')+' goes to a closer desert, with lower dunes'])

# faq
rx(r'(?<=id="dt-fq">).*?(?=</h2>)','FAQ: Marrakech to Merzouga in 2 Days')
faq=[
('Is a 2-day trip to Merzouga worth it?','<p>Yes, if the dunes are your main goal. You get a camel ride, a night in camp and a sunrise over Erg Chebbi. You do not get time to visit the kasbahs and gorges on the way. For those, add a day. Our '+L('../destinations/merzouga.html','Merzouga guide')+' shows what else is there.</p>'),
('How far is the Sahara Desert from Marrakech?','<p>The Merzouga dunes are about 560 km away. The drive takes about 10 hours, plus stops. We break it up with coffee, photos and lunch, and you can ask for a stop at any time.</p>'),
('What time do we start, and do we arrive for sunset?','<p>We start at 06:00, and at 05:00 from November to February. Winter days are short: in late December the sun sets at about 17:20. If the road is slow and we arrive after sunset, a 4×4 takes you to the camp. You then ride your camel at sunrise.</p>'),
('What time are we back in Marrakech?','<p>Between 20:00 and 21:00 on day 2. Keep that night free and book your flight or train for the next day. If you want dinner in town, we can leave you at a restaurant.</p>'),
('Is it suitable for children, or if I get car-sick?','<p>Older children who like road trips usually manage. For small children we suggest 3 days. If bends make you sick, take the front seat over the Tichka, and we drive gently. Child seats are available, so tell us the ages when you write.</p>'),
('How cold is the desert at night?','<p>In winter it can fall to about 3–5 °C, and sometimes lower. Summer evenings stay warm. Bring layers you can sleep in from November to March. Our '+L('../blog/best-time-to-visit-sahara-desert.html','best time to visit guide')+' goes season by season.</p>'),
('Should I choose Merzouga or Zagora for 2 days?','<p>Choose Merzouga for the high dunes. Choose Zagora for less driving, about 360 km each way. If you want no long drive at all, the '+L('agafay-desert-camp-overnight.html','Agafay camp')+' is close to Marrakech, in a stone desert. See '+L('../blog/merzouga-or-zagora.html','Merzouga or Zagora')+'.</p>'),
('How do I book and pay?','<ol class="dt-steps"><li><b>Write to us</b> with your date and group size, by the form or on WhatsApp.</li><li><b>Pay a 20–30% deposit</b> by bank transfer. The balance is due on arrival, in cash (EUR, USD or MAD) or by card.</li></ol><p>You can cancel for free up to 24 hours before the tour.</p>')]
a='<div class="hfaq__list dt-faq">'; i=s.index(a)+len(a); j=s.index('</section>',i)
ds=re.findall(r'\s*<details class="hfaq-item".*?</details>',s[i:j],re.S); assert len(ds)==10
end=i+s[i:j].rindex('</details>')+10
s=s[:i]+''.join(ds[:8])+s[end:]
seq(a,'</section>',r'(<summary><h3>)([^<]*)(</h3>)',[q for q,_ in faq])
seq(a,'</section>',r'(<div class="hfaq-item__a">)(.*?)(</div></details>)',[x for _,x in faq])

# custom
lead('id="dt-cu"','Small changes can make these two days yours. Tell us what you want before we confirm the camp:')
items('<ul class="dt-ticks dt-ticks--2">','</ul>',['A 4×4 to the camp instead of the camel','A '+L('merzouga-buggy-tour.html','buggy ride in the dunes')+' on the second morning (extra cost, later return)','A tent in a '+L('merzouga-luxury-desert-camp.html','luxury desert camp'),
 L('merzouga-stargazing-night.html','Stargazing')+' after dinner','An earlier start, for more time in the dunes','Special diets at the camp, on request'])

# booking box, similar tours, banner
rx(r'\n\s*<p class="dt-book__note dt-book__note--price">.*?</p>','')
card=re.search(r'<li><article class="htour"><a class="htour__link" href="2-day-marrakech-to-zagora-desert-tour\.html">.*?</article></li>',open('tours/3-day-marrakech-erg-chigaga-tour.html',encoding='utf8').read().replace('\r\n','\n'),re.S)[0]
rx(r'<li><article class="htour"><a class="htour__link" href="4-day-marrakech-erg-chigaga-tour\.html">.*?</article></li>',card)
seq('id="others"','</section>',r'(<p class="htour__desc">)([^<]*)(</p>)',['The same dunes with one more night, and time to walk in Aït Ben Haddou and the Todra Gorge.','Two nights on the road to Fes, with the Merzouga dunes in the middle.','A shorter road to the south, the palm groves of the Draa and a night near Zagora.'])
rx(r'(?<=<h2 id="hcta-title">).*?(?=</h2>)','Plan Your 2-Day Merzouga Tour')
rx(r'(?<=<p class="hcta__sub">).*?(?=</p>)','Tell us your date and how many you are. We reply with your camp, your pick-up time and the full price.')
rx('alt="Camel caravan crossing the Erg Chebbi dunes at sunset"','alt="A line of camels and riders on a dune crest at the end of the day"')

# schema
txt=lambda h:re.sub(r'\s+([.,])',r'\1',re.sub(r'\s+',' ',html.unescape(re.sub('<[^>]+>','',re.sub('</(li|p)>',' ',h))))).strip()
def ld(m):
    j=json.loads(m.group(1)); t=j.get('@type')
    if t=='TouristTrip':
        j['description']=D
        names=['Tizi n’Tichka pass','Aït Ben Haddou photo stop, Ouarzazate and the Dades Valley','Merzouga, camel ride and desert camp (night 1)','Sunrise over the Erg Chebbi dunes','Draa Valley and Ouarzazate, back to Marrakech']
        assert len(j['itinerary']['itemListElement'])==len(names)
        for x,n in zip(j['itinerary']['itemListElement'],names): x['item']['name']=n
    elif t=='FAQPage': j['mainEntity']=[{'@type':'Question','name':q,'acceptedAnswer':{'@type':'Answer','text':txt(x)}} for q,x in faq]
    else: return m.group(0)
    return '<script type="application/ld+json">'+json.dumps(j,ensure_ascii=False,separators=(',',':'))+'</script>'
s=re.sub(r'<script type="application/ld\+json">(.*?)</script>',ld,s,flags=re.S)
open(F,'w',encoding='utf8',newline='').write(s.replace('\n','\r\n') if crlf else s)
m=open('sitemap.xml',encoding='utf8',newline='').read()
m,n=re.subn(r'(/2-day-marrakech-to-merzouga-desert-tour\.html</loc><lastmod>)[\d-]+',r'\g<1>2026-12-25',m); assert n==1
open('sitemap.xml','w',encoding='utf8',newline='').write(m); print('ok')
