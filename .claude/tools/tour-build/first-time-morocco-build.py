# Build half of first-time-morocco-copy.py (2026-12-26). Never run alone, never re-run.
FH,FI='First Time in Morocco FAQ','first-time-faq'
faq=f'<section class="card faq" style="margin-top:36px">\n        <h2 class="sec-title" id="{FI}"><span class="bar"></span> {FH}</h2>\n        '+''.join(f'<details><summary>{q}<span class="plus"></span></summary><p>{x}</p></details>' for q,x in FAQ)+'\n      </section>'
TOC.append((FI,FH))
hw,hh=Image.open(I+HERO).size
s=open(F,encoding='utf8',newline='').read(); nl='\r\n' if '\r\n' in s else '\n'; s=s.replace('\r\n','\n')
def sub(pat,rep,fl=0):
    global s
    s,n=re.subn(pat,rep,s,flags=fl); assert n==1,(pat,n)
art='<article class="detail__main article">\n      '+'\n      '.join(B)+'\n      '+faq+'\n    </article>'
for u in set(re.findall(r'href="\.\./([^"#]+)"',art)): assert os.path.exists(u),u
sub(r'<article class="detail__main article">.*?</article>',lambda m:art,re.S)
m=open('blog/best-things-to-do-in-merzouga.html',encoding='utf8').read().replace('\r\n','\n')
asd=re.search(r'<aside>.*?</aside>',s,re.S).group(0)
asd=re.sub(r'(<nav class="article__toc">).*?(</nav>)',lambda k:k[1]+''.join(f'<a href="#{i}">{t}</a>' for i,t in TOC)+k[2],asd,flags=re.S)
uls=re.findall(r'<ul class="article__related">.*?</ul>',asd,re.S); assert len(uls)==2
def rel(old,items):
    ic=re.search(r'<svg.*?</svg>',old,re.S).group(0)
    return '<ul class="article__related">'+''.join(f'<li><a href="../{u}">{ic}<span>{t}</span></a></li>' for u,t in items)+'</ul>'
