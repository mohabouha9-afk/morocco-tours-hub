# Build half of five-days-morocco-copy.py (2026-12-26). Never run alone, never re-run.
FH,FI='5 Days in Morocco FAQ','five-days-faq'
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
asd=asd.replace(uls[0],rel(uls[0],[(ML,'3-Day Marrakech to Merzouga Desert Tour'),(MF,'3-Day Marrakech to Fes Desert Tour'),(ER,'5-Day Errachidia to Marrakech Desert Tour'),(ES,'3-Day Marrakech and Essaouira Tour'),(NO,'5-Day Tangier, Chefchaouen and Fes Tour')]))
asd=asd.replace(uls[1],rel(uls[1],[(B7,'One Week in Morocco: Which Itinerary to Choose'),('blog/marrakech-to-merzouga-route-guide.html','Marrakech to Merzouga: Route, Stops and Drive Time'),('blog/sleeping-in-a-sahara-desert-camp.html','Sleeping in the Sahara Desert in Morocco')]))
print('aside titles:',re.findall(r'<h3[^>]*>(?:<svg.*?</svg>)?\s*(.*?)</h3>',asd,re.S))
asd=asd.replace('Plan Your Desert Tour','Plan Your 5 Days')
sub(r'<aside>.*?</aside>',lambda k:asd,re.S)
sub(r'<img src="/assets/images/dades-gorge-cliff-hotels\.jpg"[^>]*>',f'<img src="/assets/images/{HERO}" alt="5 day Morocco itinerary: Jemaa el-Fna square and the Koutoubia minaret in Marrakech at sunset" width="@HW" height="@HH" loading="eager" fetchpriority="high">')
sub(r'<img class="hcta__bg"[^>]*>','<img class="hcta__bg" src="/assets/images/desert-camp-dunes.webp" alt="Desert camp with cream tents between the dunes, seen from above" width="@W" height="@H" loading="lazy">')
w,h=Image.open(I+'desert-camp-dunes.webp').size; s=s.replace('@HW',str(hw)).replace('@HH',str(hh)); s=s.replace('"@W"',f'"{w}"').replace('"@H"',f'"{h}"')
s=s.replace(U+I+'dades-gorge-cliff-hotels.jpg',U+I+HERO)
sub(r'<h1>.*?</h1>',f'<h1>{H1}</h1>')
sub(r'(<p class="article__meta">.*?</svg>).*?</p>',lambda k:k[1]+' 14 December 2025 · Updated 26 December 2026 · Morocco Tours Hub team</p>',re.S)
sub(r'(<h2 id="hcta-title">).*?(</h2>)',lambda k:k[1]+'Plan Your 5 Days in Morocco'+k[2])
sub(r'(<p class="hcta__sub">).*?(</p>)',lambda k:k[1]+'Tell us when you land and when you fly home. We will say what fits, and what does not.'+k[2],re.S)
sub(r'<title>.*?</title>',f'<title>{TITLE}</title>')
for k in ('name="description"','property="og:description"','name="twitter:description"'): sub(rf'(<meta {k} content=")[^"]*',lambda z:z[1]+DESC)
for k in ('property="og:title"','name="twitter:title"'): sub(rf'(<meta {k} content=")[^"]*',lambda z:z[1]+TITLE)
sub(r'<meta property="og:type" content="website">','<meta property="og:type" content="article">')
sub(r'(<meta name="keywords" content=")[^"]*',lambda z:z[1]+'5 day morocco itinerary, 5 days in morocco, is 5 days enough for morocco, 5 days in morocco from marrakech, 5 days in morocco cost')
ld=lambda d:'<script type="application/ld+json">'+json.dumps(d,ensure_ascii=False,separators=(',',':'))+'</script>'
mb=json.loads(next(x for x in re.findall(r'<script type="application/ld\+json">(.*?)</script>',m,re.S) if '"BlogPosting"' in x))
mb.update(headline=H1,description=DESC,image=U+I+HERO,datePublished='2025-12-14',dateModified='2026-12-26',mainEntityOfPage=url if isinstance(mb.get('mainEntityOfPage'),str) else {**mb['mainEntityOfPage'],'@id':url})
print('schema:',{k:v for k,v in mb.items() if k not in('author','publisher')})
bc={"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":i+1,"name":n,"item":x} for i,(n,x) in enumerate([("Home",U),("Blog",U+"blog.html"),(H1,url)])]}
fq={"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":x}} for q,x in FAQ]}
sub(r'<script type="application/ld\+json">\{"@context":"https://schema.org","@type":"Article".*?</script>',lambda z:ld(mb)+'\n'+ld(bc)+'\n'+ld(fq))
out={F:s.replace('\n',nl)}
def edit(f,pairs):
    t=out.get(f) or open(f,encoding='utf8',newline='').read()
    for o,n in pairs: assert t.count(o)==1,(f,o,t.count(o)); t=t.replace(o,n)
    out[f]=t
OLD='Morocco in 5 Days: The Best Itinerary'
b=open('blog.html',encoding='utf8').read(); d=re.search(r'<p class="htour__desc">(Short on time?.*?)</p>',b)[1]
edit('blog.html',[(f'<img src="/assets/images/dades-gorge-cliff-hotels.jpg" alt="{OLD}" width="1200" height="800"',f'<img src="/assets/images/{HERO}" alt="Jemaa el-Fna square and the Koutoubia minaret in Marrakech at sunset" width="'+str(hw)+'" height="'+str(hh)+'"'),(f'<h3 class="htour__title">{OLD}</h3>',f'<h3 class="htour__title">{H1}</h3>'),(d,'Five short routes that count your flight days: three with a night in the Sahara, one by the sea and one in the north. With hours, nights and costs.')])
edit('sitemap.xml',[(url+'</loc><lastmod>2026-11-09',url+'</loc><lastmod>2026-12-26')])
for f in glob.glob('blog/*.html'):
    f=f.replace('\\','/')
    if f==F: continue
    t=open(f,encoding='utf8',newline='').read()
    n=re.sub(r'(<a [^>]*morocco-5-day-itinerary\.html[^>]*>(?:(?!</a>).)*?)Morocco in 5 Days: The Best Itinerary',lambda z:z[1]+H1,t,flags=re.S)
    if n!=t: out[f]=n
for f,t in out.items(): open(f,'w',encoding='utf8',newline='').write(t)
print('written',len(out),list(out))
for q,x in FAQ: print(len(x.split()),q)
