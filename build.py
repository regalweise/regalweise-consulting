#!/usr/bin/env python3
"""Generates the blog home (index.html), one <slug>.html per article at the site root,
share images in og/, sitemap.xml and robots.txt.
Usage (from repo root):  python3 build.py
Add a post: append a dict to NEW in articles_new.py, add its title tag and description
to seo_meta.py, then re-run."""
import json, re, html, os, sys
from datetime import datetime
sys.path.insert(0, os.path.dirname(__file__))
from articles_new import NEW
from seo_meta import SEO

SITE = "https://regalweiseconsulting.in"
WA = "https://wa.me/919380237423"
MONTHS = ["January","February","March","April","May","June","July","August","September","October","November","December"]
FONTS = '<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,400;0,600;0,700;1,400&family=DM+Sans:wght@300;400;500;600&display=swap" rel="stylesheet">'

# ---- existing articles (migrated) ----
OLD = json.load(open(os.path.join(os.path.dirname(__file__), "articles_existing.json"), encoding="utf-8"))
OLD_META = {  # slug: (filter category, emoji, ISO date)
 "bian": ("Banking Architecture", "🏗️", "2025-05"), "iso": ("Payments", "💳", "2025-04"),
 "ai": ("Agentic AI", "🤖", "2025-03"), "ifrs": ("Credit Risk", "📊", "2025-03"),
 "kyc": ("Compliance", "🔍", "2025-02")}

def strip(h): return html.unescape(re.sub(r"<[^>]+>", " ", h))
def desc_of(body):
    m = re.search(r'<p class="art-lead">(.*?)</p>', body, re.S)
    t = re.sub(r"\s+", " ", strip(m.group(1) if m else body)).strip()
    return t if len(t) < 190 else t[:187].rsplit(" ", 1)[0] + "…"
def mins(body): return max(3, round(len(strip(body).split()) / 200))
def pretty(d): y, m = d.split("-"); return f"{MONTHS[int(m)-1]} {y}"

posts = []
for k, a in OLD.items():
    c, e, d = OLD_META[k]
    posts.append(dict(slug=k if k not in ("ai","iso","bian","ifrs","kyc") else {
        "bian":"bian-first-architecture","iso":"iso-20022-deadline","ai":"agentic-ai-banking-scale",
        "ifrs":"ifrs9-audit-readiness","kyc":"next-gen-kyc-ai-onboarding"}[k],
        cat=c, emoji=e, date=d, title=a["title"], body=a["body"]))
for n in NEW:
    b = f'<p class="art-lead">{n["lead"]}</p><div class="art-divider"></div>'
    for h, p, bl in n["sections"]:
        b += f'<h2 class="art-h2">{h}</h2><p class="art-p">{p}</p><ul class="art-list">' + "".join(f"<li>{x}</li>" for x in bl) + "</ul>"
    b += f'<div class="art-conclusion"><h4>{n["end"][0]}</h4><p>{n["end"][1]}</p></div>'
    if n.get("body"): b = n["body"]  # optional full HTML body for long-form posts
    posts.append(dict(slug=n["slug"], cat=n["cat"], emoji=n["emoji"], date=n["date"], title=n["title"], body=b,
                      updated=n.get("updated")))
posts.sort(key=lambda p: p["date"], reverse=True)
for p in posts:
    p["mins"] = mins(p["body"])
    p["seo_title"], p["desc"] = SEO.get(p["slug"], (p["title"], desc_of(p["body"])))
    p["card_desc"] = desc_of(p["body"])

LOGO = f"{SITE}/logo.jpg"
ORG = {"@type": "Organization", "@id": f"{SITE}/#org", "name": "RegalWeise Consulting", "url": f"{SITE}/",
       "logo": LOGO, "email": "sanjayashok@consultant.com"}

def ld(obj): return '<script type="application/ld+json">' + json.dumps(obj, ensure_ascii=False) + "</script>"

def head(title, desc, url, image, kind="website", extra=""):
    t, d = html.escape(title, True), html.escape(desc, True)
    return f'''<!DOCTYPE html><html lang="en"><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{t}</title><meta name="description" content="{d}"><link rel="canonical" href="{SITE}{url}"><meta name="robots" content="index, follow, max-image-preview:large">
<meta property="og:title" content="{t}"><meta property="og:description" content="{d}"><meta property="og:url" content="{SITE}{url}"><meta property="og:type" content="{kind}"><meta property="og:site_name" content="RegalWeise Consulting"><meta property="og:locale" content="en_IN">
<meta property="og:image" content="{image}"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta property="og:image:alt" content="{t}">
<meta name="twitter:card" content="summary_large_image"><meta name="twitter:title" content="{t}"><meta name="twitter:description" content="{d}"><meta name="twitter:image" content="{image}">
<link rel="icon" href="logo.jpg"><link rel="alternate" type="application/rss+xml" title="RegalWeise Insights" href="{SITE}/feed.xml">{extra}
{FONTS}<link rel="stylesheet" href="site.css"></head><body>'''

