"""Shared static templates for the review, industry tools and reading guides."""
from html import escape
import re

def build(root, base, header, footer, fonts, cta, rows):
    review = '/financial-health-review/'
    hub = '/resources/'
    pages = {}
    def page(url, title, intro, content, category, action=cta):
        pages[url] = title
        folder = root/url.strip('/')
        folder.mkdir(parents=True, exist_ok=True)
        nav = '<a href="/">Home</a>'
        if url not in (review,hub):
            nav += ' / <a href="/resources/">Resources</a>'
        title = escape(title)
        intro = escape(intro)
        (folder/'index.html').write_text(f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title} | Woodson Andrews</title>
<meta name="description" content="{intro}">
<link rel="canonical" href="{base}{url}">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{intro}">
<meta property="og:url" content="{base}{url}">
{fonts}
<link rel="stylesheet" href="/styles.css">
</head>
<body>
{header}
<main class="guide">
<nav aria-label="Breadcrumb">{nav} / {category}</nav>
<p class="eyebrow">Woodson Andrews · {category}</p>
<h1>{title}</h1>
<p class="deck">{intro}</p>
{content}
<aside><h2>Talk with Joe Pollard, CPA</h2>
<p>Bring one question to a complimentary, confidential 30-minute conversation. Based in Charlotte, Joe offers remote support nationwide. Ask about project work or ongoing executive-level financial and HR leadership.</p>
{action}</aside>
</main>
<footer class="simple-footer">{footer.split('<div class="container review-link">')[0]}</footer>
<script src="/script.js"></script>
{'<script src="/resources/tools.js"></script>' if 'data-tool=' in content else ''}
</body>
</html>
''')
    form = re.search('<form.*?</form>', (root/'index.html').read_text(), re.S)[0]
    form = form.replace('<option>Complimentary financial health review</option>', '<option selected value="Complimentary financial health review">Free financial review</option>').replace('Send My Question to Joe','Request my review').replace('I’m trying to figure out…','Preferred times, time zone or a question for Joe').replace('</form>', '<input type="hidden" name="request" value="30-minute financial health review"></form>')
    schedule = '<a class="button button-primary" href="#contact-form">Schedule Your Complimentary Financial Review</a>'
    page(review, 'Complimentary Financial Health Review',
         'Spend 30 minutes with Joe Pollard, CPA, discussing your business finances. The conversation is confidential and comes with no obligation.',
         schedule+'''
<h2>What would you like to understand better?</h2>
<ul>
<li>Find opportunities to improve profitability by comparing prices with labor and operating expenses.</li>
<li>Understand why cash runs short even in a profitable month.</li>
<li>Check whether your bookkeeping and financial reports give you the information you need in time.</li>
<li>Identify gaps in financial oversight or HR responsibilities as your team grows.</li>
</ul>
<p>Pick a priority for the call. Joe can help you weigh a focused project against ongoing <a href="/bookkeeping-accounting-charlotte.html">outsourced bookkeeping</a>, <a href="/fractional-cfo-charlotte.html">fractional CFO</a> or <a href="/fractional-hr-leadership-charlotte.html">HR leadership</a> support. You may simply need a change to your existing process.</p>
<h2>Request a time</h2>
<p>Share a few times that work for you. Joe will follow up personally to confirm your appointment. No records or uploads are needed.</p>'''+form, 'Consultation', schedule)
    from worksheets import tools
    from articles import articles
    cards = []
    for key, (index, name, intro, instructions, fields, formula, example) in tools.items():
        slug, industry = rows[index][:2]
        industry_url = '/industries/'+slug+'/'
        industry_link = f'<a href="{industry_url}">{escape(industry)}</a>'
        article_slug, title, summary, sections = articles[key]
        article_url = hub+article_slug+'/'
        tool_url = hub+key+'/'
        tool_link = f'<a href="{tool_url}">{escape(name)}</a>'
        reading = f'<a href="{article_url}">{escape(title)}</a>'
        cards.append(f'<section><h2>{industry_link}</h2><p>{tool_link}</p><p>Guide · {reading}</p></section>')
        path = root/industry_url.strip('/')/'index.html'
        html = path.read_text().replace('<section><h2>Frequently asked questions', f'<section><h2>Free resources</h2><p>{tool_link}</p><p>{reading}</p></section>\n  <section><h2>Frequently asked questions')
        path.write_text(html)
        controls = ''
        for i,(label,value) in enumerate(fields):
            if value is None:
                controls += f'<label><input type="checkbox"> {escape(label)}</label>\n'
            else:
                step = '1' if key=='salon' and i<2 else '0.01'
                minimum = -100000000 if key=='contractor' and i==1 else 0
                maximum = 10000 if step=='1' or label=='Crew hours' else 100000000
                controls += f'<label>{escape(label)}<input type="number" step="{step}" min="{minimum}" max="{maximum}" value="{value}" required></label>\n'
        button = 'Check progress' if key=='practice' else 'Calculate'
        page(tool_url,name,intro,f'''
<p>{escape(instructions)}</p>
<p>Works in this browser. No email required.</p><p><a download href="{tool_url}worksheet.pdf">Download printable worksheet (PDF)</a></p>
<form data-tool="{key}">
<div class="fields">{controls}</div>
<button class="button button-primary" type="submit">{button}</button>
<button class="button" type="reset">Reset example</button>
<output tabindex="-1" aria-live="polite"></output>
</form>
<h2>How to read the results</h2><p>{escape(formula)}</p>
<h2>Worked example</h2><p>{escape(example)}</p>
<p>For planning only. Check the figures against your own records.</p>
<p>Read {reading}</p><p>Industry services · {industry_link}</p>''','Worksheet')
        body = ''.join(f'<h2>{escape(heading)}</h2>'+''.join(f'<p>{escape(p)}</p>' for p in paragraphs) for heading,*paragraphs in sections)
        page(article_url,title,summary,f'<article>{body}</article><p>Try the {tool_link}</p><p>Industry services · {industry_link}</p>', 'Business guide')
    page(hub,'Small Business Resource Center','Explore free calculators, planning worksheets and practical guides from Woodson Andrews. Start with your industry and change the examples to match your business.', ''.join(cards),'Resources')
    return pages
