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
from articles_long import LONG, STYLES, POST_STYLE  # long-form rewrites keyed by slug; article styles
import growth as G  # calls to action, checklists, market pages, self-check

SITE = "https://regalweiseconsulting.in"
WA = "https://wa.me/919380237423"
SHOW_CONSULTING_TAB = False  # Set to True to show the Consulting link in the top menu and footer again (the consulting page itself stays online)
CONSULTING = False  # Set to True and run build.py to show it again. False hides the consulting section: no nav/footer/CTA links; consulting, services and industries URLs redirect to the blog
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
    if n["slug"] in LONG: b = LONG[n["slug"]]["body"]; n = dict(n, updated=LONG[n["slug"]]["updated"])
    posts.append(dict(slug=n["slug"], cat=n["cat"], emoji=n["emoji"], date=n["date"], title=n["title"], body=b,
                      updated=n.get("updated"), style=LONG.get(n["slug"], {}).get("style")))
posts.sort(key=lambda p: p["date"], reverse=True)
if not CONSULTING:  # hide in-article paragraphs that link to consulting service pages (kept in the source)
    for p in posts: p["body"] = re.sub(r'<p class="art-p">(?:(?!</p>).)*href="services/(?:(?!</p>).)*</p>', "", p["body"], flags=re.S)
for p in posts:
    p["mins"] = mins(p["body"])
    p["seo_title"], p["desc"] = SEO.get(p["slug"], (p["title"], desc_of(p["body"])))
    p["card_desc"] = desc_of(p["body"])

LOGO = f"{SITE}/logo.png"
ORG = {"@type": "Organization", "@id": f"{SITE}/#org", "name": "RegalWeise Consulting", "url": f"{SITE}/",
       "logo": LOGO, "email": "sanjayashok@consultant.com"}

def ld(obj): return '<script type="application/ld+json">' + json.dumps(obj, ensure_ascii=False) + "</script>"

def head(title, desc, url, image, kind="website", extra=""):
    t, d = html.escape(title, True), html.escape(desc, True)
    return f'''<!DOCTYPE html><html lang="en"><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{t}</title><meta name="description" content="{d}"><link rel="canonical" href="{SITE}{url}"><meta name="robots" content="index, follow, max-image-preview:large">
<meta property="og:title" content="{t}"><meta property="og:description" content="{d}"><meta property="og:url" content="{SITE}{url}"><meta property="og:type" content="{kind}"><meta property="og:site_name" content="RegalWeise Consulting"><meta property="og:locale" content="en_GB">
<meta property="og:image" content="{image}"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta property="og:image:alt" content="{t}">
<meta name="twitter:card" content="summary_large_image"><meta name="twitter:title" content="{t}"><meta name="twitter:description" content="{d}"><meta name="twitter:image" content="{image}">
<link rel="icon" href="favicon.svg" type="image/svg+xml"><link rel="icon" href="favicon.png" type="image/png"><link rel="apple-touch-icon" href="favicon.png"><link rel="alternate" type="application/rss+xml" title="RegalWeise Insights" href="{SITE}/feed.xml">{extra}
{FONTS}<link rel="stylesheet" href="site.css"></head><body>'''

def nav(active):
    a = lambda n: ' class="active"' if n == active else ""
    if not CONSULTING:
        return f'''<nav><a class="logo" href="index.html"><img src="logo-horizontal.svg" alt="RegalWeise"></a>
<div class="nav-links"><a href="index.html"{a("blog")}>Insights</a><a href="markets/index.html"{a("markets")}>Markets</a><a href="checklists/index.html"{a("res")}>Resources</a>{f'<a href="consulting.html"{a("consult")}>Consulting</a>' if SHOW_CONSULTING_TAB else ""}<a class="nav-cta" href="{WA}" target="_blank" rel="noopener">💬 Chat with Us</a></div></nav>'''
    return f'''<nav><a class="logo" href="index.html"><img src="logo-horizontal.svg" alt="RegalWeise Consulting"></a>
<div class="nav-links"><a href="index.html"{a("blog")}>Blog</a><a href="markets/index.html"{a("markets")}>Markets</a><a href="checklists/index.html"{a("res")}>Resources</a><a href="consulting.html">Consulting</a>
<a href="consulting.html#contact">Contact</a><a class="nav-cta" href="{WA}" target="_blank" rel="noopener">💬 Talk to Us</a></div></nav>'''

def footer():
    if not CONSULTING:
        return f'''<footer><div>© {datetime.now().year} RegalWeise. All rights reserved.</div>
<div class="links"><a href="index.html">Insights</a><a href="markets/index.html">Markets</a><a href="checklists/index.html">Free checklists</a><a href="self-check/stablecoin-readiness.html">Self-check</a>{'<a href="consulting.html">Consulting</a>' if SHOW_CONSULTING_TAB else ""}<a href="feed.xml">RSS</a></div></footer>'''
    return f'''<footer><div>© {datetime.now().year} RegalWeise Consulting. All rights reserved.</div>
<div class="links"><a href="index.html">Blog</a><a href="markets/index.html">Markets</a><a href="checklists/index.html">Free checklists</a><a href="self-check/stablecoin-readiness.html">Self-check</a><a href="consulting.html">Consulting</a><a href="consulting.html#services">Services</a><a href="consulting.html#industries">Industries</a><a href="consulting.html#contact">Contact</a><a href="feed.xml">RSS</a></div></footer>'''

def signup():
    """Monthly briefing sign-up. Posts to G.FORM_ENDPOINT when set; otherwise opens the reader's email app."""
    return (f'<form class="signup" data-endpoint="{html.escape(G.FORM_ENDPOINT, True)}" data-mail="{G.CONTACT_EMAIL}" onsubmit="return rwSub(this)">'
            '<p class="signup-h">The RegalWeise Monthly Briefing</p><p class="signup-p">One email a month: our latest analysis of payments, digital assets, risk, compliance and AI for banks. Unsubscribe any time.</p>'
            '<div class="signup-row"><label class="sr" for="rw-email">Work email</label><input id="rw-email" type="email" name="email" required placeholder="Your work email" autocomplete="email">'
            '<button type="submit">Subscribe</button></div><p class="signup-note" aria-live="polite"></p></form>'
            "<script>function rwSub(f){var e=f.email.value,n=f.querySelector('.signup-note'),u=f.dataset.endpoint;"
            "if(u){fetch(u,{method:'POST',headers:{'Accept':'application/json'},body:new FormData(f)}).then(function(r){n.textContent=r.ok?'Thank you. You are subscribed.':'Sorry, that did not work. Please email '+f.dataset.mail+'.'}).catch(function(){n.textContent='Sorry, that did not work. Please email '+f.dataset.mail+'.'});}"
            "else{location.href='mailto:'+f.dataset.mail+'?subject='+encodeURIComponent('Subscribe: RegalWeise Monthly Briefing')+'&body='+encodeURIComponent('Please add '+e+' to the RegalWeise Monthly Briefing.');n.textContent='Your email app should open with a pre-filled request. Just press send.';}return false}</script>")