def nav(active):
    a = lambda n: ' class="active"' if n == active else ""
    return f'''<nav><a class="logo" href="index.html"><img src="logo.jpg" alt="RegalWeise Consulting"></a>
<div class="nav-links"><a href="index.html"{a("blog")}>Blog</a><a href="consulting.html">Consulting</a>
<a href="consulting.html#contact">Contact</a><a class="nav-cta" href="{WA}" target="_blank" rel="noopener">💬 Talk to Us</a></div></nav>'''

def footer():
    return f'''<footer><div>© {datetime.now().year} RegalWeise Consulting. All rights reserved.</div>
<div class="links"><a href="index.html">Blog</a><a href="consulting.html">Consulting</a><a href="consulting.html#contact">Contact</a><a href="feed.xml">RSS</a></div></footer>'''

def band():
    return '''<div class="band"><div class="eyebrow">RegalWeise Consulting</div><h2>Need Help Putting This Into <em>Practice</em>?</h2>
<p>Our consulting practice supports banks and financial institutions on architecture, payments, risk, digital assets and agentic AI.</p>
<a class="btn" href="consulting.html">Explore Consulting</a></div>'''

def card(p, feature=False):
    return f'''<a class="card{" feature" if feature else ""}" data-cat="{html.escape(p["cat"],True)}" href="{p["slug"]}.html">
<div class="card-img">{p["emoji"]}</div><div class="card-body"><div class="cat">{p["cat"]}</div>
<div class="card-title">{p["title"]}</div><div class="card-desc">{html.escape(p["card_desc"])}</div>
<div class="meta">{p["mins"]} min read · {pretty(p["date"])}</div></div></a>'''

# ---- share images ----
try:
    from make_og import draw
    for p in posts:
        f = f"og/{p['slug']}.png"
        if not os.path.exists(f) or os.environ.get("OG_REBUILD"): draw(f, p["title"], p["cat"])
    if not os.path.exists("og/default.png") or os.environ.get("OG_REBUILD"):
        draw("og/default.png", "Banking, Digital Assets & Agentic AI Consulting", "RegalWeise Consulting")
except (ImportError, OSError) as e:
    print("Share images not regenerated:", e)

# ---- blog home ----
cats = sorted({p["cat"] for p in posts})
chips = '<button class="chip on" data-f="All">All</button>' + "".join(f'<button class="chip" data-f="{c}">{c}</button>' for c in cats)
home_ld = ld({"@context": "https://schema.org", "@graph": [ORG,
    {"@type": "WebSite", "@id": f"{SITE}/#site", "url": f"{SITE}/", "name": "RegalWeise Consulting", "publisher": {"@id": f"{SITE}/#org"}, "inLanguage": "en-IN"},
    {"@type": "Blog", "url": f"{SITE}/", "name": "RegalWeise Insights", "publisher": {"@id": f"{SITE}/#org"},
     "blogPost": [{"@type": "BlogPosting", "headline": p["title"], "url": f"{SITE}/{p['slug']}.html", "datePublished": p["date"]} for p in posts]}]})
home = head("RegalWeise Insights — Banking, Digital Assets & Agentic AI",
  "Practitioner insights on banking architecture, payments, stablecoins, DLT, digital assets, ServiceNow and agentic AI from RegalWeise Consulting.",
  "/", f"{SITE}/og/default.png", extra=home_ld)
home += nav("blog") + f'''<header class="hero"><div class="eyebrow">The RegalWeise Blog</div>
<h1>Insights on <em>Banking, Digital Assets</em> &amp; Agentic AI</h1>
<p>Practitioner-written perspectives on stablecoins, DLT, tokenization, ServiceNow, payments, risk and compliance — for people transforming financial services.</p></header>
<main class="wrap"><div class="filters">{chips}</div><div class="grid" id="grid">
{card(posts[0], True)}{"".join(card(p) for p in posts[1:])}</div></main>
{band()}{footer()}
<script>document.querySelectorAll('.chip').forEach(function(b){{b.onclick=function(){{document.querySelectorAll('.chip').forEach(function(x){{x.classList.remove('on')}});b.classList.add('on');var f=b.dataset.f;document.querySelectorAll('#grid .card').forEach(function(c){{c.style.display=(f==='All'||c.dataset.cat===f)?'':'none';c.classList.toggle('feature',f==='All'&&c===document.querySelector('#grid .card'))}})}}}});</script>
</body></html>'''
open("index.html", "w", encoding="utf-8").write(home)

