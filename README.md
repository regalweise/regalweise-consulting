# RegalWeise Consulting — Blog + Consulting site

Live at https://regalweiseconsulting.in (GitHub Pages, custom domain via `CNAME`).

- `index.html` — blog home (generated)
- `<slug>.html` — one page per article, at the site root (generated)
- `consulting.html` — consulting practice: services, industries, contact (hand-edited)
- `og/*.png` — 1200x630 share images for LinkedIn/WhatsApp/X (generated)
- `sitemap.xml`, `feed.xml` (RSS), `robots.txt` (generated)
- `articles_new.py` + `articles_existing.json` — article sources
- `seo_meta.py` — search title tag (<= 60 chars) and meta description (<= 160 chars) per article
- `build.py` — regenerates everything above; `make_og.py` draws the share images

**Add a post:** append an entry to `NEW` in `articles_new.py` (optionally with a full HTML `body`
and an `updated` date), add its title tag and description to `seo_meta.py`, run `python3 build.py`
(needs Pillow for share images), commit and push. For FAQ rich results, write FAQs in the body as
`<h3 class="faq-q">Question</h3><p class="faq-a">Answer</p>`; build.py adds FAQPage schema.