def band():
    if not CONSULTING:
        return '''<div class="band"><div class="eyebrow">RegalWeise Insights</div><h2>Stay Ahead of <em>Banking Change</em></h2>
<p>Clear, sourced analysis of payments, stablecoins, tokenization, risk, compliance and agentic AI for financial institutions worldwide.</p>
<a class="btn" href="index.html">Browse All Insights</a>''' + signup() + "</div>"
    return '''<div class="band"><div class="eyebrow">RegalWeise Consulting</div><h2>Need Help Putting This Into <em>Practice</em>?</h2>
<p>From a focused expert review to an advisory sprint or ongoing programme support, we help banks and financial institutions on architecture, payments, risk, digital assets and agentic AI.</p>
<a class="btn" href="consulting.html#engagements">See How We Engage</a>''' + signup() + "</div>"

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
    if True:  # redrawn every build so it follows the CONSULTING switch
        draw("og/default.png", *(("Banking, Digital Assets & Agentic AI Consulting", "RegalWeise Consulting") if CONSULTING else ("Banking, Digital Assets & Agentic AI Insights", "RegalWeise Insights")))
except (ImportError, OSError) as e:
    print("Share images not regenerated:", e)

# ---- blog home ----
cats = sorted({p["cat"] for p in posts})
chips = '<button class="chip on" data-f="All">All</button>' + "".join(f'<button class="chip" data-f="{c}">{c}</button>' for c in cats)
home_ld = ld({"@context": "https://schema.org", "@graph": [ORG,
    {"@type": "WebSite", "@id": f"{SITE}/#site", "url": f"{SITE}/", "name": "RegalWeise Consulting", "publisher": {"@id": f"{SITE}/#org"}, "inLanguage": "en"},
    {"@type": "Blog", "url": f"{SITE}/", "name": "RegalWeise Insights", "publisher": {"@id": f"{SITE}/#org"},
     "blogPost": [{"@type": "BlogPosting", "headline": p["title"], "url": f"{SITE}/{p['slug']}.html", "datePublished": p["date"]} for p in posts]}]})
home = head("RegalWeise Insights — Banking, Digital Assets & Agentic AI",
  "Practitioner insights on banking, payments, stablecoins, tokenization, digital assets and agentic AI for financial institutions in the Middle East, UK, Europe, US and Asia.",
  "/", f"{SITE}/og/default.png", extra=home_ld)
home += nav("blog") + f'''<header class="hero"><div class="eyebrow">The RegalWeise Blog</div>
<h1>Insights on <em>Banking, Digital Assets</em> &amp; Agentic AI</h1>
<p>Practitioner-written perspectives on stablecoins, DLT, tokenization, ServiceNow, payments, risk and compliance — for people transforming financial services across the Middle East, the UK, Europe, the US and Southeast Asia.</p></header>
<main class="wrap"><div class="filters">{chips}</div><div class="grid" id="grid">
{card(posts[0], True)}{"".join(card(p) for p in posts[1:])}</div></main>
{band()}{footer()}
<script>document.querySelectorAll('.chip').forEach(function(b){{b.onclick=function(){{document.querySelectorAll('.chip').forEach(function(x){{x.classList.remove('on')}});b.classList.add('on');var f=b.dataset.f;document.querySelectorAll('#grid .card').forEach(function(c){{c.style.display=(f==='All'||c.dataset.cat===f)?'':'none';c.classList.toggle('feature',f==='All'&&c===document.querySelector('#grid .card'))}})}}}});</script>
</body></html>'''
open("index.html", "w", encoding="utf-8").write(home)

# ---- presentation transforms: reuse each article's own text, add no new facts ----
SKIP_H = ("Frequently Asked Questions", "Sources")
def present(b, st):
    # 1. pull quote: first sentence of the article's own conclusion, placed before "What this means" or the last main section
    if 'class="pq"' not in b:
        m = re.search(r'<div class="art-conclusion">\s*<h4>.*?</h4>\s*<p>(.*?)</p>', b, re.S)
        if m:
            first = re.split(r'(?<=[.!?])\s+', strip(m.group(1)).strip())[0]
            if 40 <= len(first) <= 220:
                q = f'<blockquote class="pq"><p>{html.escape(first)}</p><cite>RegalWeise</cite></blockquote>'
                hs = [h for h in re.finditer(r'<h2 class="art-h2[^"]*">(.*?)</h2>', b) if strip(h.group(1)).strip() not in SKIP_H]
                tgt = next((h for h in hs if "what this means" in strip(h.group(1)).lower()), hs[-1] if len(hs) > 1 else None)
                if tgt: b = b[:tgt.start()] + q + b[tgt.start():]
    # 2. action list: bold-led bullets in the "What this means" section (or the last main section)
    hs = [h for h in re.finditer(r'<h2 class="art-h2[^"]*">(.*?)</h2>', b)]
    main = [h for h in hs if strip(h.group(1)).strip() not in SKIP_H]
    sec = next((h for h in main if "what this means" in strip(h.group(1)).lower()), main[-1] if main else None)
    if sec and 'class="ac"' not in b:
        nxt = next((h.start() for h in hs if h.start() > sec.start()), len(b))
        part = b[sec.end():nxt]
        um = re.search(r'<ul class="art-list">(.*?)</ul>', part, re.S)
        if um:
            items = re.findall(r'<li>\s*<strong>(.*?)</strong>\s*(.*?)</li>', um.group(1), re.S)
            if items and len(items) == um.group(1).count("<li>"):
                ac = '<div class="ac"><p class="ac-t">Priorities</p>' + "".join(f'<div class="ai"><b>{h.strip().rstrip(".:")}</b><span>{t.strip()}</span></div>' for h, t in items) + "</div>"
                part = part[:um.start()] + ac + part[um.end():]
                b = b[:sec.end()] + part + b[nxt:]
    # 3. trend reports: numbered main sections
    if st == "trend":
        n = [0]
        def num(m):
            txt = m.group(2)
            if strip(txt).strip() in SKIP_H or "h2n" in m.group(1): return m.group(0)
            n[0] += 1; txt = re.sub(r"^\s*\d+\.\s*", "", txt)
            return f'<h2 class="{m.group(1)} h2n"><span class="nn">{n[0]:02d}</span>{txt}</h2>'
        b = re.sub(r'<h2 class="(art-h2[^"]*)">(.*?)</h2>', num, b)
    # 4. data stories: number the exhibits
    if st == "data":
        n = [0]
        def ex(m):
            n[0] += 1; return m.group(0) + f'<p class="ex-n">Exhibit {n[0]}</p>'
        b = re.sub(r'<figure class="ig"[^>]*>', ex, b)
    return b