# ---- article pages (site root) ----
for p in posts:
    rel = [r for r in posts if r is not p and r["cat"] == p["cat"]][:3]
    rel += [r for r in posts if r is not p and r not in rel][: 3 - len(rel)]
    url, img = f"/{p['slug']}.html", f"{SITE}/og/{p['slug']}.png"
    art = {"@context": "https://schema.org", "@graph": [
        {"@type": "BlogPosting", "headline": p["title"][:110], "description": p["desc"], "image": img,
         "datePublished": p["date"], "dateModified": p.get("updated") or p["date"],
         "articleSection": p["cat"], "inLanguage": "en-IN", "wordCount": len(strip(p["body"]).split()),
         "author": {"@id": f"{SITE}/#org"}, "publisher": ORG, "mainEntityOfPage": f"{SITE}{url}"},
        {"@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Insights", "item": f"{SITE}/"},
            {"@type": "ListItem", "position": 2, "name": p["cat"], "item": f"{SITE}/"},
            {"@type": "ListItem", "position": 3, "name": p["title"], "item": f"{SITE}{url}"}]}]}
    faqs = re.findall(r'<h3 class="faq-q">(.*?)</h3>\s*<p class="faq-a">(.*?)</p>', p["body"], re.S)
    if faqs:
        art["@graph"].append({"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": strip(q).strip(),
            "acceptedAnswer": {"@type": "Answer", "text": strip(a).strip()}} for q, a in faqs]})
    page = head(p["seo_title"] + " | RegalWeise", p["desc"], url, img, "article",
                extra=f'<meta property="article:published_time" content="{p["date"]}"><meta property="article:section" content="{html.escape(p["cat"],True)}">' + ld(art))
    upd = f' · Updated {pretty(p["updated"])}' if p.get("updated") else ""
    page += nav("blog") + f'''<header class="art-head"><a class="back" href="index.html">← All Insights</a><div class="eyebrow">{p["cat"]}</div>
<h1>{p["title"]}</h1><div class="meta">{p["mins"]} min read · {pretty(p["date"])}{upd} · RegalWeise Consulting</div></header>
<article class="art-body">{p["body"]}</article>
<section class="related"><h3>Keep Reading</h3><div class="grid">{"".join(card(r) for r in rel)}</div></section>
{band()}{footer()}</body></html>'''
    open(f"{p['slug']}.html", "w", encoding="utf-8").write(page)

# ---- sitemap, RSS, robots ----
today = datetime.now().strftime("%Y-%m-%d")
lm = lambda p: (p.get("updated") or p["date"]) + ("-01" if len(p.get("updated") or p["date"]) == 7 else "")
entries = [("/", today, "1.0"), ("/consulting.html", today, "0.9")] + [(f"/{p['slug']}.html", lm(p), "0.8") for p in posts]
open("sitemap.xml", "w").write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' +
  "".join(f"  <url><loc>{SITE}{u}</loc><lastmod>{d}</lastmod><priority>{pr}</priority></url>\n" for u, d, pr in entries) + "</urlset>\n")
def rfc(d): y, m = d.split("-")[:2]; return datetime(int(y), int(m), 1).strftime("%a, %d %b %Y 00:00:00 +0530")
open("feed.xml", "w", encoding="utf-8").write('<?xml version="1.0" encoding="UTF-8"?>\n<rss version="2.0"><channel>'
  f"<title>RegalWeise Insights</title><link>{SITE}/</link><description>Practitioner insights on banking, digital assets and agentic AI.</description><language>en-in</language>" +
  "".join(f"<item><title>{html.escape(p['title'])}</title><link>{SITE}/{p['slug']}.html</link><guid>{SITE}/{p['slug']}.html</guid><pubDate>{rfc(p['date'])}</pubDate><description>{html.escape(p['desc'])}</description></item>" for p in posts)
  + "</channel></rss>\n")
open("robots.txt", "w").write(f"User-agent: *\nAllow: /\nDisallow: /regalweise-promo.html\n\nSitemap: {SITE}/sitemap.xml\n")
print(f"Built {len(posts)} posts")
