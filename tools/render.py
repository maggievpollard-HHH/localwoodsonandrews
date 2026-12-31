"""Regenerate static industry pages and link groups from industries.txt."""
from pathlib import Path
from html import escape as e
import json
import re

root = Path(__file__).resolve().parents[1]
base = 'https://charlotte.woodsonandrews.com'
home = '/industries/'
rows = [s.splitlines() for s in Path(__file__).with_name('industries.txt').read_text().strip().split('\n---\n')]
links = {home: 'Industries We Serve'}
links.update({home+r[0]+'/': r[1] for r in rows})
anchors = '\n'.join(f'<a href="{url}">{e(name)}</a>' for url, name in links.items())
menu = f'<details class="industry-menu"><summary>Industries</summary><div>{anchors}</div></details>'
footer = f'<div class="container industry-links">{anchors}</div>'
toggle = '<button class="menu-toggle" type="button" aria-label="Toggle navigation" aria-expanded="false" aria-controls="primary-nav">☰</button>'

review = '/financial-health-review/'
resources = '/resources/'
cta = f'<a class="button button-primary" href="{review}">Schedule Your Complimentary Financial Review</a>'
footer = footer.replace('</div>', f'<a href="{resources}">Resources</a></div>') + '\n<div class="container review-link">'+cta+'</div>'
for path in root.glob('*.html'):
    html = path.read_text()
    if 'class="primary-nav"' not in html:
        continue
    if 'class="menu-toggle"' not in html:
        html = html.replace('<nav class="primary-nav">', toggle+'\n    <nav id="primary-nav" class="primary-nav">')
    html = html.replace('aria-label="Open navigation"', 'aria-label="Toggle navigation"')
    if 'class="industry-menu"' in html:
        html = re.sub('<details class="industry-menu">.*?</details>', menu, html, flags=re.S)
    else:
        html = re.sub(r' *<a href="/?#industries">Industries</a>\n', '', html, count=1)
        html = html.replace('>Services</a>', '>Services</a>\n      '+menu, 1)
    if 'href="/resources/"' not in html.split('</header>')[0]:
        html = html.replace('</details>', '</details>\n      <a href="/resources/">Resources</a>', 1)
    html = re.sub(r'<a class="nav-cta".*?</a>', '<a class="nav-cta" href="/financial-health-review/">Free Review</a>', html)
    if 'class="container industry-links"' in html:
        html = re.sub('<div class="container industry-links">.*?</div>(?:\n<div class="container review-link">.*?</div>)?', footer, html, flags=re.S)
    elif '</footer>' in html:
        html = html.replace('</footer>', footer+'\n</footer>')
    else:
        html = html.replace('</body>', f'<footer class="site-footer">{footer}</footer>\n<script src="script.js"></script>\n</body>')
    if path.name == 'index.html' and 'Explore industries' not in html:
        html = html.replace('Who We Serve</h2>', 'Who We Serve</h2>\n          <a href="/industries/">Explore industries</a>')
    if html != path.read_text():
        path.write_text(html)

source = (root/'construction-accounting-charlotte.html').read_text()
header = re.search('<header.*?</header>',source,re.S)[0].replace('src="logo.png"', 'src="/logo.png"')
fonts = source[source.index('<link rel="preconnect"'):source.index('<link rel="stylesheet" href="styles.css"')].strip()

region = 'Based in Charlotte, NC. Remote consultations available nationwide.'

def paragraph(value):
    value = e(value).replace('[Joe Pollard, CPA](about-joe-pollard-cpa)', '<a href="/about-joe-pollard-cpa.html">Joe Pollard, CPA</a>')
    return '<p>'+re.sub(r'\[(.*?)\]\(([a-z-]+)\)',r'<a href="/\2-charlotte.html">\1</a>',value)+'</p>'