asd=asd.replace(uls[0],rel(uls[0],[(T7,'7-Day Marrakech to Fes Tour'),(CA9,'9-Day Morocco Tour from Casablanca'),(TA8,'8-Day Morocco Tour from Tangier'),(TT7,'7-Day Marrakech to Tangier Tour')]))
asd=asd.replace(uls[1],rel(uls[1],[(B5,'5-Day Morocco Itinerary: Five Routes'),(B7,'One Week in Morocco: Which Itinerary to Choose'),(B10,'10 Days in Morocco: Where to Spend Your Nine Nights'),(B14,'2 Weeks in Morocco: Three Itineraries, Day by Day')]))
print('aside titles:',re.findall(r'<h3[^>]*>(?:<svg.*?</svg>)?\s*(.*?)</h3>',asd,re.S))
asd=asd.replace('Plan Your Desert Tour','Plan Your First Trip')
sub(r'<aside>.*?</aside>',lambda k:asd,re.S)
sub(r'<img src="/assets/images/marrakech-souk-sunny-alley\.jpg"[^>]*>',f'<img src="/assets/images/{HERO}" alt="Morocco itinerary for first-time visitors: a sunlit souk lane in Marrakech hung with textiles" width="@HW" height="@HH" loading="eager" fetchpriority="high">')
sub(r'<img class="hcta__bg"[^>]*>','<img class="hcta__bg" src="/assets/images/dune-ridge-solo.jpg" alt="Traveller standing alone on the ridge of an orange dune under a blue sky" width="@W" height="@H" loading="lazy">')
w,h=Image.open(I+'dune-ridge-solo.jpg').size; s=s.replace('@HW',str(hw)).replace('@HH',str(hh)); s=s.replace('"@W"',f'"{w}"').replace('"@H"',f'"{h}"')
sub(r'<h1>.*?</h1>',f'<h1>{H1}</h1>')
sub(r'(<p class="article__meta">.*?</svg>).*?</p>',lambda k:k[1]+' 4 January 2026 · Updated 26 December 2026 · Morocco Tours Hub team</p>',re.S)
sub(r'(<h2 id="hcta-title">).*?(</h2>)',lambda k:k[1]+'Plan Your First Trip to Morocco'+k[2])
sub(r'(<p class="hcta__sub">).*?(</p>)',lambda k:k[1]+'Send us your dates and your airports. We will answer with a route, the hours in the car and a price.'+k[2],re.S)
sub(r'<title>.*?</title>',f'<title>{TITLE}</title>')
for k in ('name="description"','property="og:description"','name="twitter:description"'): sub(rf'(<meta {k} content=")[^"]*',lambda z:z[1]+DESC)
for k in ('property="og:title"','name="twitter:title"'): sub(rf'(<meta {k} content=")[^"]*',lambda z:z[1]+TITLE)
sub(r'<meta property="og:type" content="website">','<meta property="og:type" content="article">')
sub(r'(<meta name="keywords" content=")[^"]*',lambda z:z[1]+'morocco itinerary for first-time visitors, first time in morocco itinerary, how many days do you need in morocco, first time in morocco where to go')
ld=lambda d:'<script type="application/ld+json">'+json.dumps(d,ensure_ascii=False,separators=(',',':'))+'</script>'
mb=json.loads(next(x for x in re.findall(r'<script type="application/ld\+json">(.*?)</script>',m,re.S) if '"BlogPosting"' in x))
mb.update(headline=H1,description=DESC,image=U+I+HERO,datePublished='2026-01-04',dateModified='2026-12-26',mainEntityOfPage=url if isinstance(mb.get('mainEntityOfPage'),str) else {**mb['mainEntityOfPage'],'@id':url})
print('schema:',{k:v for k,v in mb.items() if k not in('author','publisher')})
bc={"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":i+1,"name":n,"item":x} for i,(n,x) in enumerate([("Home",U),("Blog",U+"blog.html"),(H1,url)])]}
fq={"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":x}} for q,x in FAQ]}
sub(r'<script type="application/ld\+json">\{"@context":"https://schema.org","@type":"Article".*?</script>',lambda z:ld(mb)+'\n'+ld(bc)+'\n'+ld(fq))
out={F:s.replace('\n',nl)}
def edit(f,pairs):
    t=out.get(f) or open(f,encoding='utf8',newline='').read()
    for o,n in pairs: assert t.count(o)==1,(f,o,t.count(o)); t=t.replace(o,n)
    out[f]=t
OLD='The Best Morocco Itinerary for First-Time Visitors'
b=open('blog.html',encoding='utf8').read(); d=re.search(r'<p class="htour__desc">(Not sure how long to spend.*?)</p>',b)[1]
edit('blog.html',[(f'alt="{OLD}" width="1200" height="800"',f'alt="Sunlit souk lane in Marrakech hung with textiles" width="{hw}" height="{hh}"'),(f'<h3 class="htour__title">{OLD}</h3>',f'<h3 class="htour__title">{H1}</h3>'),(d,'One clear route for a first trip: nine days from Marrakech to Fes, with two nights by the dunes. With hours, costs and what to change if you have less time.')])
edit('sitemap.xml',[(url+'</loc><lastmod>2026-11-09',url+'</loc><lastmod>2026-12-26')])
for f in glob.glob('blog/*.html'):
    f=f.replace('\\','/')
    if f==F: continue
    t=open(f,encoding='utf8',newline='').read()
    n=re.sub(r'(<a [^>]*best-morocco-itinerary-first-time-visitors\.html[^>]*>(?:(?!</a>).)*?)(?:The )?Best Morocco Itinerary for First-Time Visitors',lambda z:z[1]+H1,t,flags=re.S)
    if n!=t: out[f]=n
for f,t in out.items(): open(f,'w',encoding='utf8',newline='').write(t)
print('written',len(out),list(out))
for q,x in FAQ: print(len(x.split()),q)