# ---- article pages (site root) ----
for p in posts:
    rel = [r for r in posts if r is not p and r["cat"] == p["cat"]][:3]
    rel += [r for r in posts if r is not p and r not in rel][: 3 - len(rel)]
    url, img = f"/{p['slug']}.html", f"{SITE}/og/{p['slug']}.png"
    art = {"@context": "https://schema.org", "@graph": [
        {"@type": "BlogPosting", "headline": p["title"][:110], "description": p["desc"], "image": img,
         "datePublished": p["date"], "dateModified": p.get("updated") or p["date"],
         "articleSection": p["cat"], "inLanguage": "en", "wordCount": len(strip(p["body"]).split()),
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
    st = p.get("style") or POST_STYLE.get(p["slug"]); fmt = f'<span class="fmt">{STYLES[st]}</span>' if st in STYLES else ""
    body = present(p["body"], st)
    if st in ("trend", "explainer", "tracker", "data"):
        heads = []
        def _id(m):
            txt = strip(m.group(2)).strip()
            if txt in ("Frequently Asked Questions", "Sources"): return m.group(0)
            hid = "s-" + re.sub(r"[^a-z0-9]+", "-", txt.lower()).strip("-")[:50]; heads.append((hid, txt))
            return f'<h2 class="{m.group(1)}" id="{hid}">{m.group(2)}</h2>'
        body = re.sub(r'<h2 class="(art-h2[^"]*)">(.*?)</h2>', _id, body)
        if len(heads) >= 3:
            toc = '<details class="toc" open><summary>Contents</summary><ol>' + "".join(f'<li><a href="#{a}">{html.escape(b)}</a></li>' for a, b in heads) + "</ol></details>"
            body = body.replace('<div class="art-divider"></div>', '<div class="art-divider"></div>' + toc, 1)
    page += nav("blog") + f'''<div class="progress" aria-hidden="true"></div><header class="art-head{" st-" + st if st else ""}"><a class="back" href="index.html">← All Insights</a><div class="eyebrow">{p["cat"]}{fmt}</div>
<h1>{p["title"]}</h1><div class="meta">{p["mins"]} min read · {pretty(p["date"])}{upd} · RegalWeise Consulting</div></header>
<article class="art-body{" st-" + st if st else ""}">{body}</article>
<section class="related"><h3>Keep Reading</h3><div class="grid">{"".join(card(r) for r in rel)}</div></section>
{band()}{footer()}<script>(function(){{var b=document.querySelector('.progress');addEventListener('scroll',function(){{var h=document.documentElement;b.style.width=(h.scrollTop/(h.scrollHeight-h.clientHeight)*100)+'%'}},{{passive:true}})}})();</script></body></html>'''
    open(f"{p['slug']}.html", "w", encoding="utf-8").write(page)

# ---- service and industry landing pages (content lives in consulting.html's SERVICES / INDUSTRIES) ----
import subprocess, shutil
DATA = "consulting_data.json"
if shutil.which("node"):
    subprocess.run(["node", "extract_consulting.js", "_consulting.html", DATA], check=True)
CD = json.load(open(DATA, encoding="utf-8"))
SVC_SLUG = {"sv_bian": "banking-architecture-bian-consulting", "sv_pay": "payments-transformation-iso-20022-consulting",
  "sv_data": "data-governance-consulting-banks", "sv_credit": "credit-risk-consulting", "sv_market": "market-risk-treasury-consulting",
  "sv_alm": "asset-liability-management-alm-consulting", "sv_finance": "finance-transformation-consulting-banks",
  "sv_auto": "hyperautomation-intelligent-operations-banking", "sv_capital": "capital-markets-front-to-back-transformation",
  "sv_kyc": "kyc-aml-onboarding-consulting", "sv_ai": "agentic-ai-banking-consulting"}
SVC_SEO = {"sv_bian": "BIAN Consulting & Banking Architecture", "sv_pay": "Payments & ISO 20022 Consulting for Banks",
  "sv_data": "Data Governance Consulting for Banks", "sv_credit": "Credit Risk Consulting: Basel, IFRS 9, LOS",
  "sv_market": "Market Risk & Treasury Consulting", "sv_alm": "ALM Consulting: Liquidity, FTP & IRRBB",
  "sv_finance": "Finance Transformation Consulting for Banks", "sv_auto": "Hyperautomation & RPA Consulting for Banks",
  "sv_capital": "Capital Markets Front-to-Back Consulting", "sv_kyc": "KYC, Onboarding & AML Consulting",
  "sv_ai": "Agentic AI Consulting for Banks"}
SVC_POSTS = {"sv_bian": ["bian-first-architecture", "agentic-ai-banking-scale", "iso-20022-deadline"],
  "sv_pay": ["qatar-open-banking-regulation-qcb-platform-what-banks-need-to-know", "what-is-duitnow-malaysia-real-time-payments-explained", "uae-cheque-decline-electronic-transfers-uaefts-data", "bnm-rmit-explained-risk-management-in-technology-malaysia", "rba-payments-review-priorities-debit-amex-apple-pay", "uae-post-quantum-cryptography-banks-cbuae", "malaysia-cyber-alert-rm10000-transfer-cap-what-banks-should-learn", "project-nexus-explained-instant-cross-border-payments", "bank-of-england-systemic-stablecoin-rules", "iso-20022-deadline", "stablecoins-banks-position", "cbdc-india-digital-rupee"],
  "sv_data": ["eba-supervisory-reporting-overhaul-53-percent-fewer-data-points", "ifrs9-audit-readiness", "bian-first-architecture", "next-gen-kyc-ai-onboarding"],
  "sv_credit": ["bnm-personal-financing-rules-1-january-2027-flat-rate-ban-malaysia", "apra-2026-bank-stress-test-results-cet1-cyber-scenario", "ifrs9-audit-readiness", "agentic-ai-banking-scale", "next-gen-kyc-ai-onboarding"],
  "sv_market": ["eu-frtb-market-risk-rules-apply-1-january-2027-multiplier", "dlt-capital-markets-production", "irrbb-explained-eve-nii-outlier-tests", "tokenized-deposits-vs-stablecoins", "stablecoins-banks-position"],
  "sv_alm": ["australia-at1-phase-out-1-january-2027-what-changes-for-banks", "irrbb-explained-eve-nii-outlier-tests", "tokenized-deposits-vs-stablecoins", "stablecoins-banks-position", "ifrs9-audit-readiness"],
  "sv_finance": ["ifrs9-audit-readiness", "servicenow-agentic-ai-enterprise", "agentic-ai-banking-scale"],
  "sv_auto": ["servicenow-ai-agents-banking-use-cases", "servicenow-agentic-ai-enterprise", "agentic-ai-banking-scale"],
  "sv_capital": ["digital-euro-agreement-what-banks-need-to-know", "mas-tokenised-deposits-guide-singapore-what-banks-need-to-know", "stripe-bridge-national-trust-bank-occ-approval", "stablecoin-regulation-compared", "banque-de-france-euroclear-tokenised-commercial-paper", "dlt-capital-markets-production", "tokenized-real-world-assets", "digital-asset-custody-institutions"],
  "sv_kyc": ["sama-banking-products-services-governance-framework-saudi-banks", "mas-aml-penalties-six-payment-institutions-singapore-psn01", "australia-aml-ctf-reforms-explained-what-banks-must-do", "fatf-us-mutual-evaluation-2026-what-banks-should-do", "next-gen-kyc-ai-onboarding", "aml-digital-assets-travel-rule", "agentic-ai-banking-scale"],
  "sv_ai": ["hkma-agentic-ai-governance-discussion-paper-material-ai-agent-registry", "nydfs-agentic-ai-request-for-information-banks", "bank-of-england-ai-consortium-report-agentic-ai-failure-mechanisms", "ai-powered-cyber-attacks-banks-regulators-us-malaysia-india", "hsbc-bars-third-party-ai-agents-what-banks-should-learn", "ai-rules-for-banks-2027-tracker-fsb-mas-hkma-eu-fdic", "occ-ai-supervisory-framework-generative-agentic-ai-banks", "emirates-nbd-agentic-commerce-ai-shopping-agents", "agentic-ai-banking-scale", "servicenow-agentic-ai-enterprise", "servicenow-ai-agents-banking-use-cases"]}
IND_SLUG = {k: {"payments": "payments-cards", "lending": "lending-nbfc", "shared": "financial-shared-services",
  "treasury": "treasury-operations", "wealth": "wealth-management", "capital": "capital-markets",
  "investment": "investment-banking", "corporate": "corporate-banking", "retail": "retail-banking",
  "digital": "digital-banking", "fintech": "fintech", "insurance": "insurance"}[k] + "-consulting" for k in CD["industries"]}
IND_SVC = {"retail": ["sv_bian", "sv_kyc", "sv_auto", "sv_ai"], "corporate": ["sv_pay", "sv_credit", "sv_alm", "sv_kyc"],
  "investment": ["sv_capital", "sv_market", "sv_kyc", "sv_data"], "digital": ["sv_bian", "sv_kyc", "sv_ai", "sv_data"],
  "fintech": ["sv_pay", "sv_kyc", "sv_bian", "sv_ai"], "payments": ["sv_pay", "sv_kyc", "sv_bian", "sv_auto"],
  "insurance": ["sv_data", "sv_finance", "sv_auto", "sv_ai"], "lending": ["sv_credit", "sv_kyc", "sv_auto", "sv_data"],
  "capital": ["sv_capital", "sv_market", "sv_data", "sv_auto"], "treasury": ["sv_alm", "sv_market", "sv_finance", "sv_pay"],
  "wealth": ["sv_kyc", "sv_data", "sv_ai", "sv_capital"], "shared": ["sv_auto", "sv_finance", "sv_ai", "sv_data"]}
IND_POSTS = {"retail": ["next-gen-kyc-ai-onboarding", "agentic-ai-banking-scale", "bian-first-architecture"],
  "corporate": ["stablecoins-banks-position", "tokenized-deposits-vs-stablecoins", "iso-20022-deadline"],
  "investment": ["dlt-capital-markets-production", "tokenized-real-world-assets", "digital-asset-custody-institutions"],
  "digital": ["bian-first-architecture", "next-gen-kyc-ai-onboarding", "agentic-ai-banking-scale"],
  "fintech": ["stablecoin-regulation-compared", "cbdc-india-digital-rupee", "aml-digital-assets-travel-rule"],
  "payments": ["iso-20022-deadline", "cbdc-india-digital-rupee", "stablecoins-banks-position"],
  "insurance": ["agentic-ai-banking-scale", "servicenow-agentic-ai-enterprise", "ifrs9-audit-readiness"],
  "lending": ["ifrs9-audit-readiness", "next-gen-kyc-ai-onboarding", "agentic-ai-banking-scale"],
  "capital": ["dlt-capital-markets-production", "tokenized-real-world-assets", "digital-asset-custody-institutions"],
  "treasury": ["tokenized-deposits-vs-stablecoins", "stablecoins-banks-position", "dlt-capital-markets-production"],
  "wealth": ["tokenized-real-world-assets", "digital-asset-custody-institutions", "aml-digital-assets-travel-rule"],
  "shared": ["servicenow-ai-agents-banking-use-cases", "servicenow-agentic-ai-enterprise", "agentic-ai-banking-scale"]}
BY_SLUG = {p["slug"]: p for p in posts}
SVC_OF_POST = {}
for k, sl in SVC_POSTS.items():
    for s_ in sl: SVC_OF_POST.setdefault(s_, k)

def clip(t, n=155):
    t = re.sub(r"\s+", " ", strip(t)).strip()
    return t if len(t) <= n else t[:n - 1].rsplit(" ", 1)[0].rstrip(",;:—-") + "…"

def sub_nav(prefix):
    return nav("").replace('href="', f'href="{prefix}').replace(f'href="{prefix}http', 'href="http').replace('src="', f'src="{prefix}')

def redirect_stub():
    return (f'<!DOCTYPE html><html lang="en"><head><meta charset="UTF-8"><title>Moved | RegalWeise Insights</title>'
            f'<meta name="robots" content="noindex"><link rel="canonical" href="{SITE}/"><meta http-equiv="refresh" content="0; url=/">'
            f'</head><body><p>This page has moved. <a href="/">Go to RegalWeise Insights</a>.</p></body></html>')

def sub_page(kind, key, d, url, seo_title, related_svc, post_slugs, faqs):
    pre = "../"
    img = f"{SITE}/og/{kind}-{key}.png"
    try:
        if not os.path.exists(f"og/{kind}-{key}.png") or os.environ.get("OG_REBUILD"):
            draw(f"og/{kind}-{key}.png", d["title"], "Consulting services" if kind == "svc" else "Industry focus")
    except Exception as e: print("og:", e)
    desc = clip(d["sub"])
    hub = ("Services", f"{SITE}/consulting.html#services") if kind == "svc" else ("Industries", f"{SITE}/consulting.html#industries")
    graph = [{"@type": "Service", "name": d["title"], "serviceType": d["title"], "description": strip(d["sub"]).strip(),
              "provider": {"@id": f"{SITE}/#org"}, "areaServed": ["Middle East", "North Africa", "United States", "United Kingdom", "European Union", "Southeast Asia", "Australia", "India"], "url": f"{SITE}{url}", "image": img},
             ORG,
             {"@type": "BreadcrumbList", "itemListElement": [
               {"@type": "ListItem", "position": 1, "name": "Consulting", "item": f"{SITE}/consulting.html"},
               {"@type": "ListItem", "position": 2, "name": hub[0], "item": hub[1]},
               {"@type": "ListItem", "position": 3, "name": d["title"], "item": f"{SITE}{url}"}]},
             {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": strip(a).strip()}} for q, a in faqs]}]
    page = head(seo_title + " | RegalWeise", desc, url, img, extra=ld({"@context": "https://schema.org", "@graph": graph}))
    page = page.replace('href="favicon.svg"', f'href="{pre}favicon.svg"').replace('href="favicon.png"', f'href="{pre}favicon.png"').replace('href="site.css"', f'href="{pre}site.css"')
    tags = "".join(f"<span>{html.escape(t)}</span>" for t in (d.get("tags") or d.get("services") or []))
    outs = "".join(f'<div class="outcome"><b>{o["icon"]}</b>{html.escape(o["text"])}</div>' for o in d["outcomes"])
    relhead = "Industries we serve" if kind == "svc" else "Relevant services"
    rel = "".join(f'<a href="{pre}{a}">{html.escape(b)}</a>' for a, b in related_svc)
    faq_html = "".join(f'<h3 class="faq-q">{html.escape(q)}</h3><p class="faq-a">{a}</p>' for q, a in faqs)
    cards = "".join(card(BY_SLUG[s_]).replace('href="', f'href="{pre}') for s_ in post_slugs if s_ in BY_SLUG)
    page += sub_nav(pre) + f'''<header class="art-head"><div class="crumbs"><a href="{pre}consulting.html">Consulting</a> / <a href="{pre}consulting.html#{"services" if kind == "svc" else "industries"}">{hub[0]}</a></div>
<div class="eyebrow">{html.escape(d.get("cat") or "Industry Focus")}</div><h1>{html.escape(d["title"])}</h1><p class="art-sub" style="color:rgba(255,255,255,.7);max-width:760px;margin-top:16px;line-height:1.8">{html.escape(strip(d["sub"]).strip())}</p></header>
<article class="art-body">{d["body"]}
<h2 class="svc-h2">{"Capabilities" if kind == "svc" else "Services for this sector"}</h2><div class="tagrow">{tags}</div>
<h2 class="svc-h2">Outcomes we work towards</h2><div class="outcomes">{outs}</div>
<h2 class="svc-h2">{relhead}</h2><div class="tagrow">{rel}</div>
<h2 class="svc-h2">Frequently asked questions</h2>{faq_html}
<div class="cta-inline">Available as an <a href="{pre}consulting.html#engagements">expert review, advisory sprint or ongoing programme support</a>. Discuss your {html.escape(d["title"])} priorities: <a href="{pre}consulting.html#contact">send an enquiry</a> or <a href="{WA}" target="_blank" rel="noopener">message on WhatsApp</a>.</div></article>
<section class="related"><h3>Related insights</h3><div class="grid">{cards}</div></section>
{band().replace('href="', f'href="{pre}')}{footer().replace('href="', f'href="{pre}')}</body></html>'''
    os.makedirs(os.path.dirname(url.lstrip("/")), exist_ok=True)
    if not CONSULTING: page = redirect_stub()
    open(url.lstrip("/"), "w", encoding="utf-8").write(page)

def andjoin(xs):
    xs = list(xs); return xs[0] if len(xs) == 1 else ", ".join(xs[:-1]) + " and " + xs[-1]
IND_SEO = {"retail": "Retail Banking Consulting", "corporate": "Corporate Banking Consulting", "investment": "Investment Banking Consulting",
  "digital": "Digital Banking Consulting", "fintech": "Fintech Consulting: Payments, KYC, Compliance", "payments": "Payments & Cards Consulting",
  "insurance": "Insurance Transformation Consulting", "lending": "Lending & NBFC Consulting", "capital": "Capital Markets Consulting",
  "treasury": "Treasury Operations Consulting", "wealth": "Wealth Management Consulting", "shared": "Financial Shared Services Consulting"}

def delivers(body):
    return [strip(x).strip().rstrip(":") for x in re.findall(r"<strong>(.*?)</strong>", body)][:6]

ind_of_svc = {k: [i for i, v in IND_SVC.items() if k in v] for k in SVC_SLUG}
sub_urls = []
for k, d in CD["services"].items():
    url = f"/services/{SVC_SLUG[k]}.html"; sub_urls.append(url)
    dl = delivers(d["body"])
    faqs = [(f"What does RegalWeise's {d['title']} service include?",
             "The engagement covers " + andjoin(dl) + ". Each piece can be taken on its own or as one programme." if dl else strip(d["sub"])),
            (f"What outcomes can a bank expect from {d['title'].lower()}?", "; ".join(o["text"] for o in d["outcomes"]) + "."),
            ("Which kinds of institutions do you work with on this?",
             "We apply this service across " + andjoin(CD["industries"][i]["title"] for i in ind_of_svc[k]) + ", for clients across the Middle East, the UK, Europe, the US and Southeast Asia.")]
    rel = [(f"industries/{IND_SLUG[i]}.html", CD["industries"][i]["title"]) for i in ind_of_svc[k]]
    sub_page("svc", k, d, url, SVC_SEO[k], rel, SVC_POSTS[k], faqs)
for k, d in CD["industries"].items():
    url = f"/industries/{IND_SLUG[k]}.html"; sub_urls.append(url)
    dl = delivers(d["body"])
    faqs = [(f"How does RegalWeise support {d['title'].lower()}?",
             "Our work in this sector focuses on " + andjoin(dl) + "." if dl else strip(d["sub"])),
            (f"Which consulting services are most relevant for {d['title'].lower()}?",
             "Most engagements draw on " + andjoin(CD["services"][x]["title"] for x in IND_SVC[k]) + "."),
            ("What results do these programmes aim for?", "; ".join(o["text"] for o in d["outcomes"]) + ".")]
    rel = [(f"services/{SVC_SLUG[x]}.html", CD["services"][x]["title"]) for x in IND_SVC[k]]
    sub_page("ind", k, d, url, IND_SEO[k], rel, IND_POSTS[k], faqs)

# (per-post call-to-action boxes are added in the business-development section below)

# blog home: crawlable links to every service and industry page
_links = "".join(f'<a href="services/{SVC_SLUG[k]}.html">{html.escape(d["title"])}</a>' for k, d in CD["services"].items())
_ilinks = "".join(f'<a href="industries/{IND_SLUG[k]}.html">{html.escape(d["title"])}</a>' for k, d in CD["industries"].items())
_home = open("index.html", encoding="utf-8").read()
_sec = (f'<section class="wrap" style="padding-bottom:50px"><div class="eyebrow">RegalWeise Consulting</div>'
        f'<h2 style="font-family:Cormorant Garamond,serif;font-size:2rem;margin-bottom:12px">Consulting services</h2><div class="tagrow">{_links}</div>'
        f'<h2 style="font-family:Cormorant Garamond,serif;font-size:2rem;margin:26px 0 12px">Industries we serve</h2><div class="tagrow">{_ilinks}</div></section>')
if CONSULTING:
    open("index.html", "w", encoding="utf-8").write(_home.replace("</main>", "</main>" + _sec, 1))
    shutil.copyfile("_consulting.html", "consulting.html")  # the consulting page is kept in _consulting.html (not served while hidden)
else: open("consulting.html", "w", encoding="utf-8").write(redirect_stub())

# ---- 404 page ----
nf = head("Page not found | RegalWeise", ("The page you were looking for has moved. Browse RegalWeise insights and consulting services." if CONSULTING else "The page you were looking for has moved. Browse the latest RegalWeise insights."), "/404.html", f"{SITE}/og/default.png")
nf = nf.replace('<meta name="robots" content="index, follow, max-image-preview:large">', '<meta name="robots" content="noindex">')
nf = nf.replace('href="site.css"', 'href="/site.css"').replace('href="favicon.svg"', 'href="/favicon.svg"').replace('href="favicon.png"', 'href="/favicon.png"')
nf += sub_nav("/") + '''<header class="hero"><div class="eyebrow">404</div><h1>This page has <em>moved</em></h1>
<p>''' + ('Try the latest insights or our consulting services.' if CONSULTING else 'Try the latest insights below.') + '''</p></header><main class="wrap"><div class="grid">''' + "".join(card(p_).replace('href="', 'href="/') for p_ in posts[:3]) + '''</div></main>''' + band().replace('href="', 'href="/') + footer().replace('href="', 'href="/') + "</body></html>"
open("404.html", "w", encoding="utf-8").write(nf)

# ---- business development: call-to-action boxes, checklists, market pages, self-check (content in growth.py) ----
from urllib.parse import quote
growth_urls = []

def og_img(name, title, label):
    f = f"og/{name}.png"
    try:
        if not os.path.exists(f) or os.environ.get("OG_REBUILD"): draw(f, title, label)
        return f"{SITE}/{f}"
    except Exception as e:
        print("og:", e); return f"{SITE}/og/default.png"

def crumbs(*items):
    return {"@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": i, "name": n, "item": f"{SITE}{u}"} for i, (n, u) in enumerate(items, 1)]}

def fix(h, pre):  # make root-relative links work from a sub-folder
    return h.replace('href="', f'href="{pre}').replace(f'href="{pre}http', 'href="http').replace(f'href="{pre}mailto:', 'href="mailto:').replace(f'href="{pre}#', 'href="#').replace('src="', f'src="{pre}')

def page_in(active, title, desc, url, img, graph, body):
    pre = "../" * url.strip("/").count("/")
    pg = head(title + " | RegalWeise", desc, url, img, extra=ld({"@context": "https://schema.org", "@graph": [ORG] + graph}))
    pg = pg.replace('href="favicon.svg"', f'href="{pre}favicon.svg"').replace('href="favicon.png"', f'href="{pre}favicon.png"').replace('href="site.css"', f'href="{pre}site.css"')
    pg += fix(nav(active), pre) + body + fix(band(), pre) + fix(footer(), pre) + "</body></html>"
    os.makedirs(os.path.dirname(url.lstrip("/")) or ".", exist_ok=True)
    open(url.lstrip("/"), "w", encoding="utf-8").write(pg); growth_urls.append(url)

def checklist_for(slug, svc):
    for k, c in G.CHECKLISTS.items():
        if slug in c["posts"]: return k
    for k, c in G.CHECKLISTS.items():
        if svc in c["svcs"]: return k
    return None

def cta_box(svc, subject, pre="", checklist=None, headline=None):
    h, t = G.SVC_CTA.get(svc, G.GENERIC_CTA)
    h = headline or h
    more = []
    if svc: more.append(f'Related service: <a href="{pre}' + (f'services/{SVC_SLUG[svc]}.html' if CONSULTING else f'consulting.html#{svc}') + f'">{html.escape(CD["services"][svc]["title"])}</a>')
    if checklist: more.append(f'Free checklist: <a href="{pre}checklists/{checklist}.html">{html.escape(G.CHECKLISTS[checklist]["short"])}</a>')
    contact = f"{pre}consulting.html#contact"
    mail = f"mailto:{G.CONTACT_EMAIL}?subject=" + quote("Enquiry: " + subject)
    return (f'<aside class="cta-box"><div class="eyebrow">Work with RegalWeise</div><h3>{html.escape(h)}</h3><p>{html.escape(t)}</p>'
            f'<div class="cta-btns"><a class="btn" href="{contact}">Discuss with our team</a><a class="btn ghost" href="{mail}">Email us</a>'
            f'<a class="btn ghost" href="{WA}" target="_blank" rel="noopener">WhatsApp</a></div>'
            + (f'<p class="cta-more">{" · ".join(more)}</p>' if more else "") + "</aside>")

def leader_q(slug, svc):
    vs = G.LEADER_VIEW_POST.get(slug) or G.LEADER_VIEW.get(svc)
    if not vs: return ""
    order = ["CEO", "CTO", "CDO", "CISO", "Chief AI Officer", "Head of Product", "BFSI Practice Head"]
    vs = sorted(vs, key=lambda x: order.index(x[0]) if x[0] in order else len(order))
    items = "".join(f'<li><b>{html.escape(r)}</b><span>{html.escape(v)}</span></li>' for r, v in vs)
    return (f'<section class="lq" aria-label="What it means for technology leaders"><div class="eyebrow">Our view</div>'
            f'<h3>What it means for technology leaders</h3><ul class="lq-l">{items}</ul>'
            f'<p class="lq-cta"><a href="consulting.html#contact">Want to discuss what it means for your firm? Talk to us →</a></p></section>')

# 1. a call-to-action box in every post, after "What this means for banks" (before the FAQs), or at the end
FAQ_H = '<h2 class="art-h2">Frequently Asked Questions</h2>'
for p_ in posts:
    f = f"{p_['slug']}.html"; t = open(f, encoding="utf-8").read()
    svc = SVC_OF_POST.get(p_["slug"])
    box = leader_q(p_["slug"], svc) + cta_box(svc, p_["title"], checklist=checklist_for(p_["slug"], svc))
    t = t.replace(FAQ_H, box + FAQ_H, 1) if FAQ_H in t else t.replace("</article>", box + "</article>", 1)
    open(f, "w", encoding="utf-8").write(t)

def _ig_tl(title, items):
    return (f'<figure class="ig" role="group" aria-label="{html.escape(title)}"><p class="ig-title">{html.escape(title)}</p><ol class="ig-tl">'
            + "".join(f'<li class="{(it[2] if len(it) > 2 else "")}"><b>{html.escape(it[0])}</b><span>{html.escape(it[1])}</span></li>' for it in items) + "</ol></figure>")

def tile(href, icon, label, title, text):
    return f'<a class="res-tile" href="{href}"><span class="res-ic">{icon}</span><span class="cat">{label}</span><b>{html.escape(title)}</b><span>{html.escape(text)}</span></a>'

# 2. free checklists
for k, c in G.CHECKLISTS.items():
    url = f"/checklists/{k}.html"; img = og_img(f"chk-{k}", c["title"], "Free checklist")
    n = c["total"]; hidden = sum(h for _, _, h in c["groups"]); shown = n - hidden
    groups = "".join(f'<h2 class="art-h2">{html.escape(g)}</h2><ul class="chk">' + "".join(f'<li><label><input type="checkbox"><span>{html.escape(i)}</span></label></li>' for i in items)
                     + (f'<li class="chk-lock"><span>🔒 {h} {"more " if items else ""}check{"s" if h > 1 else ""} in the full checklist</span></li>' if h else "") + "</ul>" for g, items, h in c["groups"])
    req_body = quote(f"Please send me the full version of the RegalWeise checklist: {c['title']}.\n\nName:\nCompany:\nRole:\nMarket:\n")
    gate = (f'<aside class="chk-gate"><div class="eyebrow">Full checklist</div><h3>Get all {n} checks</h3>'
            f'<p>This page shows {shown} of {n} checks. The full checklist includes the remaining {hidden} checkpoints, with the references and evidence a supervisor or bank client will expect. Tell us who you are and we will send it to you.</p>'
            f'<div class="cta-btns"><a class="btn" href="mailto:{G.CONTACT_EMAIL}?subject={quote("Full checklist request: " + c["title"])}&body={req_body}">Request the full checklist</a>'
            f'<a class="btn ghost" href="{WA}" target="_blank" rel="noopener">WhatsApp</a></div></aside>') if hidden else ""
    reads = "".join(fix(card(BY_SLUG[s_]), "../") for s_ in c["posts"][:3] if s_ in BY_SLUG)
    body = (f'<header class="art-head"><a class="back" href="index.html">← All checklists</a><div class="eyebrow">Free checklist</div><h1>{html.escape(c["title"])}</h1>'
            f'<div class="meta">{shown} of {n} checks shown · {html.escape(c.get("cat", ""))} · RegalWeise Consulting</div></header>'
            f'<article class="art-body"><p class="art-lead">{html.escape(c["intro"])}</p>'
            f'<div class="chk-tip"><span>Tick each item you can evidence today. This free version shows the starting checks in each area; the full checklist is available on request.</span><button type="button" class="chk-print" onclick="window.print()">Print or save as PDF</button></div>'
            + (fix(_ig_tl("Key dates", c["dates"]), "") if c.get("dates") else "")
            + f'{groups}<p class="chk-score" aria-live="polite">0 of {shown} checks ticked</p>' + gate
            + (f'<p class="chk-note">{html.escape(c["note"])} Last checked: {G.CHECKED}. This checklist is general information, not legal advice.</p>' if c.get("note") else "")
            + ('<h2 class="art-h2">Sources</h2>' + '<ul class="art-sources">' + "".join(f'<li><a href="{u}" target="_blank" rel="noopener">{html.escape(nm)}</a></li>' for nm, u in c["sources"]) + "</ul>" if c.get("sources") else "")
            + cta_box(c["svcs"][0], c["title"], "../", headline="Want a second opinion on your gaps?")
            + f'</article><section class="related"><h3>Related insights</h3><div class="grid">{reads}</div></section>'
            "<script>(function(){var b=document.querySelectorAll('.chk input'),s=document.querySelector('.chk-score');function u(){var n=0;b.forEach(function(x){if(x.checked)n++});s.textContent=n+' of '+b.length+' checks ticked'}b.forEach(function(x){x.onchange=u})})();</script>")
    page_in("res", c["title"], c["intro"][:155].rsplit(" ", 1)[0] + "…" if len(c["intro"]) > 155 else c["intro"], url, img,
            [{"@type": "WebPage", "name": c["title"], "description": c["intro"], "url": f"{SITE}{url}", "publisher": {"@id": f"{SITE}/#org"}},
             crumbs(("Resources", "/checklists/index.html"), (c["title"], url))], body)

CHK_ICON = {"AI regulation by market": "⚖️", "AI governance and risk": "🤖", "Payments, risk and digital assets": "✅"}
def res_groups():
    out = ""
    for grp in G.CHECKLIST_GROUPS:
        tiles = "".join(tile(f"checklists/{k}.html", CHK_ICON.get(grp, "✅"), "Free checklist", c["title"], c["intro"].split(". ")[0] + ".")
                        for k, c in G.CHECKLISTS.items() if c.get("cat") == grp)
        if grp == "Payments, risk and digital assets":
            tiles = tile("self-check/stablecoin-readiness.html", "🧭", "Self-check", G.SELF_CHECK["title"], "Ten questions, an instant score and next steps.") + tiles
        out += f'<h2 class="sec-h res-h">{html.escape(grp)}</h2><div class="res-grid">{tiles}</div>'
    return out
res_tiles = res_groups()
page_in("res", "Free Checklists for Banks: AI, Agentic AI, Payments and Risk", "Free, printable checklists for banks: AI rules in the EU, US, UAE, Singapore and Malaysia, agentic AI, AI GRC, AI model risk, payments and risk.",
        "/checklists/index.html", f"{SITE}/og/default.png",
        [{"@type": "CollectionPage", "name": "Free checklists and tools for banks", "url": f"{SITE}/checklists/index.html"}, crumbs(("Resources", "/checklists/index.html"))],
        '<header class="hero"><div class="eyebrow">Free resources</div><h1>Checklists and tools <em>for banks</em></h1><p>Practical, printable checklists on AI regulation, agentic AI, AI governance, payments and risk, plus a quick self-check. Free to use and share with your team.</p></header>'
        f'<main class="wrap res-page">{fix(res_tiles, "../")}</main>')

# 3. stablecoin readiness self-check
sc = G.SELF_CHECK
url = f"/self-check/{sc['slug']}.html"
qs = "".join(f'<fieldset class="sc-q"><legend><i>{i}</i>{html.escape(q)}</legend>' + "".join(
      f'<label><input type="radio" name="q{i}" value="{v}" required><span>{l}</span></label>' for l, v in (("Yes", 2), ("Partly", 1), ("No", 0))) + "</fieldset>"
      for i, q in enumerate(sc["questions"], 1))
bands_js = json.dumps([[a, b, h, t] for a, b, h, t in sc["bands"]])
body = (f'<header class="art-head"><a class="back" href="../checklists/index.html">← All resources</a><div class="eyebrow">Self-check</div><h1>{html.escape(sc["title"])}</h1>'
        f'<div class="meta">10 questions · About 2 minutes · Nothing is stored</div></header>'
        f'<article class="art-body"><p class="art-lead">{html.escape(sc["intro"])}</p><form class="sc" onsubmit="return rwScore(this)">{qs}'
        '<button class="btn" type="submit">See my score</button></form>'
        '<div class="sc-result" hidden aria-live="polite"><div class="eyebrow">Your result</div><p class="sc-big"></p><h3 class="sc-band"></h3><p class="sc-text"></p>'
        f'<div class="cta-btns"><a class="btn sc-mail" href="mailto:{G.CONTACT_EMAIL}">Discuss my results</a><a class="btn ghost sc-wa" href="{WA}" target="_blank" rel="noopener">WhatsApp</a>'
        f'<a class="btn ghost" href="../checklists/{sc["checklist"]}.html">Get the full checklist</a></div></div>'
        + cta_box("sv_capital", sc["title"], "../", checklist=sc["checklist"])
        + "</article><script>var RWB=" + bands_js + ";function rwScore(f){var s=0;for(var i=1;i<=10;i++){s+=+f['q'+i].value}"
        "var b=RWB.filter(function(x){return s>=x[0]&&s<=x[1]})[0],r=document.querySelector('.sc-result');"
        "r.querySelector('.sc-big').textContent=s+' / 20';r.querySelector('.sc-band').textContent=b[2];r.querySelector('.sc-text').textContent=b[3];"
        "var m='Hello RegalWeise, my bank scored '+s+'/20 ('+b[2]+') on your stablecoin readiness self-check. I would like to discuss next steps.';"
        f"r.querySelector('.sc-mail').href='mailto:{G.CONTACT_EMAIL}?subject='+encodeURIComponent('Stablecoin readiness results')+'&body='+encodeURIComponent(m);"
        f"r.querySelector('.sc-wa').href='{WA}?text='+encodeURIComponent(m);r.hidden=false;r.scrollIntoView({{behavior:'smooth'}});return false}}</script>")
page_in("res", sc["seo"], sc["desc"], url, og_img("self-check-" + sc["slug"], sc["title"], "Self-check"),
        [{"@type": "WebPage", "name": sc["title"], "description": sc["desc"], "url": f"{SITE}{url}", "publisher": {"@id": f"{SITE}/#org"}},
         crumbs(("Resources", "/checklists/index.html"), (sc["title"], url))], body)

# 4. priority-market pages
def mentions(p, kws):
    t = strip(p["body"]) + " " + p["title"]
    return sum(len(re.findall(r"\b" + re.escape(k) + r"\b", t)) for k in kws)
mkt_tiles = ""
for k, m in G.MARKETS.items():
    url = f"/markets/{k}.html"; name = m["name"]; Name = name[0].upper() + name[1:]
    mp = [p_ for p_ in posts if mentions(p_, m["keywords"]) >= 2][:9]
    cards = "".join(fix(card(p_), "../") for p_ in mp)
    regs = "".join(f"<li>{html.escape(r)}</li>" for r in m["regulators"])
    svcs = "".join(f'<li><a href="../services/{SVC_SLUG[x]}.html"><b>{html.escape(CD["services"][x]["title"])}</b></a><span>{html.escape(G.SVC_CTA[x][1])}</span></li>' if CONSULTING else
                   f'<li><a href="../consulting.html#{x}"><b>{html.escape(CD["services"][x]["title"])}</b></a><span>{html.escape(G.SVC_CTA[x][1])}</span></li>' for x in m["svcs"])
    desc = f"Banking analysis for {name}: regulation, payments, digital assets, risk and AI, with the regulators we follow and our domain expertise."
    body = (f'<header class="hero"><div class="eyebrow">Market focus {m["emoji"]}</div><h1>Banking insights for <em>{html.escape(name)}</em></h1><p>{html.escape(m["intro"])}</p></header>'
            f'<main class="wrap mkt"><h2 class="sec-h">Latest analysis on {html.escape(name)}</h2><div class="grid">{cards}</div>'
            f'<div class="mkt-cols"><div><h2 class="sec-h">Regulators we follow</h2><ul class="art-list">{regs}</ul></div>'
            f'<div><h2 class="sec-h">Our expertise for {html.escape(name)}</h2><ul class="mkt-svcs">{svcs}</ul></div></div>'
            + "".join(f'<a class="mkt-chk" href="../checklists/{ck}.html"><span>⚖️ Free checklist</span><b>{html.escape(cc["title"])}</b></a>' for ck, cc in G.CHECKLISTS.items() if cc.get("market") == k)
            + cta_box(m["svcs"][0], f"{Name} priorities", "../", headline=f"Working on a priority in {name}?") + "</main>")
    page_in("markets", m["seo"], desc, url, og_img(f"mkt-{k}", f"Banking Insights for {Name}", "Market focus"),
            [{"@type": "CollectionPage", "name": m["seo"], "description": desc, "url": f"{SITE}{url}", "about": {"@type": "Place", "name": Name.replace("The ", "")},
              "hasPart": [{"@type": "BlogPosting", "headline": p_["title"], "url": f"{SITE}/{p_['slug']}.html"} for p_ in mp]},
             crumbs(("Markets", "/markets/index.html"), (Name, url))], body)
    mkt_tiles += tile(f"markets/{k}.html", m["emoji"], "Market focus", Name, f"{len(mp)} article{'' if len(mp) == 1 else 's'} · regulators we follow · our expertise")
page_in("markets", "Insights by Market: Malaysia, UAE, Singapore, Australia, US, EU", "Banking analysis by market: Malaysia, the UAE, Singapore, Australia, the US and the EU, with the regulators we follow and our expertise in each.",
        "/markets/index.html", f"{SITE}/og/default.png",
        [{"@type": "CollectionPage", "name": "Priority markets", "url": f"{SITE}/markets/index.html"}, crumbs(("Markets", "/markets/index.html"))],
        '<header class="hero"><div class="eyebrow">Markets</div><h1>Insights by <em>market</em></h1><p>Our analysis for banks and fintechs in Malaysia, the UAE, Singapore, Australia, the United States and the European Union, alongside our wider coverage of the Middle East, the UK and Asia.</p></header>'
        f'<main class="wrap"><div class="res-grid">{fix(mkt_tiles, "../")}</div></main>')

# 5. one-page consulting overview (replaces the full consulting section while CONSULTING is False)
if not CONSULTING:
    svc_tiles = "".join(f'<div class="cs-svc" id="{k}"><span class="cs-ic">{html.escape(CD["services"][k].get("icon", "") or "")}</span><b>{html.escape(CD["services"][k]["title"])}</b>'
                        f'<span>{html.escape(G.SVC_CTA[k][1])}</span></div>' for k in ["sv_ai", "sv_auto"] + [x for x in SVC_SLUG if x not in ("sv_ai", "sv_auto")])
    ai = "".join(f'<div class="cs-ai-t"><span class="cs-ic">{i}</span><b>{html.escape(a)}</b><span>{html.escape(b)}</span></div>' for i, a, b in G.CONSULT_AI)
    rules = "".join(f'<a class="cs-rule" href="checklists/{ck}.html"><span class="cs-ic">{i}</span><b>{html.escape(a)}</b><span>{html.escape(b)}</span><em>Free checklist →</em></a>' for i, a, b, ck in G.AI_RULES)
    eng = "".join(f'<div class="cs-eng"><div class="cat">{a}</div><h3>{b}</h3><p>{c}</p></div>' for a, b, c in G.ENGAGEMENTS)
    mail = f"mailto:{G.CONTACT_EMAIL}?subject=" + quote("Consulting enquiry")
    who = "".join(f'<div class="cs-grp"><p class="cs-grp-h">{html.escape(grp)}</p><div class="cs-who">' + "".join(f'<div class="cs-eng"><h3>{html.escape(a)}</h3><p>{html.escape(b)}</p></div>' for a, b in items) + "</div></div>" for grp, items in G.CONSULT_FOR.items())
    body = (f'<header class="hero"><div class="eyebrow">RegalWeise Consulting</div><h1>{G.CONSULT_HERO[0]} <em>{G.CONSULT_HERO[1]}</em></h1>'
            f'<p>{html.escape(G.CONSULT_INTRO)}</p></header><main class="wrap cs">'
            f'<section class="cs-ai"><div class="eyebrow">Our focus</div><h2>AI, agentic AI and <em>AI compliance</em> for banking</h2><div class="cs-ai-g">{ai}</div><p class="cs-ai-h">AI rules and guidance we track</p><div class="cs-rules">{rules}</div></section>'
            f'<h2 class="sec-h">Who we work with</h2><div class="cs-groups">{who}</div>'
            f'<h2 class="sec-h">Our capabilities</h2><div class="cs-grid">{svc_tiles}</div>'
            f'<h2 class="sec-h">How we work with you</h2><div class="cs-engs">{eng}</div>'
            f'<h2 class="sec-h">Markets we cover</h2><p class="cs-p">{html.escape(G.CONSULT_REGIONS)} See our <a href="markets/index.html">insights by market</a>.</p>'
            f'<section class="cta-box" id="contact"><div class="eyebrow">Contact</div><h3>Tell us about your priority</h3><p>Send a short note on the challenge, the market and the timing. We reply to every enquiry.</p>'
            f'<div class="cta-btns"><a class="btn" href="{mail}">Email {G.CONTACT_EMAIL}</a><a class="btn ghost" href="{WA}" target="_blank" rel="noopener">WhatsApp</a></div>'
            f'<p class="cta-more">Not ready to talk yet? Try our <a href="checklists/index.html">free checklists</a> or the <a href="self-check/stablecoin-readiness.html">stablecoin readiness self-check</a>.</p></section></main>')
    page_in("consult", "Banking Domain Expertise for Bank and Technology Leaders", "Banking domain expertise for bank leaders and their technology partners, with a focus on AI, agentic AI and AI compliance.",
            "/consulting.html", f"{SITE}/og/default.png",
            [{"@type": "ProfessionalService", "name": "RegalWeise Consulting", "url": f"{SITE}/consulting.html", "email": G.CONTACT_EMAIL,
              "areaServed": ["Middle East", "North Africa", "United States", "United Kingdom", "European Union", "Southeast Asia", "Australia", "India"],
              "hasOfferCatalog": {"@type": "OfferCatalog", "name": "Consulting services", "itemListElement": [{"@type": "Offer", "itemOffered": {"@type": "Service", "name": CD["services"][k]["title"]}} for k in SVC_SLUG]}},
             crumbs(("Consulting", "/consulting.html"))], body)

# blog home: free resources and priority markets
_res = (f'<section class="wrap res"><div class="eyebrow">Free resources</div><h2 class="sec-h">Checklists and tools for banks</h2>{res_tiles}'
        f'<div class="eyebrow" style="margin-top:40px">Markets</div><h2 class="sec-h">Insights by market</h2><div class="res-grid">{mkt_tiles}</div></section>')
_home = open("index.html", encoding="utf-8").read()
open("index.html", "w", encoding="utf-8").write(_home.replace("</main>", "</main>" + _res, 1))

# ---- sitemap, RSS, robots ----
today = datetime.now().strftime("%Y-%m-%d")
lm = lambda p: (p.get("updated") or p["date"]) + ("-01" if len(p.get("updated") or p["date"]) == 7 else "")
entries = [("/", today, "1.0")] + ([("/consulting.html", today, "0.9")] + [(u, today, "0.8") for u in sub_urls] if CONSULTING else []) + [(u, today, "0.8") for u in growth_urls] + [(f"/{p['slug']}.html", lm(p), "0.7") for p in posts]
open("sitemap.xml", "w").write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' +
  "".join(f"  <url><loc>{SITE}{u}</loc><lastmod>{d}</lastmod><priority>{pr}</priority></url>\n" for u, d, pr in entries) + "</urlset>\n")
def rfc(d): y, m = d.split("-")[:2]; return datetime(int(y), int(m), 1).strftime("%a, %d %b %Y 00:00:00 +0530")
open("feed.xml", "w", encoding="utf-8").write('<?xml version="1.0" encoding="UTF-8"?>\n<rss version="2.0"><channel>'
  f"<title>RegalWeise Insights</title><link>{SITE}/</link><description>Practitioner insights on banking, digital assets and agentic AI.</description><language>en</language>" +
  "".join(f"<item><title>{html.escape(p['title'])}</title><link>{SITE}/{p['slug']}.html</link><guid>{SITE}/{p['slug']}.html</guid><pubDate>{rfc(p['date'])}</pubDate><description>{html.escape(p['desc'])}</description></item>" for p in posts)
  + "</channel></rss>\n")
open("robots.txt", "w").write(f"User-agent: *\nAllow: /\nDisallow: /regalweise-promo.html\n\nSitemap: {SITE}/sitemap.xml\n")
print(f"Built {len(posts)} posts")
