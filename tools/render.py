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

region = 'Based in Charlotte, we serve Mecklenburg County and nearby communities from Concord, North Carolina, to Fort Mill, South Carolina. Remote consultations and ongoing support are available nationwide.'

def paragraph(value):
    return '<p>'+re.sub(r'\[(.*?)\]\(([a-z-]+)\)',r'<a href="/\2-charlotte.html">\1</a>',e(value))+'</p>'

def render(url,title,description,h1,lead,art,body):
    name = links[url]
    crumbs = {'/':'Home',home:links[home],url:name}
    trail = ' / '.join(e(label) if u==url else f'<a href="{u}">{label}</a>' for u,label in crumbs.items())
    graph = [{'@type':'BreadcrumbList','itemListElement':[
        dict({'@type':'ListItem'},position=i,name=label,item=base+u)
        for i,(u,label) in enumerate(crumbs.items(),1)]}]
    graph.append({'@type':'Service','name':title.split(' |')[0],'url':base+url,
                  'description':description,'areaServed':['Charlotte, NC','United States'],
                  'provider':{'@type':'Organization','name':'Woodson Andrews','url':base+'/'}})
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
  <link rel="stylesheet" href="/styles.css">
  <script type="application/ld+json">{json.dumps({'@context':'https://schema.org','@graph':graph},indent=2)}</script>
</head>
<body>
{header}
<main class="sectors">
  <section class="sector-intro">
    <div class="container">
      <nav aria-label="Breadcrumb">{trail}</nav>
      <div class="sector-grid">
        <div>
          <p class="eyebrow">{e(name) if url!=home else 'Woodson Andrews · Charlotte, NC'}</p>
          <h1>{e(h1)}</h1>
          <p>{e(lead)}</p>
          {cta}
        </div>
        {art}
      </div>
    </div>
  </section>
  {body}
  <p>{region}</p>
  {cta}
  <p><a href="mailto:joe.pollard@woodsonandrews.com">joe.pollard@woodsonandrews.com</a></p>
  </section>
</main>
<footer class="simple-footer">
  {footer.split('<div class="container review-link">')[0]}
  <div class="container">Woodson Andrews · Charlotte, North Carolina · <a href="/">Home</a></div>
</footer>
<script src="/script.js"></script>
</body>
</html>
''')

cards = ''
for r in rows:
    slug,name,title,desc,headline,lead,problem,p1,p2,help_title,*rest = r
    url = home+slug+'/'
    art = f'<img src="{url}illustration.svg" width="440" height="360" alt="{e((root/url.strip("/")/"illustration.svg").read_text().split("<title>")[1].split("</title>")[0])}">'
    cards += f'<article><h2><a href="{url}">{e(name)}</a></h2>{paragraph(lead)}</article>\n'
    def pairs(items):
        return '\n'.join(f'<h3>{e(h)}</h3>'+paragraph(p) for h,p in zip(items[::2],items[1::2]))
    body = f'''<section><h2>{e(problem)}</h2>{paragraph(p1)}{paragraph(p2)}</section>
  <section><h2>{e(help_title)}</h2>{pairs(rest[:6])}</section>
  <section><h2>{e(rest[6])}</h2>{paragraph(rest[7])}</section>
  <section><h2>Frequently asked questions</h2>{pairs(rest[8:-2])}</section>
  <section><h2>{e(rest[-2])}</h2>{paragraph(rest[-1])}'''
    render(url,title,desc,headline,lead,art,body)

render(home,'Industries We Serve | Woodson Andrews Charlotte', 'Explore CPA-led bookkeeping, fractional CFO and HR services for contractors, landscapers, healthcare practices and beauty businesses in Charlotte and nationwide.',
       links[home], 'From the cost of a service call to the budget for a second practice, start with the decisions you face every week.',
       '<img src="/joe-pollard.jpg" alt="Joe Pollard, CPA, of Woodson Andrews">',
       f'<div class="container sector-cards">{cards}</div><section><h2>Work directly with Joe Pollard, CPA</h2><p>Choose monthly <a href="/bookkeeping-accounting-charlotte.html">bookkeeping</a>, a focused project or ongoing <a href="/fractional-cfo-charlotte.html">fractional CFO</a> and <a href="/fractional-hr-leadership-charlotte.html">HR leadership</a>. Get experienced executive guidance without hiring full-time executives. Joe responds personally when questions come up between meetings.</p>')

from resources import build
pages = build(root, base, header, footer, fonts, cta, rows)

sitemap = root/'sitemap.xml'
xml = sitemap.read_text()
for url in [*links, *pages]:
    if base+url+'<' not in xml:
        xml = xml.replace('</urlset>', f'  <url><loc>{base+url}</loc></url>\n</urlset>')
sitemap.write_text(xml)