def render(url,title,description,h1,lead,body):
    name = links[url]
    crumbs = {'/':'Home',home:links[home],url:name}
    trail = ' / '.join(e(label) if u==url else f'<a href="{u}">{label}</a>' for u,label in crumbs.items())
    if url != home:
        trail = f'<a href="{home}">← All industries</a>'
    graph = [{'@type':'BreadcrumbList','itemListElement':[
        dict({'@type':'ListItem'},position=i,name=label,item=base+u)
        for i,(u,label) in enumerate(crumbs.items(),1)]}]
    graph.append({'@type':'Service','name':title.split(' |')[0],'url':base+url,
                  'description':description,'areaServed':['Charlotte, NC','United States'],
                  'provider':{'@type':'Organization','name':'Woodson Andrews','url':base+'/'}})
    extra_style = '<link rel="stylesheet" href="/advisor.css">' if url == home else ''
    content = body if url == home else f'''<main class="sectors">
  <section class="sector-intro">
    <div class="container">
      <nav aria-label="Breadcrumb">{trail}</nav>
      <div class="sector-grid">
        <div>
          <p class="eyebrow">{e(name) if url!=home else 'Woodson Andrews · Charlotte, NC'}</p>
          <h1>{e(h1)}</h1>
          <p>{e(lead)}</p>
          <a class="button button-primary" href="{review}">Request a free financial review</a>
        </div>
      </div>
    </div>
  </section>
  {body}
  <p>{region}</p>
  {cta}
  <p><a href="mailto:joe.pollard@woodsonandrews.com">joe.pollard@woodsonandrews.com</a></p>
  </section>
</main>'''
    directory = root/url.strip('/')
    directory.mkdir(exist_ok=True)
    (directory/'index.html').write_text(f'''<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{e(title)}</title>
  <meta name="description" content="{e(description)}">
  <link rel="canonical" href="{base+url}">
  <meta property="og:type" content="website">
  <meta property="og:title" content="{e(title)}">
  <meta property="og:description" content="{e(description)}">
  <meta property="og:url" content="{base+url}">
  <meta property="og:image" content="{base}/joe-pollard.jpg">
  <meta property="og:image:alt" content="Joe Pollard, CPA, of Woodson Andrews">
  {fonts}
  <link rel="stylesheet" href="/styles.css">{extra_style}
  <script type="application/ld+json">{json.dumps({'@context':'https://schema.org','@graph':graph},indent=2)}</script>
</head>
<body>
{header}
{content}
<footer class="simple-footer">
  {footer.split('<div class="container review-link">')[0]}
  <div class="container">Woodson Andrews · Charlotte, North Carolina · <a href="/">Home</a></div>
</footer>
<script src="/script.js"></script>
</body>
</html>
''')

services = [
    ('Bookkeeping and accounting', 'bookkeeping-accounting'),
    ('Controller oversight', 'controller-services'),
    ('Fractional CFO planning', 'fractional-cfo'),
    ('HR and workforce planning', 'fractional-hr-leadership'),
]
cards = ''
for row in rows:
    *row, service_heading = row
    slug, name, title, desc, question, headline, lead, concern = row[:8]
    issues = ''.join(f'<li>{e(item)}</li>' for item in row[8:11])
    reports, experience, bio, example, setup, outcome = row[15:21]
    url = home+slug+'/'
    cards += f'<li><a href="{url}"><strong>{e(name)}</strong><span>{e(question)}</span></a></li>\n'
    offerings = ''.join(
        f'<div><dt><a href="/{link}-charlotte.html">{label}</a></dt><dd>{e(text)}</dd></div>'
        for (label, link), text in zip(services, row[11:15], strict=True))
    faq = ''.join(f'<details><summary>{e(q)}</summary>{paragraph(a)}</details>'
                  for q,a in zip(row[21:-2:2],row[22:-2:2],strict=True))
    body = f'''<section><h2>{e(concern)}</h2><ul class="sector-issues">{issues}</ul></section>
  <section><h2>{e(service_heading)}</h2><dl class="sector-services">{offerings}</dl></section>
  <section class="sector-report"><h2>What your monthly review could include</h2>{paragraph(reports)}
    <details><summary>Example · {e(example)}</summary>{paragraph(setup)}{paragraph(outcome)}</details>
  </section>
  <section><h2>{e(experience)}</h2>{paragraph(bio)}</section>
  <section><h2>Frequently asked questions</h2>{faq}<p><a href="/resources/business-owner-questions/#{slug}">More questions from business owners</a></p></section>
  <section><h2>{e(row[-2])}</h2>{paragraph(row[-1])}
  <p>Start with a complimentary 30-minute call with Joe. Together you’ll decide whether a one-time review or ongoing support fits your business.</p>'''
    render(url,title,desc,headline,lead,body)

service_links = ''.join(f'<a class="proof-item" href="/{link}-charlotte.html"><strong>{label}</strong><span>{e(note)}</span></a>'
                        for (label, link), note in zip(services, [
                            'Monthly books and reporting', 'Job costs and financial controls',
                            'Cash flow and investment decisions', 'Hiring and compensation'], strict=True))
directory_content = f'''<main class="industry-directory">
  <section class="about-hero">
    <div class="container">
      <nav class="breadcrumbs" aria-label="Breadcrumb"><a href="/">Home</a> / Industries We Serve</nav>
      <div class="about-hero-grid">
        <div>
          <p class="eyebrow">Woodson Andrews · Charlotte, NC</p>
          <h1>Industries we serve<span>Work directly with Joe.</span></h1>
          <p class="about-hero-intro">Whether you’re pricing a job, hiring a crew or expanding a practice, Joe Pollard, CPA, helps you see what the decision means for your cash flow and your team.</p>
          <a class="button button-primary" href="#industries">Find your industry</a>
        </div>
        <div><img class="about-hero-photo" src="/joe-pollard.jpg" alt="Joe Pollard, CPA"></div>
      </div>
    </div>
  </section>
  <nav class="proof-bar" aria-label="Advisory services"><div class="container proof-grid">{service_links}</div></nav>
  <section id="industries" class="section">
    <div class="container bio-grid">
      <div class="bio-copy">
        <p class="eyebrow">Industry expertise</p>
        <h2>Find your industry</h2>
        <ul class="industry-list">{cards}</ul>
      </div>
      <aside class="experience-card">
        <p class="eyebrow">Your advisor</p>
        <h3>Joe Pollard, CPA, MBA</h3>
        <p>Joe works directly with owners on accounting, staffing and operating decisions.</p>
        <hr>
        <h3>Financial operations</h3>
        <p>At TruBridge, Joe supported forecasting and performance reviews for a business unit with more than $225 million in annual revenue.</p>
        <hr>
        <h3>Budgeting and investment</h3>
        <p>At Accenture, Joe was responsible for executing a $1.5 billion annual operating budget.</p>
        <a href="/about-joe-pollard-cpa.html">More about Joe →</a>
      </aside>
    </div>
  </section>
  <section class="container cta-box">
    <p class="eyebrow">Complimentary financial review</p>
    <h2>What decision are you facing?</h2>
    <p>Spend 30 minutes with Joe discussing your priorities. {region}</p>
    <a class="button button-primary" href="{review}">Request a free financial review</a>
  </section>
</main>'''
render(home, 'Charlotte CPA Services by Industry | Woodson Andrews',
       'Explore CPA-led bookkeeping, fractional CFO and HR services for contractors, landscapers, healthcare practices and beauty businesses in Charlotte and nationwide.',
       None, None, directory_content)

from resources import build
pages = build(root, base, header, footer, fonts, cta, rows)

sitemap = root/'sitemap.xml'
xml = sitemap.read_text()
for url in [*links, *pages]:
    if base+url+'<' not in xml:
        xml = xml.replace('</urlset>', f'  <url><loc>{base+url}</loc></url>\n</urlset>')
sitemap.write_text(xml)
