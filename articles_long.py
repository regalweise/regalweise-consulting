# Long-form versions of the digital-asset, DLT and ServiceNow articles (rewritten December 2026).
# build.py uses LONG[slug]["body"] in place of the short body from articles_new.py.
# Facts were checked against the linked sources in December 2026; re-check before each update.

def lead(t): return f'<p class="art-lead">{t}</p><div class="art-divider"></div>'
def keys(*xs): return '<div class="art-keys"><h3>Key takeaways</h3><ul>' + "".join(f"<li>{x}</li>" for x in xs) + "</ul></div>"
def h2(t): return f'<h2 class="art-h2">{t}</h2>'
def p(t): return f'<p class="art-p">{t}</p>'
def ul(*xs): return '<ul class="art-list">' + "".join(f"<li>{x}</li>" for x in xs) + "</ul>"
def table(head, *rows):
    return ('<table class="art-table"><thead><tr>' + "".join(f"<th>{h}</th>" for h in head) + "</tr></thead><tbody>"
            + "".join("<tr>" + "".join(f"<td>{c}</td>" for c in r) + "</tr>" for r in rows) + "</tbody></table>")
def faqs(*qa): return h2("Frequently Asked Questions") + "".join(f'<h3 class="faq-q">{q}</h3><p class="faq-a">{a}</p>' for q, a in qa)
def end(h, t): return f'<div class="art-conclusion"><h4>{h}</h4><p>{t}</p></div>'
def sources(*links): return h2("Sources") + '<ul class="art-sources">' + "".join(f'<li><a href="{u}" target="_blank" rel="noopener">{n}</a></li>' for n, u in links) + "</ul>"

# Infographics: responsive HTML/CSS blocks styled in site.css (.ig-*). Use at least one per post.
def _ig(title, inner, cap=""): return f'<figure class="ig" role="group" aria-label="{title}"><p class="ig-title">{title}</p>{inner}' + (f'<figcaption class="ig-cap">{cap}</figcaption>' if cap else "") + "</figure>"
def stats(title, *items, cap=""):  # items: (big number, label)
    return _ig(title, '<div class="ig-stats">' + "".join(f'<div class="ig-stat"><b>{n}</b><span>{l}</span></div>' for n, l in items) + "</div>", cap)
def timeline(title, *items, cap=""):  # items: (date, text) or (date, text, "now"|"next")
    return _ig(title, '<ol class="ig-tl">' + "".join(f'<li class="{(it[2] if len(it) > 2 else "")}"><b>{it[0]}</b><span>{it[1]}</span></li>' for it in items) + "</ol>", cap)
def compare(title, old_head, new_head, *rows, cap=""):  # rows: (aspect, old, new). Side-by-side before/after; use instead of a 3-column table
    inner = f'<div class="ig-cmp"><div class="h blank"></div><div class="h">{old_head}</div><div class="h new">{new_head}</div>'
    inner += "".join(f'<div class="lbl">{a}</div><div class="old"><span class="tag">{old_head}</span>{o}</div><div class="new"><span class="tag">{new_head}</span>{n}</div>' for a, o, n in rows)
    return _ig(title, inner + "</div>", cap)
def flow(title, *steps, cap=""):  # steps: (heading, text) or (heading, text, "key")
    parts = [f'<div class="ig-step {(st[2] if len(st) > 2 else "")}"><i>{i}</i><b>{st[0]}</b><span>{st[1]}</span></div>' for i, st in enumerate(steps, 1)]
    return _ig(title, '<div class="ig-flow">' + '<div class="ig-arrow" aria-hidden="true">→</div>'.join(parts) + "</div>", cap)


# ---- Presentation library (December 2026): more ways to present an article so each post looks different ----
# Article styles: set LONG[slug]["style"] to one of STYLES. build.py adds a format label, a style-specific hero accent,
# numbered sections or a contents menu where the style calls for it.
STYLES = {"briefing": "Executive briefing", "data": "Data story", "trend": "Trend report",
          "explainer": "Explainer", "spotlight": "Market spotlight", "tracker": "Regulatory tracker"}

# Style for each post (used when a LONG entry has no "style"; also covers the older posts in articles_existing.json).
POST_STYLE = {
 "stablecoins-banks-position": "briefing", "stablecoin-regulation-compared": "tracker", "tokenized-deposits-vs-stablecoins": "explainer",
 "cbdc-india-digital-rupee": "spotlight", "tokenized-real-world-assets": "trend", "digital-asset-custody-institutions": "explainer",
 "aml-digital-assets-travel-rule": "briefing", "dlt-capital-markets-production": "trend", "servicenow-agentic-ai-enterprise": "briefing",
 "servicenow-ai-agents-banking-use-cases": "trend", "bank-of-england-systemic-stablecoin-rules": "tracker",
 "banque-de-france-euroclear-tokenised-commercial-paper": "data", "irrbb-explained-eve-nii-outlier-tests": "explainer",
 "emirates-nbd-agentic-commerce-ai-shopping-agents": "spotlight", "fatf-us-mutual-evaluation-2026-what-banks-should-do": "data",
 "project-nexus-explained-instant-cross-border-payments": "spotlight", "stripe-bridge-national-trust-bank-occ-approval": "data",
 "eba-supervisory-reporting-overhaul-53-percent-fewer-data-points": "tracker",
 "bian-first-architecture": "trend", "iso-20022-deadline": "tracker", "agentic-ai-banking-scale": "briefing",
 "ifrs9-audit-readiness": "explainer", "next-gen-kyc-ai-onboarding": "trend",
}

def exhibit(n, headline, inner, source="", notes=""):  # numbered exhibit with a takeaway headline and source line; inner = any infographic or HTML
    return (f'<figure class="ex"><p class="ex-n">Exhibit {n}</p><p class="ex-h">{headline}</p>{inner}'
            + (f'<p class="ex-notes">Notes: {notes}</p>' if notes else "") + (f'<p class="ex-src">Source: {source}</p>' if source else "") + "</figure>")
def bars(title, *rows, cap="", unit=""):  # horizontal bar chart: rows (label, value[, shown text]) ; values are numbers from a source
    mx = max(r[1] for r in rows) or 1
    inner = '<div class="ig-bars">' + "".join(f'<div class="bar"><span class="bl">{r[0]}</span><span class="bt"><i style="width:{max(2, round(r[1] / mx * 100))}%"></i></span><b>{r[2] if len(r) > 2 else f"{r[1]}{unit}"}</b></div>' for r in rows) + "</div>"
    return _ig(title, inner, cap)
def matrix(title, x_axis, y_axis, tl, tr, bl, br, cap=""):  # 2x2: axes (low, high); quadrants (heading, text) top-left, top-right, bottom-left, bottom-right
    q = lambda c, cls: f'<div class="mq {cls}"><b>{c[0]}</b><span>{c[1]}</span></div>'
    inner = (f'<div class="ig-mx"><div class="my"><span>{y_axis[1]}</span><span>{y_axis[0]}</span></div><div class="mg">{q(tl, "q-tl")}{q(tr, "q-tr")}{q(bl, "q-bl")}{q(br, "q-br")}</div>'
             f'<div class="mx"><span>{x_axis[0]}</span><span>{x_axis[1]}</span></div></div>')
    return _ig(title, inner, cap)
def scale(title, *stages, current=None, cap=""):  # maturity scale / stage model: stages (name, text); current = 1-based stage to highlight
    inner = '<ol class="ig-scale">' + "".join(f'<li class="{"on" if current == i else ""}"><b>{s[0]}</b><span>{s[1]}</span></li>' for i, s in enumerate(stages, 1)) + "</ol>"
    return _ig(title, inner, cap)
def regions(title, *cards, cap=""):  # region / country cards: (flag, name, headline metric or status, note)
    inner = '<div class="ig-reg">' + "".join(f'<div class="rc"><span class="rf">{c[0]}</span><b>{c[1]}</b><strong>{c[2]}</strong><span>{c[3]}</span></div>' for c in cards) + "</div>"
    return _ig(title, inner, cap)
def tracker(title, *rows, cap=""):  # status tracker: (date, item, status) ; status one of proposed, consultation, final, in force, pending
    inner = '<div class="ig-trk">' + "".join(f'<div class="trow"><span class="td">{r[0]}</span><span class="ti">{r[1]}</span><span class="pill p-{r[2].replace(" ", "-")}">{r[2]}</span></div>' for r in rows) + "</div>"
    return _ig(title, inner, cap)
def quote(text, who=""):  # pull quote: a short line from the article or an attributed public statement (verbatim, sourced)
    return f'<blockquote class="pq"><p>{text}</p>' + (f'<cite>{who}</cite>' if who else "") + "</blockquote>"
def callout(label, title, text, open_=False):  # expandable aside, e.g. "Case in point", "Behind the numbers", "Regional angle"
    return f'<details class="co"{" open" if open_ else ""}><summary><span>{label}</span>{title}</summary><div>{text}</div></details>'
def define(term, meaning):  # glossary / definition box
    return f'<div class="df"><b>{term}</b><span>{meaning}</span></div>'
def actions(title, *items):  # action list for banks: (verb heading, one sentence); for "What this means for banks" sections
    return f'<div class="ac"><p class="ac-t">{title}</p>' + "".join(f'<div class="ai"><b>{a}</b><span>{b}</span></div>' for a, b in items) + "</div>"
def h2n(n, text):  # numbered section heading, e.g. for "three shifts" structures
    return f'<h2 class="art-h2 h2n"><span class="nn">{n:02d}</span>{text}</h2>'
def brief(label, *items):  # "In brief" / "At a glance" box as an alternative to keys(); label e.g. "At a glance"
    return f'<div class="art-keys brief"><h3>{label}</h3><ul>' + "".join(f"<li>{x}</li>" for x in items) + "</ul></div>"

S_OCC = ("OCC Bulletin 2026-3: GENIUS Act regulations", "https://occ.gov/news-issuances/bulletins/2026/bulletin-2026-3.html")
S_HKMA = ("HKMA: Granting of stablecoin issuer licences (10 April 2026)", "https://www.hkma.gov.hk/eng/news-and-media/press-releases/2026/04/20260410-4/")
S_MICA = ("EUR-Lex: Regulation (EU) 2023/1114 on markets in crypto-assets (MiCA)", "https://eur-lex.europa.eu/eli/reg/2023/1114/oj")
S_RBI_FAQ = ("RBI: Digital Rupee (e₹) FAQs", "https://rbi.org.in/scripts/FAQDisplay.aspx?Id=169")
S_RBI_HB = ("RBI Handbook of Statistics, Table 152: e₹ in circulation", "https://rbi.org.in/scripts/PublicationsView.aspx?id=23977")
S_JPM = ("J.P. Morgan: JPM Coin (JPMD) USD deposit token for institutional clients", "https://www.jpmorgan.com/payments/newsroom/jpm-coin-usd-deposit-token-institutional-clients")
S_KC = ("Kansas City Fed: A brief history of deposit tokens and tokenized deposits", "https://www.kansascityfed.org/research/payments-system-research-briefings/a-brief-history-of-deposit-tokens-and-tokenized-deposits/")
S_RWA = ("RWA.xyz: Tokenized U.S. Treasury funds dashboard", "https://app.rwa.xyz/treasuries")
S_SNOW = ("ServiceNow: AI Control Tower expansion at Knowledge 2026", "https://investor.servicenow.com/news/news-details/2026/ServiceNow-expands-AI-Control-Tower-to-discover-observe-govern-secure-and-measure-AI-deployed-across-any-system-in-the-enterprise/default.aspx")
S_SNOW_ALL = ("ServiceNow: Control Tower Alliance (28 October 2026)", "https://investor.servicenow.com/news/news-details/2026/ServiceNow-launches-Control-Tower-Alliance-to-help-enterprises-adopt-AI-safely-at-scale/default.aspx")
S_FATF = ("FATF: Virtual assets and the Travel Rule (Recommendations 15 and 16)", "https://www.fatf-gafi.org/en/topics/virtual-assets.html")
S_FIU = ("FIU-IND: Reporting entities including virtual digital asset service providers", "https://fiuindia.gov.in/")

LONG = {}

LONG["stablecoins-banks-position"] = {"updated": "2026-12", "body": lead(
 "Stablecoins have moved from a crypto-trading tool to a serious settlement option for cross-border payments, treasury and e-commerce. "
 "Banks do not have to issue one, but every bank now needs a clear, board-approved stance on how it will interact with them.")
 + keys("Clear rules in the US, EU and Hong Kong have turned stablecoins into a product and infrastructure decision for banks.",
        "There are four realistic positions: observe, connect, distribute or issue. Each carries different capital, liquidity and compliance work.",
        "Indian banks face foreign stablecoin rules indirectly through correspondents, corporate clients and overseas branches, even while the RBI remains cautious at home.")
 + h2("Why the Conversation Has Changed")
 + p("For most of the last decade, banks treated stablecoins as a risk to monitor. That changed when major jurisdictions wrote dedicated rules. "
     "The US GENIUS Act was enacted on 18 July 2025, and the OCC finalised its implementing rule in October 2026, ahead of the law taking effect in January 2027. "
     "Hong Kong's Stablecoins Ordinance took effect on 1 August 2025, and the HKMA granted its first two issuer licences, to HSBC and to Anchorpoint, a Standard Chartered-backed joint venture, on 10 April 2026. "
     "The EU's MiCA rules for e-money tokens have applied since mid-2024.")
 + p("Clear rules on reserves, redemption and licensing give regulated institutions a legal route to participate. That moves stablecoins from the risk register into product, treasury and payments strategy.")
 + ul("Settlement that runs 24/7, outside correspondent banking cut-off times",
      "Programmable money that can be built into treasury, trade and supply-chain workflows",
      "Pressure on cross-border payment margins as corporates ask for cheaper alternatives",
      "A new class of clients (issuers, exchanges and payment firms) that need reserve banking, custody and settlement services")
 + h2("The Four Positions a Bank Can Take")
 + p("Most banks will land on one of four postures. The choice should be deliberate and reviewed at least annually, because the regulatory ground is still moving.")
 + table(["Position", "What it means", "Main work involved"],
         ["Observe", "Monitor regulation and client demand with no exposure", "Policy statement, horizon scanning, client-demand tracking"],
         ["Connect", "Bank stablecoin issuers and service providers: reserve accounts, on/off-ramps, custody", "Enhanced due diligence, reserve-account operations, AML monitoring of issuer flows"],
         ["Distribute", "Give clients access to regulated stablecoins inside existing channels", "Product governance, conduct rules, wallet and custody integration"],
         ["Issue", "Launch a bank-issued stablecoin or a tokenized deposit", "Licensing, reserve management, smart-contract risk, ledger operations"])
 + h2("What This Means for Indian Banks")
 + p("India has taken a different path. The RBI has repeatedly said that central bank money should remain the anchor of the system, and it prefers its own CBDC, the e₹, to private stablecoins. "
     "In 2026 the RBI also argued for keeping banks insulated from crypto assets and privately issued stablecoins, while the government's Economic Survey signalled that a framework was under consideration.")
 + p("That does not make the topic irrelevant for Indian banks. Banks with overseas branches, GIFT City units, correspondent relationships or exporter clients will meet stablecoin flows through those channels. The practical steps today are:")
 + ul("Map which clients, counterparties and group entities already touch stablecoins",
      "Set an explicit policy on stablecoin-linked flows in correspondent banking and trade finance",
      "Track the e₹ and the RBI's tokenisation pilots as the domestic alternative",
      "Prepare a fast-follow plan in case India adopts a framework")
 + h2("How to Choose Your Position")
 + p("Start with a capability assessment rather than a technology pilot. Four questions usually settle the answer:")
 + ul("<strong>Client demand:</strong> which segments (exporters, fintechs, remittance firms, treasury clients) are asking, and how much volume is at stake?",
      "<strong>Liquidity impact:</strong> what happens to deposits and funding if clients hold balances in stablecoins instead?",
      "<strong>Compliance readiness:</strong> can your AML, sanctions and Travel Rule controls handle on-chain flows?",
      "<strong>Operating model:</strong> who owns the decision: payments, treasury, digital or risk?")
 + faqs(("Do banks need to issue their own stablecoin?", "No. Issuing is the most demanding option. Many banks will create more value by connecting to or distributing regulated stablecoins, or by issuing tokenized deposits instead."),
        ("Are stablecoins legal in India?", "India has no dedicated stablecoin framework. The RBI has taken a cautious stance and promotes the e₹, so Indian banks should treat stablecoins as an indirect, cross-border exposure for now and keep policies under review."),
        ("What is the difference between a stablecoin and a tokenized deposit?", "A stablecoin is a token backed by a pool of reserve assets held by an issuer. A tokenized deposit is a commercial bank deposit recorded on a ledger, and it remains a liability of the bank."))
 + end("The Bottom Line", "Doing nothing is also a position, and it is the one most likely to be decided by someone else. Agree your stance at board level, map your exposure, and revisit it as rules in the US, Hong Kong and India evolve.")
 + sources(S_OCC, S_HKMA, S_MICA, S_RBI_FAQ)}

LONG["stablecoin-regulation-compared"] = {"updated": "2026-12", "body": lead(
 "Stablecoin rules are now arriving jurisdiction by jurisdiction, and they are not identical. For banks that operate across borders, the differences in reserves, licensing and permitted issuers shape product design, partner choice and compliance work.")
 + keys("The US, EU and Hong Kong all require full backing and redemption at par, but differ on who may issue and how they are supervised.",
        "US issuers may not pay interest or yield to holders, and anti-money-laundering rules come in a separate Treasury rulemaking.",
        "India has no stablecoin framework; the RBI favours its CBDC and has argued for limiting bank exposure.")
 + h2("The Major Frameworks at a Glance")
 + p("The headline regimes share one philosophy: fully backed, redeemable, supervised. The detail is where banks feel the difference. Always check the regulator's current text before acting, because implementing rules are still being finalised.")
 + table(["", "United States", "European Union", "Hong Kong", "India"],
         ["Law", "GENIUS Act, enacted 18 July 2025", "MiCA (Regulation 2023/1114)", "Stablecoins Ordinance, in force 1 August 2025", "No dedicated framework"],
         ["Who may issue", "Permitted payment stablecoin issuers: bank subsidiaries, approved non-banks, qualifying state issuers", "Credit institutions and e-money institutions (for e-money tokens)", "HKMA-licensed issuers", "Not recognised"],
         ["Reserves", "Full backing with high-quality assets; monthly certification by CEO and CFO under OCC proposals", "Full backing; reserve and liquidity rules", "Full backing with high-quality liquid assets, segregated", "n/a"],
         ["Interest to holders", "Prohibited", "Prohibited for e-money tokens", "Not permitted", "n/a"],
         ["Status (Dec 2026)", "OCC final rule October 2026; law effective January 2027", "Applies since 2024", "First licences April 2026 (HSBC, Anchorpoint)", "RBI cautious; government reviewing"])
 + h2("United States: The GENIUS Act")
 + p("The GENIUS Act creates a federal framework for payment stablecoins. Only permitted issuers may issue them to US persons. The OCC, which supervises national banks and federal non-bank issuers, published its proposal in February 2026 and finalised it in October 2026. "
     "The rule covers reserves, redemption, risk management, custody and capital. Bank Secrecy Act, anti-money-laundering and sanctions requirements are being handled in a separate rulemaking with the Treasury.")
 + h2("European Union: MiCA")
 + p("MiCA regulates e-money tokens, which reference a single official currency, and asset-referenced tokens, which reference a basket. Issuers need authorisation, must hold reserves and must honour redemption. For EU banks, the main questions are whether to issue under MiCA and how to treat non-compliant tokens in client services.")
 + h2("Hong Kong: Licensing Through the HKMA")
 + p("Hong Kong licenses fiat-referenced stablecoin issuers through the HKMA. After assessing 36 applicants from the first round, it granted its first two licences in April 2026. HSBC plans a Hong Kong dollar stablecoin for retail customers, while Anchorpoint plans distribution through business partners. The first batch was deliberately small, signalling a high bar on reserves and AML controls.")
 + h2("India: A Cautious Path")
 + p("India does not recognise stablecoins as payment instruments. The RBI has repeatedly warned about risks to monetary sovereignty and financial stability, and promotes the e₹ instead. The government's Economic Survey 2025–26 indicated that a framework was being considered, so the position may change, but banks should plan on today's rules.")
 + h2("What This Means for Indian and APAC Banks")
 + p("Even where the home regulator is cautious, banks with global clients meet foreign stablecoin rules through correspondent relationships, treasury clients and group entities.")
 + ul("Map which stablecoins your clients and counterparties already use, and under which regime each is issued",
      "Prefer tokens issued under a recognised regime (GENIUS, MiCA, HKMA) when assessing counterparties",
      "Align AML and sanctions screening with the Travel Rule for any on-chain flows",
      "Review GIFT City (IFSCA) and overseas-branch opportunities separately from domestic policy")
 + faqs(("When does the GENIUS Act take effect?", "The Act was enacted on 18 July 2025. Reporting on the OCC's final rule places the effective date in January 2027, with agencies finalising implementing rules before then."),
        ("Which banks hold Hong Kong stablecoin licences?", "The HKMA granted the first two licences on 10 April 2026, to The Hongkong and Shanghai Banking Corporation and to Anchorpoint Financial, a joint venture of Standard Chartered, Animoca Brands and Hong Kong Telecommunications."),
        ("Can Indian banks hold stablecoins?", "There is no framework that permits it, and the RBI has argued for limiting bank exposure to crypto assets and private stablecoins. Banks should seek specific regulatory guidance before any exposure."))
 + end("The Bottom Line", "Stablecoin regulation is converging on full backing and strict redemption, but licensing and supervision still differ. Build one internal view of each regime and apply it consistently across products, partners and branches.")
 + sources(S_OCC, S_HKMA, S_MICA, S_RBI_FAQ)}

LONG["tokenized-deposits-vs-stablecoins"] = {"updated": "2026-12", "body": lead(
 "Banks have two routes to on-chain money: tokenize their own deposits, or take part in stablecoin ecosystems. They are often presented as rivals. In practice they solve different problems, and many large banks will use both.")
 + keys("A tokenized deposit is still a bank deposit: a liability of the bank, inside the regulatory perimeter.",
        "A stablecoin is backed by a separate pool of reserves and can circulate beyond one bank's clients.",
        "JPMorgan's JPM Coin (JPMD) shows the deposit-token model running on public blockchains for institutional clients.")
 + h2("Two Models of On-Chain Money")
 + p("Both models put money on a distributed ledger so it can move 24/7 and be programmed. The difference is what sits behind the token and who carries the risk.")
 + table(["", "Tokenized deposit", "Stablecoin"],
         ["What it is", "A commercial bank deposit recorded on a ledger", "A token backed by a pool of reserve assets"],
         ["Whose liability", "The issuing bank's", "The issuer's, ring-fenced against reserves"],
         ["Balance-sheet effect", "Stays on the bank's balance sheet; can fund lending", "Reserves held separately; no lending against them"],
         ["Who can hold it", "Usually the bank's own (often institutional) clients", "Potentially anyone who passes the issuer's checks"],
         ["Interest", "Can follow deposit rules", "Prohibited in the US, EU and Hong Kong regimes"],
         ["Best fit", "Treasury, intraday liquidity, collateral, client payments within a network", "Open, cross-platform payments and settlement"])
 + h2("What Is Happening in the Market")
 + p("JPMorgan's blockchain unit Kinexys ran a proof of concept for a USD deposit token, JPMD, from June 2025 with clients including B2C2, Coinbase and Mastercard. It launched JPMD for institutional clients on the Base network in November 2025, announced plans to bring it to the Canton Network in 2026, and extended it to Ethereum in October 2026. "
     "JPMorgan and DBS have also said they are working on interoperability between their deposit-token networks.")
 + p("In India, the RBI began a pilot in October 2025 to tokenize certificates of deposit and settle them in wholesale e₹ on its Unified Markets Interface. That is a different instrument, but it points the same way: bank money and securities moving together on shared ledgers.")
 + h2("When Each Model Makes Sense")
 + ul("<strong>Choose tokenized deposits</strong> for intra-group liquidity, corporate treasury sweeps, collateral and margin movements, and payments between clients of the same bank or network.",
      "<strong>Engage with stablecoins</strong> when clients need to pay or settle with counterparties outside your network, or on public platforms where regulated stablecoins are the common settlement asset.",
      "<strong>Use both</strong> when you serve global corporates: deposit tokens for your own clients, plus on/off-ramps to regulated stablecoins.")
 + h2("Questions for Your Bank")
 + ul("Which client flows would gain most from 24/7 settlement?",
      "Can your core banking and treasury systems reconcile a ledger balance in real time?",
      "Which networks would your clients actually use, and do they connect to other banks?",
      "How will deposit insurance, accounting and capital treatment apply to tokenized balances?")
 + faqs(("Is a tokenized deposit the same as a CBDC?", "No. A CBDC such as India's e₹ is central bank money. A tokenized deposit is commercial bank money: a claim on a private bank, like an ordinary deposit."),
        ("Why might banks prefer tokenized deposits?", "They stay on the balance sheet, can continue to fund lending and fit existing deposit rules. JPMorgan has said institutional clients can treat JPMD as bank deposits for accounting purposes."),
        ("Can tokenized deposits work across banks?", "That is the main challenge. Interoperability efforts, such as the one between JPMorgan and DBS, aim to let deposit tokens move between bank networks."))
 + end("The Bottom Line", "Tokenized deposits and stablecoins are complements, not substitutes. Decide which client problems you are solving first, then pick the model that solves them inside your risk appetite.")
 + sources(S_JPM, S_KC, S_OCC, S_RBI_FAQ)}

LONG["cbdc-india-digital-rupee"] = {"updated": "2026-12", "body": lead(
 "Central bank digital currencies are central bank money in digital form. The Reserve Bank of India launched wholesale and retail pilots of the digital rupee (e₹) in late 2022. Four years on, the retail pilot is modest in value but growing in use cases, and the wholesale side is becoming the base for tokenized financial markets.")
 + keys("The e₹ is legal tender issued by the RBI, held in wallets provided by banks and approved non-banks.",
        "Retail e₹ in circulation was about ₹772 crore at the end of March 2026, down from ₹1,016 crore a year earlier, even as users and use cases grew.",
        "The RBI plans cross-border CBDC pilots and wider welfare (DBT) use in 2026–27, and is using wholesale e₹ to settle tokenized certificates of deposit.")
 + h2("Retail and Wholesale e₹: What Is the Difference?")
 + table(["", "e₹-R (retail)", "e₹-W (wholesale)"],
         ["Users", "Individuals and merchants", "Banks and financial institutions"],
         ["Pilot start", "December 2022", "November 2022"],
         ["Main uses", "Person-to-person and merchant payments, programmable welfare payments", "Interbank settlement, government securities, tokenized certificates of deposit"],
         ["Access", "Wallet apps from participating banks and non-banks", "Direct participation by eligible institutions"])
 + h2("Where the Retail Pilot Stands")
 + p("The RBI creates retail e₹ and issues it to banks and approved non-banks, much as it issues paper currency. Users hold it in a wallet app and can load or redeem it from their bank account at any time of day.")
 + p("Adoption has been uneven. RBI data show retail e₹ in circulation fell to about ₹772 crore at the end of March 2026 from ₹1,016 crore a year earlier. At the same time, the RBI Governor said in July 2026 that the pilot had reached about 12 million users and 175 million transactions. "
     "In other words, more people are using it, but they are not keeping large balances in it.")
 + p("Programmability is where the retail e₹ is finding a role. In February 2026 a CBDC-based Public Distribution System pilot in Gujarat began delivering food subsidies to over 26,000 families, and the RBI plans to extend CBDC use in direct benefit transfer schemes in 2026–27.")
 + h2("Wholesale e₹ and Tokenization")
 + p("The wholesale e₹ is quieter but strategically more important for banks. The RBI has developed the Unified Markets Interface (UMI), a platform for tokenizing financial assets with wholesale CBDC as the settlement asset. "
     "A pilot to issue and trade certificates of deposit in tokenized form, settled in e₹-W, started in October 2025 with a small group of banks. RBI officials have said other money-market instruments, such as commercial paper, could follow.")
 + h2("Cross-Border Ambitions")
 + p("The RBI says it will explore bilateral and multilateral cross-border CBDC pilots in 2026–27. It has signed a digital assets arrangement with the Monetary Authority of Singapore and has held discussions with the Central Bank of the UAE about a cross-border pilot.")
 + h2("What Indian Banks Should Prepare")
 + ul("<strong>Treasury and markets:</strong> build operational readiness for tokenized money-market instruments settled in e₹-W.",
      "<strong>Retail and government business:</strong> design programmable payment use cases with state governments and welfare schemes.",
      "<strong>Technology:</strong> plan integration of CBDC wallets and ledgers with core banking, reconciliation and fraud monitoring.",
      "<strong>Cross-border:</strong> follow the Singapore and UAE pilots for trade and remittance corridors.")
 + faqs(("Is the digital rupee legal tender?", "Yes. The e₹ is issued by the RBI and is at par with physical currency."),
        ("Does the e₹ pay interest?", "No. Like cash, the retail e₹ does not earn interest."),
        ("How is the e₹ different from UPI?", "UPI moves commercial bank money between bank accounts. The e₹ is central bank money held in a digital wallet, so a payment in e₹ is settled in central bank money itself."),
        ("Which banks offer e₹ wallets?", "The RBI's FAQ lists participating banks, including SBI, ICICI Bank, IDFC First Bank and Yes Bank, along with approved non-banks. The list changes as the pilot expands."))
 + end("The Bottom Line", "The retail e₹ is still a pilot, but the wholesale e₹ is becoming the settlement layer for tokenized markets in India. Banks that prepare their treasury, technology and government-business teams now will be ready when pilots become production.")
 + sources(S_RBI_FAQ, S_RBI_HB)}

LONG["tokenized-real-world-assets"] = {"updated": "2026-12", "body": lead(
 "Tokenization represents ownership of traditional assets as digital tokens on a ledger. The appeal is operational: faster settlement, fractional access, automated servicing and 24/7 transferability. In 2026 the market moved from pilots to meaningful scale, led by tokenized money-market and Treasury funds.")
 + keys("RWA.xyz put distributed on-chain real-world assets, excluding stablecoins, at roughly $38–39 billion in late 2026.",
        "Tokenized US Treasury funds are the largest segment, at about $14 billion in December 2026.",
        "In India, the RBI's tokenized certificate-of-deposit pilot shows how domestic tokenization will likely run on wholesale CBDC.")
 + h2("Where Tokenization Is Working")
 + table(["Asset class", "Why it suits tokenization", "Where it stands"],
         ["Money-market and Treasury funds", "Simple, liquid, high demand as on-chain collateral and cash management", "Largest segment; products from BlackRock, Franklin Templeton, Ondo and Circle"],
         ["Bonds", "Faster issuance and settlement, automated coupons", "Repeated issues by governments, development banks and corporates"],
         ["Private credit", "Fractional access, better data on loan performance", "Growing, but valuation and liquidity remain issues"],
         ["Commodities (mainly gold)", "Easy fractional ownership", "Several billion dollars on-chain"],
         ["Deposits and CDs", "Pair cash and securities on one ledger", "Bank deposit tokens; RBI tokenized CD pilot"])
 + h2("How the Market Has Grown")
 + p("Data providers measure the market differently, so numbers vary. RWA.xyz showed distributed on-chain real-world assets at roughly $38–39 billion in September and October 2026, up from about $6 billion at the start of 2025. "
     "Its Treasury dashboard showed tokenized Treasury funds at about $14.4 billion in December 2026. The largest single products, such as BlackRock's BUIDL, each held a few billion dollars.")
 + h2("What Institutions Need to Get Right")
 + ul("<strong>Legal structure:</strong> the token must give enforceable rights to the underlying asset. That usually means a regulated fund, trust or special-purpose vehicle.",
      "<strong>Settlement asset:</strong> the cash leg matters as much as the asset. Options include stablecoins, tokenized deposits and wholesale CBDC.",
      "<strong>Custody:</strong> who holds the keys, and how client assets are segregated.",
      "<strong>Transfer restrictions:</strong> eligibility checks (KYC, investor type, jurisdiction) built into the token or the platform.",
      "<strong>Interoperability:</strong> a token on one chain is of limited use if your counterparties are on another.")
 + h2("The India Angle")
 + p("India is approaching tokenization through central bank infrastructure. The RBI's Unified Markets Interface is designed to tokenize financial assets with wholesale e₹ as the settlement asset, and a tokenized certificate-of-deposit pilot started in October 2025. "
     "For Indian banks and asset managers, the practical path is to build capability around these pilots and, for international products, through GIFT City.")
 + faqs(("What is a real-world asset (RWA) in tokenization?", "A traditional financial or physical asset, such as a bond, fund unit, loan or gold, whose ownership is recorded as a token on a blockchain."),
        ("Is tokenization the same as crypto?", "No. Tokenization uses similar ledger technology, but the token represents an existing regulated asset, and the issuer, custodian and investor rules still apply."),
        ("What is the biggest barrier to scale?", "Fragmented liquidity and the lack of a widely accepted on-chain cash leg. Progress on tokenized deposits, regulated stablecoins and wholesale CBDC is addressing this."))
 + end("The Bottom Line", "Tokenization is scaling first where assets are simple and demand for on-chain collateral is high. Start with a clear use case, a sound legal wrapper and a settlement asset your counterparties accept.")
 + sources(S_RWA, S_JPM, S_RBI_FAQ)}

LONG["digital-asset-custody-institutions"] = {"updated": "2026-12", "body": lead(
 "Custody is the gate through which institutional capital enters digital assets. Holding a private key safely is a different problem from holding a security in a depository, and regulators expect banks to show they understand the difference before they hold tokens for themselves or for clients.")
 + keys("Whoever controls the private key controls the asset, so key management is the core of digital-asset custody.",
        "Regulated stablecoin and tokenization regimes now include custody standards, as in the OCC's GENIUS Act rule.",
        "Banks should decide early whether to build custody, buy technology, or partner with a regulated custodian.")
 + h2("Why Digital-Asset Custody Is Different")
 + p("In traditional custody, a depository or registrar keeps the record of ownership, and errors can usually be reversed. On a blockchain, whoever controls the private key can move the asset, and transfers are generally final. Custody therefore becomes a question of key security, operational control and legal segregation.")
 + table(["", "Traditional securities custody", "Digital-asset custody"],
         ["Record of ownership", "Central depository or registrar", "Distributed ledger"],
         ["Control", "Account instructions through intermediaries", "Private keys"],
         ["Error correction", "Usually reversible through the operator", "Transfers are generally final"],
         ["Operating hours", "Market hours", "24/7"])
 + h2("The Building Blocks")
 + ul("<strong>Key management:</strong> hardware security modules, multi-party computation (MPC) or multi-signature wallets, with clear key-ceremony and recovery procedures.",
      "<strong>Wallet tiers:</strong> cold storage for most assets, warm or hot wallets for operational liquidity, with limits and approvals between them.",
      "<strong>Segregation:</strong> client assets held separately from the bank's own, with legal opinions on bankruptcy remoteness.",
      "<strong>Transaction controls:</strong> whitelisted addresses, policy engines, maker-checker approval and real-time screening.",
      "<strong>Reconciliation:</strong> continuous matching of on-chain balances to the books and records.",
      "<strong>Resilience:</strong> business continuity, insurance where available, and tested incident response.")
 + h2("What Regulators Are Asking For")
 + p("Custody is now written into the main stablecoin regimes. The OCC's GENIUS Act rule, finalised in October 2026, includes standards for custody activities at OCC-supervised firms alongside reserve and redemption rules. Hong Kong's licensing regime requires reserve assets to be segregated. In India, banks should seek specific RBI guidance before taking any custody exposure, given the RBI's cautious stance on crypto assets.")
 + h2("Build, Buy or Partner?")
 + table(["Option", "Best for", "Watch out for"],
         ["Build in-house", "Large banks with long-term digital-asset strategies", "Cost, scarce skills, time to market"],
         ["Buy technology", "Banks that want control but faster delivery", "Vendor concentration and integration effort"],
         ["Partner with a regulated custodian", "Banks testing demand or serving a few clients", "Third-party risk, client experience, revenue share"])
 + faqs(("What is MPC custody?", "Multi-party computation splits the signing of a transaction across several parties or devices, so no single key holder can move assets alone."),
        ("Can banks custody crypto assets in India?", "There is no specific framework permitting it, and the RBI has argued for limiting bank exposure to crypto assets. Banks should take regulatory advice first. Tokenized instruments on RBI-led platforms are a different matter."),
        ("Is self-custody by clients a risk for banks?", "It can be. Banks that move funds to self-hosted wallets need Travel Rule and sanctions controls on those transfers."))
 + end("The Bottom Line", "Custody is not an IT add-on. Treat it as a regulated business line with its own risk framework, and choose build, buy or partner based on your strategy and the regulators you answer to.")
 + sources(S_OCC, S_HKMA, S_FATF)}

LONG["aml-digital-assets-travel-rule"] = {"updated": "2026-12", "body": lead(
 "Digital assets create financial-crime risk, but they also produce unusually transparent data. Banks that serve crypto businesses or hold tokens need controls designed for public ledgers, not ones borrowed from card or wire monitoring.")
 + keys("FATF standards extend AML obligations to virtual asset service providers (VASPs), including the Travel Rule.",
        "In India, VASPs have been reporting entities under the PMLA since March 2023 and must register with FIU-IND.",
        "On-chain analytics adds source-of-funds and counterparty insight that traditional monitoring cannot see.")
 + h2("The Regulatory Baseline")
 + p("The Financial Action Task Force (FATF) applies its standards to virtual assets through Recommendation 15. Its Travel Rule, which builds on Recommendation 16 for wire transfers, requires VASPs to obtain, hold and send originator and beneficiary information with transfers.")
 + p("In India, the government brought VASPs under the Prevention of Money Laundering Act in March 2023. They must register with the Financial Intelligence Unit – India (FIU-IND), carry out customer due diligence, keep records and report suspicious transactions. Stablecoin regimes abroad are adding their own rules: in the US, AML and sanctions requirements for stablecoin issuers are being set in a separate Treasury rulemaking under the GENIUS Act.")
 + h2("Where Banks Are Exposed")
 + ul("Banking VASPs and exchanges as corporate clients",
      "Customers sending money to or receiving money from exchanges",
      "Correspondent relationships with banks that serve digital-asset firms",
      "The bank's own digital-asset activities: custody, tokenized products or stablecoin services")
 + h2("Using On-Chain Analytics")
 + p("Blockchain analytics tools trace fund flows across addresses and score wallet risk. Combined with traditional transaction monitoring, they give a fuller picture of where money came from and where it is going.")
 + table(["Control", "What it does", "Example red flags"],
         ["Wallet screening", "Checks addresses against sanctions and risk lists", "Sanctioned addresses, darknet markets, mixers"],
         ["Source-of-funds tracing", "Follows funds back several hops", "Funds originating from hacks or scams"],
         ["Behavioural monitoring", "Spots unusual patterns", "Rapid in-and-out flows, structuring, chain-hopping"],
         ["Travel Rule exchange", "Shares originator and beneficiary data", "Missing or inconsistent counterparty information"])
 + h2("Designing the Control Framework")
 + ul("Extend KYC and EDD to cover VASP clients, including their licensing, ownership and own AML controls",
      "Integrate on-chain analytics with your case management, not as a separate silo",
      "Agree a Travel Rule messaging solution and counterparty due-diligence process",
      "Document alert handling so regulators and auditors can follow decisions",
      "Train investigators in blockchain tracing")
 + faqs(("What is the Travel Rule?", "A FATF requirement for virtual asset service providers to share originator and beneficiary information when they transfer virtual assets, similar to rules for wire transfers."),
        ("Do Indian crypto exchanges have AML obligations?", "Yes. Since March 2023, VASPs have been reporting entities under the PMLA and must register with FIU-IND, do customer due diligence and report suspicious transactions."),
        ("Can blockchain analytics replace transaction monitoring?", "No. It adds data that traditional monitoring lacks, so the two work best together."))
 + end("The Bottom Line", "Treat digital-asset AML as an extension of your KYC and monitoring architecture with extra data sources, not as a separate silo. The ledger's transparency is an advantage if your controls are built to use it.")
 + sources(S_FATF, S_FIU, S_OCC)}

LONG["dlt-capital-markets-production"] = {"updated": "2026-12", "body": lead(
 "After years of pilots, distributed ledger technology (DLT) is now running in production in specific corners of capital markets, notably repo, collateral mobility and tokenized funds. The lesson from what works is clear: start with a narrow, high-volume use case where both legs of the trade can live on the ledger.")
 + keys("DLT succeeds where it removes reconciliation and settlement friction in high-volume, short-dated activity.",
        "A reliable on-chain cash leg (tokenized deposits, regulated stablecoins or wholesale CBDC) is what turns pilots into production.",
        "In India, the RBI's tokenized CD pilot on wholesale e₹ is the most important domestic signal.")
 + h2("Where DLT Is in Production")
 + table(["Use case", "Why DLT helps", "Examples"],
         ["Intraday repo", "Atomic swap of cash and collateral; repo terms measured in hours", "Bank-run repo platforms, including JPMorgan's Kinexys network"],
         ["Collateral mobility", "Move collateral between venues and accounts 24/7", "Tokenized money-market fund units used as margin"],
         ["Tokenized funds", "Instant subscriptions and redemptions, on-chain transfer", "Tokenized Treasury and money-market funds"],
         ["Bond issuance", "Faster issuance, automated servicing", "Digital bonds from governments and development banks"],
         ["Money-market instruments", "Shorter settlement, single ledger for asset and cash", "RBI tokenized certificates of deposit"])
 + h2("What Separates Production From Pilots")
 + ul("<strong>A narrow scope:</strong> one product, one set of participants, measurable benefit.",
      "<strong>Both legs on-chain:</strong> without on-chain cash, settlement still depends on legacy rails.",
      "<strong>Legal certainty:</strong> clear finality, ownership and insolvency treatment of tokens.",
      "<strong>Integration:</strong> connections to existing booking, risk, accounting and regulatory reporting.",
      "<strong>Network effect:</strong> enough counterparties to make the platform worth joining.")
 + h2("The Cash Leg Is the Turning Point")
 + p("The biggest shift since 2025 is the arrival of credible on-chain money. JPMorgan's deposit token (JPMD) went live for institutional clients on public chains in late 2025 and 2026. Regulated stablecoins now have legal frameworks in the US, EU and Hong Kong. India's RBI is using wholesale e₹ to settle tokenized certificates of deposit on its Unified Markets Interface.")
 + h2("A Practical Roadmap")
 + ul("<strong>Assess:</strong> rank use cases by volume, settlement pain and counterparty readiness.",
      "<strong>Pilot with intent:</strong> choose one where you can measure cost, capital or liquidity gains.",
      "<strong>Integrate:</strong> plan reconciliation, accounting and reporting from day one.",
      "<strong>Scale:</strong> join or build networks that your counterparties already use.")
 + faqs(("Is DLT replacing central securities depositories?", "Not yet. Most production uses sit alongside existing infrastructure. Some regulators are testing tokenized securities inside existing market infrastructure."),
        ("What is atomic settlement?", "Delivery of an asset and payment of cash happen together in one step, so neither side carries settlement risk."),
        ("What is India doing on DLT in capital markets?", "The RBI is piloting tokenized certificates of deposit settled in wholesale e₹ on its Unified Markets Interface, and officials have said other money-market instruments may follow."))
 + end("The Bottom Line", "DLT pays off where it removes reconciliation and settlement friction at volume. Pick a narrow use case, secure an on-chain cash leg, and build for integration rather than for a demo.")
 + sources(S_JPM, S_RWA, S_RBI_FAQ)}

LONG["servicenow-agentic-ai-enterprise"] = {"updated": "2026-12", "body": lead(
 "ServiceNow built its franchise on workflows. Its agentic AI push extends that foundation: AI agents that reason, decide and act across IT, customer and risk processes, using the same data and controls as the workflows they sit in. For regulated firms, the governance layer matters as much as the agents.")
 + keys("ServiceNow's agents work inside governed workflows, which gives them context, permissions and an audit trail.",
        "Its AI Control Tower, expanded in 2026, aims to discover, observe, govern, secure and measure AI across the enterprise, including AI that runs outside ServiceNow.",
        "Success depends on clean data, clear human-in-the-loop rules and measurable outcomes.")
 + h2("From Workflow Automation to Agents")
 + p("Traditional automation follows fixed rules. Agentic AI can interpret a request, plan the steps, call tools and complete tasks, asking a human only when needed. ServiceNow's advantage is that its platform already holds the records, approvals and service catalogues that agents need to act safely.")
 + table(["", "Workflow automation", "Agentic AI on ServiceNow"],
         ["Logic", "Fixed rules and scripts", "Reasoning over context, with guardrails"],
         ["Scope", "Single process steps", "Multi-step tasks across processes"],
         ["Human role", "Handles every exception", "Approves high-risk actions, reviews outcomes"],
         ["Control", "Process design", "Policies, permissions and monitoring of agent behaviour"])
 + h2("Governance: The AI Control Tower")
 + p("ServiceNow introduced the AI Control Tower at Knowledge 2025 and expanded it at Knowledge 2026. It now covers five areas: discovering, observing, governing, securing and measuring AI systems and agents, including those running on other platforms. "
     "ServiceNow added runtime observability of agent behaviour through its acquisition of Traceloop, and in October 2026 launched a Control Tower Alliance of partners to extend governance and security integrations.")
 + p("For banks and insurers, this matters because regulators will ask how an automated decision was made. An audit trail that records what an agent did and why is a prerequisite for using agents in regulated processes.")
 + h2("Where Enterprises Start")
 + ul("<strong>IT service management:</strong> triage, resolution of common incidents and request fulfilment.",
      "<strong>Customer service:</strong> case summarisation, next-best action and routine resolutions.",
      "<strong>HR and employee service:</strong> answers and transactions for policy questions.",
      "<strong>Risk and compliance:</strong> control testing, evidence gathering and issue management.")
 + h2("Making It Work")
 + ul("Fix data quality in the CMDB, knowledge base and case records before scaling agents",
      "Define which actions agents may take alone and which need approval",
      "Measure outcomes (time to resolve, cost per case, error rates), not just usage",
      "Set up an AI governance forum that includes risk, compliance and business owners")
 + faqs(("What is ServiceNow AI Control Tower?", "ServiceNow's control plane for enterprise AI. It is designed to discover, observe, govern, secure and measure AI models and agents, both on ServiceNow and on other platforms."),
        ("Is agentic AI safe for regulated industries?", "It can be, with the right controls: limited permissions, human approval for high-risk actions, full audit trails and ongoing monitoring of outcomes."),
        ("Do agents replace workflows?", "No. On ServiceNow, agents work within workflows, which supply the data, approvals and records that make their actions accountable."))
 + end("The Bottom Line", "ServiceNow's agentic AI is most valuable where workflows and data are already in good shape. Start with well-understood processes, put governance in place from day one, and scale what you can measure.")
 + sources(S_SNOW, S_SNOW_ALL)}

LONG["servicenow-ai-agents-banking-use-cases"] = {"updated": "2026-12", "body": lead(
 "Banks already run large parts of operations, risk and service management on ServiceNow. That makes it a practical place to deploy AI agents, because governed workflows and clean data already exist there. Here are five use cases that deliver value without stretching risk appetite.")
 + keys("Start where ServiceNow already holds the process and the data.",
        "Keep humans in the loop for credit, payments and customer-impacting decisions.",
        "Use an AI governance layer, such as ServiceNow's AI Control Tower, to keep an audit trail of every agent action.")
 + h2("1. Customer Service Case Handling")
 + p("Agents can summarise cases, retrieve account context, draft responses and resolve routine requests such as address changes or statement copies. Complex or sensitive cases go to a human with the work already prepared.")
 + ul("Faster first response and resolution", "Consistent answers drawn from approved knowledge", "Human review for complaints and vulnerable customers")
 + h2("2. Card Disputes and Chargebacks")
 + p("Disputes are document-heavy and rule-driven. ServiceNow offers a disputes solution built with Visa, and agents can gather evidence, classify disputes, check scheme rules and prepare submissions for an analyst to approve.")
 + h2("3. Operational Resilience and Incident Response")
 + p("Agents can correlate alerts, identify affected business services, draft regulator and customer communications, and track remediation. This supports operational resilience expectations, where banks must show they can stay within impact tolerances.")
 + h2("4. Risk and Control Testing")
 + p("In integrated risk management, agents can collect evidence, test controls against defined criteria, flag exceptions and draft issue records. Control owners stay accountable, but spend less time gathering evidence.")
 + h2("5. KYC Refresh and Onboarding Operations")
 + p("Periodic KYC reviews involve chasing documents, checking registries and updating records. Agents can orchestrate these steps, pre-fill reviews and route exceptions, while final risk decisions stay with analysts.")
 + h2("Comparing the Five Use Cases")
 + table(["Use case", "Value", "Risk level", "Human role"],
         ["Customer service cases", "High volume, quick wins", "Low to medium", "Complaints, exceptions"],
         ["Card disputes", "Cost and speed", "Medium", "Approves submissions"],
         ["Incident response", "Resilience and speed", "Medium", "Decides on communications"],
         ["Control testing", "Analyst productivity", "Low", "Signs off results"],
         ["KYC refresh", "Backlog reduction", "Medium to high", "Makes risk decisions"])
 + h2("Governance First")
 + p("ServiceNow's AI Control Tower, expanded in 2026, is designed to discover, observe, govern, secure and measure AI agents across the enterprise. Banks should use it, or an equivalent, to log what each agent did and why, enforce permissions, and monitor outcomes. Regulators will expect that evidence.")
 + faqs(("Which banking use case should come first?", "Usually customer service case handling or control testing: high volume, well-defined and lower risk, with clear metrics."),
        ("Can AI agents make credit decisions on ServiceNow?", "They can support them by gathering data and preparing analysis, but credit decisions should stay with approved models and human decision-makers under your model-risk policy."),
        ("How do we measure success?", "Track time to resolve, cost per case, backlog, error and rework rates, and customer satisfaction before and after deployment."))
 + end("The Bottom Line", "The best first agents in a bank sit inside processes ServiceNow already runs. Start small, keep humans on the decisions that matter, and use governance tooling to prove every action to auditors and regulators.")
 + sources(S_SNOW, S_SNOW_ALL)}

S_BOE_PS = ("Bank of England: Final sterling-denominated systemic stablecoins policy statement and Code of Practice (15 December 2026)", "https://www.bankofengland.co.uk/paper/2026/ps/final-sterling-denominated-systemic-stablecoins-ps-and-code-of-practice")
S_BOE_JOINT = ("Bank of England and FCA: Approach to joint regulation of systemic stablecoin issuers (30 June 2026)", "https://www.bankofengland.co.uk/paper/2026/boe-and-fcas-approach-to-joint-regulation-of-systemic-stablecoin-issuers")
S_BOE_CP = ("Bank of England: Consultation on regulating systemic stablecoins (10 November 2025)", "https://www.bankofengland.co.uk/news/2025/november/boe-launches-consultation-on-regulating-systemic-stablecoins")
S_SC_FDIC = ("Sullivan & Cromwell: FDIC clarifies treatment of tokenized deposits and stablecoin reserve assets (10 December 2026)", "https://www.sullcrom.com/insights/memo/2026/December/FDIC-Clarifies-Treatment-Tokenized-Deposits-Stablecoin-Reserve-Assets")

LONG["bank-of-england-systemic-stablecoin-rules"] = {"updated": "2026-12", "body": lead(
 "On 15 December 2026 the Bank of England published its final policy statement and Code of Practice for sterling-denominated systemic stablecoins. "
 "The final regime is noticeably more workable than the 2025 proposals: per-person holding limits are gone, a smaller share of reserves must sit at the Bank, and eligible issuers get a central bank liquidity backstop. "
 "For banks in the UK, and for any institution that clears or settles sterling, the question is no longer whether sterling stablecoins will be regulated but what role to play once they are.")
 + keys("Per-holder limits proposed in 2025 have been replaced by a temporary issuance guardrail, initially set at £40 billion.",
        "Systemic issuers may hold up to 70% of backing assets in short-term UK government debt, with at least 30% in unremunerated deposits at the Bank of England.",
        "Eligible issuers can use a Bank of England liquidity facility as a backstop, and must process full redemption requests within 24 hours.",
        "Banking groups that want to issue must do so through a separate, non-deposit-taking and insolvency-remote entity with distinct branding.")
 + h2("What the Bank of England Published")
 + p("The package completes a process that began with a consultation in November 2025 and continued with a policy statement and draft Code of Practice in June 2026. "
     "The regime applies to sterling stablecoins that HM Treasury recognises as systemic, meaning they are used widely enough for payments that a failure could affect financial stability. "
     "The Bank will regulate these issuers for prudential risk, while the FCA regulates them for conduct, financial crime and consumer outcomes.")
 + p("Non-systemic issuers sit under the FCA's new cryptoasset regime. The FCA opened its authorisation window for qualifying stablecoin issuance on 30 September 2026, and the joint Bank and FCA approach paper indicates that FCA authorisation will be needed for UK stablecoin issuance from 25 October 2027. "
     "An issuer that grows large enough to be recognised as systemic moves into joint supervision, with the Bank taking on prudential oversight.")
 + h2("What Changed from the 2025 Proposals")
 + p("The most-discussed change is the removal of holding limits. The November 2025 consultation had proposed temporary caps of £20,000 per coin for individuals and £10 million for businesses. "
     "Industry argued that per-holder limits would be costly to enforce across wallets and would discourage everyday use. The Bank has instead chosen an aggregate cap on issuance, which it describes as cheaper and easier to implement.")
 + table(["Design point", "November 2025 consultation", "Final regime (December 2026)"],
         ["Limits on use", "Temporary holding limits: £20,000 per coin for individuals, £10 million for businesses", "No per-holder limits; temporary issuance guardrail initially £40 billion"],
         ["Backing assets", "Up to 60% short-term UK government debt, 40% unremunerated Bank deposits", "Up to 70% short-term UK government debt, at least 30% unremunerated Bank deposits"],
         ["Liquidity support", "Bank considering central bank liquidity arrangements", "Eligible issuers can access a Bank liquidity facility, as a backstop and subject to approval"],
         ["Redemption", "Prompt redemption at par", "Full redemption requests processed within 24 hours"])
 + p("The Bank has kept one point its critics wanted changed: deposits held at the Bank as backing will remain unremunerated. That still limits the income an issuer can earn on its reserves, and it will shape which business models are viable.")
 + h2("How the UK Compares with the US")
 + p("The timing invites comparison with Washington. On 10 December 2026 the FDIC approved its final rule implementing the GENIUS Act for the banks it supervises, which lets them issue payment stablecoins through subsidiaries. The rule takes effect on 18 January 2027. "
     "Both regimes require full backing and redemption at par, and both push bank issuance into a separate legal entity. The main differences are in the reserve mix and the role of the central bank.")
 + table(["Feature", "UK (Bank of England, systemic issuers)", "US (GENIUS Act, FDIC rule)"],
         ["Who may issue", "Authorised issuers; banking groups through a separate, insolvency-remote entity", "Permitted issuers, including subsidiaries of insured banks"],
         ["Reserves at the central bank", "At least 30%, unremunerated", "No equivalent central bank deposit requirement"],
         ["Central bank liquidity", "Backstop facility for eligible issuers", "Not part of the FDIC rule"],
         ["Deposit insurance", "Not applicable to stablecoin holders", "Reserves held at banks are not insured on a pass-through basis to holders"],
         ["Tokenized deposits", "Not the focus of this regime", "FDIC says tokenized deposits that meet the legal definition of a deposit are treated as deposits"])
 + h2("What This Means for Banks")
 + p("The final rules make sterling stablecoins a realistic part of the UK payments landscape, but they also make clear that a stablecoin is not a bank deposit. Banks need to decide which side of that line they want to stand on, and plan for both.")
 + ul("<strong>Decide on issuance structure early.</strong> The PRA expects a banking group's stablecoin to sit in a separate, non-deposit-taking, insolvency-remote entity with its own branding. That has capital, governance and brand implications, and it is a reason many banks will prefer tokenized deposits for their own clients.",
      "<strong>Prepare to bank the issuers.</strong> Issuers will need operating accounts, settlement services, custody of government debt and payment-system access. This is a fee-earning opportunity for transaction banks, with enhanced due diligence attached.",
      "<strong>Model the deposit impact.</strong> With no holding limits, retail and corporate balances could move into stablecoins over time. Treasury and ALM teams should run scenarios on funding and liquidity, even though the £40 billion guardrail caps the early market.",
      "<strong>Align financial-crime controls.</strong> The FCA leads on anti-money-laundering supervision of issuers, and the 24-hour redemption clock only starts once a request is complete. Banks that provide on- and off-ramps need monitoring that covers on-chain flows.",
      "<strong>Watch the open items.</strong> Statutory trust powers depend on government legislation, and the Bank and FCA plan to finalise their joint approach in 2027. Product launches should be phased around those milestones.")
 + h2("A Note for Banks Outside the UK")
 + p("Banks in the Gulf, Southeast Asia and the EU should not treat this as a domestic UK story. Sterling is a major trade and treasury currency, and London is a hub for correspondent banking. "
     "A regulated sterling stablecoin with central bank backstops could become a settlement option for cross-border clients, and its design choices (a reserve share at the central bank and an aggregate issuance cap) offer a template that other central banks may study.")
 + faqs(("Are there limits on how much sterling stablecoin a person can hold?", "Not under the final regime. The Bank of England dropped the per-holder limits it proposed in 2025 and replaced them with a temporary cap on total issuance, initially set at £40 billion."),
        ("Can a UK bank issue its own stablecoin?", "A banking group can, but the PRA expects issuance through a separate, non-deposit-taking and insolvency-remote entity with distinct branding. A bank that wants to keep the activity on its own balance sheet would look at tokenized deposits instead."),
        ("When do the rules apply?", "Some elements, such as statutory trust arrangements, depend on government legislation, and the Bank and FCA plan to finalise their joint approach in 2027. The FCA's authorisation regime for stablecoin issuance is already open, with authorisation required for UK issuance from 25 October 2027 according to the joint Bank and FCA approach paper."))
 + end("The Bottom Line", "The UK now has a usable rulebook for sterling stablecoins that is more open than the 2025 proposals suggested. Banks have roughly a year before the full regime bites. Use it to choose a role (issuer, service provider to issuers, or tokenized-deposit alternative) and to test the liquidity and compliance implications of each.")
 + sources(S_BOE_PS, S_BOE_JOINT, S_BOE_CP, S_SC_FDIC)}

S_BDF_PR = ("Banque de France and Euroclear: Tokenised commercial paper brought to the market (15 December 2026)", "https://www.banque-france.fr/en/press-release/banque-de-france-and-euroclear-bring-tokenised-commercial-paper-market")
S_BDF_PYTH = ("Banque de France: Pythagore project, NEU CP and NEU MTN market modernisation", "https://www.banque-france.fr/en/pythagore-project-neu-cp-neu-mtn-market-modernization")
S_BDF_2025 = ("Banque de France and Euroclear: Project launch announcement (10 October 2025)", "https://www.banque-france.fr/en/press-release/banque-de-france-and-euroclear-tokenize-short-term-debt-paris")
S_EC_PYTH = ("Euroclear: Pythagore, digitalising the NEU CP market through DLT", "https://www.euroclear.com/innovation/en/digital-assets/pythagore.html")
S_ECB_PONTES = ("European Central Bank: Pontes", "https://www.ecb.europa.eu/paym/target/pontes/html/index.en.html")
S_ECB_PR = ("European Central Bank: Eurosystem brings central bank money to tokenised finance (21 September 2026)", "https://www.ecb.europa.eu/press/pr/date/2026/html/ecb.pr260921~e754847a7b.en.html")

LONG["banque-de-france-euroclear-tokenised-commercial-paper"] = {"updated": "2026-12", "body": lead(
 "On 15 December 2026 the Banque de France and Euroclear launched the operational infrastructure for tokenised Negotiable European Commercial Paper (NEU CP), with the first issuances scheduled for the same week. "
 "The French short-term debt market has about €300 billion outstanding, and the two institutions describe it as the largest euro-denominated short-term debt market in the EU. "
 "What makes this launch matter beyond France is how it settles: tokenised paper is exchanged against tokenised central bank money through Pontes, the Eurosystem's bridge between DLT platforms and TARGET services.")
 + keys("Project Pythagore has moved from design into production, with eight first-wave issuers including Crédit Agricole, BPI France, Caisse des Dépôts and SFIL.",
        "Securities and cash settle together on a delivery-versus-payment basis in central bank money, using the Eurosystem's Pontes service, which went live on 21 September 2026.",
        "Tokenised issuance is designed to sit inside the existing NEU CP market rather than create a separate digital market.",
        "The Banque de France treats 2027 as a ramp-up year, with migration of the market to Euroclear's new infrastructure planned by 2028.")
 + stats("Pythagore at a glance",
         ("€300bn", "NEU CP outstanding, the largest euro short-term debt market in the EU"),
         ("8", "first-wave issuers of tokenised paper"),
         ("~50", "market firms involved in preparing the launch"),
         ("14 months", "of joint work before the infrastructure went live"),
         cap="Source: Banque de France and Euroclear joint release, 15 December 2026.")
 + h2("What Was Launched")
 + p("Pythagore was announced in October 2025 as a joint project to modernise the NEU CP market using distributed ledger technology. "
     "Fourteen months later, and after work with around fifty market firms, the infrastructure is operational. Euroclear runs the DLT platform, which covers the life of a tokenised security from issuance to redemption and connects to existing market infrastructure. "
     "The Banque de France, which oversees the NEU CP market, co-leads the project.")
 + p("The first wave brings in eight issuers: Crédit Agricole S.A., BRED Banque Populaire, BPI France, Caisse des Dépôts et Consignations, Crédit Mutuel Arkéa, SFIL, Crédit Agricole CIB and LMA SA. "
     "On the buy side and in the intermediary chain, the launch names Amundi, Arkéa Asset Management, the European Investment Bank, CACEIS, BNP Paribas Securities Services, Ostrum and Uptevia, alongside several of the issuing banks and the Banque de France itself.")
 + p("Euroclear describes the platform as multi-asset and multi-CSD, and built so that it can later support NEU MTN, the medium-term note segment. Its project page also says the platform is designed to be ready for round-the-clock operation.")
 + h2("Why the Pontes Link Matters")
 + p("Most tokenisation pilots of the last few years settled the cash leg in commercial bank money, in a stablecoin, or in a one-off central bank experiment. That limited how far large institutions were willing to scale. "
     "Pontes changes the picture for the euro area. It connects authorised market DLT platforms to TARGET services, so that the cash side of a tokenised trade can settle in central bank money, either with cash tokens on the Eurosystem's platform or in T2, the Eurosystem's real-time gross settlement system. "
     "A hash-link protocol ties the two legs together, so that a delivery-versus-payment trade either completes on both sides or not at all.")
 + flow("How a tokenised NEU CP trade settles",
         ("Trade agreed", "Issuer, dealer and investor agree the terms of a tokenised NEU CP deal."),
         ("Securities leg", "The tokenised paper is recorded and moved on Euroclear's DLT platform."),
         ("Cash leg", "Payment is made in central bank money through Pontes, as cash tokens or in T2."),
         ("Hash-link", "The two legs are locked together: both settle, or neither does.", "key"),
         ("Settled", "The buyer holds the tokens and the seller holds central bank money."),
         cap="Simplified view based on the ECB's Pontes description and the Banque de France and Euroclear release.")
 + p("According to the joint release, Pythagore is the first use case of the tokenisation features in Pontes. Access to Pontes at launch requires a T2 connection, which means the service is aimed at banks and market infrastructures rather than end investors. "
     "The ECB has said further features and longer operating hours will be added step by step.")
 + compare("Conventional vs tokenised NEU CP", "Conventional", "Tokenised (Pythagore)",
         ("Ownership record", "Book entries at the central securities depository", "Tokens on Euroclear's DLT platform, linked to existing infrastructure"),
         ("Cash settlement", "Central bank money through existing settlement links", "Central bank money via Pontes (cash tokens or T2), with synchronised DvP"),
         ("Operating hours", "Standard market hours", "Designed for longer hours and, in time, 24/7"),
         ("Market structure", "One NEU CP market", "Same market: an extra issuance channel, not a separate venue"),
         ("Timeline", "In place today", "Live December 2026, ramp-up 2027, full migration targeted by 2028"),
         cap="Sources: Banque de France, Euroclear and ECB.")
 + timeline("From project to market",
         ("Oct 2025", "Banque de France and Euroclear announce Project Pythagore"),
         ("Sep 2026", "Eurosystem's Pontes goes live on 21 September"),
         ("Dec 2026", "Tokenised NEU CP infrastructure launched on 15 December", "now"),
         ("2027", "Ramp-up and automation year", "next"),
         ("By 2028", "NEU CP market migrates to Euroclear's new infrastructure", "next"),
         cap="Sources: Banque de France, Euroclear and ECB. Dates after December 2026 are plans, not commitments.")
 + h2("What This Means for Banks")
 + p("Commercial paper is a core funding and liquidity tool. Once a market of this size starts to move on-chain, the change reaches treasury, custody, operations and risk teams, not only innovation labs.")
 + ul("<strong>Treasury and ALM.</strong> Banks that issue or invest in short-term paper should test how faster, potentially extended-hours settlement changes intraday liquidity needs, collateral timing and cash forecasting. Atomic settlement removes some principal risk but leaves less room to fund positions late in the day.",
      "<strong>Connectivity to Pontes.</strong> Euro-area banks with T2 access should decide whether to connect directly, through a market DLT operator, or through an agent bank. Banks outside the euro area will usually reach it through a correspondent or custodian, and should ask those providers about their plans.",
      "<strong>Custody and asset servicing.</strong> Custodians will need to hold, report and service tokenised instruments alongside conventional ones, with one set of client statements and reconciliations. Mismatched records between ledgers are the main operational risk to manage.",
      "<strong>Issuer readiness.</strong> Issuing banks need documentation, issuing-and-paying-agent processes and accounting that work for both channels during a long transition period.",
      "<strong>Risk and regulatory reporting.</strong> Market, liquidity and operational risk frameworks should recognise tokenised securities and smart-contract processes explicitly, rather than treating them as exceptions.")
 + h2("A Note for Banks Outside Europe")
 + p("For banks in the Gulf, Southeast Asia, the UK and the US, the lesson is about design rather than geography. Central banks in Singapore, Hong Kong and the UAE are also testing tokenised money and securities, and the debate everywhere is whether tokenised assets should settle in central bank money or in private tokens. "
     "Pythagore shows a central bank choosing to bring tokenised instruments into an existing, regulated market and to settle them in its own money. "
     "International banks that issue or invest in euro paper will meet this infrastructure directly; others can use it as a reference model when local regulators consult on their own approach.")
 + faqs(("What is NEU CP?", "NEU CP, or Negotiable European Commercial Paper, is the French market for short-term debt securities issued by banks, companies and public bodies, supervised by the Banque de France. It is used mainly for short-term funding and cash management."),
        ("Is the tokenised paper settled in a stablecoin or a CBDC?", "Neither in the retail sense. The cash leg settles in central bank money through the Eurosystem's Pontes service, which links DLT platforms to TARGET services. This is wholesale central bank money available to banks and market infrastructures with T2 access."),
        ("Will the conventional NEU CP market be replaced?", "Not immediately. Tokenised issuance is designed to become part of the existing market. The Banque de France describes 2027 as a ramp-up year and plans for the market to migrate to Euroclear's new infrastructure by 2028."))
 + end("The Bottom Line", "Europe has moved tokenisation into a core funding market and settled it in central bank money. That is a stronger signal than any pilot. Banks that issue, invest in or service euro short-term paper should start planning their Pontes connectivity, their liquidity processes for faster settlement and their custody model now, while the market is still ramping up.")
 + sources(S_BDF_PR, S_BDF_PYTH, S_BDF_2025, S_EC_PYTH, S_ECB_PONTES, S_ECB_PR)}

S_BIS_SRP31 = ("Basel Framework SRP31: Interest rate risk in the banking book (version effective 1 January 2026)", "https://www.bis.org/committees/bcbs/basel-framework/81550/chapter.pdf")
S_BIS_FSI = ("BIS FSI summary: IRRBB, Pillar 2 standardised framework", "https://www.bis.org/fsi/fsisummaries/irrbb.htm")
S_BIS_RECAL = ("Basel Committee: Recalibration of shocks for interest rate risk in the banking book (16 July 2024)", "https://www.bis.org/bcbs/publ/d578.pdf")
S_BIS_P2 = ("Basel Committee: IRRBB, additional Pillar 2 guidance, consultative document (9 November 2026)", "https://www.bis.org/publications/interest-rate-risk-banking-book---additional-pillar-2-guidance")
S_EU_SOT = ("Commission Delegated Regulation (EU) 2024/856 on IRRBB supervisory outlier tests", "https://boe.es/doue/2024/856/L00001-00007.pdf")
S_EBA_SOT = ("EBA: Opinion updating the definition of a large decline in net interest income (27 April 2023)", "https://eba.europa.eu/publications-and-media/press-releases/eba-updates-definition-large-decline-net-interest-income")
S_EBA_HEAT = ("EBA: IRRBB Heatmap, medium to long term objectives (26 January 2026)", "https://www.eba.europa.eu/publications-and-media/press-releases/eba-outlines-medium-long-term-objectives-its-interest-rate-risk-banking-book-heatmap")
S_OCC_IRR = ("OCC: Interest Rate Risk Statistics Report, Fall 2026", "https://www.occ.gov/publications-and-resources/publications/interest-rate-risk-statistics-reports/files/pub-interest-rate-risk-statistics-fall-2026.pdf")
S_FED_SVB = ("Federal Reserve: Review of the supervision and regulation of Silicon Valley Bank, executive summary (April 2023)", "https://www.federalreserve.gov/publications/2023-april-svb-executive-summary.htm")
S_SAMA_IRRBB = ("SAMA Rulebook: Interest Rate Risk in the Banking Book", "https://rulebook.sama.gov.sa/en/node/8984")
S_CBUAE_IRRBB = ("CBUAE Rulebook: Interest Rate and Rate of Return Risk in the Banking Book Standards", "https://rulebook.centralbank.ae/node/2343")

LONG["irrbb-explained-eve-nii-outlier-tests"] = {"updated": "2026-12", "body": lead(
 "Interest rate risk in the banking book, usually shortened to IRRBB, is the risk that changes in interest rates hurt a bank's earnings or the value of its balance sheet. "
 "It sits outside the trading book, so it does not show up in daily market risk numbers, yet it was at the centre of the bank failures of March 2023. "
 "This guide explains how banks measure it, what supervisors test, how the rules differ across the EU, the US, Saudi Arabia and the UAE, and what is changing in 2027.")
 + keys("Banks measure IRRBB in two ways: the change in economic value of equity (ΔEVE) and the change in net interest income (ΔNII).",
        "The Basel standard sets six prescribed rate shocks and an outlier test: a fall in EVE of more than 15% of Tier 1 capital draws supervisory attention.",
        "The EU adds a second test on earnings: a fall in one-year NII of more than 5% of Tier 1 capital.",
        "Deposit behaviour is the assumption that matters most, and the one supervisors now challenge hardest.",
        "The Basel Committee is consulting on new Pillar 2 guidance until 9 February 2027.")
 + stats("IRRBB in four numbers",
         ("15%", "of Tier 1 capital: the Basel outlier threshold for a fall in EVE"),
         ("5%", "of Tier 1 capital: the EU threshold for a large fall in one-year NII"),
         ("6", "prescribed interest rate shock scenarios"),
         ("9 Feb 2027", "comment deadline for new Basel IRRBB guidance"),
         cap="Sources: Basel Framework SRP31; Commission Delegated Regulation (EU) 2024/856; Basel Committee consultative document, 9 November 2026.")
 + h2("What IRRBB Is")
 + p("A bank's banking book holds the loans, deposits, bonds and hedges it keeps to maturity or for the long term. When rates move, the income from those positions and their present value both change. "
     "The Basel Framework splits the risk into three types:")
 + ul("<strong>Gap risk:</strong> assets and liabilities reprice at different times, so a parallel or twisting yield curve changes the margin between them.",
      "<strong>Basis risk:</strong> two positions with similar tenors are priced off different reference rates, and those rates move apart.",
      "<strong>Option risk:</strong> customers or the bank can change the timing of cash flows, for example by prepaying a mortgage or withdrawing a deposit early.")
 + p("IRRBB is a Pillar 2 risk. There is no fixed capital charge in Pillar 1. Instead, banks measure it, set limits, hold capital through their internal capital assessment where needed, and disclose it. Supervisors review it and can require more capital or less risk.")
 + h2("EVE and NII: Two Lenses on the Same Risk")
 + p("Economic value of equity measures how the net present value of all banking book cash flows changes when rates move. It looks at the whole life of the balance sheet. "
     "Net interest income measures how interest earned minus interest paid changes over a fixed horizon, usually 12 months. It looks at near-term earnings. "
     "The two can point in opposite directions, which is why supervisors want both.")
 + compare("EVE vs NII", "Economic value (ΔEVE)", "Earnings (ΔNII)",
         ("Question answered", "How much is the balance sheet worth after a rate shock?", "How much will interest income change over the next year?"),
         ("Time horizon", "Full run-off of all positions", "Usually 12 months, on a run-off or constant balance sheet"),
         ("Typical weakness exposed", "Long fixed-rate assets funded by short or behavioural deposits", "Margins squeezed when deposit costs rise faster than asset yields"),
         ("Basel outlier test", "Yes: fall of more than 15% of Tier 1 capital", "No threshold in the standard; supervisors may add tests"),
         ("EU outlier test", "Yes: 15% of Tier 1 capital", "Yes: fall of more than 5% of Tier 1 capital"),
         cap="Sources: Basel Framework SRP31 and BIS FSI summary; Commission Delegated Regulation (EU) 2024/856.")
 + h2("The Six Shock Scenarios")
 + p("The Basel standard prescribes six interest rate shocks for measuring and disclosing ΔEVE: parallel up, parallel down, steepener (short rates down, long rates up), flattener (short rates up, long rates down), short rates up and short rates down. "
     "A bank's IRRBB exposure under the standard is the largest fall in EVE across the six.")
 + p("The size of each shock depends on the currency. In July 2024 the Basel Committee recalibrated the shocks, as the standard requires it to do from time to time. It extended the data to December 2023, switched to local, currency-specific factors, raised the calibration from the 99th to the 99.9th percentile and moved rounding from 50 to 25 basis points. "
     "The recalibrated shocks apply from 1 January 2026. The EU sets its own post-shock floor, starting at minus 150 basis points for immediate maturities and rising by 3 basis points a year until it reaches zero.")
 + flow("How a bank measures IRRBB",
         ("Map cash flows", "Slot every banking book position into repricing time buckets, by currency."),
         ("Set behaviour", "Model deposit run-off, prepayments and early withdrawals."),
         ("Apply shocks", "Run the six prescribed scenarios plus the bank's own stress scenarios."),
         ("Measure", "Calculate ΔEVE and ΔNII for each scenario.", "key"),
         ("Act", "Compare with limits and outlier tests, hedge, hold capital and disclose."),
         cap="Simplified view based on Basel Framework SRP31 and the EU outlier-test regulation.")
 + h2("Why Deposit Assumptions Decide the Answer")
 + p("Current and savings accounts have no contractual maturity, but many stay with a bank for years. How long a bank assumes they stay, and how fast their rates follow the market, often matters more than any other input. "
     "An optimistic assumption makes long fixed-rate assets look well hedged; a cautious one shows a large mismatch.")
 + p("The Basel standardised framework caps what banks may assume. For retail transactional deposits, at most 90% can be treated as stable core balances, with an average maturity of no more than five years. "
     "The caps are 70% and 4.5 years for retail non-transactional deposits, and 50% and four years for wholesale deposits.")
 + stats("Basel caps on non-maturity deposits",
         ("90%", "retail transactional: maximum core share, average maturity up to 5 years"),
         ("70%", "retail non-transactional: up to 4.5 years"),
         ("50%", "wholesale: up to 4 years"),
         cap="Source: Basel Framework SRP31.112, Table 4.")
 + p("The cost of getting this wrong is well documented. The Federal Reserve's review of Silicon Valley Bank found that the bank had breached its long-term interest rate risk limits on and off since 2017, and that in April 2022 it changed its deposit duration assumptions to address a limit breach rather than reduce the risk. "
     "It also removed interest rate hedges in the same period.")
 + h2("How the Rules Differ by Region")
 + p("The Basel standard is the common base, but each supervisor applies it in its own way.")
 + ul("<strong>European Union.</strong> A delegated regulation in force since May 2024 sets the six EVE scenarios, a 15% of Tier 1 EVE test, and an NII test on the parallel up and down shocks with a 5% of Tier 1 threshold. The 5% figure was set in 2023, up from the 2.5% the EBA first proposed, because of rate conditions at the time. Its January 2026 heatmap report found outlier numbers had improved but noted that ΔEVE and ΔNII results remain asymmetric.",
      "<strong>United States.</strong> The OCC publishes statistics from its examinations of 791 midsize and community banks. In its Fall 2026 report, the median bank showed an 8% fall in 12-month NII and a 7% fall in EVE under a 400 basis point drop in rates.",
      "<strong>Saudi Arabia.</strong> SAMA's IRRBB rules applied from 1 January 2018. They moved the outlier threshold from 20% of total capital to 15% of Tier 1, require Pillar 3 disclosure of ΔEVE and ΔNII under the six scenarios, and set a zero floor on shocked rates.",
      "<strong>United Arab Emirates.</strong> The Central Bank of the UAE's standards require monthly repricing schedules on contractual and behavioural bases, at least a 200 basis point parallel shock up and down, and quarterly reporting. Banks offering Islamic financial services must apply the same principles to rate of return risk.")
 + timeline("How IRRBB rules have developed",
         ("2004", "Basel Committee publishes its interest rate risk principles"),
         ("Apr 2016", "Revised IRRBB standard with six shocks and a 15% of Tier 1 outlier test"),
         ("2018", "Implementation of the 2016 standard begins, including in Saudi Arabia"),
         ("May 2024", "EU outlier-test regulation enters into force"),
         ("Jan 2026", "Recalibrated Basel shocks take effect"),
         ("Nov 2026", "Basel consults on additional Pillar 2 guidance", "now"),
         ("Feb 2027", "Consultation closes on 9 February", "next"),
         cap="Sources: BIS FSI summary; SAMA Rulebook; Delegated Regulation (EU) 2024/856; Basel Committee publications of July 2024 and November 2026.")
 + h2("What Is Changing in 2027")
 + p("On 9 November 2026 the Basel Committee published a consultation on additional Pillar 2 guidance for IRRBB, with comments due by 9 February 2027. "
     "It responds to weaknesses seen during a period of high inflation, sharp rate rises and market volatility. The proposals cover model risk management and validation, stress testing, IRRBB controls, the treatment of embedded gains and losses in securities portfolios, short- and medium-term earnings indicators, and a new set of supervisory information to help supervisors compare banks and spot outliers earlier.")
 + h2("What This Means for Banks")
 + p("IRRBB is moving from a technical calculation owned by treasury to a board-level risk with closer supervisory scrutiny. Banks in every region should check five things now:")
 + ul("<strong>Deposit models.</strong> Test core-deposit and pass-through assumptions against recent behaviour, and document why they hold under stress, not only in calm markets.",
      "<strong>Both lenses.</strong> Report ΔEVE and ΔNII side by side to the asset and liability committee, with limits for each, so a hedge that helps one does not quietly hurt the other.",
      "<strong>Securities portfolios.</strong> Track unrealised gains and losses on held-to-maturity and available-for-sale books, since the Basel consultation brings them into scope.",
      "<strong>Data and models.</strong> Make cash-flow data, behavioural models and shock engines traceable and independently validated, ready for the proposed supervisory information.",
      "<strong>Islamic banking.</strong> Banks in the Gulf and Southeast Asia with Islamic windows should apply the same rigour to rate of return risk and displaced commercial risk.")
 + p('For banks reviewing their framework, our <a href="services/asset-liability-management-alm-consulting.html">asset and liability management services</a> cover IRRBB measurement, behavioural modelling and ALCO reporting.')
 + faqs(("What is the difference between IRRBB and market risk?", "Market risk covers positions in the trading book, which are valued daily and carry a Pillar 1 capital charge. IRRBB covers interest rate risk in the banking book, such as loans, deposits and investment securities held for the long term, and is handled under Pillar 2."),
        ("What is the IRRBB supervisory outlier test?", "It compares the largest fall in a bank's economic value of equity under the prescribed rate shocks with its Tier 1 capital. Under the Basel standard, a fall of more than 15% of Tier 1 capital marks the bank as an outlier. The EU also tests whether one-year net interest income falls by more than 5% of Tier 1 capital."),
        ("Do banks hold Pillar 1 capital for IRRBB?", "No. IRRBB is a Pillar 2 risk. Banks assess the capital they need for it in their internal capital assessment, and supervisors can require more capital or a lower risk position if they find the exposure excessive."))
 + end("The Bottom Line", "IRRBB rewards banks that understand their deposits and penalises those that rely on convenient assumptions. Measure both value and earnings, test the behavioural models hard, and use the Basel consultation window to prepare for closer supervision in 2027.")
 + sources(S_BIS_SRP31, S_BIS_FSI, S_BIS_RECAL, S_BIS_P2, S_EU_SOT, S_EBA_SOT, S_EBA_HEAT, S_OCC_IRR, S_FED_SVB, S_SAMA_IRRBB, S_CBUAE_IRRBB)}

S_ENBD = ("Emirates NBD: First bank in the region to launch agentic commerce capabilities and payment passkeys (14 December 2026)", "https://www.emiratesnbd.com/en/media-center/emirates-nbd-becomes-first-bank-in-the-region-to-launch-agentic-commerce-capabilities")
S_ENBD_LEAP = ("Emirates NBD: Why banks should build their own agentic AI framework", "https://www.emiratesnbd.com/en/innovation/insights/why-banks-should-build-their-own-agentic-ai-framework")
S_FCA_AGENTS = ("FCA: Personal AI agents, good practice and areas for improvement (November 2026)", "https://www.fca.org.uk/publications/good-and-poor-practice/personal-ai-agents")
S_MC_AGENTPAY = ("Mastercard: Mastercard unveils Agent Pay (29 April 2025)", "https://www.mastercard.com/mea/en/news-and-trends/press/2025/april/mastercard-unveils-agent-pay-pioneering-agentic-payments-technology-to-power-commerce-in-the-age-of-ai.html")
S_VISA_ICC = ("Visa: Visa opens the door to AI-driven shopping for businesses worldwide (8 April 2026)", "https://investor.visa.com/news/news-details/2026/Visa-Opens-the-Door-to-AI-Driven-Shopping-for-Businesses-Worldwide/default.aspx")
S_GN_OTP = ("Gulf News: UAE banks ordered to tighten anti-fraud security beyond OTPs (May 2026)", "https://gulfnews.com/amp/story/business/banking/uae-banks-ordered-to-tighten-anti-fraud-security-beyond-otps-1.500548327")

LONG["emirates-nbd-agentic-commerce-ai-shopping-agents"] = {"updated": "2026-12", "body": lead(
 "On 14 December 2026 Emirates NBD became the first bank in the Gulf to let its cardholders connect AI shopping agents to their cards and control them from the bank's own app. "
 "Through a new Agentic Control Centre in the ENBD X app, customers can see which agents are linked to their cards, set monthly and per-transaction spending limits, and follow every purchase an agent makes for them. "
 "The launch is small in scope, but it answers a question every card issuer now faces: when software starts paying on a customer's behalf, who sets the rules, and where do they live?")
 + keys("Emirates NBD cardholders can now manage AI agents linked to their cards, with monthly and per-transaction limits and a view of each purchase.",
        "The bank also launched payment passkeys for Visa and Mastercard credit cards, replacing passwords and SMS passcodes with tokenised payments and device biometrics.",
        "Card networks have built the rails (Mastercard Agent Pay and Visa Intelligent Commerce), but issuers decide how much control customers get and how disputes are handled.",
        "The UK FCA's November 2026 good-practice review gives banks a usable checklist: identify the agent, check its mandate, record what it does and keep strong authentication.")
 + stats("The launch at a glance",
         ("14 Dec 2026", "Emirates NBD launches agentic commerce in the ENBD X app"),
         ("2", "limits customers can set for each agent: monthly and per transaction"),
         ("2", "card networks for payment passkeys on credit cards: Visa and Mastercard"),
         ("4", "agent protocols Visa's Intelligent Commerce Connect supports"),
         cap="Sources: Emirates NBD release, 14 December 2026; Visa release, 8 April 2026.")
 + h2("What Emirates NBD Launched")
 + p("The announcement has two parts. The first is agentic commerce. AI agents connected to a customer's card can complete purchases within controls that the customer sets, and the Agentic Control Centre gives one place to review those agents, set limits and monitor what they buy. "
     "The second is payment passkeys. These combine payment tokenisation with fingerprint or face recognition on the customer's device, so online card payments no longer depend on passwords or one-time passcodes. Emirates NBD says it is the first bank in the region to let customers create both Visa and Mastercard passkeys for their credit cards.")
 + p("The two features belong together: an agent needs a credential it can use safely, and the bank needs proof that the customer agreed. The release does not name the AI platforms that can connect or give rollout figures.")
 + p("Passkeys also fit the UAE central bank's push for licensed institutions to move beyond single-factor checks such as SMS passcodes.")
 + h2("How an Agentic Card Payment Works")
 + p("Card networks have spent the last two years building the rails for this. Mastercard launched Agent Pay in April 2025, built on agentic tokens that extend the tokenisation already used for mobile wallets and card-on-file payments. Under Agent Pay, AI agents must be registered and verified before they can pay, and consumers decide what an agent may buy. "
     "Visa's Intelligent Commerce portfolio offers tokenisation, spend controls and authentication for agents, and in April 2026 it added Intelligent Commerce Connect, a single integration that supports four agent protocols, including the Trusted Agent Protocol and the Agentic Commerce Protocol.")
 + flow("A card purchase made by an AI agent",
         ("Customer sets the mandate", "The customer links an agent to a card and sets what it may spend."),
         ("Agent gets a token", "The agent pays with a tokenised credential, not the card number."),
         ("Limits are checked", "The issuer checks the purchase against the customer's limits.", "key"),
         ("Consent confirmed", "Strong authentication, such as a passkey, confirms the payment."),
         ("Activity is recorded", "The bank logs the agent, its permissions and the purchase."),
         cap="Simplified view based on the Emirates NBD release, Mastercard's Agent Pay release and the FCA's November 2026 review.")
 + p("The third step matters most for an issuer. Networks can verify an agent and protect the credential, but only the issuer holds the customer relationship, the limits and the fraud models. That is why Emirates NBD keeps the controls in its own app.")
 + h2("What Changes for Issuers")
 + p("Agentic checkout changes who presses the pay button, and that affects authentication, limits and disputes.")
 + compare("Online card checkout: today and with AI agents", "Customer checkout", "Agent checkout",
           ("Who pays", "The customer completes checkout", "An agent completes checkout within set limits"),
           ("Credential", "Card details or a stored card", "A tokenised credential issued for the agent"),
           ("Authentication", "Password or one-time passcode", "Passkey with device biometrics"),
           ("Controls", "The card's overall credit limit", "Monthly and per-purchase limits per agent"),
           ("Dispute evidence", "The customer's own session", "The agent's identity, mandate and action log"),
           cap="Sources: Emirates NBD release, 14 December 2026; Mastercard Agent Pay release; FCA review of personal AI agents.")
 + p("Disputes are the hardest part. A purchase can sit within the customer's limits and still not be what the customer wanted, because the agent misread an instruction. Issuers will need evidence of what the agent was told and what it did, logged at the time of purchase.")
 + h2("What Regulators Expect")
 + p("No Gulf regulator has yet issued rules specific to AI shopping agents. The most detailed guide so far comes from the UK. In late November 2026 the FCA published a review of good practice and areas for improvement for firms that deal with personal AI agents. It creates no new rules, but it shows how existing payment, conduct and financial-crime rules apply.")
 + ul("<strong>Identify the agent.</strong> Firms should know whether a customer or an agent is acting, decide which agents to accept, and confirm their authority.",
      "<strong>Check the mandate.</strong> Firms should confirm what the customer has allowed, including time limits, transaction limits and actions that need active approval.",
      "<strong>Keep strong authentication.</strong> Allowing agents to pay without considering consent, or skipping strong customer authentication, is listed as poor practice.",
      "<strong>Record and monitor.</strong> Firms should record the agent's identity, authority and actions, and watch for unusual patterns such as many rapid transactions.",
      "<strong>Keep responsibility.</strong> Bringing in an agent does not move the firm's obligations to the agent provider.")
 + p("Emirates NBD's design lines up with much of this checklist: customer-set limits, monitoring in the bank's app and passkey authentication. Banks elsewhere can use the FCA list as a starting point while local rules develop.")
 + h2("What This Means for Banks")
 + ul("<strong>Own the controls.</strong> Put agent limits, revocation and purchase history in your own app. If the controls live only on the AI platform, the bank loses sight of its customer.",
      "<strong>Move authentication to passkeys first.</strong> Agentic payments rest on tokenised credentials and device-based authentication. Banks still relying on SMS passcodes should fix that before adding agents.",
      "<strong>Update dispute handling.</strong> Define what evidence you need when a customer says an agent got it wrong, and agree with schemes and merchants how agent logs will be shared.",
      "<strong>Extend fraud and AML monitoring.</strong> Agents can be hijacked or used to test stolen credentials at speed. Treat agent identity as a new signal in fraud models and set thresholds for unusual volumes.",
      "<strong>Govern the agents you build.</strong> Emirates NBD describes an in-house agent platform with audit logging and human oversight built in. Agent features need the same model-risk discipline as any AI system.")
 + faqs(("What is agentic commerce?", "Agentic commerce is shopping in which an AI agent searches, chooses and pays for goods or services on a customer's behalf, within limits the customer has set. Card networks support it with tokenised credentials issued for the agent, and banks control it through spending limits and authentication."),
        ("Is it safe to let an AI agent use my card?", "It depends on the controls. The safer designs give the agent a tokenised credential instead of the card number, let the customer set spending limits, require strong authentication and let the customer see and stop the agent's activity from the bank's app."),
        ("Who is liable if an AI agent makes the wrong purchase?", "There is no single answer yet. Card scheme rules and payment laws were written for purchases made by people, and regulators such as the UK FCA have said firms must set out liability, redress and dispute arrangements clearly rather than assume an agent shifts responsibility away from them."))
 + end("The Bottom Line", "Emirates NBD has shown what an issuer-led model for AI shopping looks like: the agent pays with a token, the customer sets the limits and the bank keeps the record. Card issuers elsewhere should decide now whether they want to own those controls, before AI platforms set the terms for them.")
 + sources(S_ENBD, S_ENBD_LEAP, S_FCA_AGENTS, S_MC_AGENTPAY, S_VISA_ICC, S_GN_OTP)}

S_FATF_USMER = ("FATF: Mutual Evaluation Report of the United States 2026 (1 December 2026)", "https://www.fatf-gafi.org/en/publications/Mutualevaluations/united-states-mer-2026.html")
S_FATF_RBA26 = ("FATF: Policy statement, Strategic Dialogue on an effective risk-based approach (7 December 2026)", "https://www.fatf-gafi.org/en/publications/risk-based-approach/strategic-dialogue-2026.html")
S_UST_FATF = ("US Treasury: FATF report recognizes US leadership in combating illicit finance (9 December 2026)", "https://home.treasury.gov/news/press-releases/sb0709")
S_FINCEN_NPRM = ("Federal Register: FinCEN proposed rule on AML/CFT programs (April 2026)", "https://www.federalregister.gov/documents/2026/04/10/2026-07033/anti-money-laundering-and-countering-the-financing-of-terrorism-programs")
S_FED_NPRM = ("Federal Register: Federal Reserve proposed rule on AML/CFT programs (9 July 2026)", "https://www.federalregister.gov/documents/2026/07/09/2026-13919/anti-money-laundering-and-countering-the-financing-of-terrorism-programs")

LONG["fatf-us-mutual-evaluation-2026-what-banks-should-do"] = {"updated": "2026-12", "body": lead(
 "On 1 December 2026 the Financial Action Task Force (FATF) published its first full assessment of the United States' anti-money-laundering system in ten years. "
 "The verdict is mixed. The FATF calls the US regime mature and highly capable, and rates its use of financial intelligence, asset recovery and terrorist-financing work highly. "
 "But it finds long-standing gaps in company ownership transparency and in the coverage of lawyers, accountants and real estate agents, and it has placed the US in enhanced follow-up. "
 "A week later the FATF launched new principles calling on countries to move away from defensive, box-ticking compliance. Together the two documents point to where bank AML programmes are heading in 2027.")
 + keys("The US was rated high on four of eleven effectiveness outcomes, substantial on five and low on two: preventive measures and the transparency of companies and trusts.",
        "Three FATF Recommendations, all about non-financial businesses and professions such as lawyers and real estate agents, were rated non-compliant.",
        "The US is in enhanced follow-up, not on any FATF list, and has three years to act on its key recommended actions.",
        "With gatekeepers largely outside the rules and a narrow beneficial ownership register, US banks remain the main line of defence, while proposed rules would let them focus resources on higher risks.")
 + stats("The US evaluation at a glance",
         ("4 / 5 / 2", "effectiveness outcomes rated high, substantial and low"),
         ("3", "Recommendations rated non-compliant, all on non-financial professions"),
         ("3 years", "to complete the key recommended actions"),
         ("250m+", "Bank Secrecy Act reports that more than 460 agencies can query"),
         cap="Source: FATF, APG and CFATF, Mutual Evaluation Report of the United States, 1 December 2026.")
 + h2("What the FATF Found")
 + p("The evaluation was carried out jointly by the FATF and two regional bodies, the Asia/Pacific Group on Money Laundering and the Caribbean Financial Action Task Force, with an on-site visit in March 2026. "
     "On effectiveness, the US scored high on international cooperation, confiscation, money laundering investigations and the targeting of proliferation financing. The report credits US authorities with USD 18.1 billion paid into federal forfeiture funds between fiscal years 2021 and 2025, and notes that more than 460 agencies can directly search over 250 million Bank Secrecy Act reports.")
 + p("The two low ratings tell the more important story for banks. The first is on preventive measures. Banks and other financial institutions are well covered, but lawyers, accountants, trust and company service providers and real estate agents largely sit outside comprehensive anti-money-laundering obligations. "
     "The second is on companies and trusts. The FATF notes that the rules implementing the Corporate Transparency Act exclude domestic companies and US persons from beneficial ownership reporting, so the federal register covers only part of the highest-risk legal entities, and state registries generally do not collect this information.")
 + timeline("From assessment to new principles",
            ("Mar 2026", "FATF assessors visit the United States"),
            ("Apr 2026", "FinCEN proposes reformed AML/CFT programme rules"),
            ("Oct 2026", "FATF plenary adopts the US report"),
            ("1 Dec 2026", "Report published; US placed in enhanced follow-up", "now"),
            ("7 Dec 2026", "FATF launches principles for a risk-based approach"),
            ("Next 3 years", "US to complete its key recommended actions", "next"),
            cap="Sources: FATF report and policy statement; US Treasury release, 9 December 2026; Federal Register.")
 + h2("What Enhanced Follow-Up Means")
 + p("Enhanced follow-up is not the FATF grey list. It means the US will report back to the FATF more often on how it is fixing the weaknesses. The priority actions are to improve transparency of beneficial ownership and to bring the gatekeeper professions inside the anti-money-laundering rules. "
     "The US Treasury welcomed the report on 9 December, pointing to the strengths it records and saying the recommendations support its work to modernise the Bank Secrecy Act rules.")
 + h2("The Reform Already Under Way")
 + p("That modernisation is already in motion. In April 2026 FinCEN proposed new rules for bank AML/CFT programmes, and the Federal Reserve published a matching proposal in July. The comment periods have closed, and as far as published records show, the rules have not yet been finalised.")
 + compare("Bank AML programmes: current rule and 2026 proposals", "Current rule", "2026 proposals",
           ("Risk assessment", "Expected in practice, not explicit", "An explicit, documented process, updated after big changes"),
           ("National priorities", "Not built into the rule", "Reviewed and reflected in the risk assessment"),
           ("Resources", "Not addressed", "More attention to higher risks, less to lower"),
           ("Enforcement trigger", "Not defined", "Significant or systemic failure of a sound programme"),
           cap="Sources: FinCEN proposed rule, April 2026; Federal Reserve proposed rule, July 2026.")
 + p("The proposals and the FATF's new principles point the same way. The FATF policy statement, agreed in early December, asks countries to judge anti-money-laundering systems by outcomes, to reward proportionate measures, to discourage overly defensive behaviour and to allow simplified measures where risk is lower.")
 + h2("What This Means for Banks")
 + ul("<strong>Do not rely on the register alone.</strong> With domestic companies outside federal beneficial ownership reporting, banks still need to collect and verify ownership information themselves, especially for shell companies and complex structures.",
      "<strong>Watch gatekeeper risk.</strong> Accounts used by law firms, company formation agents and property intermediaries carry the risks the FATF found unregulated. Review how your monitoring treats client money accounts and pooled funds.",
      "<strong>Build the risk assessment now.</strong> The proposed rules make a documented risk assessment, linked to national priorities, the centre of the programme. Banks that build one now will be ready whatever the final text says.",
      "<strong>Use the room to re-allocate.</strong> The proposals and FATF principles support spending less on low-risk alerts and more on serious threats. Keep evidence that shows why each shift is justified.",
      "<strong>For banks outside the US:</strong> correspondent banks in the Gulf, Europe and Southeast Asia should note the findings in their country risk assessments of the US, especially on corporate transparency, without treating enhanced follow-up as a listing.")
 + faqs(("Is the United States on the FATF grey list?", "No. The US has been placed in enhanced follow-up, which means more frequent reporting to the FATF on its progress. It is not on the list of jurisdictions under increased monitoring."),
        ("Why does the FATF focus on lawyers and real estate agents?", "These professions help create companies, move client money and buy property, which criminals use to hide the source of funds. The FATF found that in the US they largely sit outside comprehensive anti-money-laundering obligations, so three of its Recommendations on them were rated non-compliant."),
        ("Has FinCEN finalised its new AML programme rule?", "Not as far as published records show. FinCEN proposed the rule in April 2026 and the Federal Reserve published a matching proposal in July 2026. The comment periods have closed, and banks are waiting for the final rules."))
 + end("The Bottom Line", "The FATF has told the US that its banks are well covered but its company register and gatekeeper professions are not. Until those gaps close, US banks will carry more of the burden. The good news is that rule-makers now want programmes built on real risk, not volume. Banks that use this period to build a sharp risk assessment will be ready for both.")
 + sources(S_FATF_USMER, S_UST_FATF, S_FATF_RBA26, S_FINCEN_NPRM, S_FED_NPRM)}

S_NGP_ABOUT = ("Nexus Global Payments: About Nexus", "https://nexusglobalpayments.org/about-nexus/")
S_NGP_SCOPE = ("Nexus Global Payments documentation: Scope of Nexus payments", "https://docs.nexusglobalpayments.org/payment-setup/scope-of-nexus-payments")
S_NGP_NTO = ("Nexus Global Payments: Appointment of the Nexus Technical Operator (February 2026)", "https://www.businesswire.com/news/home/20260209818123/en/Nexus-Global-Payments-Appoints-Technical-Operator")
S_NGP_CHAIR = ("Nexus Global Payments: First Board Chair and addition of Indonesia (1 February 2026)", "https://www.prnewswire.com/news-releases/nexus-global-payments-appoints-first-board-chair-and-expands-network-with-the-addition-of-indonesia-302675229.html")
S_BI_NEXUS = ("Bank Indonesia: BI joins Project Nexus (2 February 2026)", "https://www.bi.go.id/en/publikasi/ruang-media/news-release/Pages/sp_282426.aspx")
S_BIS_NEXUS = ("BIS Innovation Hub: Project Nexus", "https://www.bis.org/project/nexus")
S_BIS_NEXUS24 = ("BIS: Project Nexus completes blueprint for connecting instant payment systems (1 July 2024)", "https://www.bis.org/media-releases/20240701-project-nexus-completes-comprehensive-blueprint-connecting-domestic-instant-payment-systems")
S_MAS_NEXUS24 = ("MAS: Project Nexus completes comprehensive blueprint (1 July 2024)", "https://www.mas.gov.sg/news/media-releases/2024/project-nexus-completes-comprehensive-blueprint-for-connecting-domestic-ipses-globally")
S_BIS_NEXUS21 = ("BIS: Nexus, a blueprint for instant cross-border payments (28 July 2021)", "https://www.bis.org/publications/nexus-blueprint-instant-cross-border-payments")

LONG["project-nexus-explained-instant-cross-border-payments"] = {"updated": "2026-12", "body": lead(
 "Paying someone in your own country now takes seconds in most major economies. Paying someone in the next country can still take days, pass through several banks and cost a noticeable share of the amount sent. "
 "Project Nexus is the most advanced attempt to close that gap. It connects national instant payment systems through one shared hub, so a payment from Singapore to India or from Malaysia to the Philippines can arrive almost as quickly as a domestic transfer. "
 "Designed by the Bank for International Settlements (BIS), Nexus is now owned by six Asian central banks, a technical operator is building it, and go-live is targeted for 2027. This guide explains what Nexus is, how a payment works, and what banks should prepare.")
 + keys("Nexus is a hub that links domestic instant payment systems. Each system connects once and can then reach every other member.",
        "Nexus Global Payments, a not-for-profit company in Singapore, runs the scheme. Its members are the central banks of India, Indonesia, Malaysia, the Philippines, Singapore and Thailand.",
        "A joint venture of Malaysia's PayNet and Singapore's NETS is building the platform, with go-live targeted for 2027.",
        "The first version covers single account-to-account payments that need a currency conversion. QR-code and merchant payments are planned for later.")
 + stats("Nexus at a glance",
         ("6", "member countries"),
         ("1", "connection per payment system to reach all members"),
         ("60 sec", "target, sender to recipient, in most cases"),
         ("2027", "targeted go-live"),
         cap="Sources: Nexus Global Payments; BIS Innovation Hub project page; NTO appointment release, February 2026.")
 + h2("The Problem Nexus Solves")
 + p("Most cross-border payments still travel through correspondent banking: a chain of banks, each holding accounts with the next, each adding time, fees and compliance checks. "
     "Commenting on the 2024 blueprint, the Reserve Bank of India pointed to World Bank figures putting the average cost of sending USD 200 abroad at about 6.2%. "
     "Meanwhile, domestic instant payment systems have spread fast. Nexus Global Payments says payments now complete within seconds inside more than 100 countries.")
 + p("Central banks first tried to join these domestic systems one pair at a time. Bilateral links work, but they do not scale. Each new link needs its own legal agreement, technical build, FX arrangement and compliance set-up. "
     "With six countries, linking every pair directly would take 15 separate links. Through a hub, each country builds one connection, six in total, and a seventh member adds one more connection rather than six.")
 + compare("Bilateral links versus the Nexus hub", "Bilateral links", "Nexus hub",
           ("Connections for 6 countries", "15 separate links", "6, one per system"),
           ("Adding a new country", "A new link to every member", "One new connection"),
           ("Rules and standards", "Agreed pair by pair", "One scheme rulebook"),
           ("Message format", "Varies by link", "Common ISO 20022 specifications"),
           cap="Link counts are simple arithmetic for six members. Sources: BIS, 1 July 2024; MAS, 1 July 2024.")
 + h2("Who Runs Nexus")
 + p("The BIS published a first Nexus blueprint in July 2021, and its Innovation Hub ran the project from 2022. A prototype later connected test versions of the euro area's TARGET Instant Payment Settlement (TIPS), Malaysia's Real-time Retail Payments Platform and Singapore's FAST. "
     "In July 2024 the BIS and five Asian central banks completed a full blueprint covering the scheme rules, governance, commercial model and technology. The Reserve Bank of India joined the next phase, bringing India's Unified Payments Interface (UPI) into scope.")
 + p("In March 2025 the central banks of India, Malaysia, the Philippines, Singapore and Thailand founded Nexus Global Payments (NGP), a not-for-profit organisation incorporated in Singapore, and the BIS handed the project over to it. "
     "In February 2026 NGP appointed its first independent board chair, and Bank Indonesia moved from special observer to full member, committing to connect its BI-FAST system. "
     "In the same month NGP appointed a joint venture of PayNet and NETS, the payment system operators of Malaysia and Singapore, as the Nexus Technical Operator, supported by Amazon Web Services and Endava.")
 + timeline("From BIS idea to live network",
            ("Jul 2021", "BIS publishes the first Nexus blueprint"),
            ("Jul 2024", "Full blueprint completed; India joins the next phase"),
            ("Mar 2025", "Nexus Global Payments founded in Singapore"),
            ("Feb 2026", "Indonesia joins as sixth member; first board chair named"),
            ("Feb 2026", "PayNet–NETS joint venture appointed technical operator", "now"),
            ("2027", "Targeted go-live", "next"),
            cap="Sources: BIS; MAS; Bank Indonesia; Nexus Global Payments releases, February 2026.")
 + h2("How a Nexus Payment Works")
 + p("A Nexus payment is two domestic instant payments joined together. The sender's bank pays in the sender's currency on the home system, and the recipient's bank is paid in the recipient's currency on the destination system. "
     "In between, an FX provider converts the currency. Nexus itself carries the messages and applies the common rules.")
 + flow("A Nexus payment, step by step",
        ("Sender starts", "Enters a mobile number or account details in the bank's app"),
        ("Home leg", "Sender's bank pays out over the domestic instant payment system"),
        ("Nexus and FX", "Nexus routes the payment; an FX provider converts the currency", "key"),
        ("Destination leg", "The recipient's bank is paid over its own instant system"),
        ("Recipient paid", "Funds arrive, in most cases within 60 seconds of sending"),
        cap="Sources: Nexus Global Payments documentation; BIS Innovation Hub project page.")
 + p("NGP's documentation sets out the scope of the first version clearly:")
 + ul("<strong>In scope:</strong> account-to-account payments between people and businesses, in any direction, started with a proxy such as a mobile number or with account details.",
      "<strong>Cross-currency only:</strong> Nexus is built for payments that need a currency conversion. Payments in the same currency, even between two countries, are not supported.",
      "<strong>One payment per message:</strong> each ISO 20022 pacs.008 message carries a single transaction. Banks can split a bulk file and send each payment on its own.",
      "<strong>Not yet in scope:</strong> payments started by scanning a QR code, including merchant payments at the till or online. NGP says these will be added later.")
 + p("Each domestic leg follows the instant-payment standard of making funds available irrevocably within seconds, which NGP describes as typically within 20 seconds.")
 + h2("Nexus and Other Cross-Border Options")
 + p("Nexus does not replace correspondent banking, SWIFT or newer options such as stablecoins and tokenised deposits. It targets one specific job: everyday payments between people and businesses, in local currency, between countries whose domestic instant systems are connected. "
     "Large-value treasury payments, trade finance and same-currency transfers will continue to use other rails. For banks, the question is not which rail wins, but which rail each client payment should use.")
 + h2("What This Means for Banks")
 + p("<strong>In member countries</strong> (India, Indonesia, Malaysia, the Philippines, Singapore and Thailand), banks will decide how far to take part. The main questions are:")
 + ul("<strong>Your role:</strong> will you simply send and receive Nexus payments for your own customers, or also act as an FX provider and earn a margin on conversion?",
      "<strong>FX pricing:</strong> customers will see an instant, cross-border option next to your existing remittance products. Price and disclose it consistently, or risk losing the flow to competitors.",
      "<strong>Screening at instant speed:</strong> sanctions and fraud checks must finish within seconds. Review whether your screening engine, false-positive rates and escalation paths can meet that without manual queues.",
      "<strong>ISO 20022 readiness:</strong> Nexus uses ISO 20022 messages and APIs. Banks that have already migrated payment data to rich ISO 20022 fields will find onboarding easier.",
      "<strong>Operations:</strong> plan 24/7 support, liquidity in each currency if you provide FX, and exception handling for payments that fail.")
 + p("<strong>Banks outside the network</strong>, in the Gulf, Europe, the UK or the US, should watch Nexus as a model. A single hub with one rulebook is a far simpler route to instant cross-border payments than many bilateral links. "
     "Global banks with branches or subsidiaries in member countries may be able to take part locally, and corporates with Asian supply chains or workforces will ask why their payments cannot move as quickly.")
 + faqs(("Which countries are in Nexus?", "Nexus Global Payments has six member countries: India, Indonesia, Malaysia, the Philippines, Singapore and Thailand. Their central banks own the organisation. Indonesia moved from special observer to full member in February 2026."),
        ("When will Nexus go live?", "The technical operator appointed in February 2026 was scheduled to begin development in early 2026, and go-live is targeted for 2027. Each country will connect its domestic instant payment system, so not every route may open on the same day."),
        ("Can I pay a shop abroad with Nexus?", "Not in the first version. NGP's documentation says payments started by QR code, including merchant payments at the till or online, are out of scope for now and will be added later. The first phase covers account-to-account payments by mobile number or account details."))
 + end("The Bottom Line", "Nexus turns the idea of instant cross-border payments into a working scheme with owners, an operator and a target date. The rules favour banks that can screen, price FX and handle ISO 20022 data at instant speed. Banks in member markets have about a year to choose their role and get ready. Banks elsewhere should study the model, because a single hub is likely to become the template for linking instant payments between other regions.")
 + sources(S_NGP_ABOUT, S_NGP_SCOPE, S_NGP_NTO, S_NGP_CHAIR, S_BI_NEXUS, S_BIS_NEXUS, S_BIS_NEXUS24, S_MAS_NEXUS24, S_BIS_NEXUS21)}

S_OCC_BRIDGE = ("OCC Corporate Decision #1365: Bridge National Trust Bank (preliminary approval 12 February 2026; final approval 18 December 2026)", "https://www.occ.gov/topics/charters-and-licensing/interpretations-and-decisions/2026/cd1365.pdf")
S_BPI_BRIDGE = ("Bank Policy Institute: Comment letter on the Bridge National Trust Bank charter application (13 November 2025)", "https://bpi.com/wp-content/uploads/2025/11/BPI-comment-letter-re-Bridge-Stripe-NTB-Charter-Application-11-13-25vfinalforsubmission.pdf")
S_GENIUS_EFF = ("Cornell LII: 12 U.S.C. § 5913 and GENIUS Act effective date note", "https://www.law.cornell.edu/uscode/text/12/5913")
S_SC_GENIUS = ("Sullivan & Cromwell: GENIUS Act enacted (18 July 2025)", "https://www.sullcrom.com/SullivanCromwell/_Assets/PDFs/Memos/GENIUS-Act-Enacted.pdf")
S_TP_BRIDGE = ("TokenPost: OCC gives Stripe's Bridge final approval for national trust bank (22 December 2026)", "https://www.tokenpost.com/news/regulation/80731")
S_INF_BRIDGE = ("The Inference: Stripe's Bridge wins final OCC approval to open a federal trust bank (22 December 2026)", "https://theinference.org/article/stripe-s-bridge-bank-opens-but-the-occ-approved-less-than-planned")
S_CT_BRIDGE = ("Cointelegraph: Bridge receives conditional OCC approval (17 February 2026)", "https://cointelegraph.com/news/bridge-stripe-occ-approval-national-trust-bank")

LONG["stripe-bridge-national-trust-bank-occ-approval"] = {"updated": "2026-12", "body": lead(
 "On 18 December 2026 the US Office of the Comptroller of the Currency (OCC) gave final approval to Bridge National Trust Bank, the trust bank set up by Bridge, the stablecoin company owned by Stripe. "
 "The bank was authorised to open on 21 December 2026, less than a month before the federal stablecoin law, the GENIUS Act, takes effect. "
 "It is a clear signal that payment companies can now hold a federal banking charter for stablecoins and digital-asset custody without becoming a deposit-taking bank.")
 + keys("The OCC granted final conditional approval on 18 December 2026 and authorised Bridge National Trust Bank to open on 21 December 2026.",
        "On opening day the bank may only offer digital-asset custody in a fiduciary capacity. Moving Bridge's stablecoin issuance into the bank comes next, and reserve services for other issuers need a further 60-day notice and OCC non-objection.",
        "The bank is uninsured and limited to trust activities. It must hold at least $45 million of Tier 1 capital and 180 days of operating expenses in liquid assets.",
        "For incumbent banks, the competition is now in custody, stablecoin issuance for clients and reserve management, not only in payments.")
 + stats("The charter at a glance",
         ("$45m", "minimum Tier 1 capital"),
         ("$22.5m", "minimum in eligible liquid assets (or 50% of Tier 1, if higher)"),
         ("180 days", "of operating expenses held in liquid assets"),
         ("60 days", "notice before reserve services for other issuers"),
         cap="Source: OCC Corporate Decision #1365, final approval letter dated 18 December 2026.")
 + h2("What the OCC Approved")
 + p("Bridge applied for a national trust bank charter in October 2025. The OCC gave preliminary conditional approval on 12 February 2026, which allowed the organisers to raise capital, build controls and complete the pre-opening steps. "
     "Its letter of 18 December 2026 confirms those steps were met and authorises the New York-based bank to open on 21 December 2026.")
 + p("The business plan described in the February letter covers five activities: issuing US-dollar stablecoins, custody of digital assets as a fiduciary, orchestration services that move value between currencies and stablecoins, reserve management for stablecoin issuers, and collateral trustee services for stablecoin holders. "
     "The OCC states that these activities are permissible for a national trust bank.")
 + timeline("From application to opening",
            ("Jul 2025", "GENIUS Act signed into law"),
            ("Oct 2025", "Bridge applies for a national trust bank charter"),
            ("Dec 2025", "OCC letters to five digital-asset trust banks, cited as precedent"),
            ("12 Feb 2026", "Preliminary conditional approval"),
            ("18 Dec 2026", "Final conditional approval", "now"),
            ("21 Dec 2026", "Authorised to open"),
            ("18 Jan 2027", "Latest date the GENIUS Act takes effect", "next"),
            cap="Sources: OCC Corporate Decision #1365; Cornell LII, 12 U.S.C. § 5913 note; Sullivan & Cromwell, 18 July 2025.")
 + h2("A Narrower Start Than First Planned")
 + p("Bridge itself asked the OCC for a reduced set of opening-day activities, phased customer onboarding and a later start for reserve management and trustee services for unaffiliated issuers. The OCC did not object. "
     "As a result, the bank opens with fiduciary custody only. The OCC also approved the transfer of Bridge's existing stablecoin issuance, with its reserve assets and liabilities, from an affiliate into the bank, using an exemption under the Federal Reserve's affiliate-transaction rules (Regulation W). Press reports say Bridge plans to make that move in the coming weeks.")
 + compare("Business plan versus opening day", "Feb 2026 plan", "Dec 2026 opening",
           ("Digital-asset custody", "Fiduciary custody planned", "Allowed from opening"),
           ("Stablecoin issuance", "Primary issuer of its own coins", "Transfer from affiliate approved"),
           ("Reserve services for other issuers", "Part of the plan", "Deferred: 60-day notice and non-objection"),
           ("Customer onboarding", "No phasing set", "Phased, at Bridge's request"),
           ("Liquid-asset floor", "$27.5m or 50% of Tier 1", "$22.5m or 50% of Tier 1"),
           cap="Source: OCC Corporate Decision #1365, letters of 12 February and 18 December 2026.")
 + h2("The Conditions That Matter")
 + p("Most conditions run for the first three years unless the OCC replaces them in writing.")
 + ul("<strong>Trust activities only:</strong> the bank must not become a \"bank\" under the Bank Holding Company Act definition, so it cannot take insured deposits or make commercial loans in the usual way. The February letter states that it will not be an insured depository institution.",
      "<strong>Capital and liquidity:</strong> at least $45 million of Tier 1 capital, of which the greater of 50% or $22.5 million must be held in eligible liquid assets, plus a separate buffer of 180 days of operating expenses.",
      "<strong>GENIUS Act conformity:</strong> the bank must conform, stop or divest its stablecoin issuance and redemption activities to comply with the GENIUS Act and the OCC's implementing rules, with compliance judged at the OCC's discretion.",
      "<strong>No surprises:</strong> any significant change to products or services, including new orchestration or transaction services, needs 60 days' notice and OCC non-objection.",
      "<strong>Federal Reserve stock:</strong> the bank must complete its subscription for stock in a Federal Reserve Bank.")
 + p("The approval did not go uncontested. In November 2025 the Bank Policy Institute argued that national trust banks should be limited to genuine fiduciary work and asked the OCC to stop the bank issuing stablecoins or holding reserves in its own name. The OCC's capital, liquidity and notice conditions address some of its concerns, but the OCC did not accept the core argument.")
 + h2("Part of a Wider Pattern")
 + p("Bridge is not the first. The OCC's decision cites letters issued on 12 December 2025 to five digital-asset trust banks, including Ripple National Trust, BitGo, Fidelity Digital Assets and Paxos. Press reports in February 2026 also noted pending applications from other crypto firms. "
     "The OCC's own decision puts the scale of the existing uninsured national trust bank sector at $6.8 trillion in assets under administration as of 30 September 2025.")
 + flow("How Bridge's bank is set to grow",
        ("Open", "Fiduciary digital-asset custody, with phased onboarding"),
        ("Migrate", "Move existing stablecoin issuance and reserves from the affiliate", "key"),
        ("Conform", "Align issuance and redemption with GENIUS Act rules"),
        ("Expand", "Reserve and trustee services for other issuers, after 60-day notice"),
        cap="Source: OCC Corporate Decision #1365; TokenPost, 22 December 2026.")
 + h2("What This Means for Banks")
 + p("A federally chartered, OCC-supervised stablecoin issuer owned by a large payment company changes the competitive picture. Banks should look at four areas:")
 + ul("<strong>Custody:</strong> fiduciary digital-asset custody is now offered by OCC-supervised trust banks whose main business is crypto. Decide where to compete and where to partner.",
      "<strong>Stablecoin issuance for clients:</strong> Bridge markets tools that let businesses launch their own stablecoins. Corporate clients may ask their bank why it cannot offer the same, or may go to a non-bank instead. Banks should decide whether to issue, partner or offer tokenised deposits.",
      "<strong>Reserves and treasury services:</strong> stablecoin reserves have to sit somewhere. Banks that can hold reserve cash, manage short-dated government securities and provide 24/7 liquidity can win business from issuers, including newly chartered ones.",
      "<strong>Counterparty due diligence:</strong> an OCC charter changes the risk profile of a stablecoin partner, but it does not remove the need to review reserves, redemption terms, sanctions controls and wind-down plans.")
 + p("Banks outside the US should take note too. Gulf, European and Southeast Asian banks with US-linked clients will increasingly deal with OCC-supervised issuers and custodians, and should map them against local rules such as MiCA or the UAE, Singapore and Hong Kong regimes.")
 + faqs(("Can Bridge National Trust Bank take deposits?", "No. The OCC limited it to trust company activities and requires that it not become a \"bank\" under the Bank Holding Company Act definition. The OCC's February 2026 letter says it will not be an insured depository institution, and stablecoins are not treated as deposits."),
        ("When does the GENIUS Act take effect?", "The Act was signed on 18 July 2025. It takes effect on the earlier of 18 months after enactment, which is 18 January 2027, or 120 days after the federal stablecoin regulators issue final implementing rules. Bridge's charter requires it to bring its stablecoin activities into line with the Act and the OCC's rules."),
        ("Can the bank offer reserve management to other stablecoin issuers now?", "Not yet. Bridge asked to delay these services, and the OCC requires at least 60 days' notice and supervisory non-objection before the bank provides reserve management or collateral trustee services to unaffiliated issuers."))
 + end("The Bottom Line", "The OCC has opened the door to stablecoin issuers inside the federal banking system, but on a step-by-step basis with tight capital, liquidity and notice conditions. For incumbent banks, the message is that stablecoin infrastructure is becoming regulated banking business. Now is the time to choose a position on custody, client issuance and reserve services, before the GENIUS Act takes effect and new trust banks scale up.")
 + sources(S_OCC_BRIDGE, S_BPI_BRIDGE, S_GENIUS_EFF, S_SC_GENIUS, S_TP_BRIDGE, S_INF_BRIDGE, S_CT_BRIDGE)}

# Daily post 2026-12-24: EBA revised ITS on supervisory reporting (53% fewer data points)
S_EBA_REP = ("EBA press release: The EBA delivers simpler, smarter and more proportionate reporting requirements (18 December 2026)", "https://www.eba.europa.eu/publications-and-media/press-releases/eba-delivers-simpler-smarter-and-more-proportionate-reporting-requirements")
S_EBA_REP_FR = ("EBA/ITS/2026/04: Final report on revised ITS on supervisory reporting (18 December 2026)", "https://www.eba.europa.eu/sites/default/files/2026-12/9ccfa1c7-8fb8-4c56-b134-933b257a12f5/EBA%20ITS%202026%2004%20%28Final%20report%20on%20revised%20ITS%20on%20supervisory%20reporting%29.pdf")
S_EBA_RD = ("EBA press release: Risk Dashboard for Q3 2026 (21 December 2026)", "https://www.eba.europa.eu/publications-and-media/press-releases/eueea-banks-maintain-strong-profitability-lending-growth-continues-pace-and-capital-ratios-show-some")
S_ESGN_REP = ("ESG News: EU plans 53% cut to bank reporting (22 December 2026)", "https://esgnews.com/eba-bank-reporting-53-percent-fewer-data-points/")

LONG["eba-supervisory-reporting-overhaul-53-percent-fewer-data-points"] = {"updated": "2026-12", "body": lead(
 "On 18 December 2026 the European Banking Authority (EBA) sent the European Commission its final proposals for a leaner supervisory reporting framework for EU banks. "
 "The EBA says the package removes 53% of reporting data points on a net basis, mainly by folding stress-test and supervisory benchmarking data into one standard set of templates. "
 "First reports under the new rules are due for the reference date of 31 December 2027, so banks have about a year to plan the change to their reporting systems.")
 + keys("The EBA published its final revised Implementing Technical Standards (ITS) on supervisory reporting on 18 December 2026, amending Commission Implementing Regulation (EU) 2024/3117.",
        "The headline saving is a 53% net cut in data points. Stress-testing data points fall by 55% and supervisory benchmarking data by up to 65%, especially for credit risk and IFRS 9 portfolios.",
        "Most of the savings come from integration rather than deletion: the core ITS alone shrinks by about 4%, and reporting for small and non-complex institutions by about 11%.",
        "Most templates apply from the 31 December 2027 reference date. Liquidity, asset encumbrance, benchmarking and ESG reports follow from 31 December 2028.",
        "Feedback on the draft technical package is open until 1 February 2027, and the Commission is expected to adopt the ITS in the first half of 2027.")
 + stats("The reporting cut at a glance",
         ("53%", "net cut in reporting data points"),
         ("55%", "fewer stress-testing data points"),
         ("up to 65%", "less benchmarking data"),
         ("~11%", "fewer data points for small banks"),
         cap="Source: EBA press release and final report EBA/ITS/2026/04, 18 December 2026. Figures exclude further cuts at national level.")
 + h2("What the EBA Published")
 + p("The package has two parts. The first is the final report on the revised ITS on supervisory reporting, which changes the regulation that sets out what EU banks must report to supervisors, covering both financial reporting (FINREP) and prudential reporting (COREP). "
     "The second is a draft technical package for phase 2 of reporting framework version 4.4. It contains 22 updated or new modules, validation rules, the data point model (DPM), XBRL taxonomies and a set of FAQs. Banks and software vendors need the technical package to build the changes into their reporting tools.")
 + p("The proposals follow a consultation that opened on 10 April 2026 and further simplification measures announced on 6 November 2026. They form part of the wider EU push to cut the regulatory burden on banks without weakening supervision. "
     "The EBA notes that the published reductions do not include any further savings that national supervisors may make in their own reporting requests.")
 + h2("Where the Savings Come From")
 + p("The 53% figure is easy to misread. According to the final report, the core ITS on its own, before stress-test and benchmarking data are brought in, falls by only about 4% in net data points. "
     "The large reduction comes from replacing separate data collections with one integrated set of templates. Today, banks taking part in the EU-wide stress test and in supervisory benchmarking of internal models submit large, partly overlapping data sets alongside their regular reports. "
     "Under the new design, much of that information is drawn from the standard reporting framework instead.")
 + compare("Supervisory reporting: today and under the revised ITS", "Today", "Revised ITS",
           ("Stress-test data", "Separate, ad hoc collection", "Built into standard reporting; 55% fewer data points"),
           ("Benchmarking", "Own ITS and templates", "Integrated; up to 65% less data"),
           ("Small banks", "Current SNCI templates", "About 11% fewer data points"),
           ("Core ITS", "Regulation (EU) 2024/3117", "About 4% net reduction"),
           ("Instructions", "Annexes to the ITS", "Published on the EBA website"),
           cap="Source: EBA final report EBA/ITS/2026/04, 18 December 2026.")
 + p("Two further design choices matter for reporting teams. First, the final report says detailed instructions will be published on the EBA website rather than in the Official Journal, which should allow faster corrections. "
     "Second, the report aligns definitions with the European Central Bank's granular data collections, AnaCredit and the planned Integrated Reporting Framework (IReF), as part of a longer move towards one consistent data dictionary.")
 + h2("When the Changes Apply")
 + p("The new framework comes in two waves. Most of it, including FINREP, COREP own funds, operational risk losses, stress-test data and market risk, applies from the reference date of 31 December 2027. "
     "Liquidity, asset encumbrance, supervisory benchmarking of credit risk and IFRS 9 models, and ESG reports follow a year later, from 31 December 2028. Until then, benchmarking continues under the existing rules.")
 + timeline("From consultation to first reports",
            ("10 Apr 2026", "Consultation opens"),
            ("6 Nov 2026", "Further simplification measures announced"),
            ("18 Dec 2026", "Final ITS sent to the Commission", "now"),
            ("1 Feb 2027", "Feedback on technical package closes", "next"),
            ("H1 2027", "Commission adoption and fixed implementation calendar expected"),
            ("31 Dec 2027", "First reference date for most templates"),
            ("31 Dec 2028", "Liquidity, encumbrance, benchmarking and ESG"),
            cap="Source: EBA press release and final report EBA/ITS/2026/04, 18 December 2026.")
 + p("The timing of the final technical package needs watching. The press release says the EBA plans to finalise it in March 2027, while the final report speaks of early 2027. Either way, banks will have well under a year between the final taxonomy and the first reference date.")
 + h2("Why Supervisors Still Get What They Need")
 + p("Lighter reporting does not mean less scrutiny. Three days after the reporting package, the EBA's Risk Dashboard for the third quarter of 2026 showed EU and EEA banks with an average CET1 ratio of 15.9%, a return on equity of 11.3% and a non-performing loan ratio of 1.8%. "
     "These figures are built from the same supervisory reports. The aim is to collect each data point once and reuse it, not to stop collecting it.")
 + h2("What This Means for Banks")
 + p("Fewer data points should mean lower running costs, but the change itself is a project. Banks should plan for the following:")
 + ul("<strong>Map the change:</strong> compare current templates and data lineage with the new version 4.4 modules, and identify which stress-test and benchmarking feeds now become part of regular reporting.",
      "<strong>Raise data quality:</strong> stress-test and IFRS 9 benchmarking data will flow through regular, validated submissions. Weak controls in credit risk data will become visible more often, not less.",
      "<strong>Respond by 1 February 2027:</strong> reporting teams and vendors should test the draft technical package and send feedback while it can still change.",
      "<strong>Avoid building twice:</strong> align reporting data models with AnaCredit and IReF definitions now, so the same data can serve both EBA and ECB collections.",
      "<strong>Budget for two go-lives:</strong> plan resources for the 31 December 2027 and 31 December 2028 reference dates, and do not switch off legacy benchmarking processes too early.")
 + flow("A practical implementation path",
        ("Assess", "Gap analysis against v4.4 modules and DPM"),
        ("Feed back", "Test the draft package by 1 Feb 2027"),
        ("Rebuild", "Update data lineage, validations and XBRL output", "key"),
        ("Parallel run", "Dry runs before the Dec 2027 reference date"),
        ("Wave 2", "Liquidity, benchmarking and ESG for Dec 2028"),
        cap="Based on the dates and contents in the EBA press release and final report, 18 December 2026.")
 + p("Banks outside the EU should take note as well. Groups from the Gulf, the UK and Asia with EU subsidiaries will report under the new templates, and other supervisors are watching the EU's move to integrated, reuse-based reporting closely.")
 + faqs(("Does the 53% cut mean banks report half as much data?", "Not exactly. The 53% is a net reduction in data points across the whole package, largely from merging stress-test and benchmarking collections into standard reporting. The core ITS on its own falls by about 4%, so day-to-day FINREP and COREP work changes less than the headline suggests."),
        ("When do banks first report under the new rules?", "For most templates, the first reference date is 31 December 2027. Liquidity, asset encumbrance, supervisory benchmarking and ESG reports move to the new framework from the 31 December 2028 reference date."),
        ("Is the new framework final?", "Not yet. The EBA has sent the final draft ITS to the European Commission, which is expected to adopt them in the first half of 2027. Feedback on the draft technical package is open until 1 February 2027."))
 + end("The Bottom Line", "The EBA's revised reporting standards are a real simplification, but the savings come from smarter integration rather than from supervisors asking fewer questions. Banks that use 2027 to clean up credit risk and IFRS 9 data, align with ECB definitions and test the new taxonomy early will gain the most from lower reporting costs.")
 + sources(S_EBA_REP, S_EBA_REP_FR, S_EBA_RD, S_ESGN_REP)}

S_AU_REF = ("AUSTRAC: AML/CTF reform", "https://www.austrac.gov.au/amlctf-reform")
S_AU_SUM = ("AUSTRAC: Summary of changes for current regulated entities", "https://www.austrac.gov.au/about-us/amlctf-reform/summary-changes-current-regulated-entities")
S_AU_T2 = ("AUSTRAC: AML/CTF obligations factsheet for tranche 2 reporting entities", "https://www.austrac.gov.au/sites/default/files/2025-07/AMLCTF_obligations_factsheet_for_tranche_2_REs.pdf")
S_AU_RISK = ("AUSTRAC: Risks facing soon-to-be regulated sectors", "https://www.austrac.gov.au/risks-facing-soon-be-regulated-sectors")
S_AU_ACT = ("Federal Register of Legislation: AML/CTF Amendment Act 2024 (No. 110, 2024)", "https://www.legislation.gov.au/C2024A00110/asmade/details")
S_AU_APH = ("Parliament of Australia: AML/CTF Amendment Bill 2024", "https://www.aph.gov.au/Parliamentary_Business/Bills_Legislation/Bills_Search_Results/Result?bId=r7243")
S_AU_WA = ("Small Business Development Corporation (WA): New AML/CTF reforms explained", "https://www.smallbusiness.wa.gov.au/blog/anti-money-laundering-and-counter-terrorism-new-reforms-explained")

LONG["australia-aml-ctf-reforms-explained-what-banks-must-do"] = {"updated": "2026-12", "style": "explainer", "body": lead(
 "Australia has rebuilt its anti-money-laundering and counter-terrorism financing (AML/CTF) regime. The Anti-Money Laundering and Counter-Terrorism Financing Amendment Act 2024 changes how every reporting entity, including banks, designs its AML/CTF program and checks its customers, "
 "and from 1 July 2026 it brought lawyers, accountants, real estate businesses and dealers in precious metals and stones into AUSTRAC's regulation. "
 "This guide explains what changed, when each part applies, and what banks in Australia and their overseas partners should do about it.")
 + keys("The Amendment Act received Royal Assent on 10 December 2024 and is being phased in between 2025 and 2029.",
        "For banks and other current reporting entities, the main changes took effect on 31 March 2026: a single, outcomes-based AML/CTF program, a risk assessment that now covers proliferation financing, and an explicit duty to appoint a fit and proper AML/CTF compliance officer.",
        "Customer due diligence is now split into initial and ongoing duties, designated business groups have been replaced by reporting groups, and a broader travel rule applies to value transfers.",
        "So-called tranche 2 businesses, such as lawyers, accountants, real estate agents and precious-metal dealers, have had AML/CTF obligations since 1 July 2026.",
        "Several transitions run to 2029, including the move from IFTI to IVTS reporting and new reports on unverified self-hosted virtual asset wallets.")
 + stats("Australia's AML/CTF reform at a glance",
         ("10 Dec 2024", "Royal Assent to the Amendment Act"),
         ("31 Mar 2026", "new rules apply to current reporting entities"),
         ("1 Jul 2026", "tranche 2 sectors regulated"),
         ("31 Mar 2029", "key transitions end"),
         cap="Sources: Federal Register of Legislation; AUSTRAC summary of changes for current regulated entities; AUSTRAC AML/CTF reform page.")
 + h2("What the Reform Is and Why It Matters")
 + p("Australia's AML/CTF Act dates from 2006. The Amendment Act, passed by both houses of Parliament on 29 November 2024, is the largest change to it since then. "
     "According to the Parliament's bill summary, it extends the regime to further services that the Financial Action Task Force (FATF) treats as high risk for money laundering and terrorism financing, repeals the Financial Transaction Reports Act 1988, and makes related changes to ten other Acts.")
 + p("The reform has two aims. The first is to simplify and modernise the obligations of businesses already regulated, such as banks, remitters, casinos and virtual asset service providers, so that they focus on outcomes rather than on box-ticking. "
     "The second is to close a long-standing gap by regulating the professions that FATF calls gatekeepers: those who can help criminals buy property, set up companies or move value without passing through a bank.")
 + h2("Key Dates: How the Reform Is Phased In")
 + p("The changes arrive in stages. Banks have already passed the most important date, 31 March 2026, but several obligations are still in transition.")
 + timeline("From Royal Assent to the end of transition",
            ("10 Dec 2024", "Amendment Act receives Royal Assent"),
            ("31 Mar 2025", "New tipping-off offence applies"),
            ("31 Mar 2026", "New program, CDD, reporting group and travel rule duties for current entities"),
            ("1 Jul 2026", "Tranche 2 obligations start; new SMR and TTR forms available"),
            ("29 Jul 2026", "Usual deadline for tranche 2 businesses to enrol"),
            ("Now", "Banks operating under the new rules; transitions continue", "now"),
            ("31 Mar 2029", "Initial CDD transition and default IVTS reporting date; self-hosted wallet reports start", "next"),
            cap="Sources: AUSTRAC summary of changes for current regulated entities; AUSTRAC tranche 2 factsheet; WA Small Business Development Corporation.")
 + h2("What Changed for Banks on 31 March 2026")
 + p("For banks and other entities that were already regulated, AUSTRAC's summary sets out the changes that took effect on 31 March 2026. They touch almost every part of a financial crime compliance framework.")
 + compare("Bank AML/CTF obligations: before and after 31 March 2026", "Before", "From 31 Mar 2026",
           ("Program", "Split into Part A and Part B", "One program: risk assessment, policies, roles"),
           ("Risk scope", "Money laundering and terrorism financing", "Adds proliferation financing"),
           ("Compliance officer", "Not an explicit legal duty", "Explicit duty: fit and proper officer"),
           ("Customer checks", "Customer identification procedures", "Initial and ongoing due diligence"),
           ("Groups", "Designated business groups", "Reporting groups"),
           ("Value transfers", "Earlier funds transfer rules", "Broader travel rule, domestic and international"),
           cap="Source: AUSTRAC, Summary of changes for current regulated entities (last updated 31 March 2026).")
 + p("<strong>A single AML/CTF program.</strong> Programs no longer have to be split into Part A, covering general controls, and Part B, covering customer identification. "
     "Instead, a program must contain a risk assessment, AML/CTF policies, and clear roles and responsibilities. The risk assessment must cover money laundering, terrorism financing and proliferation financing. "
     "Where proliferation financing risk is low, AUSTRAC says it can be handled within the wider policies rather than in a separate set of controls.")
 + p("<strong>Accountable people.</strong> Appointing a fit and proper AML/CTF compliance officer to run the program is now an explicit legal requirement. The governing body and senior management have defined roles in overseeing financial crime risk and compliance, which brings AML/CTF closer to the accountability model banks already know from prudential regulation.")
 + p("<strong>Customer due diligence.</strong> Due diligence is now divided into initial and ongoing duties. Before providing a designated service, a bank must establish key facts about the customer on reasonable grounds and identify the related risk. This covers the customer, people acting for them, people on whose behalf the service is provided, and beneficial owners, together with screening. "
     "Simplified due diligence is possible where risk is low; enhanced due diligence is required in higher-risk cases, such as foreign politically exposed persons or where a suspicious matter reporting obligation arises. Banks must also watch customers they onboarded before the change for significant changes in their circumstances.")
 + p("<strong>Reporting groups and overseas operations.</strong> Designated business groups ceased to exist on 31 March 2026. Groups that want to share compliance functions must now form a reporting group. "
     "Foreign branches and subsidiaries may use controls that suit local conditions, provided they achieve the outcomes the Act requires, and must comply with Australian obligations overseas unless local law prevents it.")
 + p("<strong>The travel rule.</strong> A broader travel rule now applies to domestic and international value transfer services, including financial institutions, remittance providers and virtual asset service providers. The institution must collect, verify and pass on information about the transfer as it moves along the payment chain.")
 + h2("Tranche 2: The New Sectors Since 1 July 2026")
 + define("Tranche 2", "The businesses brought under AUSTRAC regulation from 1 July 2026: lawyers and conveyancers, real estate businesses including property developers, accountants and trust and company service providers, and dealers in precious metals, stones and products.")
 + p("From 1 July 2026, AML/CTF obligations apply to businesses that provide certain services in four broad groups, as set out in AUSTRAC's tranche 2 factsheet:")
 + ul("Lawyers, conveyancers and other legal services",
      "Real estate businesses, including agents, buyer's agents and property developers",
      "Professional services, including accountants and trust and company service providers",
      "Dealers in precious metals, stones and products")
 + p("These businesses must enrol with AUSTRAC, usually by 29 July 2026, and follow the same core framework as banks: an AML/CTF program overseen by the governing body, a compliance officer, customer due diligence, reporting to AUSTRAC and record keeping. "
     "AUSTRAC's guidance on the risks facing these sectors highlights warning signs in four areas: the customer, the service, how it is delivered, and links to other countries.")
 + p("For banks, this matters in two ways. Many of their business customers are now reporting entities themselves, which changes how banks should assess and monitor them. And the information those professions now collect should, over time, improve the quality of beneficial ownership and source-of-funds information in transactions that reach banks.")
 + h2("Reporting Duties and What Is Still in Transition")
 + define("IVTS", "International value transfer service reports, which replace IFTI (international funds transfer instruction) reports. The obligation sits with the reporting entity closest to the Australian customer, with a default transition date of 31 March 2029.")
 + p("Core reporting duties continue under the reformed Act. AUSTRAC's factsheet summarises them as follows.")
 + stats("Core reporting and record-keeping duties",
         ("24 hours", "to report a suspicious matter linked to terrorism financing"),
         ("3 days", "business days for other suspicious matter reports"),
         ("A$10k", "physical currency threshold for transaction reports (A$10,000)"),
         ("7 years", "record retention for most obligations"),
         cap="Source: AUSTRAC, AML/CTF obligations factsheet for tranche 2 reporting entities (July 2025).")
 + p("Several changes still lie ahead for banks:")
 + ul("<strong>IVTS replaces IFTI.</strong> International value transfer service (IVTS) reports replace international funds transfer instruction (IFTI) reports. The obligation sits with the reporting entity closest to the Australian customer. Banks must keep filing IFTI reports until the transition date: 31 March 2029 by default, or a later date notified to AUSTRAC, no later than 30 September 2029.",
      "<strong>New report forms.</strong> From 1 July 2026 to 30 March 2029, entities already enrolled on 30 March 2026 can choose between the current and new forms for suspicious matter reports and threshold transaction reports.",
      "<strong>Initial CDD transition.</strong> In some circumstances, entities may keep using their existing customer identification procedures until 31 March 2029.",
      "<strong>Self-hosted wallets.</strong> Reporting of transfers involving unverified self-hosted virtual asset wallets begins on 31 March 2029.")
 + h2("What This Means for Banks")
 + p("Most Australian banks will have updated their programs for 31 March 2026. The work now is to make sure the new design works in practice and to prepare for the 2029 deadlines. A sensible sequence looks like this:")
 + flow("Making the reformed program work",
        ("Risk assessment", "ML, TF and proliferation financing, reviewed regularly"),
        ("Accountability", "Fit and proper compliance officer; board oversight on record", "key"),
        ("Customer checks", "Initial and ongoing CDD; re-check legacy customers on change"),
        ("Payments", "Travel rule data on every value transfer"),
        ("2029 readiness", "Plan the IFTI to IVTS switch and wallet reporting"),
        cap="Based on the obligations described in AUSTRAC's summary of changes for current regulated entities.")
 + ul("<strong>Test outcomes, not documents.</strong> An outcomes-based regime puts more weight on evidence that controls work. Keep records of how risk assessments drive policies, monitoring rules and staff decisions.",
      "<strong>Refresh business customer risk models.</strong> Treat law firms, accountants, real estate agencies and bullion dealers as regulated entities with their own duties, while still monitoring the flows that pass through their accounts.",
      "<strong>Fix payment data early.</strong> Travel rule compliance depends on complete payer and payee data. ISO 20022 structured fields make this easier, so align AML data requirements with payments modernisation work.",
      "<strong>Plan IVTS as a data project.</strong> The move from IFTI to IVTS reports changes who reports and what is reported. Start mapping systems well before 2029.")
 + p("The reform also matters to banks outside Australia. Correspondent banks in Singapore, Malaysia, the UAE and elsewhere that route payments to Australian banks should expect more detailed requests for originator and beneficiary information under the travel rule. "
     "Foreign banks with branches or subsidiaries in Australia must meet the new program and due diligence rules there, and Australian banks with operations abroad must apply Australian outcomes to those operations unless local law prevents it.")
 + faqs(("When did Australia's AML/CTF reforms take effect?", "The Amendment Act received Royal Assent on 10 December 2024 and is being phased in. Changes for existing reporting entities such as banks took effect on 31 March 2026, new sectors were regulated from 1 July 2026, and several transitions run until 31 March 2029."),
        ("What is tranche 2 in Australian AML/CTF law?", "Tranche 2 refers to the businesses brought under AUSTRAC regulation from 1 July 2026: lawyers and conveyancers, real estate businesses including property developers, accountants and trust and company service providers, and dealers in precious metals, stones and products."),
        ("Do Australian banks still need Part A and Part B AML/CTF programs?", "No. Since 31 March 2026 a program no longer has to be split into Part A and Part B. It must instead include a risk assessment covering money laundering, terrorism financing and proliferation financing, AML/CTF policies, and defined roles, including a fit and proper AML/CTF compliance officer."))
 + end("The Bottom Line", "Australia's reformed AML/CTF regime asks banks to prove that their controls work, not just that they exist. With the 31 March 2026 changes in place and tranche 2 sectors now regulated, the priorities are clear accountability, stronger customer and payment data, and an early start on the 2029 reporting changes.")
 + sources(S_AU_SUM, S_AU_REF, S_AU_T2, S_AU_RISK, S_AU_ACT, S_AU_APH, S_AU_WA)}

S_MY_JOINT = ("ABM, AIBIM, ADFIM and PayNet: Joint media statement on the temporary RM10,000 transaction limit (19 December 2026)", "https://www.maybank2u.com.my/iwov-resources/pdf/personal/announcement/2026/joint-pr-temporary-rm10k-transaction-limit-19122026.pdf")
S_MY_BNM26 = ("Malay Mail (Bernama): Bank Negara says the banking system remains on a sound footing (26 December 2026)", "https://www.malaymail.com/news/malaysia/2026/12/26/your-savings-are-safe-says-bank-negara-as-it-reaffirms-banking-system-on-sound-footing/248508")
S_MY_SC = ("Malay Mail (Bernama): Securities Commission warning after the cyber threat level was raised (24 December 2026)", "https://www.malaymail.com/news/money/2026/12/24/malaysias-heightened-cyber-threat-alert-prompts-securities-commission-warning-to-investors-market-players/248378")
S_MY_MBB = ("Malay Mail (Bernama): Maybank2u website unavailable until 8am on 26 December (24 December 2026)", "https://www.malaymail.com/news/money/2026/12/24/maybank2u-website-to-remain-unavailable-until-8am-on-dec-26-as-precaution-amid-cyber-incidents/248308")
S_MY_CIMB = ("Malay Mail: CIMB cuts default daily transfer limit and limits Clicks web hours (25 December 2026)", "https://www.malaymail.com/news/money/2026/12/25/cimb-cuts-daily-transfer-limit-from-rm5000-to-rm1000-clicks-offline-midnight-to-6am-octo-app-still-available/248464")
S_MY_BOOST = ("Malay Mail: Boost eWallet resumes in stages after its 15 December suspension (25 December 2026)", "https://www.malaymail.com/news/money/2026/12/25/boost-ewallet-resumes-after-dec-15-security-suspension-duitnow-qr-money-transfers-remain-offline/248468")
S_MY_STAR = ("The Star: Ceiling per transaction meant to protect customers, say banks (20 December 2026)", "https://www.thestar.com.my/news/nation/2026/12/20/ceiling-per-transaction-meant-to-protect-customers-say-banks")
S_MY_IN = ("IntelliNews via Yahoo Finance: Malaysia's banks switch off digital services as cyber alerts spread across Asia (24 December 2026)", "https://finance.yahoo.com/technology/ai/articles/malaysias-banks-switch-off-digital-033611433.html")
S_MY_BT = ("Business Today: Association of Banks allay fears over transaction limits (21 December 2026)", "https://www.businesstoday.com.my/2026/12/21/association-of-banks-allay-fears-over-transaction-limits-say-measures-are-precautionary/")
S_MY_BNMH = ("Bank Negara Malaysia: latest news, including \"Beware of fake content claiming to be from BNM\" (24 December 2026)", "https://www.bnm.gov.my/")
S_SG_MAS = ("MAS: Statement on cybersecurity incidents at financial institutions (3 December 2026)", "https://www.mas.gov.sg/news/media-releases/2026/mas-statement-in-response-to-media-queries-regarding-cybersecurity-incidents-at-fis")
S_SG_ACT = ("MAS and ABS: Taskforce to strengthen cyber and technology resilience against AI-driven threats (28 July 2026)", "https://www.mas.gov.sg/news/media-releases/2026/mas-and-abs-establish-taskforce-to-strengthen-cyber-and-technology-resilience")

LONG["malaysia-cyber-alert-rm10000-transfer-cap-what-banks-should-learn"] = {"updated": "2026-12", "style": "tracker", "body": lead(
 "Malaysia's banks have spent the run-up to the new year deliberately slowing down their own digital channels. After the National Security Council raised the national cyber threat level, every bank and payment institution in the country applied a temporary RM10,000 cap on each instant transfer, and several large banks have narrowed online banking hours or cut default limits. "
 "On 26 December Bank Negara Malaysia (BNM) told the public that the banking system remains on a sound footing and that savings are safe. This post sets out what has happened, how it compares with Singapore's response, and what banks elsewhere should take from it.")
 + keys("A joint statement dated 19 December by Malaysia's three banking associations and PayNet capped DuitNow Transfer, DuitNow QR and instant transfers over the Shared ATM Network at RM10,000 per transaction, for retail and corporate customers, until further notice.",
        "The trigger was the National Security Council's decision to raise Malaysia's cyber threat level from Sederhana (moderate) to Waspada (caution). The Securities Commission said the new level took effect on 24 December.",
        "Individual banks have gone further: CIMB cut its default daily online transfer limit from RM5,000 to RM1,000, and Maybank took its Maybank2u website offline until 8am on 26 December.",
        "No Malaysian bank or authority has publicly said that a cyberattack caused these outages; the measures are presented as precautions.",
        "The episode is a live test of a question every bank faces: how far to throttle digital channels during a threat, and how to keep customers served while doing so.")
 + stats("Malaysia's precautionary measures at a glance",
         ("RM10k", "cap per instant transfer (RM10,000), all banks"),
         ("3", "instant channels capped: DuitNow Transfer, DuitNow QR, SAN"),
         ("RM1,000", "CIMB's new default daily online transfer limit"),
         ("4 Jan 2027", "end of CIMB and Maybank web maintenance windows"),
         cap="Sources: joint statement by ABM, AIBIM, ADFIM and PayNet (19 Dec 2026); Malay Mail reports on CIMB and Maybank (24 and 25 Dec 2026).")
 + h2("What Happened")
 + p("The chain of events started outside Malaysia. On 3 December the Monetary Authority of Singapore (MAS) said it was following up on cybersecurity incidents at Azalea Investment Management and UOB Kay Hian, in which attackers gained unauthorised access to systems and took customers' personal information. Both firms said customers' assets were safe and no unauthorised transactions had been found. MAS placed Singapore's financial sector on heightened alert.")
 + p("In Malaysia, the Boost eWallet suspended its service on 15 December for what it called additional security measures. IntelliNews reports that the National Security Council, at a special meeting on 18 December, decided to raise the national cyber threat level. "
     "On 19 December the Association of Banks in Malaysia (ABM), the Association of Islamic Banking and Financial Institutions Malaysia (AIBIM), the Association of Development Finance Institutions of Malaysia (ADFIM) and Payments Network Malaysia (PayNet) announced the RM10,000 cap with immediate effect.")
 + timeline("How the alert unfolded",
            ("3 Dec", "MAS puts Singapore's financial sector on heightened alert"),
            ("15 Dec", "Boost suspends its eWallet for security measures"),
            ("19 Dec", "Banks and PayNet cap instant transfers at RM10,000"),
            ("24 Dec", "Higher threat level in force; SC urges vigilance; Maybank2u site offline"),
            ("25 Dec", "CIMB cuts default limits; Boost restores some services"),
            ("26 Dec", "BNM: banking system sound, savings safe", "now"),
            ("4 Jan 2027", "CIMB and Maybank web maintenance windows due to end", "next"),
            cap="Sources: MAS (3 Dec 2026); joint statement (19 Dec 2026); Malay Mail and Bernama reports (24 to 26 Dec 2026).")
 + h2("The RM10,000 Cap and How Banks Are Applying It")
 + p("The joint statement applies the cap to every bank and financial institution and to all customers, including corporates. It covers the three instant channels most exposed to fast fraud: DuitNow Transfer, DuitNow QR and instant transfers over the Shared ATM Network. "
     "Customers with larger payments are directed to Interbank GIRO (IBG) or RENTAS, the high-value system. Standing instructions above RM10,000 may also be affected. The associations gave no end date and said the measure will be reviewed as the situation evolves.")
 + p("Banks have layered their own controls on top. According to Malay Mail, CIMB from 25 December cut the default daily transfer limit on its OCTO app and Clicks website from RM5,000 to RM1,000 for customers who had not set their own limit, capped debit card purchases at RM10,000 a day, and added a 12-hour cooling-off period before any increase in an online limit takes effect. Clicks web is offline from midnight to 6am until 4 January 2027. "
     "Maybank kept its Maybank2u website offline until 8am on 26 December, leaving the MAE app, self-service machines and branches available, with daily scheduled website maintenance from 10pm to 8am until 4 January. IntelliNews, citing The Star, reports that Public Bank blocked online and mobile banking access from abroad on 23 December.")
 + p("The cost falls hardest on businesses. IntelliNews reports that small-business groups asked for the cap to be reviewed within 72 hours, and the associations later described it as a precautionary measure focused on customer protection.")
 + tracker("Where the measures stand",
            ("19 Dec 2026", "RM10,000 cap on DuitNow Transfer, DuitNow QR and SAN instant transfers", "in force"),
            ("24 Dec 2026", "National cyber threat level raised to Waspada", "in force"),
            ("25 Dec 2026", "CIMB default daily online transfer limit cut to RM1,000", "in force"),
            ("4 Jan 2027", "CIMB and Maybank website maintenance windows due to end", "pending"),
            cap="Sources: joint statement (19 Dec 2026); Securities Commission via Bernama (24 Dec 2026); Malay Mail reports on CIMB and Maybank.")
 + h2("Malaysia and Singapore: Two Responses Compared")
 + p("Both countries are dealing with the same regional threat picture, but their public responses differ in emphasis. Malaysia has used visible, system-wide limits on customer channels. Singapore has so far relied on supervisory alerts and an industry taskforce built before this episode.")
 + compare("Two regulatory responses in December 2026", "Malaysia", "Singapore",
           ("Trigger", "National threat level raised to Waspada", "Data theft at two investment firms"),
           ("Customer impact", "RM10,000 instant-transfer cap; shorter web hours", "Assets safe; no unauthorised trades found"),
           ("Regulator message", "BNM: system sound, savings safe", "MAS: sector on heightened alert"),
           ("Industry action", "Joint statement by ABM, AIBIM, ADFIM and PayNet", "MAS-ABS AI cyber taskforce, formed in 2026"),
           cap="Sources: joint statement (19 Dec 2026); Malay Mail/Bernama (26 Dec 2026); MAS statements of 3 Dec and 28 Jul 2026.")
 + callout("Regional angle", "Singapore's AI-driven cyber taskforce", "In July 2026 MAS and the Association of Banks in Singapore set up the AI-Driven Cyber and Technology Risk Taskforce. Its members include DBS, OCBC, UOB, SGX and NETS, and it focuses on industry collaboration, trials of AI-enabled defensive tools and guidance on controls against AI-enabled threats.")
 + p("Singapore's taskforce is worth noting. In July MAS and the Association of Banks in Singapore announced the AI-Driven Cyber and Technology Risk Taskforce, whose members include DBS, OCBC, UOB, SGX and NETS, to share intelligence, trial AI-enabled defensive tools and develop guidance on controls against AI-enabled threats. "
     "The lesson for other markets is that a standing structure makes it easier to coordinate quickly when an alert comes.")
 + h2("What This Means for Banks")
 + p("Throttling a payment channel is a legitimate control, but it is a blunt one. Malaysia's experience shows that the decision to do it should be planned well before a crisis, not improvised during one. Banks in the UAE, Australia, the UK and elsewhere can use this episode to test their own playbooks.")
 + flow("A playbook for a heightened cyber alert",
        ("Pre-agree triggers", "Link threat levels to specific channel limits"),
        ("Throttle, don't stop", "Cap amounts and hours before switching channels off", "key"),
        ("Keep alternatives open", "Branches, ATMs, apps and high-value rails"),
        ("Communicate early", "Clear notices to retail and corporate clients"),
        ("Review and restore", "Set review dates and criteria to lift limits"),
        cap="RegalWeise view, based on the measures described in the joint statement and bank notices of 19 to 25 December 2026.")
 + ul("<strong>Pre-agree channel limits.</strong> Decide in advance which limits, cooling-off periods and service windows apply at each threat level, and who can approve them. Industry-wide caps, like PayNet's, work best when payment schemes and banks have rehearsed them.",
      "<strong>Protect corporate payments.</strong> A per-transaction cap hits payroll, suppliers and treasury flows. Make sure corporate clients can move to high-value rails such as RENTAS quickly, and identify critical standing instructions before limits change.",
      "<strong>Separate precaution from incident.</strong> Customers and markets react to uncertainty. Clear statements that services are limited as a precaution, as BNM and the Securities Commission have made, help maintain confidence.",
      "<strong>Watch the fraud side-effects.</strong> BNM warned on 24 December about fake content claiming to be from the central bank. Service disruption creates openings for scammers posing as banks; customer messaging should say how the bank will and will not contact them.",
      "<strong>Plan the exit.</strong> Limits left in place too long push activity elsewhere and hurt small businesses. Set review criteria and a timetable for restoring normal service.")
 + faqs(("Why did Malaysian banks limit DuitNow transfers to RM10,000?", "The banking associations and PayNet introduced the temporary cap on 19 December 2026 after the National Security Council raised Malaysia's national cyber threat level from moderate to caution. They describe it as a precaution to protect customers, to be reviewed as the situation evolves."),
        ("Which payments does the RM10,000 limit cover?", "It covers DuitNow Transfer, DuitNow QR and instant transfers through the Shared ATM Network, for all retail and corporate customers of banks and financial institutions. Larger payments can be made through Interbank GIRO or RENTAS."),
        ("Has a cyberattack been confirmed at a Malaysian bank?", "As at 26 December 2026, no Malaysian bank or authority had publicly attributed the service limits to a cyberattack on a Malaysian bank. BNM has said the banking system remains on a sound footing and depositors' savings are safe."))
 + end("The Bottom Line", "Malaysia has chosen to accept short-term inconvenience in exchange for lower risk during a period of heightened threat. Whether or not attacks follow, the episode gives every bank a useful test: know in advance how you would slow your channels, who decides, how customers keep paying, and when normal service returns.")
 + sources(S_MY_JOINT, S_MY_BNM26, S_MY_SC, S_MY_MBB, S_MY_CIMB, S_MY_BOOST, S_MY_STAR, S_MY_BT, S_MY_BNMH, S_MY_IN, S_SG_MAS, S_SG_ACT)}


# ---- Daily posts 2026-12-27 ----
S_OCC_SI = ("OCC Bulletin 2026-54: Super Intelligence: Supervisory Framework (4 November 2026)", "https://occ.gov/news-issuances/bulletins/2026/bulletin-2026-54.html")
S_OCC_MRM = ("OCC News Release 2026-29: OCC Issues Updated Model Risk Management Guidance (17 April 2026)", "https://occ.gov/news-issuances/news-releases/2026/nr-occ-2026-29.html")
S_ML_SI = ("Morgan Lewis: OCC Issues AI Supervisory Framework for Bank Examination (7 December 2026)", "https://www.morganlewis.com/pubs/2026/12/occ-issues-ai-supervisory-framework-for-bank-examination")
S_GT_SI = ("Greenberg Traurig: OCC Issues AI Supervisory Framework for Generative and Agentic Systems (20 November 2026)", "https://www.gtlaw.com/en/insights/2026/11/occ-issues-ai-supervisory-framework-for-generative-and-agentic-systems")
S_FS_HEAR = ("FedScoop: Financial regulators confident on bank security, mostly mum on technical details (15 December 2026)", "https://fedscoop.com/ai-agents-banking-system-cybersecurity-risks-occ-fed-fdic/")
S_CBUAE_PQC = ("CBUAE: CBUAE and UAE Cyber Security Council strengthen financial sector readiness for post-quantum cryptography (11 December 2026)", "https://centralbank.ae/media/n1ccennm/cbuae-and-uae-csc-strengthen-financial-sector-readiness-for-post-quantum-cryptography-en.pdf")
S_KT_PQC = ("Khaleej Times: UAE banks, financial firms prepare for cybersecurity risks posed by quantum computing (11 December 2026)", "https://www.khaleejtimes.com/uae-banks-financial-firms-prepare-for-cybersecurity-risks-posed-by-quantum-computing")
S_PQ_PQC = ("PostQuantum: CBUAE post-quantum cryptography initiative for the financial sector (11 December 2026)", "https://postquantum.com/quantum-policy/cbuae-pqc-financial-sector/")
S_RBA_34 = ("RBA Media Release 2026-34: Review of Payments System Regulation (9 December 2026)", "https://www.rba.gov.au/media-releases/2026/mr-26-34.html")
S_RBA_17 = ("RBA Media Release 2026-17: Review of Payments System Regulation (25 June 2026)", "https://www.rba.gov.au/media-releases/2026/mr-26-17.html")
S_RBA_IP = ("RBA: Review of Payments System Regulation, Issues Prioritisation (December 2026)", "https://www.rba.gov.au/payments-and-infrastructure/regulatory-reviews/review-of-payments-system-regulation-2026/issues-prioritisation/")
S_RBA_SUB = ("RBA: Summary of Submissions to the Issues Paper (6 October 2026)", "https://www.rba.gov.au/payments-and-infrastructure/regulatory-reviews/review-of-payments-system-regulation-2026/summary-of-submissions/pdf/summary-of-submissions-to-issues-paper.pdf")
S_BRIGHT = ("Bright Law: Reserve Bank Review of Payments System Regulation issues priorities (14 December 2026)", "https://www.brightlaw.com.au/reserve-bank-review-of-payments-system-regulation-issues-priorities/")

LONG["occ-ai-supervisory-framework-generative-agentic-ai-banks"] = {"updated": "2026-12", "style": "trend", "body": lead(
 "US bank examiners now have a playbook for generative and agentic AI. The Office of the Comptroller of the Currency (OCC) issued Bulletin 2026-54, titled \"Super Intelligence: Supervisory Framework\", on 4 November 2026. It tells examiners how to scale their work to the consequences of each AI use, the authority it is given and the human oversight around it. "
 "On 15 December, Comptroller Jonathan Gould told the Senate Banking Committee that banks face a growing level of AI-driven attacks. This report sets out three shifts the framework brings for banks in the US and for foreign banks with US federal branches.")
 + keys("The framework guides examiners at national banks, federal savings associations and federal branches of foreign banks, and may be used for community banks.",
        "It creates no new requirements; examiners judge each AI use by its consequences, the agency it is given and the human oversight around it.",
        "Law firm summaries describe 16 components around six pillars and four illustrative risk tiers.",
        "For agentic AI, attention falls on permissions, kill switches, logging and whether reviewers can really stop an action.")
 + timeline("How US supervision of bank AI moved in 2026",
            ("17 Apr", "Revised model risk guidance; generative and agentic AI out of scope"),
            ("16 Sep", "CSBS publishes an AI framework for state supervisors"),
            ("2 Oct", "Executive Order 14434 published in the Federal Register"),
            ("4 Nov", "OCC Bulletin 2026-54: Super Intelligence framework"),
            ("15 Dec", "Senate hearing: Comptroller flags AI-driven attacks", "now"),
            ("2027", "OCC technology framework for examiners to roll out", "next"),
            cap="Sources: OCC News Release 2026-29 and Bulletin 2026-54; Morgan Lewis (7 Dec 2026) for the CSBS date; FedScoop (15 Dec 2026).")
 + h2n(1, "From model validation to consequence-based supervision")
 + p("For more than a decade, US supervisors looked at bank analytics mainly through model risk management. In April 2026 the OCC replaced its long-standing 2011 guidance with revised interagency guidance that it expects to matter most to banks with more than $30 billion in assets, and said that non-compliance will not lead to supervisory criticism. "
     "Crucially, it left generative and agentic AI out of scope, describing those models as novel and rapidly evolving, and said the OCC, the Federal Reserve and the FDIC plan to ask the industry for views on them.")
 + p("The November framework fills that gap. It does not treat AI as a separate risk category or require a separate AI risk appetite; examiners fold AI into the risks they already assess. A chatbot that drafts internal notes and an agent that moves customer money are now explicitly different supervisory problems.")
 + compare("Two OCC documents, two kinds of system", "Model risk guidance (Apr 2026)", "AI framework (Nov 2026)",
           ("Covers", "Models other than generative and agentic AI", "Generative and agentic AI"),
           ("Most relevant to", "Banks with over $30bn in assets", "All OCC-supervised banks, tailored"),
           ("Status", "Guidance, not enforceable standards", "Examiner guide, no new expectations"),
           ("Main lens", "Model development and validation", "Consequence, autonomy, oversight"),
           cap="Sources: OCC News Release 2026-29 (17 Apr 2026); OCC Bulletin 2026-54 (4 Nov 2026).")
 + quote("This supervisory framework does not establish supervisory expectations for banks.", "OCC Bulletin 2026-54")
 + h2n(2, "Autonomy becomes a risk factor in its own right")
 + p("According to Greenberg Traurig's summary of the OCC guide, the framework sets out four illustrative tiers. At one end are low-risk tools that stay fully under human control and touch no sensitive data; at the other are critical uses that act partly or fully on their own with high customer or financial impact. There is no scoring formula and no fixed set of controls per tier.")
 + p("Placement depends on how serious and reversible decisions are, the use's impact, its autonomy and permissions, data sensitivity, explainability and whether it was built or bought. Payment agents, real-time credit decisions and systems that can release fraud holds are singled out for closer attention.")
 + flow("The six pillars of the OCC framework",
        ("Purpose", "Permitted use is defined"),
        ("Risk", "Classify by consequence", "key"),
        ("Control", "Controls match the tier"),
        ("Oversight", "Humans can intervene"),
        ("Resilience", "Detect, contain, recover"),
        ("Assurance", "Test, challenge, audit"),
        cap="Pillars as listed in Greenberg Traurig (20 Nov 2026) and Morgan Lewis (7 Dec 2026) summaries of the OCC guide.")
 + matrix("Where examiner attention is likely to concentrate", ("Lower consequence", "Higher consequence"), ("Assisted", "Agentic"),
          ("Watch permissions", "Agents acting alone on low-impact internal tasks"),
          ("Closest scrutiny", "Payment agents, real-time credit, fraud-hold release"),
          ("Lightest touch", "Assistive tools where a person does the work"),
          ("Review before action", "Material outputs checked by an expert first"),
          cap="RegalWeise view, drawing on the classification factors in the OCC framework as summarised by Greenberg Traurig. Not an OCC classification.")
 + h2n(3, "Human oversight has to be real, and provable")
 + p("The framework distinguishes a human in the loop, who reviews an action before it happens, from a human on the loop, who monitors and can step in. Either way, reviewers need the expertise, information, time and authority to reject, change, pause or halt an action. If the volume of approvals is too high for anyone to intervene meaningfully, the oversight may not count.")
 + define("Human on the loop", "A person who monitors an AI system as it acts and has the authority and means to intervene, as opposed to approving each action in advance.")
 + p("For agentic systems, the summaries list least-privilege permissions, rate limits, circuit breakers, kill switches, tested fallbacks and customer remediation, plus evidence to rebuild material actions: inputs, sources, tool calls, approvals and overrides. "
     "Buying AI from a vendor does not generally move accountability away from the bank, and the framework also covers nested or fourth-party AI inside a supplier's service.")
 + callout("Behind the hearing", "What the Comptroller told the Senate", "At the hearing on 15 December 2026, Comptroller Gould said the OCC is working on nearly a dozen items to make cyber examinations equal to AI-enabled threats from foreign adversaries, and that a technology framework to help examiners allocate resources by risk will be rolled out over 2027.")
 + h2("What This Means for Banks")
 + p("The framework is addressed to examiners, but banks will feel it in their next technology and risk reviews. It also reaches beyond US-owned banks: federal branches and agencies of foreign banks, including Gulf and Asian banks with US operations, fall within its definition of a bank.")
 + actions("Five priorities for the next examination cycle",
           ("Inventory", "Record every generative and agentic AI use with its data, permissions and degree of autonomy."),
           ("Tier", "Rank uses by consequence and reversibility so that controls and testing match the risk."),
           ("Evidence", "Keep logs that show what an agent did: inputs, tool calls, approvals and overrides."),
           ("Staff the loop", "Check that reviewers have the time, information and authority to stop an action."),
           ("Revisit vendors", "Cover model changes, incident notice, data use and fourth-party AI in contracts."))
 + faqs(("What is OCC Bulletin 2026-54?", "It is the OCC's supervisory framework for banks' use of what it calls super intelligence, meaning generative and agentic AI, issued on 4 November 2026. It guides examiners in scaling their work to the consequences, autonomy and human oversight of each AI use and does not create new requirements for banks."),
        ("Does the framework apply to community banks?", "Examiners may use it for community banks, tailoring their work to the bank's size, complexity and risk profile and to the nature and autonomy of each AI use. There is no asset threshold in the bulletin."),
        ("How does it relate to model risk management guidance?", "The OCC's revised model risk guidance of April 2026 placed generative and agentic AI out of scope. The November framework covers those systems, while the model risk principles continue to apply to other models."))
 + end("The Bottom Line", "US supervisors have chosen proportionality over prescription: the more an AI system can do on its own, and the more harm it could cause, the more evidence of control examiners will look for. Banks that can show what their AI does, who can stop it and how they know will find these examinations far easier.")
 + sources(S_OCC_SI, S_OCC_MRM, S_GT_SI, S_ML_SI, S_FS_HEAR)}

LONG["uae-post-quantum-cryptography-banks-cbuae"] = {"updated": "2026-12", "style": "briefing", "body": lead(
 "The UAE has started preparing its financial sector for the day quantum computers can break today's encryption. On 11 December 2026 the Central Bank of the UAE (CBUAE) and the UAE Cyber Security Council announced joint work to make banks and other licensed firms ready for post-quantum cryptography, starting with an inventory of every cryptographic asset they use. "
 "There is no migration deadline yet, but the message to banks in the UAE is clear: the assessment should begin now. This briefing covers what was announced, why it matters and how the UAE compares with other markets.")
 + brief("At a glance",
         "The CBUAE and the UAE Cyber Security Council announced the initiative on 11 December 2026, during GITEX Global in Dubai, after a workshop for banks operating in the UAE.",
         "It covers CBUAE-regulated firms, including banks, insurers and reinsurers, finance companies, payment service providers and exchange houses.",
         "The aim is a common framework for the transition spanning planning, implementation and verification, with an emphasis on crypto-agility.",
         "Phase one is an inventory of cryptographic assets and a risk assessment, so that firms can set priorities by data sensitivity and system criticality.",
         "No completion date has been announced. The work rests on the UAE National Encryption Policy and the executive regulation of the Encryption Law.")
 + stats("The UAE initiative in brief",
         ("11 Dec", "announcement by the CBUAE and the Cyber Security Council (2026)"),
         ("5", "types of licensed firm named, from banks to exchange houses"),
         ("3", "stages in the planned framework: plan, implement, verify"),
         ("15%+", "of UAE critical infrastructure entities had begun moving to PQC, per the Head of Cybersecurity"),
         cap="Sources: CBUAE press release (11 Dec 2026); PostQuantum (11 Dec 2026), reporting Dr Mohamed Al Kuwaiti's remarks at GITEX.")
 + h2n(1, "What was announced")
 + p("The CBUAE said it is working with the UAE Cyber Security Council to raise the financial sector's readiness to adopt post-quantum cryptography. The announcement followed a workshop for representatives of banks operating in the UAE, with speakers including Saif Humaid Al Dhaheri, the CBUAE's Assistant Governor for Banking Operations and Support Services, Dr Mohamed Al Kuwaiti, Head of Cybersecurity for the UAE Government, and Dr Najwa Aaraj, CEO of QuantumGate.")
 + p("The initiative aims to set a common framework for the move to quantum-safe cryptography, covering legacy systems and data that must stay confidential for a long time. The CBUAE has not published a guideline or a deadline; for now the framework is an aim, and the first concrete step is the cryptographic inventory.")
 + define("Post-quantum cryptography (PQC)", "Encryption and digital signature methods designed to withstand attacks by large quantum computers, which could break widely used public-key algorithms such as RSA and elliptic-curve cryptography.")
 + define("Crypto-agility", "The ability to replace cryptographic algorithms, keys and certificates quickly, without redesigning the applications and devices that rely on them.")
 + flow("The CBUAE's planned transition path",
        ("Inventory", "Map cryptographic assets", "key"),
        ("Prioritise", "Rank by data sensitivity and criticality"),
        ("Plan", "Set the transition roadmap"),
        ("Implement", "Move to quantum-safe methods"),
        ("Verify", "Confirm the change works"),
        cap="Source: CBUAE press release (11 Dec 2026). Inventory and prioritisation form phase one; later phases have not yet been defined in detail.")
 + h2n(2, "Why banks cannot wait for a deadline")
 + p("The risk is not only in the future. Information a bank encrypts today, such as customer records, account data or long-dated contracts, may need protecting for years or even decades, as the CBUAE noted. An attacker who copies encrypted data now could read it later once quantum decryption becomes practical, which is why supervisors want the work to start well before a capable quantum computer exists.")
 + p("Replacing cryptography is also slow: it sits inside payment switches, card systems, hardware security modules, apps, certificates and vendor links. Most banks do not know where all of it is, which is why the UAE has started with an inventory.")
 + quote("Post-quantum readiness is essential to protecting the UAE's digital infrastructure over the long term.", "Dr Mohamed Al Kuwaiti, Head of Cybersecurity for the UAE Government")
 + h2n(3, "How the UAE compares")
 + p("The UAE is not alone in turning to the quantum threat this month. In Australia, the Reserve Bank urged the payments industry on 9 December to move to post-quantum cryptography in line with national cyber agency guidance, and said it may revisit regulation if industry efforts look insufficient. In the US, senators pressed bank regulators on post-quantum timelines at a hearing on 15 December.")
 + regions("Post-quantum signals from regulators, December 2026",
           ("🇦🇪", "UAE", "Joint programme", "CBUAE and Cyber Security Council; inventory first, no deadline yet"),
           ("🇦🇺", "Australia", "Industry urged", "Reserve Bank urges a move to PQC in line with national guidance"),
           ("🇺🇸", "United States", "Timelines questioned", "Senators press bank regulators at the 15 December hearing"),
           cap="Sources: CBUAE (11 Dec 2026); Reserve Bank of Australia Media Release 2026-34 (9 Dec 2026); FedScoop (15 Dec 2026).")
 + scale("Post-quantum readiness stages",
         ("Unaware", "No view of where cryptography is used"),
         ("Inventoried", "Cryptographic assets and owners mapped"),
         ("Prioritised", "Order set by data life and criticality"),
         ("Agile", "Algorithms can be swapped without redesign"),
         ("Migrated", "Quantum-safe methods live and verified"),
         current=2, cap="RegalWeise view, not a CBUAE framework. The CBUAE's phase one corresponds to stages 2 and 3; the highlighted stage is where it starts.")
 + h2("What This Means for Banks")
 + p("For banks in the UAE, the inventory is the immediate task, and supervisors are likely to ask about it. Banks elsewhere in the Gulf and in Asia that serve UAE clients, or plan to enter the UAE market, should expect similar questions from their own regulators.")
 + ul("<strong>Find the cryptography.</strong> Build an inventory across applications, infrastructure, hardware security modules, certificates and third-party connections, with an owner for each item.",
      "<strong>Rank by data life.</strong> Data that must stay secret for many years, and systems that would be hardest to change, should move first.",
      "<strong>Ask vendors now.</strong> Core banking, card, payment and security suppliers each need a credible quantum-safe roadmap; include it in contract renewals.",
      "<strong>Design for agility.</strong> New systems should allow algorithms to be changed by configuration, so a later switch does not require a rebuild.",
      "<strong>Report to the board.</strong> Treat the transition as a multi-year resilience programme with a budget and milestones, not a one-off IT task.")
 + faqs(("What did the CBUAE announce on post-quantum cryptography?", "On 11 December 2026 the CBUAE and the UAE Cyber Security Council announced joint work to prepare CBUAE-regulated firms for post-quantum cryptography. The first phase is an inventory of cryptographic assets and an assessment of the related risks."),
        ("Is there a deadline for UAE banks to migrate?", "No. The announcement set out a phased approach but no completion date. Banks were encouraged to begin assessing their exposure now."),
        ("Which firms does the UAE initiative cover?", "It covers financial institutions regulated by the CBUAE, including banks, insurance and reinsurance companies, finance companies, payment service providers and exchange houses."))
 + end("The Bottom Line", "The UAE has made post-quantum cryptography a supervisory topic before setting a deadline, which gives banks time to plan but no reason to delay. Those that complete a solid inventory now will be able to move in an orderly way when timelines arrive; those that wait may find the work far harder.")
 + sources(S_CBUAE_PQC, S_KT_PQC, S_PQ_PQC, S_RBA_34, S_FS_HEAR)}

LONG["rba-payments-review-priorities-debit-amex-apple-pay"] = {"updated": "2026-12", "style": "spotlight", "body": lead(
 "Australia's payments regulator has chosen its next battles. On 9 December 2026 the Reserve Bank of Australia (RBA) said it will prioritise possible regulation in three areas: competition between debit card networks, competition between American Express and the four-party card schemes, and access to contactless payment functions on Apple devices. "
 "Public consultation on options is expected from mid-2027. This spotlight explains what the RBA decided, what it set aside for later, and what it means for banks and card issuers in Australia and beyond.")
 + keys("The RBA's Review of Payments System Regulation, launched on 25 June 2026, named three priority issues on 9 December 2026: debit network competition, American Express versus four-party networks, and access to contactless functions on Apple devices.",
        "The RBA says each raises material competition and efficiency concerns, but prioritising an issue does not mean it will necessarily regulate.",
        "Four-party scheme fees, the future of account-to-account payments and agentic commerce will be assessed further before the RBA decides whether to consider options.",
        "The RBA urged the industry to move to post-quantum cryptography and said it may revisit regulation if industry efforts on AI and quantum threats fall short.",
        "Any public consultation on regulatory options is expected to start from mid-2027.")
 + stats("Australia's payments review in numbers",
         ("3", "issues prioritised for possible regulation"),
         ("12", "issues assessed in the RBA's prioritisation paper"),
         ("75", "stakeholders made written submissions"),
         ("Mid-2027", "earliest public consultation on options"),
         cap="Sources: RBA Media Release 2026-34 (9 Dec 2026); RBA Issues Prioritisation paper (Dec 2026); RBA Summary of Submissions (6 Oct 2026).")
 + h2("What the RBA Decided")
 + p("The review followed changes to the Payment Systems (Regulation) Act 1998 that widened the payment systems and participants the RBA can oversee. It opened with an issues paper in June, took written submissions until 7 August and published a summary of submissions in October. The December paper sorts the issues into three groups.")
 + table(("Approach", "Issues", "What happens next"),
         ("Priority", "Debit network competition; Amex vs four-party networks; Apple contactless access", "Develop possible regulatory options; consult from mid-2027"),
         ("Further assessment", "Four-party scheme fees; account-to-account payments; agentic commerce", "Gather more evidence, including on existing initiatives"),
         ("Industry action urged", "Cryptography and resilience to AI and quantum threats", "Move to post-quantum cryptography; regulation may be revisited"),
         ("Monitor", "Other topics, such as buy now, pay later and token portability", "Reconsider if significant issues arise"))
 + timeline("Australia's payments review so far",
            ("25 Jun 2026", "Review launched with an issues paper"),
            ("7 Aug 2026", "Written submissions close"),
            ("6 Oct 2026", "Summary of 75 submissions published"),
            ("9 Dec 2026", "RBA names three priority issues", "now"),
            ("Mid-2027", "Public consultation on options expected", "next"),
            cap="Sources: RBA Media Releases 2026-17 and 2026-34; RBA Summary of Submissions.")
 + h2("Priority 1: Competition Between Debit Networks")
 + define("Dual-network debit card", "A debit card carrying two networks, usually eftpos and either Visa or Mastercard, so that a payment can be processed over either one.")
 + p("Australia has pushed least-cost routing for years, letting merchants send dual-network debit payments over the cheaper network. Submissions summarised by the RBA argue that the gap is now in mobile wallets and online payments: when these cards were first tokenised, only the international networks were supported, and adding an eftpos token alongside an existing one remains difficult. "
     "Some proposed requiring both networks in every form; others said wallet routing is improving and extending it everywhere could cost more than it saves.")
 + h2("Priority 2: American Express and the Four-Party Schemes")
 + p("American Express runs a three-party network and is outside Australia's interchange regulation. Stakeholders cited RBA estimates that three-party networks accounted for almost a quarter of the value of credit and charge card transactions in 2024, and argued that Amex's use of partner banks and third-party acquirers now looks much like a four-party model. Amex and some industry groups disagreed, saying it is a genuine competitor and that recent reforms should be given time to work.")
 + h2("Priority 3: Contactless Access on Apple Devices")
 + p("The third priority concerns access to the NFC chip on iPhones and Apple Watches. Many submissions said third-party wallets face restrictive or costly terms and that Apple Pay fees, which issuers pay, are not visible to merchants or consumers. Apple responded that Apple Pay is network-neutral, supported by more than 125 Australian financial institutions, and that its NFC and Secure Element platform has been open in Australia since October 2024.")
 + regions("The three priorities at a glance",
           ("🏧", "Debit networks", "Wallets and online", "Can eftpos compete in tokenised and online payments?"),
           ("💳", "Amex vs four-party", "Almost a quarter", "Three-party share of credit and charge card value, 2024"),
           ("📱", "Apple contactless", "125+ institutions", "Support Apple Pay in Australia, according to Apple"),
           cap="Sources: RBA Media Release 2026-34; RBA Summary of Submissions (stakeholder and Apple statements, RBA estimates as cited).")
 + callout("Regional angle", "What submissions borrowed from Europe and the UK", "Several stakeholders pointed to Europe, where fee-free access to host card emulation has allowed competing third-party wallets, and asked for similar terms in Australia. On American Express, some pointed to the UK's approach to three-party schemes that use third-party acquirers. These are stakeholder arguments, not RBA conclusions.")
 + quote("prioritising an issue does not mean that the RBA will necessarily take regulatory action.", "Reserve Bank of Australia, 9 December 2026")
 + h2("What This Means for Banks")
 + p("For Australian issuers and acquirers, the decisions shape the next two to three years of card economics. For international banks and fintechs, Australia is again a test case for how far a central bank will go in regulating big technology platforms and global card schemes.")
 + ul("<strong>Issuers.</strong> Expect scrutiny of how debit cards are provisioned in wallets and online. Plans to tokenise both networks will be easier to defend than plans to keep one.",
      "<strong>Apple Pay economics.</strong> Wallet fees and terms could change if the RBA pursues fair-access rules. Banks should know what they pay today and what alternatives would cost.",
      "<strong>Amex partner banks.</strong> Any interchange-like regulation of three-party networks would affect rewards cards issued with Amex.",
      "<strong>Payments strategy.</strong> Account-to-account payments and agentic commerce remain under assessment, so investment cases should allow for regulation arriving later.",
      "<strong>Resilience.</strong> The RBA's call to move to post-quantum cryptography applies across the payments chain, including terminals, switches and card systems.")
 + faqs(("What are the RBA's payments regulation priorities?", "On 9 December 2026 the RBA said it will prioritise possible regulatory options for competition across debit card networks, competition between American Express and four-party networks, and access to contactless payment functions on Apple devices."),
        ("When will the RBA consult on new payments rules?", "The RBA expects to begin any public consultation on regulatory options from mid-2027."),
        ("Is the RBA regulating agentic commerce?", "Not yet. The RBA will further assess evidence on agentic commerce payments, along with four-party scheme fees and account-to-account payments, before deciding whether to consider regulatory options."))
 + end("The Bottom Line", "Australia's central bank is turning from card prices to market structure: who controls the routing, the wallet and the network. Banks that understand their exposure to each of the three priorities now will be ready to shape the options when consultation opens in 2027.")
 + sources(S_RBA_34, S_RBA_17, S_RBA_IP, S_RBA_SUB, S_BRIGHT)}

# ---- Daily posts, 28 December 2026 ----
S_FSB_AI = ("FSB: FSB finalises sound practices for the responsible adoption of AI (15 October 2026)", "https://www.fsb.org/2026/10/fsb-finalises-sound-practices-for-the-responsible-adoption-of-artificial-intelligence/")
S_MAS_AI = ("MAS: Supervisory expectations on responsible AI adoption by financial institutions (7 October 2026)", "https://www.mas.gov.sg/news/media-releases/2026/mas-sets-out-supervisory-expectations-on-responsible-ai-adoption-by-financial-institutions")
S_HKMA_ART = ("HKMA: \"ART\" Framework to promote responsible A.I. adoption (15 October 2026)", "https://www.hkma.gov.hk/eng/news-and-media/press-releases/2026/10/20261015-3/")
S_HKMA_DPA = ("HKMA: Discussion Paper on Agentic A.I. Governance in the Banking Sector (November 2026)", "https://www.hkma.gov.hk/media/eng/doc/key-information/press-release/2026/20261102e3a1.pdf")
S_EU_1744 = ("EUR-Lex: Regulation (EU) 2026/1744, Digital Omnibus on AI (8 July 2026)", "https://eur-lex.europa.eu/eli/reg/2026/1744/oj/eng/xhtml")
S_FDIC_RFI = ("Federal Register: FDIC Request for Information Regarding Information Technology Exams (FR Doc. 2026-24372)", "https://public-inspection.federalregister.gov/2026-24372.pdf")
S_CFM_RFI = ("Consumer Finance Monitor (Ballard Spahr): FDIC seeks public input on modernising IT examinations (18 December 2026)", "https://www.consumerfinancemonitor.com/2026/12/18/fdic-seeks-public-input-on-modernizing-it-examinations-and-addressing-emerging-technology-risks/")
S_BIS_MACKLEM = ("BIS: Tiff Macklem, Financial stability in the age of AI (17 December 2026)", "https://www.bis.org/speeches/20261217-financial-stability-age-ai")

LONG["ai-rules-for-banks-2027-tracker-fsb-mas-hkma-eu-fdic"] = {"updated": "2027-01", "style": "tracker", "body": lead(
 "Banks go into 2027 with more AI rulebooks than ever, and most of them were written in the last six months. Global standard setters, Asian supervisors, the European Union and US examiners have each set out what they expect, and several clocks are now running. "
 "On 17 December the Bank for International Settlements published a speech by Bank of Canada Governor Tiff Macklem, who chairs the Financial Stability Board's vulnerabilities committee, describing the outlook for AI in finance as a flashing yellow light. This tracker sets out what is final, what has been delayed and what is still open.")
 + keys("The FSB finalised 12 sound practices for responsible AI adoption on 15 October 2026; they are not binding but boards are strongly encouraged to reference them.",
        "MAS Guidelines on AI Risk Management take effect on 7 October 2027, with later sections expected by 7 October 2028; MAS plans to consult on agentic AI guidance in 2027.",
        "The EU's Digital Omnibus on AI moved high-risk obligations for Annex III systems to 2 December 2027 and for Annex I systems to 2 August 2028.",
        "Comments on the FDIC's request for information on IT examinations, which asks about agentic AI, are due by 15 January 2027.",
        "The HKMA published a discussion paper on agentic AI governance on 2 November 2026, proposing a registry of material AI agents; responses are due before 1 February 2027.")
 + tracker("AI rules for banks: status at the end of 2026",
           ("8 Jul 2026", "EU Digital Omnibus on AI adopted (Regulation 2026/1744)", "in force"),
           ("7 Oct 2026", "MAS Guidelines on AI Risk Management issued", "final"),
           ("15 Oct 2026", "FSB sound practices for responsible AI adoption", "final"),
           ("15 Oct 2026", "HKMA ART framework announced", "final"),
           ("2 Nov 2026", "HKMA discussion paper on agentic AI governance", "consultation"),
           ("4 Nov 2026", "OCC supervisory framework for generative and agentic AI", "final"),
           ("1 Dec 2026", "FDIC request for information on IT exams", "consultation"),
           cap="Sources: Regulation (EU) 2026/1744; MAS media release (7 Oct 2026); FSB press release (15 Oct 2026); HKMA press releases (15 Oct and 2 Nov 2026); OCC Bulletin 2026-54; Federal Register Doc. 2026-24372.")
 + h2("The Global Baseline: the FSB's 12 Sound Practices")
 + p("The FSB's final report follows a consultation launched in June 2026. It groups 12 practices into two sets. The first covers organisation-wide governance: the role of the board and senior management, a governance framework, building AI into risk management and documentation, and continuous learning. The second covers the lifecycle of each use: materiality assessment, technology selection, data governance, explainability, performance evaluation, human oversight, AI-related cyber and ICT risk, and dependencies on third-party AI.")
 + p("The practices are described as a toolkit that institutions can tailor, not a rulebook. Their weight comes from who wrote them: national supervisors from the FSB's member jurisdictions, who are likely to use them as a reference point when they write or apply their own expectations.")
 + quote("It's a flashing yellow light.", "Tiff Macklem, Governor of the Bank of Canada, in a speech published by the BIS on 17 December 2026")
 + h2("Asia: Singapore Sets Dates, Hong Kong Turns to Agents")
 + p("MAS has gone furthest in Asia. Its Guidelines on AI Risk Management, issued on 7 October 2026 after a consultation in November 2025, apply to all financial institutions and all forms of AI. Institutions should meet the expectations in Sections 3 and 4 from 7 October 2027, and those in Sections 5 and 6 by 7 October 2028. MAS expects an inventory of AI use, an assessment of each use case's risk materiality and controls in proportion to the risk. It does not require a dedicated AI committee, and it is clear that firms stay accountable for AI supplied by third parties.")
 + p("The HKMA's ART framework, announced on 15 October and standing for accountability, resilience and trust, takes a different route. It pairs new supervisory guidance on responsible AI adoption with further testing of agentic AI in its sandbox, where more than 60% of second-cohort use cases explored agentic AI. It followed on 2 November with a Discussion Paper on Agentic A.I. Governance in the Banking Sector, covering intent-anchored accountability, a registry of material AI agents and intervention mechanisms, with responses due before 1 February 2027. We look at it in detail in our <a href=\"hkma-agentic-ai-governance-discussion-paper-material-ai-agent-registry.html\">trend report on the HKMA's agentic AI paper</a>.")
 + regions("Where each regime stands",
           ("🌐", "FSB", "12 practices", "Final; non-binding reference for boards"),
           ("🇸🇬", "Singapore", "7 Oct 2027", "MAS guidelines take effect; agentic AI consultation in 2027"),
           ("🇭🇰", "Hong Kong", "1 Feb 2027", "Responses due on HKMA agentic AI discussion paper"),
           ("🇪🇺", "EU", "2 Dec 2027", "Annex III high-risk obligations apply"),
           ("🇺🇸", "US", "15 Jan 2027", "FDIC comment deadline on IT exams"),
           cap="Sources: FSB (15 Oct 2026); MAS (7 Oct 2026); HKMA (15 Oct and 2 Nov 2026); Regulation (EU) 2026/1744; Consumer Finance Monitor (18 Dec 2026).")
 + h2("Europe: More Time, Same Destination")
 + p("The EU did not soften the AI Act's high-risk regime; it moved the dates. Regulation (EU) 2026/1744, adopted on 8 July 2026, says the high-risk obligations apply from 2 December 2027 for systems classified as high-risk under Article 6(2) and Annex III, and from 2 August 2028 for those under Article 6(1) and Annex I. Annex III is where most bank uses sit, including the assessment of individuals' creditworthiness. The amendment also reshapes the AI literacy duty and simplifies registration of some systems.")
 + define("Annex III high-risk system", "An AI system used in one of the areas listed in Annex III of the EU AI Act, such as credit decisions about individuals, which must meet requirements on risk management, data, documentation, human oversight and accuracy before use.")
 + h2("United States: Examiners First, Rules Later")
 + p("US agencies are working through examination practice rather than new rules. The OCC's framework of 4 November tells examiners how to scale their work to each AI use. The FDIC's request for information, dated 27 November and published on 1 December, asks 25 questions on how IT examinations should change, including how to assess risk management for agentic and frontier AI, external AI-enabled threats, post-quantum migration and reliance on a narrow base of third-party technology providers. Comments are due on 15 January 2027.")
 + timeline("Dates to put in the diary",
            ("15 Jan 2027", "FDIC comments on IT examinations close", "next"),
            ("2027", "MAS consults on agentic AI guidance"),
            ("7 Oct 2027", "MAS guidelines, Sections 3 and 4, take effect"),
            ("2 Dec 2027", "EU AI Act Annex III high-risk obligations apply"),
            ("2 Aug 2028", "EU AI Act Annex I high-risk obligations apply"),
            ("7 Oct 2028", "MAS guidelines, Sections 5 and 6, expected"),
            cap="Sources: Consumer Finance Monitor; MAS (7 Oct 2026); Regulation (EU) 2026/1744, Article 113.")
 + h2("What This Means for Banks")
 + p("The regimes differ in form, but they ask for the same building blocks: an inventory, a way to rank uses by materiality, controls and human oversight in proportion to risk, and accountability for third-party AI. A bank that operates in Singapore, Hong Kong, the EU and the US can build these once and map them to each rulebook, rather than running four separate programmes.")
 + actions("Five priorities for 2027",
           ("Map", "Link each AI use in the inventory to the regimes that apply to it and their dates."),
           ("Rank", "Use one materiality method that can satisfy MAS, the FSB practices and EU high-risk classification."),
           ("Prepare for agents", "Record the permissions, tools and intervention points of every agentic system before supervisors ask."),
           ("Respond", "Banks with US operations should decide whether to comment to the FDIC by 15 January 2027."),
           ("Review suppliers", "Bring third-party and embedded AI into contracts, assurance and exit plans."))
 + faqs(("What are the FSB's sound practices for AI?", "They are 12 practices for the responsible adoption of AI by financial institutions, published in final form on 15 October 2026. They cover organisation-wide governance and the lifecycle of each AI use, including materiality assessment, data governance, human oversight, cyber risk and third-party AI. They are not binding, but the FSB strongly encourages boards to reference them."),
        ("When do the MAS AI risk management guidelines take effect?", "On 7 October 2027. Financial institutions should meet the expectations in Sections 3 and 4 from that date, and those in Sections 5 and 6 by 7 October 2028."),
        ("Has the EU delayed the AI Act for banks?", "The Digital Omnibus on AI moved the application date of high-risk obligations. For Annex III systems, which include credit decisions about individuals, they now apply from 2 December 2027."))
 + end("The Bottom Line", "AI regulation for banks is converging on the same few controls, even as dates and legal forms differ. Banks that treat 2027 as one programme, built around a good inventory and a clear view of each system's autonomy, will meet each deadline as it arrives.")
 + sources(S_FSB_AI, S_MAS_AI, S_HKMA_ART, S_HKMA_DPA, S_EU_1744, S_FDIC_RFI, S_CFM_RFI, S_OCC_SI, S_BIS_MACKLEM)}

S_BNM_RMIT_NEWS = ("Bank Negara Malaysia: Revised Policy Document on Risk Management in Technology (RMiT)", "https://www.bnm.gov.my/news/revised-policy-document-on-risk-management-in-technology-rmit/")
S_BNM_RMIT_PD = ("Bank Negara Malaysia: Risk Management in Technology (RMiT) policy document, BNM/RH/PD 028-98", "https://www.bnm.gov.my/documents/20124/938039/pd-rmit-sep26.pdf")
S_AG_RMIT = ("Allen & Gledhill: Bank Negara Malaysia revises Risk Management in Technology Policy Document (2 October 2026)", "https://www.allenandgledhill.com/perspectives/publications/bulletins-malaysia/2026/bank-negara-malaysia-revises-risk-management-in-technology-policy-document/")
S_PWC_RMIT = ("PwC Malaysia: 2025 updates to BNM RMiT", "https://www.pwc.com/my/en/assets/pdf/2025-updates-bnm-rmit-risk-management-in-technology.pdf")
S_BNM_DEC20 = ("Bank Negara Malaysia: Ensuring Safe and Reliable Access to Financial Services (20 December 2026)", "https://www.bnm.gov.my/news/ensuring-safe-and-reliable-access-to-financial-services/")

LONG["bnm-rmit-explained-risk-management-in-technology-malaysia"] = {"updated": "2026-12", "style": "explainer", "body": lead(
 "If you run technology, cyber security or digital channels at a bank in Malaysia, one document sets the bar: Bank Negara Malaysia's policy document on Risk Management in Technology, known as RMiT. It covers everything from the board's technology risk appetite to how long a critical system may be down, how often systems must be tested by attackers and what to do when a customer's account is compromised. "
 "This guide explains what RMiT is, who it applies to, what it requires, what changed in the latest revisions and which dates matter next. It is written for banks in Malaysia and for the technology firms and international banks that serve them.")
 + brief("At a glance",
         "RMiT is Bank Negara Malaysia's main policy document on technology and cyber risk for financial institutions. The current version supersedes the one issued on 1 June 2023.",
         "Bank Negara revised RMiT in November 2025, effective 28 November 2025, and updated it on 25 September 2026 to add a Code of Practice for National Critical Information Infrastructure entities.",
         "Critical systems may have no more than 4 hours of cumulative unplanned downtime over a rolling 12 months, and no more than 120 minutes per incident.",
         "Banks need early-warning mechanisms and stand-in processing by 30 September 2027, and quarterly availability reporting from 15 October 2027.",
         "Cyber testing includes quarterly vulnerability assessments, annual intelligence-led penetration tests and a red team exercise at least once every three years.")
 + define("RMiT", "Risk Management in Technology, Bank Negara Malaysia's policy document BNM/RH/PD 028-98. It sets requirements, marked S, and guidance, marked G, on how financial institutions in Malaysia govern and manage technology and cyber risk.")
 + h2("What RMiT Is and Why It Matters")
 + p("Bank Negara Malaysia uses RMiT to make sure that the digital services Malaysians rely on are secure and available, and that institutions can recover quickly when things go wrong. Its stated aims are to strengthen how financial institutions manage technology and cyber risks, to improve service availability and resilience, and to keep public trust in the security of the financial system.")
 + p("The document matters well beyond the IT department. It assigns duties to the board, senior management and the Chief Information Security Officer, and it shapes how banks buy cloud services, launch mobile apps and contract with technology vendors. For a technology firm selling to a Malaysian bank, RMiT is in effect part of the specification.")
 + h2("Who RMiT Applies To")
 + p("RMiT applies to all financial institutions as the document defines them, which includes licensed banks, Islamic banks and investment banks. Some parts are narrowed for smaller or different types of firm. Designated payment system operators, eligible e-money issuers, non-bank registered merchant acquirers and certain other entities are excluded from Part C and two of the appendices, and some requirements on digital services and technology audits do not apply to them unless they are designated as national critical infrastructure.")
 + p("Since the September 2026 update, a further layer applies to banks and other institutions that Bank Negara designates as National Critical Information Infrastructure (NCII) entities in the banking and finance sector, under Malaysia's Cyber Security Act 2024.")
 + define("NCII entity", "An organisation designated as running National Critical Information Infrastructure. In Malaysia's banking and finance sector, Bank Negara designates these entities, and the Code of Practice in RMiT Appendix 12 applies to them.")
 + h2("How the Document Is Structured")
 + flow("The structure of RMiT",
        ("Part A", "Overview, scope, definitions and supersession"),
        ("Part B", "Policy requirements, from governance to security awareness", "key"),
        ("Part C", "Notification, cloud and emerging technology, gap analysis"),
        ("Appendices", "12 appendices, including control measures and the NCII Code of Practice"),
        cap="Source: Bank Negara Malaysia, RMiT policy document BNM/RH/PD 028-98.")
 + p("Part B is the heart of the document. Its sections cover governance, technology risk management, technology operations management, cybersecurity management, digital services, technology audits, external party assurance and security awareness. The appendices set out detailed control measures, for example for self-service terminals, digital services, mobile applications, cybersecurity, cloud services and fraud detection.")
 + h2("The Key Requirements, Area by Area")
 + p("<strong>Governance.</strong> The board approves the institution's technology risk appetite, and technology strategic plans must cover at least three years. A board-level committee must include at least one member with technology experience. Institutions need an independent, enterprise-wide technology risk management function and must designate a CISO who is independent from day-to-day technology operations and appropriately certified.")
 + p("<strong>Availability.</strong> This is where RMiT is most specific. For critical systems, cumulative unplanned downtime affecting customers or counterparties must not exceed 4 hours over a rolling 12 months, and the maximum tolerable downtime is 120 minutes per incident. Disruptions affecting 5% or more of expected daily customers or transactions must be escalated to senior management.")
 + stats("RMiT's availability and response thresholds",
         ("4 hrs", "maximum cumulative unplanned downtime for critical systems, rolling 12 months"),
         ("120 min", "maximum tolerable downtime per incident"),
         ("5%", "share of daily customers or transactions that triggers escalation"),
         ("6 hrs", "for NCII entities to submit a cyber incident report to the NC4 portal"),
         cap="Source: Bank Negara Malaysia, RMiT policy document, paragraphs 10.31 and 10.32 and Appendix 12, paragraph 18.1.3.")
 + p("<strong>Cyber resilience.</strong> Institutions need a cyber resilience framework, a cyber risk management function, a security operations centre and a cyber incident response plan, with an annual cyber drill. Appendix 5 requires quarterly vulnerability assessments, annual intelligence-led penetration tests and a compromise assessment of critical systems at least once every three years, with the security operations centre running 24 hours a day. A red team exercise is required at least once every three years.")
 + p("<strong>Cloud and emerging technology.</strong> A risk assessment is required before adopting cloud services. Before using public cloud or an emerging technology for a critical system for the first time, an institution must consult Bank Negara, and it must include its cloud roadmap in its annual outsourcing plan.")
 + p("<strong>Digital services.</strong> Appendix 3 sets controls for online and mobile banking, including a conservative default transaction limit for new customers, such as RM1,000 a day. Customers must have a secure self-service kill switch to suspend their accounts, and institutions must notify customers and reissue credentials after fraud or a data compromise.")
 + p("<strong>Audit and assurance.</strong> The technology audit plan is reviewed every year by certified auditors. A data centre resilience and risk assessment and a network resilience and risk assessment are required at least once every three years or when there is a material change.")
 + compare("RMiT main body and the NCII Code of Practice", "RMiT main body", "Appendix 12 Code of Practice",
           ("Applies to", "Financial institutions as defined", "NCII entities designated by Bank Negara"),
           ("Legal basis", "Bank Negara's policy powers", "Cyber Security Act 2024, binding once endorsed by NACSA"),
           ("Incident reporting", "Notify Bank Negara under its policy documents", "Email NC4 at once; full report within 6 hours"),
           ("Cyber audit", "Annual technology audit plan", "Cyber security audit at least every two years"),
           cap="Sources: RMiT policy document, paragraphs 11.18 and 13.2 and Appendix 12; Allen & Gledhill (2 Oct 2026).")
 + h2("What Changed in 2025 and 2026")
 + p("Bank Negara revised RMiT in November 2025, with effect from 28 November 2025 unless a paragraph says otherwise. According to PwC Malaysia's summary, the revision added stand-in processing for the least substitutable services, stronger testing expectations, mandatory identification of critical technology functions and their interdependencies, reinforced CISO independence, software bills of materials and open-source security policies, and an annual review of fraud playbooks.")
 + p("On 25 September 2026, Bank Negara updated the document again to add Appendix 12, a Code of Practice for NCII entities endorsed by Malaysia's National Cyber Security Agency (NACSA). According to Allen & Gledhill, the Code becomes legally binding on designated entities once endorsed by NACSA's Chief Executive and takes precedence over general RMiT requirements where they overlap. Entities may use alternative measures if they can show NACSA an equivalent or higher level of protection.")
 + timeline("RMiT: the dates that matter",
            ("1 Jun 2023", "Previous RMiT issued"),
            ("28 Nov 2025", "Revised RMiT takes effect"),
            ("25 Sep 2026", "Update adds the NCII Code of Practice"),
            ("20 Dec 2026", "Bank Negara statement on cyber precautions", "now"),
            ("30 Sep 2027", "Early warning and stand-in processing in place", "next"),
            ("15 Oct 2027", "Quarterly availability reporting begins", "next"),
            cap="Sources: RMiT policy document; Bank Negara Malaysia news releases; Allen & Gledhill (2 Oct 2026).")
 + callout("Regional angle", "Why RMiT is in the news in Malaysia this December", "On 20 December 2026, as banks in Malaysia took extra precautions against heightened cyber threats, Bank Negara said some digital banking and payment services might be adjusted or disrupted, that this did not reflect concerns about the safety of deposits, and that institutions were expected to keep customers informed and offer alternatives such as ATMs and branches. Our earlier analysis covers <a href=\"malaysia-cyber-alert-rm10000-transfer-cap-what-banks-should-learn.html\">the RM10,000 transfer cap</a>. Episodes like this are exactly what RMiT's availability, incident response and customer communication requirements are designed for.")
 + scale("Where banks typically stand against RMiT",
         ("Documented", "Policies exist and map to RMiT paragraphs"),
         ("Measured", "Downtime, testing and incidents tracked against thresholds"),
         ("Tested", "Drills, red teaming and recovery proven in practice"),
         ("Resilient", "Stand-in processing and early warning working end to end"),
         current=2, cap="RegalWeise view, not a Bank Negara Malaysia framework. The highlighted stage reflects where the 2027 requirements push most banks next.")
 + h2("What This Means for Banks")
 + p("For banks in Malaysia, RMiT is a living document: it has changed twice in a year, and the 2027 dates are close. For regional and international banks with Malaysian subsidiaries, and for the technology firms that serve them, it is a useful benchmark because it is more specific than most rulebooks on availability and testing.")
 + actions("Five things to do now",
           ("Re-map", "Check internal policies against the current RMiT paragraph numbers and Appendix 12, not the 2023 text."),
           ("Measure", "Track unplanned downtime on critical systems against the 4-hour and 120-minute limits."),
           ("Build", "Plan stand-in processing and early-warning mechanisms to be live before 30 September 2027."),
           ("Report", "Set up the data and sign-off needed for quarterly availability reporting from October 2027."),
           ("Contract", "Make sure cloud and technology contracts cover RMiT's service-level and incident-disclosure terms."))
 + faqs(("What is RMiT in Malaysia?", "RMiT is Bank Negara Malaysia's policy document on Risk Management in Technology. It sets the requirements financial institutions in Malaysia must meet on technology governance, cyber security, system availability, cloud, digital services and technology audits."),
        ("What is the RMiT downtime limit?", "For critical systems, cumulative unplanned downtime affecting customers or counterparties must not exceed 4 hours on a rolling 12-month basis, and the maximum tolerable downtime is 120 minutes per incident."),
        ("What is Appendix 12 of RMiT?", "Appendix 12 is a Code of Practice for National Critical Information Infrastructure entities designated by Bank Negara Malaysia in the banking and finance sector. It was added on 25 September 2026 and supports compliance with the Cyber Security Act 2024."))
 + end("The Bottom Line", "RMiT turns technology resilience in Malaysia into measurable obligations: hours of downtime, testing cycles and reporting deadlines. Banks that treat it as an operating standard, not a compliance checklist, will be better placed when the 2027 requirements arrive and when the next disruption tests them.")
 + sources(S_BNM_RMIT_NEWS, S_BNM_RMIT_PD, S_AG_RMIT, S_PWC_RMIT, S_BNM_DEC20)}

S_APRA_ST = ("APRA: 2026 trans-Tasman Bank Stress Test (information paper, 18 December 2026)", "https://www.apra.gov.au/news-and-publications/2026-trans-tasman-bank-stress-test")
S_APRA_ST_MR = ("APRA: Australia's banking system remains resilient in APRA's most severe bank stress test (18 December 2026)", "https://www.apra.gov.au/news-and-publications/australias-banking-system-remains-resilient-apras-most-severe-bank-stress")
S_APRA_RBNZ = ("APRA: APRA and RBNZ complete joint bank stress test to promote trans-Tasman resilience", "https://www.apra.gov.au/news-and-publications/apra-and-rbnz-complete-joint-bank-stress-test-promote-trans-tasman-resilience")
S_CD_CYBER = ("Cyber Daily: APRA developing world-first bank cyber stress test (8 December 2026)", "https://www.cyberdaily.au/security/14549-apra-developing-world-first-bank-cyber-stress-test")

LONG["apra-2026-bank-stress-test-results-cet1-cyber-scenario"] = {"updated": "2026-12", "style": "data", "body": lead(
 "Australia's five largest banks have come through the most severe stress test the Australian Prudential Regulation Authority (APRA) has run. Results published on 18 December 2026 show their combined Common Equity Tier 1 (CET1) ratio falling from 12.2% to 8.3% in a scenario of deep recession, a 46% fall in house prices and a cyber attack, while staying above minimum requirements before any management action. "
 "This data story sets out the numbers behind the 2026 trans-Tasman test, what they say about Australia's banks and what banks elsewhere can take from the way APRA built it.")
 + keys("ANZ, Commonwealth Bank, NAB, Westpac and Macquarie Bank, about 80% of Australian bank lending, took part in the first joint test with the Reserve Bank of New Zealand since 2017.",
        "The scenario combined a 6.0% fall in real GDP, unemployment of 10.5%, a 46% fall in house prices, oil at US$160 a barrel and a cyber attack on an offshore operation.",
        "Aggregate CET1 fell from 12.2% to a low of 8.3% before mitigating actions, and modelled credit losses reached $153 billion over five years.",
        "No bank fell below its minimum CET1 requirement; some relied on mitigating actions, which APRA judged credible, to stay above Total Capital requirements.",
        "APRA will use the results in supervision and in reviewing banks' recovery and exit plans.")
 + stats("The harshest scenario APRA has set for Australia's banks",
                 ("-6.0%", "fall in real GDP"),
                 ("10.5%", "peak unemployment rate"),
                 ("-46%", "fall in house prices"),
                 ("-54%", "fall in the ASX 200"),
                 ("US$160", "oil price a barrel, for more than a year"),
                 cap="Source: APRA, 2026 trans-Tasman Bank Stress Test information paper (18 December 2026). Three years of stress, then two of recovery, with no extraordinary government or central bank support.")
 + h2("How the Test Was Built")
 + p("APRA designed the scenario with the Reserve Bank of New Zealand (RBNZ). It starts with escalating geopolitical tensions and a prolonged oil price shock, which lead to recessions in both Australia and New Zealand and a temporary closure of key funding markets. On top of the downturn, banks had to model a cyber attack on a bank-owned offshore operation that disrupted critical services and compromised customer data.")
 + p("APRA supplied the narrative and the parameters, and the banks ran them through their own models. Four of the five Australian participants were also tested through their New Zealand subsidiaries, which the RBNZ assessed separately and reported on in October.")
 + timeline("A ten-month exercise from design to results",
            ("Feb to Apr 2026", "Scenario developed by APRA and the RBNZ"),
            ("May 2026", "Exercise launched with participating banks"),
            ("Aug 2026", "Bank submissions received"),
            ("15 Oct 2026", "RBNZ publishes New Zealand findings"),
            ("18 Dec 2026", "APRA publishes Australian findings", "now"),
            ("1 Jan 2027", "Revised capital framework removes Additional Tier 1", "next"),
            cap="Sources: APRA information paper and media releases (October and December 2026).")
 + h2("What Happened to Capital")
 + p("The headline result is the fall in CET1, the highest-quality capital. In aggregate it dropped from 12.2% to a trough of 8.3% before mitigating actions, a decline of 3.9 percentage points for the Australian banking groups. Total Capital fell further, from 21.0% to 14.4%, partly because closed funding markets stopped banks from replacing maturing capital instruments.")
 + bars("CET1 fell almost four points but stayed above minimums",
                ("CET1 at start", 12.2, "12.2%"),
                ("CET1 low, before actions", 8.3, "8.3%"),
                ("CET1 low, after actions", 11.1, "11.1%"),
                ("Total Capital at start", 21.0, "21.0%"),
                ("Total Capital low", 14.4, "14.4%"),
                cap="Aggregate capital ratios of the five banks. Source: APRA, 2026 trans-Tasman Bank Stress Test information paper (18 December 2026).")
 + p("Credit losses drove most of the damage. Modelled losses reached $153 billion over five years, a cumulative loss rate of 3.2%, which APRA places at the severe end of its recent tests and compares with the early-1990s recession in Australia and international experience in the global financial crisis. Business lending, especially to small and medium-sized enterprises, had higher loss rates than residential mortgages, although mortgages accounted for the largest share of exposures and losses.")
 + stats("Credit losses at the severe end of APRA's recent tests",
         ("$153bn", "modelled credit losses over five years"),
         ("3.2%", "cumulative credit loss rate"),
         ("~80%", "share of Australian bank lending covered by the five banks"),
         ("15bp", "aggregate fall in net interest margin"),
         cap="Sources: APRA information paper and media release (18 December 2026).")
 + h2("What Banks Did to Recover")
 + p("Banks were asked what they would do to rebuild capital. With mitigating actions, the aggregate CET1 low rose from 8.3% to 11.1%. The biggest single lever was new equity, modelled at about $46 billion, alongside about $47 billion of Tier 2 issuance. Banks also cut dividends and costs, repriced products, sold assets and managed lending growth. APRA judged these actions credible and effective, and found that, in aggregate, the banks kept lending to households and businesses.")
 + bars("New capital did most of the work in recovery",
                ("Tier 2 issuance", 47, "about $47bn"),
                ("Equity issuance", 46, "about $46bn"),
                cap="Modelled capital issuance in mitigating actions. Other actions, such as lower dividends, cost cuts, repricing and asset sales, were not quantified in aggregate. Source: APRA information paper (18 December 2026).")
 + quote("These results are reassuring, but we cannot be complacent.", "Therese McCarthy Hockey, APRA Deputy Chair, 18 December 2026")
 + callout("Behind the numbers", "Why the cyber scenario matters", "Adding a cyber attack to a macroeconomic stress test is a sign of where APRA's attention is moving. In the 2026 test, the attack added significant customer compensation and recovery costs. Separately, Cyber Daily reported on 8 December that APRA is developing a stress test focused on AI-enabled cyber attacks, and quoted APRA Chair John Lonsdale warning that the next financial crisis might be caused by a non-financial event. APRA has not yet published details of that work.")
 + h2("What This Means for Banks")
 + p("For Australia's major banks, the result confirms strong starting capital but also shows how much recovery depends on access to markets that may be shut in a real crisis. For banks in New Zealand, Asia and the Gulf, the test is a useful model of how supervisors are joining credit, funding and operational shocks in one exercise.")
 + actions("Five lessons from Australia's stress test",
           ("Combine shocks", "Model cyber and operational events inside macroeconomic scenarios, not in a separate exercise."),
           ("Test the levers", "Check that capital-raising and asset-sale assumptions hold if markets close for a time."),
           ("Watch SME books", "Business and SME portfolios showed higher loss rates than mortgages and deserve closer monitoring."),
           ("Link to recovery plans", "Expect supervisors to compare stress results with recovery and exit plans."),
           ("Invest in models", "Supervisors will give feedback on modelling capability, so model gaps will be visible."))
 + faqs(("What was APRA's 2026 bank stress test?", "It was a joint exercise with the Reserve Bank of New Zealand testing ANZ, Commonwealth Bank, NAB, Westpac and Macquarie Bank against a severe scenario of geopolitical tension, an oil price shock, recession in Australia and New Zealand, closed funding markets and a cyber attack. APRA published its findings on 18 December 2026."),
        ("How far did bank capital fall in the APRA stress test?", "The banks' aggregate CET1 ratio fell from 12.2% to a low of 8.3% before mitigating actions, and to a low of 11.1% after them. No bank fell below its minimum CET1 requirement."),
        ("Did the APRA stress test include a cyber attack?", "Yes. Banks modelled a cyber incident affecting a bank-owned offshore operation that disrupted critical operations and compromised customer data, adding customer compensation and recovery costs."))
 + end("The Bottom Line", "Australia's major banks can absorb a deep recession, a housing slump and a cyber attack, but the 2026 test shows how much of the recovery depends on raising capital in markets that may not be open. The direction of travel is clear: operational and cyber shocks now sit inside the stress scenarios that determine how much capital is enough.")
 + sources(S_APRA_ST, S_APRA_ST_MR, S_APRA_RBNZ, S_CD_CYBER)}

# ---- Daily posts, 29 December 2026 ----
S_HSBC_AGENTS = ("HSBC: Keep your online banking safe – do not share login details with third-party agents (16 December 2026)", "https://www.hsbc.com/news-and-views/news/media-releases/2026/keep-your-online-banking-safe-do-not-share-login-details-with-third-party-agents")
S_FCA_AGENTIC = ("FCA: Our approach to agentic AI (first published 24 November 2026, updated 4 December 2026)", "https://www.fca.org.uk/firms/innovation/ai-approach/agentic-ai")
S_RT_AGENTS = ("Regulation Tomorrow (Norton Rose Fulbright): FCA good and poor practice guide on personal AI agents (1 December 2026)", "https://www.regulationtomorrow.com/2026/12/fca-good-and-poor-practice-guide-on-personal-ai-agents/")
S_TNW_BBVA = ("TNW: BBVA will bar customers from giving AI agents their bank passwords (25 December 2026)", "https://thenextweb.com/news/bbva-ai-agents-bank-passwords-contract-clause")
S_FX_OBL = ("FinanceX: Open banking and AI agents, HSBC, Wise and OBL guidance (December 2026)", "https://www.financexmagazine.com/post/open-banking-and-ai-agents-hsbc-wise-and-obl-guidance")
S_AIST_HSBC = ("AI Security Times: HSBC blocks third-party AI agents from customer accounts (December 2026)", "https://aisecuritytimes.com/ai/hsbc-blocks-ai-agents-customer-accounts")

LONG["hsbc-bars-third-party-ai-agents-what-banks-should-learn"] = {"updated": "2026-12", "style": "briefing", "body": lead(
 "On 16 December 2026 HSBC told its customers that third-party AI agents may not access their accounts or carry out transactions on its digital banking platforms, and asked them not to hand passwords or one-time passcodes to such agents or their developers. Within ten days BBVA said it would change its contract terms in the same direction, and US banks were reported to have added clauses making customers liable for losses caused by agents they authorise. "
 "Meanwhile the UK Financial Conduct Authority (FCA) has told firms that responsibility stays with them when an AI agent is involved. This briefing sets out what has happened, why banks are drawing the line and what it means for banks everywhere.")
 + brief("At a glance",
         "HSBC's statement of 16 December 2026 bars third-party AI agents from customer accounts, covering payments, deposits, custody and contract execution, fund transfers, security controls, personal information and delegated authority.",
         "HSBC says it would only reconsider once the associated risks can be safely managed.",
         "BBVA's contract change barring customers from giving AI agents their passwords takes effect on 24 February 2027, according to TNW.",
         "The FCA expects firms to establish when they are dealing with an agent, what consents are in place and whether to accept payments instructed by one.",
         "Open Banking Limited published voluntary interim guidance on AI agents in open banking on 18 December, according to FinanceX.")
 + h2("What HSBC Said")
 + p("HSBC's statement is short and firm. It says the bank does not permit third-party AI agents to access customers' accounts or to transact within its digital banking platforms, and lists the areas covered: payments, deposits, custody and contract execution, unrestricted fund transfers, changes to security controls, personal information and delegated authority. It tells customers not to share banking details or passwords with third parties, including AI agents and their developers, and reminds them that the bank will never ask them to share a one-time passcode or Secure Key code with a third party.")
 + quote("Any change to this position would only be considered once the associated risks can be safely managed.", "HSBC statement, 16 December 2026")
 + p("The statement does not name any AI product or say which markets it covers, and it does not set out a penalty for customers who share credentials. It was published in nine languages, which suggests a group-wide position rather than a UK-only one. HSBC's Chief AI Officer, David Rice, has argued separately that agents need common standards on identity, consent, security, accountability and liability before they can safely act on customers' money, according to AI Security Times.")
 + timeline("Six weeks that set the terms for AI agents and bank accounts",
            ("24 Nov 2026", "FCA publishes its approach to agentic AI"),
            ("30 Nov 2026", "FCA good and poor practice on personal AI agents"),
            ("4 Dec 2026", "FCA adds an agentic payments policy sprint"),
            ("16 Dec 2026", "HSBC bars third-party AI agents from accounts", "now"),
            ("18 Dec 2026", "Open Banking Limited interim guidance on AI agents"),
            ("24 Feb 2027", "BBVA password clause takes effect", "next"),
            cap="Sources: FCA, Our approach to agentic AI; Regulation Tomorrow (1 Dec 2026); HSBC (16 Dec 2026); FinanceX; TNW (25 Dec 2026).")
 + h2("Banks Are Choosing Different Routes")
 + p("Banks and fintechs are not all responding the same way. Some refuse access outright, some shift liability to the customer, and some offer narrow, permissioned access that does not involve sharing a password.")
 + table(["Firm", "Position", "Effect for customers"],
         ["HSBC", "No third-party AI agent access to accounts or transactions", "Agents should not be given logins or passcodes"],
         ["BBVA", "Contract change from 24 Feb 2027", "Passwords are personal; customers are bound by transactions that follow if they share them"],
         ["Wells Fargo, JPMorgan Chase", "Liability clauses, as reported by Reuters via TNW", "Customers liable for losses caused by agents they authorise"],
         ["Wise (fintech)", "Read-only access for AI assistants, as reported by FinanceX", "Balances and quotes, but no moving money"])
 + p("The common thread is that no large bank has yet let an outside agent move money using the customer's own credentials. Where access is offered, it is read-only or routed through a sign-in that the firm controls.")
 + h2("What the FCA Expects")
 + p("The FCA's page on agentic AI, first published on 24 November and updated on 4 December, applies existing rules rather than new ones. Under the Consumer Duty, firms must avoid causing foreseeable harm. Under the Senior Managers and Certification Regime, senior managers are responsible for AI used in their area, whether built in-house or by a third party. Firms should work out how they know they are dealing with an agent, what consents are in place and what the agent is allowed to do.")
 + p("The FCA also asks firms to consider any liabilities that may arise from accepting instructions from an agent, and whether it is appropriate to accept payments instructed by an AI agent or from a digital wallet controlled by one. Its good and poor practice guide on personal AI agents, summarised by Norton Rose Fulbright, lists as poor practice allowing agents to access customers' security credentials and assuming that an agent's involvement transfers responsibility away from the firm.")
 + matrix("How banks can think about agent access", ("Customer credentials", "Bank-controlled access"), ("Read only", "Can move money"),
          ("Highest risk", "Agent logs in as the customer and can pay. The model HSBC and BBVA are closing."),
          ("Managed delegation", "Permissioned access with limits, consent and kill switches. Where standards are heading."),
          ("Hidden exposure", "Agent uses shared logins to read data. Still breaches credential rules."),
          ("Low risk", "Read-only access through a sign-in the firm controls, as Wise offers."),
          cap="RegalWeise view, not a regulatory framework. Based on positions described by HSBC, the FCA, TNW and FinanceX.")
 + h2("What This Means for Banks")
 + p("Customers are already using AI assistants with their finances, so a bank that says nothing is still making a choice. The safest short-term position is clear rules on credentials and liability. The longer-term opportunity is to offer a safe, permissioned route before customers find an unsafe one.")
 + actions("Five things to settle now",
           ("State a position", "Tell customers plainly whether AI agents may use their credentials, as HSBC has done."),
           ("Review terms", "Check whether account terms address agents, credential sharing and who bears losses."),
           ("Detect agents", "Assess whether fraud and channel monitoring can tell an agent session from a human one."),
           ("Design a route", "Decide what read-only or limited access could be offered through APIs and strong consent."),
           ("Track the rules", "Follow the FCA's agentic payments work and open banking guidance on agents."))
 + faqs(("Has HSBC banned AI agents?", "HSBC said on 16 December 2026 that it does not permit third-party AI agents to access customers' accounts or transact within its digital banking platforms, and asked customers not to share passwords or passcodes with them. It said it would reconsider only once the risks can be safely managed."),
        ("What does the FCA say about AI agents in financial services?", "The FCA says existing rules apply. Firms remain responsible under the Consumer Duty and the Senior Managers and Certification Regime, and should consider how they identify agents, what consents are in place, and whether to accept payments instructed by an AI agent."),
        ("Who is liable if an AI agent makes a payment?", "It depends on the bank's terms and the law in each market. Some banks, such as BBVA from February 2027, state that customers who share credentials are bound by the transactions that follow, while the FCA warns firms not to assume an agent's involvement shifts responsibility away from them."))
 + end("The Bottom Line", "Banks are drawing a line between AI agents that act on a customer's credentials and agents that act through a route the bank controls. The first is being shut down; the second is where standards, regulators and banks are now heading.")
 + sources(S_HSBC_AGENTS, S_FCA_AGENTIC, S_RT_AGENTS, S_TNW_BBVA, S_FX_OBL, S_AIST_HSBC)}

S_E247_CHQ = ("Emirates 24|7: UAE cheque use falls for the first time since 2020 as electronic transfers surge, Central Bank data shows (26 December 2026)", "https://www.emirates247.com/uae/uae-cheque-use-falls-for-the-first-time-since-2020-as-electronic-transfers-surge-central-bank-data-shows/9255")
S_CBUAE_MBOS = ("Central Bank of the UAE: Monthly Banking Operations Statistics, 2019 to July 2026", "https://centralbank.ae/media/v1cidvdd/monthly-banking-operations-statisitics-2019-2026-_july-2026.pdf")
S_CBUAE_PAY = ("Central Bank of the UAE: Payments and Settlements", "https://centralbank.ae/en/our-operations/payments-and-settlements/")
S_CBUAE_AANI = ("Central Bank of the UAE: Aani delivers a transformational leap in the UAE's digital payments landscape, 12.5 million users and instant transfers in 3 seconds (10 April 2026)", "https://www.centralbank.ae/en/news-and-publications/news-and-insights/press-release/aani-delivers-a-transformational-leap-in-the-uae-s-digital-payments-landscape-12-5-million-users-and-instant-transfers-in-3-seconds/")

LONG["uae-cheque-decline-electronic-transfers-uaefts-data"] = {"updated": "2026-12", "style": "data", "body": lead(
 "The UAE is one of the last advanced economies where cheques still matter in daily business, from rent to supplier payments. That is starting to change. Central Bank of the UAE data for January to October 2026, reported on 26 December, show the number of cheques settled falling by 4.8% on the same period of 2025, the first decline for that period since 2020, while the value of electronic transfers through the UAE Funds Transfer System (UAEFTS) rose by about 19%. "
 "This data story looks at the numbers behind the shift and what they mean for banks in the UAE and for those that serve UAE businesses.")
 + keys("18.14 million cheques were settled in the UAE from January to October 2026, down 918,330, or 4.8%, on a year earlier.",
        "The value of those cheques fell 7.9% to Dh1.11 trillion, and the average cheque fell from Dh63,167 to Dh61,113.",
        "UAEFTS transfers reached Dh23.85 trillion over the same ten months, up from Dh20.05 trillion.",
        "UAEFTS customer transfers were worth about 8.4 times the value of cheques, up from 6.6 times a year earlier.",
        "In 2025, by contrast, the number of UAE cheques still grew by 1.4%, according to the Central Bank's monthly statistics.")
 + stats("Cheques fall as UAE transfers climb, January to October 2026",
         ("-4.8%", "number of cheques settled"),
         ("-7.9%", "value of cheques settled"),
         ("+19%", "value of UAEFTS transfers"),
         ("8.4x", "customer transfers to cheques, by value"),
         cap="Change on January to October 2025; the ratio compares UAEFTS customer transfers with cheques. Source: Central Bank of the UAE data, as reported by Emirates 24|7 (26 December 2026).")
 + h2("Cheques: The First Real Decline")
 + p("For years, cheque volumes in the UAE held up even as card and app payments grew. The Central Bank's monthly statistics show 22.59 million cheques cleared in 2024 and 22.90 million in 2025, a rise of 1.4%, with the value of cheques up 8.6% to about Dh1.45 trillion. Post-dated cheques remain embedded in rental contracts, trade credit and security arrangements, which is why the number has been slow to move.")
 + p("2026 is different. Over the first ten months, 18,140,542 cheques were settled, 918,330 fewer than a year earlier. Their value fell faster than their number, by 7.9% to Dh1.1086 trillion, so the average cheque shrank by about 3.25%. A falling average suggests that some larger payments are moving to electronic channels first.")
 + bars("Cheque numbers turned down in 2026",
        ("2024, full year", 22.59, "22.59m"),
        ("2025, full year", 22.90, "22.90m"),
        ("Jan to Oct 2025", 19.06, "19.06m"),
        ("Jan to Oct 2026", 18.14, "18.14m"),
        cap="Cheques cleared in the UAE, millions. Full-year figures: Central Bank of the UAE, Monthly Banking Operations Statistics. Ten-month figures: Central Bank data reported by Emirates 24|7 (26 December 2026); the 2025 figure is derived from the reported 2026 total and fall.")
 + h2("Electronic Transfers: Growth on Both Sides")
 + p("The other side of the story is UAEFTS, the Central Bank's large-value transfer system. From January to October 2026 it carried Dh23.85 trillion, up from Dh20.05 trillion a year earlier. Customer transfers, made by banks on behalf of their clients, grew 16.5% to about Dh9.31 trillion, and transfers between banks themselves grew 20.6% to about Dh14.54 trillion.")
 + bars("UAEFTS values rose by almost a fifth",
        ("Customer transfers, Jan to Oct 2026", 9.31, "Dh9.31tn"),
        ("Bank transfers, Jan to Oct 2026", 14.54, "Dh14.54tn"),
        ("Total, Jan to Oct 2025", 20.05, "Dh20.05tn"),
        ("Total, Jan to Oct 2026", 23.85, "Dh23.85tn"),
        cap="Value of UAEFTS transfers, trillions of dirhams. Source: Central Bank of the UAE data, as reported by Emirates 24|7 (26 December 2026).")
 + p("The trend was visible before 2026. According to the Central Bank's monthly statistics, customer transfers through UAEFTS rose 33.1% in 2025 to about Dh9.85 trillion, while cheque values grew far more slowly. Customer transfers alone were worth about 6.6 times cheques in the first ten months of 2025 and about 8.4 times in the same period of 2026.")
 + compare("The UAE payments mix, a year apart", "Jan to Oct 2025", "Jan to Oct 2026",
           ("Cheques settled", "19.06 million", "18.14 million"),
           ("Cheque value", "Dh1.20 trillion", "Dh1.11 trillion"),
           ("Average cheque", "Dh63,167", "Dh61,113"),
           ("UAEFTS value", "Dh20.05 trillion", "Dh23.85 trillion"),
           cap="Source: Central Bank of the UAE data, as reported by Emirates 24|7 (26 December 2026). 2025 cheque figures derived from the reported 2026 figures and changes.")
 + callout("Behind the numbers", "Instant payments and e-cheques", "Two pieces of UAE infrastructure sit behind the shift. Aani, the instant payments platform run by Al Etihad Payments, a Central Bank subsidiary, passed 12.5 million users with transfers in about three seconds, according to the Central Bank's announcement of 10 April 2026. And the UAE Image Cheque Clearing System offers e-cheques as a value-added service under the National Payment Systems Strategy, which gives banks a digital route even for customers who still want a cheque.")
 + h2("What This Means for Banks")
 + p("For banks in the UAE, a shrinking cheque book is good news for costs and fraud risk, but it moves value into channels that need different controls. Cheque-based products, such as post-dated cheques used as security for loans and rent, will need digital equivalents. For international banks and fintechs serving UAE corporates, the data show that electronic and instant rails are becoming the default for business payments in the UAE.")
 + actions("Five priorities for UAE banks",
           ("Plan the run-off", "Model branch, clearing and processing costs as UAE cheque volumes keep falling."),
           ("Replace the security role", "Develop digital alternatives to post-dated cheques for rent, trade credit and loan security."),
           ("Scale fraud controls", "Strengthen real-time monitoring as more value moves through instant and electronic transfers."),
           ("Use richer data", "Build services such as reconciliation and cash forecasting on electronic payment data."),
           ("Serve corporates", "Offer UAE business clients integrated transfer, collection and treasury tools."))
 + faqs(("Is cheque use falling in the UAE?", "Yes. Central Bank of the UAE data show 18.14 million cheques settled from January to October 2026, down 4.8% on a year earlier, the first decline for that period since 2020. The value of cheques fell 7.9%."),
        ("What is UAEFTS?", "The UAE Funds Transfer System is the Central Bank of the UAE's system for electronic transfers between banks, covering both customer transfers made on clients' behalf and transfers between banks. It carried Dh23.85 trillion from January to October 2026."),
        ("What is Aani?", "Aani is the UAE's instant payments platform, run by Al Etihad Payments, a subsidiary of the Central Bank. The Central Bank said in April 2026 that it had passed 12.5 million users, with transfers completed in about three seconds."))
 + end("The Bottom Line", "The UAE has reached a turning point: cheques are finally falling while electronic transfers grow by close to a fifth a year. Banks that plan for the run-off of cheques, and for the new risks of faster money, will be ready when the shift accelerates.")
 + sources(S_E247_CHQ, S_CBUAE_MBOS, S_CBUAE_PAY, S_CBUAE_AANI)}

S_MAS_TD = ("MAS: Guide on the Tokenisation of Bank Deposits (issued 18 November 2026)", "https://www.mas.gov.sg/-/media/mas-media-library/regulation/guidelines/ppd/guide-on-the-tokenisation-of-bank-deposits/guide-on-the-tokenisation-of-bank-deposits_18-nov-2026vf.pdf")
S_BAKER_TD = ("Baker McKenzie: Singapore, MAS issues guide on the tokenisation of bank deposits (December 2026)", "https://www.bakermckenzie.com/en/insight/publications/2026/12/singapore-mas-issues-guide-on-the-tokenisation-of-bank-deposits")
S_RT_TD = ("Rajah & Tann Asia: MAS issues guide on the tokenisation of bank deposits (December 2026)", "https://www.rajahtannasia.com/viewpoints/mas-issues-guide-on-the-tokenisation-of-bank-deposits/")
S_FNS_TD = ("Fintech News Singapore: MAS tokenisation guide and digital wallets (25 November 2026)", "https://fintechnews.sg/142347/e-wallets/mas-tokenisation-guide-digital-wallets/")

LONG["mas-tokenised-deposits-guide-singapore-what-banks-need-to-know"] = {"updated": "2026-12", "style": "trend", "body": lead(
 "Singapore has answered a question that banks building on blockchain have been asking for years: when is a digital token a bank deposit? The Monetary Authority of Singapore (MAS) issued its Guide on the Tokenisation of Bank Deposits on 18 November 2026, and law firms in Singapore have spent December explaining what it means. "
 "The guide is short, but it settles the legal character of tokenised deposits, how they must be described to customers and how on-chain records must be kept. This report sets out three shifts it brings for banks in Singapore and for regional banks watching Singapore as a model.")
 + keys("MAS's guide, issued on 18 November 2026, explains when a digital token represents or constitutes a deposit under Singapore's Banking Act 1970.",
        "The test is substance, not technology or label: tokenisation does not by itself change the legal or economic nature of a product.",
        "A tokenised deposit must stay account-based; MAS does not expect bearer instruments to be tokenised deposits.",
        "Banks should not call a product a deposit unless it qualifies, and must disclose transfer conditions, error handling and which record prevails.",
        "Deposit insurance, insolvency and resolution treatment follow the product's legal character as a deposit.")
 + define("Tokenised deposit", "A bank deposit represented or constituted as a digital token using distributed ledger or similar technology. In Singapore, it remains a claim on the issuing bank under an account relationship, and is treated as a deposit under the Banking Act 1970.")
 + h2n(1, "From technology questions to a substance test")
 + p("Until now, banks in Singapore exploring tokenised deposits had to work out for themselves whether a token sitting on a ledger was still a deposit, with all that implies for regulation, deposit insurance and resolution. MAS's answer is that the existing definitions in the Banking Act and its Guidelines on the Definition of a Deposit still apply. What matters is the substance of the arrangement, not the technology used or the name it is given.")
 + quote("tokenisation does not, in and of itself, determine or alter the legal or economic nature of a product", "MAS, Guide on the Tokenisation of Bank Deposits, paragraph 2.2")
 + p("MAS describes the account-based nature of a deposit as a fundamental characteristic and points to three features. The depositor's right to repayment comes from the account terms, not from holding the token. The bank keeps an ongoing account relationship and can identify the depositor and what it owes. And transfers need the bank's consent, given either for each transfer or in advance. Transfers between banks are supported by a separate interbank settlement arrangement, while each bank's tokenised deposits stay within its own account relationships.")
 + flow("Four arrangements MAS uses to illustrate the guide",
        ("Example 1", "Tokens mirror existing deposits; core banking records stay authoritative"),
        ("Example 2", "Native tokenised deposit; transfers executed on the ledger with bank consent", "key"),
        ("Example 3", "As Example 2, with transfers allowed under advance consent"),
        ("Example 4", "Internal operational token; not a tokenised deposit"),
        cap="Source: MAS, Guide on the Tokenisation of Bank Deposits (18 November 2026), Appendix.")
 + h2n(2, "From marketing freedom to naming discipline")
 + p("The second shift is about what banks can call their products. MAS says a bank should not describe a product as a deposit if it does not qualify under the Banking Act, and should refrain from using the words tokenised deposit where it is not certain. Banks that are unsure should engage MAS early. This matters in a market where stablecoins, tokenised money market funds and other digital money products are competing for the same customers and the same wallets.")
 + p("The guide also sets out what banks must tell depositors where a tokenised deposit differs from a conventional one: the conditions, timing and reversibility of transfers; how erroneous or unauthorised transactions are handled; which record prevails if the ledger and the bank's books disagree; what happens if the technology fails; and any fees. Depositors must also be told about their rights and protections, including deposit insurance.")
 + compare("What MAS expects, and what it does not", "Fits the guide", "Does not fit",
           ("Nature", "Account-based claim on the bank", "Bearer instrument held by whoever has the token"),
           ("Transfers", "With bank consent, per transfer or in advance", "Freely transferable without the bank"),
           ("Naming", "Called a deposit only if it qualifies", "Deposit label on an uncertain product"),
           ("Records", "Reconciled, correctable, entitlements preserved", "Ledger as the only, unreconciled record"),
           cap="Source: MAS, Guide on the Tokenisation of Bank Deposits, sections 2 to 5.")
 + h2n(3, "From pilots to operating discipline on-chain")
 + p("The third shift is operational. Banks must maintain on-chain records with proper reconciliation, have procedures to correct errors, and make sure depositors' entitlements are preserved if the authoritative record becomes unavailable or unreliable. For banks that have run tokenisation pilots in Singapore, this moves the conversation from whether the technology works to whether it can be run with the controls expected of any deposit system.")
 + p("Fintech News Singapore noted that, in MAS's native examples, each customer's digital wallet on the ledger constitutes their deposit account. That framing is worth noting: in Singapore, a wallet can be a bank account, provided the bank keeps the account relationship.")
 + callout("Regional angle", "Why Singapore's approach travels", "The guide does not create a new licence or rulebook; it applies existing deposit law to new technology. That makes it a practical reference for supervisors and banks across Southeast Asia, the Gulf and Australia that are weighing tokenised deposits against stablecoins. Our earlier analysis compares <a href=\"tokenized-deposits-vs-stablecoins.html\">tokenised deposits and stablecoins</a>.")
 + h2("What This Means for Banks")
 + p("For banks in Singapore, the guide gives the legal clarity needed to move tokenised deposits from pilots towards products. For regional banks with Singapore operations, and for technology firms building tokenisation platforms, it is a design specification: account-based, consent-driven, reconciled to the core and clearly described.")
 + actions("Five steps for banks considering tokenised deposits",
           ("Test the design", "Check each token design against MAS's three account-based features."),
           ("Choose the model", "Decide whether tokens will mirror core balances, as in Example 1, or be native, as in Examples 2 and 3."),
           ("Fix the record", "Define which record prevails and how ledger and core banking are reconciled."),
           ("Write disclosures", "Prepare customer disclosures on transfers, errors, failures, fees and deposit insurance."),
           ("Engage early", "Talk to MAS before launch where the deposit label is uncertain."))
 + faqs(("What is MAS's Guide on the Tokenisation of Bank Deposits?", "It is guidance issued by the Monetary Authority of Singapore on 18 November 2026 explaining when a digital token represents or constitutes a deposit under the Banking Act 1970, how such products should be described and disclosed, and how on-chain records should be maintained."),
        ("Are tokenised deposits covered by deposit insurance in Singapore?", "MAS says the treatment of a tokenised deposit under deposit insurance, insolvency and resolution frameworks follows its legal character as a deposit, and that banks should disclose depositors' rights and protections, including deposit insurance."),
        ("Can a tokenised deposit be a bearer token?", "No. MAS does not expect bearer instruments to be tokenised deposits. A tokenised deposit must remain account-based, with the bank able to identify the depositor and with transfers requiring the bank's consent."))
 + end("The Bottom Line", "Singapore has chosen continuity over novelty: a tokenised deposit is a deposit, with the same protections and the same obligations. That clarity removes an obstacle to building real products, and puts the burden on banks to prove their ledgers can be run like any other deposit system.")
 + sources(S_MAS_TD, S_BAKER_TD, S_RT_TD, S_FNS_TD)}

S_FEDSCOOP_CYB = ("FedScoop: Financial regulators confident on bank security, mostly mum on technical details (15 December 2026)", "https://fedscoop.com/ai-agents-banking-system-cybersecurity-risks-occ-fed-fdic/")
S_BD_CYB = ("Banking Dive: Senators press regulators on banks' cyber preparedness (17 December 2026)", "https://www.bankingdive.com/news/senators-press-regulators-on-banks-cyber-preparedness/886135/")
S_STAR_CYB = ("Reuters via The Star: US regulators tell Congress consumers' money is safe amid rising cyber risks (16 December 2026)", "https://www.thestar.com.my/tech/tech-news/2026/12/16/us-regulators-tell-congress-consumers039-money-is-safe-amid-rising-cyber-risks")
S_HILL_AI = ("The Hill: Lawmakers question regulators on AI, bank failures in House hearing (1 December 2026)", "https://thehill.com/business/6252037-house-ai-banking-risks/")
S_BNM_RES = ("Bank Negara Malaysia: Strengthening the Resilience of Our Systems (public notice, 18 December 2026)", "https://www.bnm.gov.my/news/strengthening-the-resilience-of-our-systems/")
S_WIRE_IN = ("The Wire: Govt puts banks on alert for AI-driven cybersecurity risks after spate of attacks in December (29 December 2026)", "https://m.thewire.in/article/banking/govt-puts-banks-on-alert-for-ai-driven-cybersecurity-risks-after-spate-of-attacks-in-december")
S_BT_IN = ("Business Today: After Bank of Maharashtra cyber attack, finance ministry works with RBI and IBA to strengthen safeguards (22 December 2026)", "https://www.businesstoday.in/industry/banks/story/after-bank-of-maharashtra-cyber-attack-finance-ministry-works-with-rbi-and-iba-to-strengthen-safeguards-575084-2026-12-22")

S_YF_SG = ("Intellinews via Yahoo Finance: Malaysia's banks switch off digital services as cyber alerts spread across Asia (24 December 2026)", "https://finance.yahoo.com/technology/ai/articles/malaysias-banks-switch-off-digital-033611433.html")
S_PE_SG = ("Payment Expert: Singapore puts financial sector on alert over cyberattacks (23 December 2026)", "https://paymentexpert.com/2026/12/23/singapore-financial-cyber-alert-mas/")
S_CSA_SG = ("Cyber Security Agency of Singapore: Open letter from the Commissioner of Cybersecurity to leaders of organisations (23 December 2026)", "https://www.csa.gov.sg/news-events/press-releases/open-letter-from-the-commissioner-of-cybersecurity-to-leaders-of-organisations-in-singapore-on-the-cyber-threat/")
S_ECB_EL = ("ECB: Interview with Frank Elderson, Milano Finanza (10 December 2026)", "https://www.ecb.europa.eu/press/inter/date/2026/html/ecb.in261209~58445ec832.en.html")
S_NAT_UAE = ("The National: UAE calls on government and private sectors to immediately report cyber attacks (26 December 2026)", "https://www.thenationalnews.com/news/uae/2026/12/26/uae-calls-on-government-and-private-sectors-to-immediately-report-cyber-attacks/")
S_NAT_UAE2 = ("The National: UAE cyber security hub reveals almost 500,000 attacks in 14 hours (9 December 2026)", "https://www.thenationalnews.com/news/uae/2026/12/09/uae-cyber-security-hub-reveals-almost-500000-attacks-in-14-hours/")
S_GT_UAE = ("Gulf Today: CBUAE, UAE Cyber Security Council strengthen financial sector readiness (12 December 2026)", "https://www.gulftoday.ae/business/2026/12/12/cbuae-uae-cyber-security-council-strengthen-financial-sector-readiness")

LONG["ai-powered-cyber-attacks-banks-regulators-us-malaysia-india"] = {"updated": "2026-12", "style": "spotlight", "body": lead(
 "December 2026 has been a hard month for bank security, and for the people who supervise it. In Singapore, the Monetary Authority of Singapore (MAS) put the financial sector on heightened alert on 3 December, warning that attackers using AI tools were striking at greater scale and speed. In Frankfurt, the European Central Bank (ECB) confirmed it had collected action plans from every bank it supervises on the risks from frontier AI models. In Washington, the heads of the OCC, the Federal Reserve and the FDIC faced the Senate on 15 December. Bank Negara Malaysia told institutions to raise their guard on 18 December, the UAE Cyber Security Council urged every sector, finance included, to report attacks without delay on 26 December, and India's finance ministry met the heads of public sector banks on 28 December. "
 "Six markets, one common driver: AI is making attacks faster and cheaper. This spotlight compares how each is responding and what it means for banks everywhere.")
 + keys("MAS placed Singapore's financial sector on heightened alert on 3 December, and Singapore's Cyber Security Agency (CSA) told boards on 23 December that AI has changed the speed, scale and economics of attacks.",
        "The ECB has asked the banks it supervises for action plans on risks from advanced AI models and received them from all of them; almost half of banks have made insufficient progress on DORA, according to ECB Executive Board member Frank Elderson.",
        "US regulators told the Senate on 15 December that AI is driving a rise in attacks, and that the Fed and OCC had paused cyber exams in May so banks could patch vulnerabilities exposed by a new AI model.",
        "In the UAE, the Cyber Security Council called on 26 December for attacks to be reported without delay, while the Central Bank of the UAE (CBUAE) and the Council began a post-quantum readiness push for banks.",
        "Bank Negara Malaysia (18 December) and India's finance ministry (28 December) focused on vigilance, response and recovery after a run of incidents.")
 + regions("Six markets, one month: how regulators responded",
           ("🇸🇬", "Singapore", "MAS alert, 3 Dec", "Heightened alert; CSA letter of 23 Dec asks boards to Lock Down, Find First, Fix Fast, Be Ready"),
           ("🇪🇺", "EU", "ECB interview, 10 Dec", "AI action plans from all supervised banks; almost half lag on DORA"),
           ("🇦🇪", "UAE", "Council call, 26 Dec", "Report attacks without delay; CBUAE post-quantum push for banks"),
           ("🇺🇸", "United States", "Senate hearing, 15 Dec", "Exams resumed after an AI-driven pause; push for powers over tech providers"),
           ("🇲🇾", "Malaysia", "BNM notice, 18 Dec", "Institutions told to heighten vigilance; some digital services may be affected"),
           ("🇮🇳", "India", "Ministry meeting, 28 Dec", "Public sector banks told to focus on response and recovery"),
           cap="Sources: MAS via Intellinews and Payment Expert; CSA open letter (23 December 2026); ECB interview with Milano Finanza (10 December 2026); The National and Gulf Today (UAE); FedScoop and Banking Dive (US); Bank Negara Malaysia (18 December 2026); The Wire (29 December 2026).")
 + h2("Singapore: The Regulator Names AI as the Accelerant")
 + p("Singapore was among the first to act. MAS put the financial sector on heightened alert on 3 December, in a statement following incidents at UOB Kay Hian and Azalea Investment Management, and said that cyber threat actors enabled by AI tools were launching attacks at greater scale and speed and against more targets. Payment Expert reported on 23 December that MAS wanted firms to step up security monitoring, scan their IT environments for vulnerabilities, harden systems and strengthen business continuity readiness.")
 + p("The same day, the Commissioner of Cybersecurity, Gwenda Fong, wrote an open letter to the leaders of organisations in Singapore after the CSA raised the National Cyber Threat Alert Level. It asks boards and CEOs to move from periodic, compliance-style assessments to continuous testing, and sets out four actions: Lock Down exposure and access, Find First weaknesses before attackers do, Fix Fast the vulnerabilities being exploited, and Be Ready to respond and recover.")
 + quote("Advances in Artificial Intelligence (AI) have fundamentally changed the speed, scale and economics of cyberattacks.", "Gwenda Fong, Commissioner of Cybersecurity, CSA open letter, 23 December 2026")
 + h2("EU: Action Plans for Frontier AI")
 + p("In the euro area, the ECB has turned AI-driven cyber risk into a supervisory request. In an interview with Milano Finanza published on 10 December, Executive Board member Frank Elderson said threats are developing quickly, partly because of frontier AI models, and that the ECB had asked banks to draw up action plans covering cybersecurity, technology investment, staffing and AI-related IT risks. It has received plans from all the banks it supervises and is assessing them.")
 + p("Elderson also said that almost half of banks have made insufficient progress in implementing the Digital Operational Resilience Act (DORA), particularly on reliance on third-party providers and operational continuity, and that operational and ICT risk is now the second most significant risk category in the ECB's annual review after credit risk. Preventing intrusions is not enough, he said: banks must be able to restore operations when an attack succeeds.")
 + h2("United States: AI Moves Into the Supervisory Agenda")
 + p("At the Senate Banking Committee on 15 December, Comptroller Jonathan Gould, Fed Vice Chair for Supervision Michelle Bowman and FDIC Chairman Travis Hill told senators that customers' money was safe, while acknowledging that AI is raising the level of attacks. FedScoop reported that the Fed and the OCC had paused cyber examinations in May, after the release of Anthropic's Mythos model, to give banks time to fix the vulnerabilities such tools can find. Bowman and Gould said exams have since resumed.")
 + quote("banks are in a process of remediating, in some cases, a half century worth of software bugs", "Jonathan Gould, Comptroller of the Currency, Senate Banking Committee, 15 December 2026 (via FedScoop)")
 + p("Gould asked Congress to affirm regulators' authority under the Bank Service Company Act to supervise and take action against core processors and other third-party providers, according to Banking Dive. Senator Mark Warner pressed for a timeline on post-quantum cryptography after the US National Security Agency urged on 2 December that the transition be accelerated; no deadline was given. Gould also said the OCC plans a technology framework for examiners during 2027.")
 + timeline("December 2026: AI and cyber risk in bank supervision",
            ("3 Dec", "MAS puts Singapore's financial sector on alert"),
            ("10 Dec", "ECB interview on frontier AI action plans"),
            ("12 Dec", "CBUAE and UAE Council post-quantum push"),
            ("15 Dec", "US Senate Banking Committee cyber hearing"),
            ("18 Dec", "Bank Negara Malaysia resilience notice"),
            ("23 Dec", "Singapore CSA open letter to leaders"),
            ("26 Dec", "UAE Council: report attacks without delay"),
            ("28 Dec", "India: ministry meets public sector bank heads", "now"),
            ("2027", "OCC technology framework for examiners", "next"),
            cap="Sources: Intellinews via Yahoo Finance; ECB (10 December 2026); Gulf Today (12 December 2026); Banking Dive (17 December 2026); Bank Negara Malaysia (18 December 2026); CSA (23 December 2026); The National (26 December 2026); The Wire (29 December 2026).")
 + h2("UAE: A National Call to Report, and a Quantum Deadline in View")
 + p("The UAE's response has come through its national cyber authority. On 26 December the UAE Cyber Security Council called on government and private organisations, naming finance among the sectors, to report attacks, attempted attacks and suspicious activity without delay, to raise alert levels, intensify monitoring and activate incident response plans, The National reported. Earlier in the month the Council's chairman, Dr Mohamed Al Kuwaiti, said the UAE had seen almost 500,000 attacks in a single 14-hour period and that agentic AI was intensifying the threat.")
 + p("For banks specifically, the CBUAE and the Council have started a post-quantum readiness programme, according to Gulf Today on 12 December. Its first phase asks banks, insurers, payment firms and exchange houses to build an inventory of their cryptographic assets and assess the risks. Our earlier piece covers <a href=\"uae-post-quantum-cryptography-banks-cbuae.html\">the UAE's post-quantum push</a> in detail.")
 + h2("Malaysia and India: Vigilance, Response and Recovery")
 + p("In Malaysia, a rise in the National Cyber Security Threat Level led Bank Negara Malaysia to say on 18 December that it had instructed financial institutions to heighten cyber vigilance and preparedness, that some digital services could be temporarily affected, and that it was working with the National Cyber Security Agency. Our analysis of <a href=\"malaysia-cyber-alert-rm10000-transfer-cap-what-banks-should-learn.html\">Malaysia's RM10,000 transfer cap</a> covers what followed for customers.")
 + p("India saw the sharpest run of incidents. The Wire reported on 29 December that nearly a dozen lenders had faced cyber attacks in December, and that the Department of Financial Services met public sector bank heads on 28 December and issued a directive to focus on response and recovery plans. Business Today reported that the Indian Banks' Association had formed a working group to study risks from AI, citing a K7 CyberSecurity briefing on an AI-assisted intrusion that took under ten hours.")
 + flow("How AI is changing the attack chain",
        ("Find", "Scan code and systems for weaknesses faster"),
        ("Build", "Write and adapt exploits and malicious code", "key"),
        ("Automate", "Attack more targets at lower cost and skill"),
        ("Compress", "Hours, not weeks, from entry to impact"),
        cap="Based on the AI capabilities described in the CSA open letter (23 December 2026) and Business Today (22 December 2026).")
 + callout("Regional angle", "What the six responses have in common", "Singapore and the EU ask boards and banks for plans and continuous testing; the US is focused on patching and technology providers; the UAE and Malaysia rely on national alert levels and reporting; India stresses recovery. Australia's APRA, which used a cyber scenario in its 2026 stress test, points the same way: see <a href=\"apra-2026-bank-stress-test-results-cet1-cyber-scenario.html\">APRA's 2026 stress test</a>.")
 + h2("What This Means for Banks")
 + p("The lesson from all six markets is that AI does not create new kinds of attack so much as it speeds up the old ones. Many AI-enabled attacks, as Singapore's CSA notes, still exploit unpatched software and weak access controls. Banks with old code, slow patching and weak oversight of technology providers are the most exposed, and supervisors are responding by asking about remediation speed, third-party risk and recovery rather than prevention alone.")
 + actions("Five priorities for banks",
           ("Shorten patch cycles", "Measure how long known vulnerabilities stay open, especially in legacy and core systems."),
           ("Map providers", "Know which core processors, cloud and AI providers could stop critical services, as the ECB and US regulators are asking."),
           ("Rehearse recovery", "Test response and recovery plans for coordinated attacks over holidays and weekends."),
           ("Plan for quantum", "Start a cryptographic inventory; the UAE and US are pressing for faster post-quantum moves."),
           ("Govern AI defences", "Bring AI used for detection and response under the same model risk and governance rules as other AI."))
 + faqs(("Are AI-powered cyber attacks on banks increasing?", "Regulators in several markets say so. MAS said in December 2026 that attackers using AI tools were striking at greater scale and speed, the ECB pointed to frontier AI models, and US bank regulators told the Senate that AI is contributing to an increasing level of attacks."),
        ("What has the ECB asked banks to do about AI cyber threats?", "The ECB asked the banks it supervises to draw up action plans on risks from advanced AI models, covering cybersecurity, technology investment, staffing and AI-related IT risks. ECB Executive Board member Frank Elderson said in December 2026 that it had received plans from all supervised banks."),
        ("What did Singapore ask financial institutions to do?", "MAS put the financial sector on heightened alert on 3 December 2026 and asked firms to step up monitoring, scan for vulnerabilities, harden systems and strengthen business continuity. The CSA's open letter of 23 December asks leaders to Lock Down, Find First, Fix Fast and Be Ready."))
 + end("The Bottom Line", "From Singapore to Frankfurt, Washington, Abu Dhabi, Kuala Lumpur and New Delhi, December showed supervisors converging on the same message: AI has shortened the time banks have to fix weaknesses. Speed of remediation, control of technology providers and tested recovery plans are now the measures that matter.")
 + sources(S_YF_SG, S_PE_SG, S_CSA_SG, S_ECB_EL, S_NAT_UAE, S_NAT_UAE2, S_GT_UAE, S_FEDSCOOP_CYB, S_BD_CYB, S_BNM_RES, S_WIRE_IN, S_BT_IN)}

S_CON_DE = ("Council of the EU: Digital euro (policy page, reviewed 10 December 2026)", "https://www.consilium.europa.eu/en/policies/digital-euro")
S_CON_DE_TL = ("Council of the EU: Digital euro timeline", "https://www.consilium.europa.eu/en/policies/digital-euro/timeline/")
S_WF_DE = ("William Fry: Digital euro agreed under Irish presidency (15 December 2026)", "https://www.williamfry.com/knowledge/digital-euro-agreed-under-irish-presidency/")
S_DEC_DE = ("Decrypt: EU strikes deal to create digital euro, ban 'no cash' signs (10 December 2026)", "https://decrypt.co/384930/eu-strikes-deal-to-create-digital-euro-ban-no-cash-signs")
S_TNW_DE = ("TNW: EU agrees digital euro law with holding caps and free basic payments (10 December 2026)", "https://thenextweb.com/news/eu-digital-euro-legal-framework-agreement")
S_BS_DE = ("Brussels Signal: EU agrees digital euro with holding cap and mandatory acceptance for most businesses (December 2026)", "https://brusselssignal.eu/2026/12/eu-agrees-digital-euro-with-holding-cap-and-mandatory-acceptance-for-most-businesses/")

LONG["digital-euro-agreement-what-banks-need-to-know"] = {"updated": "2026-12", "style": "tracker", "body": lead(
 "After three and a half years of negotiation, the EU has a deal on the digital euro. In the early hours of 10 December 2026, the Council of the EU and the European Parliament reached a political agreement on a law that would let the European Central Bank issue a digital form of cash, alongside stronger safeguards for paper money. The texts still need formal adoption, and the ECB has not set a launch date. "
 "For banks in the euro area, and for international banks and fintechs that serve EU customers, the deal turns a policy debate into a programme. This tracker sets out what has been agreed, what is still open and the dates to plan around.")
 + keys("The political agreement of 10 December 2026 covers both the digital euro and a separate regulation protecting the use of cash in the EU.",
        "Individual holdings will be capped: the ECB sets the limit within a ceiling fixed by the Council, reviewable every two years. No figure is in the agreed text.",
        "Basic services, including holding, sending and receiving digital euros, will be free for consumers; merchant and inter-provider fees will be capped.",
        "Most businesses will have 18 months from launch to accept the digital euro; 'no cash' signs will be banned.",
        "The ECB plans a 12-month pilot with 36 payment service providers in the second half of 2027; any issuance decision would be followed by at least 24 months of preparation.")
 + tracker("Digital euro: where each piece stands",
           ("Jun 2023", "European Commission proposal for the digital euro", "final"),
           ("19 Dec 2025", "Council negotiating position", "final"),
           ("9 Jul 2026", "European Parliament position confirmed", "final"),
           ("10 Dec 2026", "Political agreement between Council and Parliament", "final"),
           ("2027", "Formal adoption of the legal texts", "pending"),
           ("H2 2027", "ECB pilot with 36 payment service providers", "proposed"),
           ("Not set", "ECB decision to issue", "pending"),
           cap="Sources: Council of the EU, Digital euro policy page and timeline; William Fry (15 December 2026); Decrypt (10 December 2026). Adoption timing is RegalWeise's expectation; no date has been announced.")
 + h2("What Was Agreed")
 + p("The digital euro would be a central bank digital currency issued by the ECB, backed like cash and worth its face value, according to the Council. People would hold it in a wallet that can be funded from an ordinary bank account, and it would work both online and offline, including without an internet connection. The Council describes a high level of privacy that still complies with anti-money-laundering rules, and William Fry reports that the ECB will have no access to users' identities.")
 + p("The deal also strengthens cash. Shops and businesses in the EU will have to accept euro banknotes and coins except in a few specific cases, 'no cash' signs will be banned, and member states must guarantee effective access to cash and prepare for severe disruption to electronic payments.")
 + quote("Today's agreement on the future of our single currency is truly historic", "Simon Harris, Irish Deputy Prime Minister and Finance Minister, 10 December 2026 (via Decrypt)")
 + h2("The Holding Limit and What It Means for Deposits")
 + p("For banks, the most important number is the one the law does not contain. The agreement provides for a cap on how much digital euro a person can hold, so that it serves mainly as a means of payment rather than a store of value. The ECB will set the limit within a ceiling that the Council fixes on the ECB's recommendation, and the ceiling can be reviewed every two years.")
 + p("ECB President Christine Lagarde has suggested a figure of about €3,000 per person, Brussels Signal and TNW reported, but it is not in the text. Brussels Signal also cited ECB simulations, reported by Reuters, showing that euro-area depositors could move up to €699 billion out of banks with a €3,000 limit. That is the scale of deposit outflow banks in the EU will need to model for liquidity and funding plans.")
 + stats("The digital euro in four numbers",
         ("€3,000", "holding limit suggested by the ECB President; not in the text"),
         ("18 months", "for most businesses to accept it after launch"),
         ("36", "payment service providers in the ECB pilot"),
         ("24 months", "minimum preparation after any issuance decision"),
         cap="Sources: Brussels Signal and TNW (Lagarde's suggestion); William Fry and Decrypt (acceptance, pilot and preparation).")
 + h2("Costs, Fees and the Business Model")
 + p("Banks and other payment service providers will distribute the digital euro, open wallets and handle customer checks. Basic services must be free for consumers, though providers may charge for additional services. Merchant fees and fees between providers will be capped across the euro area, first by reference to other digital payment methods and later by reference to the actual costs of the digital euro, according to William Fry.")
 + bars("How much will the digital euro cost banks?",
        ("Banking associations (PwC study)", 18, "€18bn"),
        ("ECB estimate, upper end", 5.8, "€4bn to €5.8bn"),
        cap="Estimated implementation cost for euro-area banks, billions of euros. Source: Brussels Signal (December 2026), citing a PwC study for banking associations and ECB estimates.")
 + p("The gap between the two estimates shows how much depends on design choices still to be made. TNW notes that about two-thirds of euro-area card payments run through non-European schemes, which is the strategic case the EU is making for a public payment option that works across all euro-area countries.")
 + callout("Regional angle", "Why banks outside the EU should care", "International banks with EU subsidiaries will be distributors, and global card schemes, wallet providers and fintechs will face a new competitor on European tills. Central banks in the Gulf, Southeast Asia and Australia are watching the holding-limit and compensation model closely. Our earlier pieces compare <a href=\"cbdc-india-digital-rupee.html\">India's e-rupee</a> and <a href=\"tokenized-deposits-vs-stablecoins.html\">tokenised deposits and stablecoins</a>.")
 + h2("What This Means for Banks")
 + p("The deal removes the political uncertainty but leaves the hard numbers, the holding limit and the fee caps, to be set later. Banks in the euro area that wait for those numbers will have little time once the ECB decides to issue; those that start now can shape their wallet, onboarding and liquidity plans around a range of outcomes.")
 + actions("Five steps for euro-area banks",
           ("Model outflows", "Test liquidity and funding under holding limits around and above €3,000 per person."),
           ("Plan distribution", "Decide how the digital euro wallet fits into existing apps, onboarding and AML checks."),
           ("Price the change", "Build a business case on capped fees, free basic services and implementation cost."),
           ("Prepare offline", "Assess what offline payments and outage resilience mean for devices and fraud controls."),
           ("Track the texts", "Follow formal adoption and the ECB's pilot to fix the dates that matter."))
 + faqs(("Has the digital euro been approved?", "The Council of the EU and the European Parliament reached a political agreement on 10 December 2026. Both must still formally adopt the legal texts, and the ECB must then decide whether and when to issue."),
        ("What is the digital euro holding limit?", "The law provides for a cap on individual holdings, set by the ECB within a ceiling fixed by the Council and reviewable every two years. No figure is in the agreed text; ECB President Christine Lagarde has suggested about €3,000."),
        ("When will the digital euro launch?", "No launch date is fixed. The ECB plans a 12-month pilot with 36 payment service providers in the second half of 2027, and any decision to issue would be followed by at least 24 months of preparation. Some reports cite a 2029 target, but William Fry notes there is no committed date."))
 + end("The Bottom Line", "The EU has decided that it wants a digital euro; it has not yet decided how big it will be or what banks will earn from it. The banks that use 2027 to model the holding limit, the fees and their wallet strategy will be ready for whatever numbers the ECB chooses.")
 + sources(S_CON_DE, S_CON_DE_TL, S_WF_DE, S_DEC_DE, S_TNW_DE, S_BS_DE)}

S_APRA_AT1_FIN = ("APRA: APRA finalises changes to phase out Additional Tier 1 capital instruments (4 December 2025)", "https://www.apra.gov.au/news-and-publications/apra-finalises-changes-to-phase-out-additional-tier-1-capital-instruments")
S_APRA_AT1_LTR = ("APRA: Letter to banks, Finalising removal of Additional Tier 1 capital", "https://www.apra.gov.au/finalising-removal-of-additional-tier-1-capital")
S_APRA_AT1_2024 = ("APRA: APRA to phase out AT1 as eligible bank capital (9 December 2024)", "https://www.apra.gov.au/news-and-publications/apra-to-phase-out-at1-as-eligible-bank-capital")
S_APRA_TIERS = ("APRA: APRA consults on formalising a three-tiered approach to proportionality in banking", "https://www.apra.gov.au/news-and-publications/apra-consults-on-formalising-a-three-tiered-approach-to-proportionality")
S_CORRS_AT1 = ("Corrs Chambers Westgarth via Mondaq: APRA finalises AT1 phase-out and proposes new three-tier prudential framework", "https://www.mondaq.com/australia/compliance/1720832/apra-finalises-at1-phase-out-and-proposes-new-three-tier-prudential-framework")

LONG["australia-at1-phase-out-1-january-2027-what-changes-for-banks"] = {"updated": "2026-12", "style": "briefing", "body": lead(
 "On 1 January 2027, Australia becomes one of the first major banking markets to stop counting Additional Tier 1 (AT1) capital towards bank capital requirements. The Australian Prudential Regulation Authority (APRA) decided in December 2024 that AT1 hybrids do not do their job in a crisis, finalised the rules in December 2025, and the new prudential standards take effect in two days. "
 "This briefing sets out what changes for banks in Australia on day one, what happens to the AT1 already on issue and why banks elsewhere are watching.")
 + brief("At a glance",
         "APRA's new prudential standards and guidance removing AT1 from the capital framework take effect on 1 January 2027.",
         "Large banks replace the 1.5% of risk-weighted assets previously met with AT1 by 1.25% Tier 2 and 0.25% Common Equity Tier 1 (CET1); smaller banks can use Tier 2 for the whole amount.",
         "Existing AT1 is phased out gradually, with all bank-issued AT1 expected to be gone by 2032.",
         "The minimum leverage ratio is set at 3.25% on a CET1 basis, lower than the 3.5% APRA proposed in July 2025.",
         "Banks must meet the updated reporting requirements for the March 2027 quarter.")
 + define("Additional Tier 1 (AT1) capital", "Hybrid securities that sit between equity and debt and are designed to absorb losses by converting into shares or being written off when a bank is in trouble. In Australia they have been widely held by retail investors and are often called bank hybrids.")
 + h2n(1, "Why APRA is removing AT1")
 + p("APRA's view, set out when it announced the phase-out in December 2024, is that AT1 does not reliably stabilise a bank under stress or support an orderly resolution. It pointed to the complexity of triggering conversion or write-off, the risk of legal challenge and the contagion seen in overseas cases. Removing AT1, APRA argues, gives Australia a simpler framework built on capital that is more certain to absorb losses.")
 + quote("Simpler and more effective capital instruments mean that Australia's banking system will be better positioned to withstand future financial shocks.", "APRA, letter to banks finalising the removal of AT1")
 + h2n(2, "What changes on 1 January 2027")
 + p("The headline change is in the capital stack. Under APRA's design, the largest banks replace their 1.5% AT1 requirement with 1.25% Tier 2 and 0.25% CET1, while smaller banks can replace AT1 entirely with Tier 2, with a matching reduction in their Tier 1 requirement. APRA said in 2024 that there would be no overall increase in capital requirements for banks.")
 + compare("The capital stack, before and after 1 January 2027", "Before", "From 1 Jan 2027",
           ("AT1 layer", "1.5% of RWA in AT1 hybrids", "No longer recognised; phased out"),
           ("Large banks", "AT1 counts towards Tier 1", "1.25% Tier 2 plus 0.25% CET1"),
           ("Smaller banks", "AT1 counts towards Tier 1", "Tier 2 for the full amount, lower Tier 1 requirement"),
           ("Leverage ratio", "3.5% proposed in July 2025", "3.25% minimum on a CET1 basis"),
           cap="Sources: APRA (9 December 2024 announcement; letter finalising the removal of AT1); Corrs Chambers Westgarth via Mondaq.")
 + p("Several details changed after consultation. APRA lowered the minimum leverage ratio to 3.25% on a CET1 basis, to avoid an unintended tightening once AT1 drops out of Tier 1. It kept large exposure limits on a CET1 basis, retained the option for Tier 2 to convert or be written off, and clarified the treatment of internal Tier 2 and loss-absorbing capacity issuance in APS 111.")
 + stats("Australia's AT1 phase-out in numbers",
         ("1 Jan 2027", "new standards take effect"),
         ("1.25% + 0.25%", "Tier 2 and CET1 replacing 1.5% AT1 at large banks"),
         ("3.25%", "minimum leverage ratio, CET1 basis"),
         ("2032", "all bank-issued AT1 expected to be phased out"),
         cap="Sources: APRA letter finalising the removal of AT1; APRA announcements of 9 December 2024 and 4 December 2025.")
 + h2n(3, "What happens to AT1 already on issue")
 + p("Existing AT1 does not disappear overnight. APRA's letter says the final rules aim to ensure existing AT1 continues to operate as intended through the transition. Transitional AT1 stays in Total Capital rather than being reclassified as Tier 2, and APRA does not expect to approve regulatory calls before an instrument's first call date. The legal terms of existing instruments are unchanged, and APRA expects all bank-issued AT1 to be phased out by 2032 as instruments reach their call dates.")
 + timeline("From decision to phase-out",
            ("Dec 2024", "APRA decides to phase out AT1"),
            ("Jul 2025", "Draft standards for consultation"),
            ("4 Dec 2025", "Final standards published"),
            ("1 Jan 2027", "New standards take effect", "now"),
            ("Mar 2027", "First quarter of updated reporting", "next"),
            ("2032", "Bank-issued AT1 expected to be gone"),
            cap="Sources: APRA announcements of 9 December 2024 and 4 December 2025; APRA letter finalising the removal of AT1.")
 + callout("Regional angle", "Proportionality comes next", "The AT1 change sits alongside APRA's plan to formalise three tiers of banks: the largest above A$300 billion in assets, significant institutions from A$30 billion, and the rest. APRA consulted on the proposal until February 2026 and expects to finalise it in 2026. For international regulators, Australia is now a live test of a capital framework without AT1, and of a hybrids market that has to find new homes for retail investors.")
 + h2("What This Means for Banks")
 + p("For Australian banks, the hard work of the decision is done; what remains is execution. Treasury teams need to manage call dates and Tier 2 issuance, finance and regulatory reporting teams need to deliver the March 2027 quarter on the new basis, and boards need to confirm capital targets under the new stack. For banks in other markets, Australia offers a working model of what a capital framework without AT1 looks like.")
 + actions("Five priorities for Australian banks",
           ("Confirm targets", "Restate capital targets and buffers on the new Tier 1, Tier 2 and CET1 basis."),
           ("Plan issuance", "Map AT1 call dates to 2032 and schedule Tier 2 replacement issuance."),
           ("Deliver reporting", "Make sure systems and data are ready for the March 2027 quarter returns."),
           ("Check the leverage ratio", "Recalculate leverage on a CET1 basis against the 3.25% minimum."),
           ("Watch the tiers", "Assess where the bank will sit in APRA's proposed three-tier framework."))
 + faqs(("When does Australia's AT1 phase-out start?", "APRA's new prudential standards and guidance removing AT1 from the bank capital framework take effect on 1 January 2027, and banks must meet updated reporting requirements for the March 2027 quarter."),
        ("What replaces AT1 for Australian banks?", "Under APRA's design, the largest banks replace the 1.5% of risk-weighted assets previously met with AT1 by 1.25% Tier 2 and 0.25% CET1. Smaller banks can replace AT1 entirely with Tier 2, with a lower Tier 1 requirement."),
        ("What happens to existing bank hybrids in Australia?", "Existing AT1 is phased out gradually. Transitional AT1 remains in Total Capital, APRA does not expect to approve calls before first call dates, and it expects all bank-issued AT1 to be phased out by 2032."))
 + end("The Bottom Line", "From 1 January 2027, Australia's bank capital will rest on equity and Tier 2, not hybrids. The change is designed to be capital-neutral, but it reshapes issuance plans, leverage calculations and reporting, and it gives regulators everywhere a real-world test of life after AT1.")
 + sources(S_APRA_AT1_FIN, S_APRA_AT1_LTR, S_APRA_AT1_2024, S_APRA_TIERS, S_CORRS_AT1)}

# ---- Daily posts, 31 December 2026 ----
S_BOE_AIC = ("Bank of England: Artificial Intelligence Consortium Report 2026 (3 December 2026)", "https://www.bankofengland.co.uk/report/2026/artificial-intelligence-consortium-report-2026")
S_NRF_AIC = ("Norton Rose Fulbright, Regulation Tomorrow: AI Consortium Report 2026 (3 December 2026)", "https://www.regulationtomorrow.com/2026/12/ai-consortium-report-2026/")
S_AOS_AIC = ("A&O Shearman: AI Consortium report for 2026", "https://finreg.aoshearman.com/ai-consortium-report-for-2026")
S_FST_AIC = ("FStech: Bank of England report warns AI could amplify financial system risks (4 December 2026)", "https://fstech.co.uk/fst/Bank_Of_England_Report_Warns_AI_Could_Amplify_Financial_System_Risks.php")
S_TUK_AIC = ("techUK: Round-up of the Bank of England's AI Consortium report (23 December 2026)", "https://www.techuk.org/insights/policy-views/techuk-round-up-of-the-bank-of-englands-ai-consortium")

LONG["bank-of-england-ai-consortium-report-agentic-ai-failure-mechanisms"] = {"updated": "2026-12", "style": "trend", "body": lead(
 "Most AI guidance for banks starts with the model. The Bank of England and Financial Conduct Authority's AI Consortium Report 2026, published on 3 December, starts somewhere else. It looks at what happens when AI systems act, when many firms lean on the same few providers, and when an error in one place travels quickly through the financial system. "
 "The report is not guidance; it sets out the observations and options of a panel of practitioners. But it is the clearest picture yet of how a major supervisor's advisers think agentic AI will fail in banks, and it points to three shifts that matter well beyond the UK.")
 + keys("The AI Consortium, set up by the Bank of England and the FCA in May 2025, brought together 26 members from financial institutions, technology providers and academia, chosen from more than 300 applications.",
        "It proposes a 'failure mechanism library' for AI that acts, naming patterns such as incomplete evidence trails and delegated action runaway.",
        "Its central principle is that deployment should advance only as fast as firms can show adequate testing and effective control.",
        "The report is explicit that it does not represent the views of the Bank or the FCA; any policy would follow through normal consultation.")
 + stats("The AI Consortium at a glance",
         ("May 2025", "Consortium established by the Bank of England and FCA"),
         ("300+", "applications to join"),
         ("26", "members selected from firms, tech providers and academia"),
         ("4", "workshop themes in the 2026 report"),
         cap="Source: Bank of England, Artificial Intelligence Consortium Report 2026.")
 + p("The Consortium succeeds the AI Public-Private Forum the two authorities ran from 2020, with HM Treasury, the ICO, the CMA and Ofcom as observers. Members took part in a personal capacity.")
 + h2n(1, "From the model to the AI model system")
 + p("The first workshop looked at explainability and transparency in generative AI. It defines explainability as being able to understand why an output was produced, and transparency as having visibility into whether a system is working as expected. Its main argument is that governance has to extend beyond the individual model to the wider system around it: the data, prompts, tools, guardrails and third-party components that together produce an outcome.")
 + p("The report says generative AI materially heightens the challenge of meeting the PRA's model risk principles (SS1/23), especially with closed-weight models firms cannot inspect. Its answer is tiering by materiality, outcome-based validation and traceability, and it warns that a model's explanations of its own reasoning should be tested, not taken at face value.")
 + define("AI model system", "The report's term for a generative AI deployment governed as a whole, covering the model and the data, prompts, tools, controls and suppliers around it, with clear ownership, a live inventory, proportionate validation and tested fallbacks.")
 + h2n(2, "From rare edge case to everyday agent")
 + p("The second theme is what the report calls edge cases: material AI deployments that act or materially shape action, where existing governance does not adequately evidence or control the risk. Agentic systems are, in the report's words, the clearest example. It names six risk patterns, from AI as an advisor to third-party black-box models.")
 + p("Its most practical idea is a proposed failure mechanism library, a shared vocabulary for how AI that acts goes wrong: incomplete evidence trails, where a firm cannot reconstruct what an agent did; delegated action runaway, where an agent keeps acting beyond what was intended; control plane compromise; silent vendor drift, where a supplier changes a model without the firm noticing; monoculture correlation; and inference without evidence. Each is paired with evidence a firm would need to show it is in control.")
 + quote("Deployment should advance only as fast as firms can demonstrate adequate testing and effective control.", "Bank of England and FCA AI Consortium Report 2026")
 + p("It also argues that human oversight only works where authority, timing, intervention points and fallbacks are defined in advance, and that complete shutdown is not always the safest response.")
 + matrix("Where agentic AI sits on the risk map (RegalWeise's view)", ("Low autonomy", "High autonomy"), ("Firm-specific", "Shared dependency"),
          ("Correlated advice", "Many firms using similar models to inform decisions; errors can align across the market."),
          ("System edge case", "Agents acting on shared models or platforms; the report's contagion concerns concentrate here."),
          ("Assisted work", "Copilots and drafting tools inside one firm; existing model risk controls largely apply."),
          ("Firm edge case", "Agents acting inside one firm's processes; evidence trails and action limits matter most."),
          cap="RegalWeise's view, drawing on the factors the report uses (autonomy, shared dependencies and criticality). Not data.")
 + h2n(3, "From firm risk to system risk")
 + p("The last two themes move from the single bank to the sector. Banks depend on a few foundation model developers, cloud providers and managed AI platforms, often through other suppliers. The report notes that the ability to switch may lag adoption, and that using different systems does not necessarily remove shared dependencies.")
 + quote("Individual firms may therefore manage their own exposure while leaving the sector collectively vulnerable.", "Bank of England and FCA AI Consortium Report 2026")
 + p("On contagion, the report says AI does not create contagion as a phenomenon, but may change its speed, scale and pathways, through fast outage-driven cascades or slower correlated errors. Because each firm sees only its own failures, it suggests voluntary, aggregated sharing of AI failure mechanisms and near misses may merit further exploration.")
 + flow("The report's four areas for action, from firm to system",
        ("Govern the system", "Treat material generative AI as an AI model system with ownership, inventory, validation and fallbacks."),
        ("Bound autonomy", "Set failure triggers, keep replayable evidence, enforce action limits and design the safe state first.", "key"),
        ("Map dependencies", "Improve supply chain transparency, test switching and diversify where practical."),
        ("Watch the system", "Combine firm monitoring with dependency mapping, cross-firm visibility and exercises."),
        cap="Source: Bank of England, Artificial Intelligence Consortium Report 2026, executive summary.")
 + h2("What This Means for Banks")
 + p("UK banks should read the report as a preview of likely supervisory questions, though it sets no new rules. Banks elsewhere should read it as a practical companion to the AI guidance their own regulators have issued, and to the FSB's sound practices on responsible AI adoption published in October 2026. The direction is the same everywhere: governance that follows the whole AI system, evidence that an agent stayed within its limits, and an honest view of how many institutions depend on the same few providers.")
 + actions("Five priorities the report points to",
           ("Inventory", "Keep a live register of AI systems that act or shape action, including those embedded in vendor products."),
           ("Evidence", "Make sure every agent action can be reconstructed and replayed after the event."),
           ("Limits", "Define tool access, action limits and approvals that cannot be delegated to an agent."),
           ("Fallbacks", "Design and test the degraded or safe state before an agent goes live."),
           ("Suppliers", "Map AI dependencies below the immediate vendor and test what happens if one changes or fails."))
 + faqs(("What is the Bank of England's AI Consortium?", "A public-private group set up by the Bank of England and the FCA in May 2025 to gather input on AI in UK financial services. It has 26 members from financial institutions, technology providers and academia, who take part in a personal capacity."),
        ("Is the AI Consortium Report 2026 regulatory guidance?", "No. The report says it sets out workshop observations and options and should not be read as the views of the Bank of England or the FCA. Any new policy would come through normal consultation."),
        ("What is an AI edge case in the report?", "A material AI deployment that acts or materially shapes action where existing governance does not adequately evidence or control the risk. Agentic AI is the clearest example."))
 + end("The Bottom Line", "The AI Consortium's report moves the conversation from whether a model can be explained to whether a bank can prove what its AI did, stop it safely and survive a failure at a shared provider. Banks that can answer those three questions will be ready for whatever formal rules follow.")
 + sources(S_BOE_AIC, S_NRF_AIC, S_AOS_AIC, S_FST_AIC, S_TUK_AIC)}

S_MAS_MPI26 = ("MAS: MAS imposes composition penalties against six major payment institutions (23 December 2026)", "https://www.mas.gov.sg/regulation/enforcement/enforcement-actions/2026/mas-imposes-composition-penalties-against-six-major-payment-institutions")
S_MAS_MPI25 = ("MAS: MAS imposes composition penalties against five major payment institutions (27 June 2025)", "https://www.mas.gov.sg/regulation/enforcement/enforcement-actions/2025/mas-imposes-composition-penalties-against-five-major-payment-institutions")
S_COMSURE_MPI = ("Comsure: Six MPIs fined S$1.32m by MAS for AML/CFT failures (26 December 2026)", "https://www.comsuregroup.com/news/six-mpis-fined-s-132m-by-mas-for-amlcft-failures-key-lessons-learned/")

LONG["mas-aml-penalties-six-payment-institutions-singapore-psn01"] = {"updated": "2026-12", "style": "data", "body": lead(
 "Two days before Christmas, the Monetary Authority of Singapore (MAS) fined six cross-border remittance firms a combined S$1.32 million for failing basic anti-money laundering and counter-terrorist financing (AML/CFT) checks. It is the second such round in 18 months: in June 2025 MAS fined five similar firms S$960,000. "
 "The amounts are small by global standards, but the pattern in the breaches is not. This data story sets out what MAS found, which controls failed most often and why Singapore's banks, which provide accounts and payment rails to these firms, should take note.")
 + keys("On 23 December 2026 MAS imposed composition penalties totalling S$1,320,000 on six major payment institutions licensed for cross-border money transfers.",
        "The breaches, found in MAS examinations of compliance with MAS Notice PSN01, ran between March 2020 and August 2023.",
        "Five of the six firms failed to screen customers or related parties properly, and five failed to include originator information in cross-border wire transfers.",
        "The largest penalty was S$430,000; the 2025 round's largest was S$280,000.",
        "MAS will publish an information paper on common issues, its supervisory expectations and areas for improvement.")
 + h2("What MAS found")
 + p("All six firms hold major payment institution licences in Singapore for cross-border money transfer services. MAS examined their compliance with Notice PSN01, its AML/CFT notice for payment service providers, and found failures that, in its words, exposed the firms to the risk of being used as conduits for financial crime. Each breach of the notice is an offence carrying a maximum fine of S$1 million per offence; MAS chose to compound the offences instead of prosecuting them.")
 + bars("Fast and Safe Remittance received the largest penalty in Singapore's latest round",
        ("Fast and Safe Remittance", 430000, "S$430,000"),
        ("Bez Impex (JC Global)", 350000, "S$350,000"),
        ("Atlantic Partners Asia", 190000, "S$190,000"),
        ("ATT Remit", 140000, "S$140,000"),
        ("OFX Singapore", 120000, "S$120,000"),
        ("Payoutt Frontier", 90000, "S$90,000"),
        cap="Composition penalties by firm. Source: MAS enforcement action, 23 December 2026.")
 + p("The penalties broadly track the length and breadth of each firm's failures. The breach periods vary, from seven months at Payoutt Frontier to more than three years at Fast and Safe Remittance, which MAS says breached the notice from March 2020 to August 2023.")
 + h2("The controls that failed most often")
 + p("Reading MAS's findings firm by firm shows that the failures cluster in a few basic controls rather than in sophisticated typologies. Screening customers and related parties against money laundering and terrorist financing information sources was missing or inadequate at five of the six firms. Including originator information in cross-border wire transfers, the core of what is often called the travel rule under FATF Recommendation 16, was also missed at five.")
 + bars("Screening and wire-transfer data were the most common failures in Singapore",
        ("Screening customers and related parties", 5, "5 of 6"),
        ("Originator information on wire transfers", 5, "5 of 6"),
        ("Checks on higher-risk customers or PEP-linked owners", 3, "3 of 6"),
        ("Obtaining customer addresses", 2, "2 of 6"),
        ("Beneficial owner inquiries", 1, "1 of 6"),
        ("Identifying people acting for customers", 1, "1 of 6"),
        cap="Number of firms cited for each type of breach. Checks on higher-risk customers include source of wealth and funds and enhanced due diligence. RegalWeise count based on the MAS enforcement action of 23 December 2026.")
 + p("Weaknesses in checks on higher-risk customers came next. Bez Impex, trading as JC Global, did not establish the source of wealth and funds of beneficial owners who were politically exposed persons or their family members. OFX Singapore did not establish source of wealth and funds for higher-risk customers, and Atlantic Partners Asia did not perform enhanced due diligence on them. Four of the six firms failed both screening and the wire-transfer requirement.")
 + callout("Behind the numbers", "How we counted the breaches", "MAS lists the failures for each firm separately. We grouped similar findings: for example, source of wealth and funds checks on higher-risk customers, source of wealth and funds checks on politically exposed owners, and enhanced due diligence are counted together as checks on higher-risk customers. A firm is counted once per category even if MAS cites several related failures.")
 + h2("A second round in 18 months")
 + p("The December action follows almost the same template as MAS's June 2025 round, when it fined five cross-border money transfer firms a total of S$960,000 for failures in customer identification and verification, beneficial owner inquiries, screening and wire-transfer information. In both rounds, the examinations covered conduct up to 2023, and in both MAS promised an information paper on common issues.")
 + stats("Singapore's two rounds of remittance-firm penalties compared",
         ("S$0.96m", "five firms fined S$960,000, 27 June 2025"),
         ("S$1.32m", "six firms fined, 23 December 2026"),
         ("11", "cross-border transfer firms penalised across the two rounds"),
         ("S$1m", "maximum fine per breach of Notice PSN01"),
         cap="Sources: MAS enforcement actions of 27 June 2025 and 23 December 2026.")
 + timeline("From breaches to penalties",
            ("Mar 2020", "Earliest breach period begins (Fast and Safe Remittance)"),
            ("Aug 2023", "Most breach periods end"),
            ("27 Jun 2025", "MAS fines five transfer firms S$960,000"),
            ("23 Dec 2026", "MAS fines six transfer firms S$1.32 million", "now"),
            ("Next", "MAS information paper on common issues", "next"),
            cap="Sources: MAS enforcement actions of 27 June 2025 and 23 December 2026. MAS has not given a date for the information paper.")
 + h2("What This Means for Banks")
 + p("Remittance firms in Singapore rely on banks for accounts, settlement and payment access. When MAS finds that a group of them did not screen customers or pass full originator data through their wire transfers, the banks that serve them inherit part of that risk. A bank receiving a payment from a remittance firm with incomplete originator data is exposed to the very gaps MAS has just penalised.")
 + p("The findings also read as a checklist for banks' own controls. The failures MAS lists, from screening related parties to source of wealth checks on politically exposed owners, are obligations banks share. And for banks across Southeast Asia and the Gulf that work with Singapore remittance partners, the message is that MAS is examining this sector systematically and acting on what it finds.")
 + actions("What Singapore's penalties point to for banks",
           ("Review", "Revisit due diligence on payment institution clients, starting with screening and wire-transfer data quality."),
           ("Test", "Sample incoming cross-border payments from remittance clients for complete originator information."),
           ("Benchmark", "Compare the bank's own screening of related parties and PEP-linked owners against the failures MAS lists."),
           ("Prepare", "Plan to map the forthcoming MAS information paper against bank and client controls as soon as it is published."))
 + faqs(("Which firms did MAS fine on 23 December 2026?", "Fast and Safe Remittance (S$430,000), Bez Impex trading as JC Global (S$350,000), Atlantic Partners Asia (SG) (S$190,000), ATT Remit (S$140,000), OFX Singapore (S$120,000) and Payoutt Frontier (S$90,000), a total of S$1,320,000."),
        ("What is MAS Notice PSN01?", "It is MAS's notice on preventing money laundering and countering the financing of terrorism for payment service providers, covering customer due diligence, screening and wire-transfer requirements. Each breach is an offence with a maximum fine of S$1 million."),
        ("Why does this matter to banks in Singapore?", "Banks provide accounts and payment access to remittance firms. Gaps in those firms' screening and wire-transfer data flow into the banks' own payment chains, so the findings bear directly on how banks assess and monitor payment institution clients."))
 + end("The Bottom Line", "Singapore's latest penalties are modest in size but consistent in message: basic screening and complete payment data are not optional, and MAS is checking the remittance sector firm by firm. Banks that serve these firms should treat the findings as a prompt to look harder at their own clients.")
 + sources(S_MAS_MPI26, S_MAS_MPI25, S_COMSURE_MPI, S_FATF)}

S_PAYNET_2025 = ("PayNet: 8.44 billion transactions processed in 2025 as digital payments become Malaysians' preferred way to pay (April 2026)", "https://paynet.my/about-us/media-centre/press-release/8-44-billion-transactions-processed-in-2025-as-digital-payments-become-malaysians-preferred-way-to-pay.html")
S_BNM_AR25_PAY = ("Bank Negara Malaysia Annual Report 2025: Promoting safe and efficient payment and remittance services", "https://www.bnm.gov.my/en/publications/annual-report/annual-report-2025/our-roles/promoting-safe-efficient-payment-remittance-services/")
S_PAYNET_2018 = ("PayNet: DuitNow, a new way to pay (press release, October 2018)", "https://www.paynet.my/press-release/2018/DuitNow-A-New-Way-to-Pay-Pay-to-Mobile-Numbers-Instantly.pdf")
S_PAYNET_NAD = ("PayNet developer documentation: National Addressing Database overview", "https://docs.developer.paynet.my/docs/national-addressing-database/introduction/overview")
S_PAYNET_DNT = ("PayNet knowledge base: What is DuitNow Transfer?", "https://knowledgebase.paynet.my/hc/en-us/articles/49480498637849-Overview")
S_PAYNET_REQ = ("PayNet developer documentation: DuitNow Request overview", "https://docs.developer.paynet.my/docs/duitNow-request/introduction/overview")
S_PAYNET_AD = ("PayNet knowledge base: What is DuitNow AutoDebit?", "https://knowledgebase.paynet.my/hc/en-us/articles/49723698978713-What-is-DuitNow-AutoDebit")
S_ABS_PNDN = ("Association of Banks in Singapore: PayNow-DuitNow linkage fact sheet (November 2023)", "https://www.abs.org.sg/docs/library/pndn-factsheet.pdf")
S_BT_QR = ("Business Today: How QR payments are boosting Malaysia's tourism economy (3 December 2026)", "https://www.businesstoday.com.my/2026/12/03/how-qr-payments-are-boosting-malaysias-tourism-economy/")
S_ENT_WISE = ("Entrepreneur Asia Pacific: Wise plugs into Malaysia's PayNet as DuitNow QR payments hit 3 billion (31 July 2026)", "https://apac.entrepreneur.com/business-news/wise-plugs-into-malaysias-paynet-as-duitnow-qr-payments-hit-3-bn")

LONG["what-is-duitnow-malaysia-real-time-payments-explained"] = {"updated": "2026-12", "style": "explainer", "body": lead(
 "In 2025 Malaysians made 3 billion payments by scanning a DuitNow QR code, twice as many as a year earlier. Behind those codes sits DuitNow, the brand for Malaysia's national real-time payment services, run by Payments Network Malaysia (PayNet) on its Real-time Retail Payments Platform. "
 "This guide explains what DuitNow is, how it works, the four DuitNow services banks offer, how far it now reaches across borders, and what it means for banks and fintechs doing business in Malaysia.")
 + brief("At a glance",
         "DuitNow lets people and businesses in Malaysia send money instantly, 24 hours a day, using a mobile number, identity card number or business registration number instead of an account number.",
         "It covers four services: DuitNow Transfer, DuitNow QR, DuitNow Request and DuitNow AutoDebit.",
         "DuitNow QR volumes doubled to 3 billion transactions in 2025, according to Bank Negara Malaysia.",
         "Malaysia's QR payments link to Singapore, Thailand, Indonesia, China and Cambodia, with an India link agreed in 2026.",
         "For banks, DuitNow is now core infrastructure: availability, fraud controls and limits on it are watched by customers and regulators alike.")
 + define("DuitNow", "The brand for Malaysia's national real-time payment services, operated by PayNet. Payments move between participating banks and e-wallets in real time, at any time of day.")
 + h2("What DuitNow is")
 + p("PayNet, Malaysia's national payments network, announced DuitNow in October 2018, describing it as a new way to pay using a mobile number and planning a public launch that December. The idea was simple: instead of asking for a bank name and account number, a payer could send money to an identifier the recipient already uses every day. PayNet's knowledge base describes DuitNow Transfer as available 24/7 through internet banking and participating e-wallets.")
 + p("Underneath, DuitNow runs on PayNet's Real-time Retail Payments Platform (RPP), which Bank Negara Malaysia (BNM) describes as Malaysia's instant payment system. Since BNM's upgraded RENTAS+ system went live on 29 September 2025, RPP transactions can settle between banks in near real time. BNM also reports that Malaysia was the first country to fully adopt ISO 20022 for cross-border payments.")
 + h2("How a DuitNow transfer works")
 + p("The key piece is the National Addressing Database (NAD), which lets customers link an account to a proxy of their choosing. According to PayNet's developer documentation, each proxy points to one account, while one account can have several proxies. The proxies PayNet lists are a mobile number, an identity card (NRIC) number, a passport number, an army or police number and, for registered businesses, a business registration number.")
 + flow("How a DuitNow Transfer moves money",
        ("Register", "The recipient links an account to a proxy, such as a mobile number, in the National Addressing Database."),
        ("Look up", "The payer enters the proxy in a banking or e-wallet app, which looks up the linked account."),
        ("Confirm", "The recipient's name is shown so the payer can check it before sending.", "key"),
        ("Pay", "The payment moves through PayNet's Real-time Retail Payments Platform in real time."),
        ("Settle", "Banks settle with each other through RENTAS+ in near real time."),
        cap="Sources: PayNet developer documentation (National Addressing Database); Bank Negara Malaysia Annual Report 2025; Entrepreneur Asia Pacific.")
 + define("Proxy", "An identifier, such as a mobile number or business registration number, that stands in for a bank account number. In DuitNow, proxies are registered in PayNet's National Addressing Database.")
 + h2("The four DuitNow services")
 + p("DuitNow started as a person-to-person transfer service but now covers most of the ways money moves in a modern economy, from paying a hawker to collecting a monthly subscription.")
 + table(["Service", "What it does", "Typical use"],
         ["DuitNow Transfer", "Instant transfers to a proxy or account number, 24/7", "Paying friends, suppliers or staff"],
         ["DuitNow QR", "A national QR standard accepted by banks and e-wallets", "Paying at shops, stalls and online"],
         ["DuitNow Request", "Merchants and billers send payment requests to customers' banking apps", "Bills and invoices"],
         ["DuitNow AutoDebit", "Real-time recurring collections based on one-time customer consent", "Subscriptions, instalments, utilities"])
 + p("PayNet describes DuitNow AutoDebit as a real-time recurring payment collection service that collects payments on the basis of a one-time consent from the customer. DuitNow Request lets merchants and billers send a request that appears in the customer's internet or mobile banking inbox. Together, these give Malaysian billers an alternative to card-based recurring payments and paper-based direct debits.")
 + h2("DuitNow in numbers")
 + stats("Malaysia's digital payments in 2025",
         ("18.4bn", "e-payment transactions in Malaysia, up 25%"),
         ("538", "e-payments per person, up from 432 in 2024"),
         ("3bn", "DuitNow QR transactions, double 2024's 1.5 billion"),
         ("29.7m", "cross-border QR transactions, up 2.5 times"),
         cap="Sources: Bank Negara Malaysia Annual Report 2025; PayNet press release on 2025 transactions.")
 + p("Growth has been fast and broad. PayNet processed 8.44 billion transactions in 2025, an average of 260 every second, with service availability of 99.995%. BNM reports almost three million registered DuitNow QR touchpoints at the end of 2025, and PayNet says 681,250 new acceptance points were added during the year, 267,780 of them among micro, small and medium enterprises. Non-urban transaction volumes in Terengganu, Kelantan and Kedah tripled.")
 + bars("DuitNow QR volumes doubled in a year",
        ("DuitNow QR, 2024", 1.5, "1.5bn"),
        ("DuitNow QR, 2025", 3.0, "3.0bn"),
        cap="Transactions per year. Source: Bank Negara Malaysia Annual Report 2025.")
 + h2("DuitNow across borders")
 + p("DuitNow is increasingly part of a regional network. The PayNow-DuitNow link with Singapore, launched in November 2023, lets customers of participating banks send money between the two countries using the recipient's mobile number, with funds arriving within minutes. On the QR side, Malaysian QR payments are interoperable with systems in Singapore, Thailand, Indonesia, China and Cambodia, and PayNet signed an agreement with NPCI International in February 2026 so that visitors from India can use UPI apps at DuitNow QR touchpoints.")
 + timeline("Key dates for DuitNow",
            ("Oct 2018", "PayNet announces DuitNow, planning a December 2018 launch"),
            ("Nov 2023", "PayNow-DuitNow link with Singapore launched"),
            ("Sep 2024", "Malaysia-Cambodia QR link phase 1"),
            ("29 Sep 2025", "RENTAS+ goes live, enabling near real-time settlement of RPP payments"),
            ("Feb 2026", "PayNet and NPCI International agree an India QR link"),
            ("19 Dec 2026", "Temporary RM10,000 cap on instant transfers during a raised cyber threat level", "now"),
            cap="Sources: PayNet (2018 press release); Association of Banks in Singapore PayNow-DuitNow fact sheet; Bank Negara Malaysia Annual Report 2025; Business Today; joint statement by Malaysia's banking associations and PayNet, 19 December 2026.")
 + p("Business Today reported in December 2026 that Malaysia has 19 cross-border QR payment corridors covering 18 markets, and that visitor QR transactions rose from 3.3 million in the first quarter of 2025 to 6.1 million a year later. BNM counts 29 live instant payment linkages in the region, and Malaysia is one of the five countries in Project Nexus, which aims to connect national instant payment systems.")
 + callout("Regional angle", "DuitNow and the December 2026 cyber alert", "When Malaysia raised its national cyber threat level in December 2026, the banking associations and PayNet applied a temporary cap of RM10,000 per transaction on DuitNow Transfer, DuitNow QR and instant transfers over the Shared ATM Network from 19 December, until further notice. The episode showed how central DuitNow has become: limits on it are felt immediately by consumers and businesses. Check with PayNet or your bank for the current position.")
 + h2("What This Means for Banks")
 + p("For banks in Malaysia, DuitNow is no longer a channel to support but infrastructure to run well. Availability, fraud detection and the speed of response to incidents are judged in real time by millions of customers. For foreign banks and fintechs entering Malaysia, connecting to PayNet's services and the National Addressing Database is part of the cost of doing business, as Wise's direct connection to PayNet in 2026 showed. For banks in Singapore, Thailand, Indonesia, the Gulf and beyond, DuitNow's cross-border links mean Malaysian customers increasingly expect to pay abroad the way they pay at home.")
 + actions("What DuitNow means in practice",
           ("Run it as core", "Treat DuitNow availability and incident response with the same rigour as core banking."),
           ("Screen in real time", "Fraud and mule-account controls must work within the seconds an instant payment takes."),
           ("Use the data", "ISO 20022 payment data from instant payments can feed screening, analytics and client insight."),
           ("Plan for limits", "Design for the possibility of temporary caps or service restrictions during cyber alerts."))
 + faqs(("What is DuitNow in Malaysia?", "DuitNow is the brand for Malaysia's national real-time payment services, run by PayNet. It lets people and businesses send money instantly at any time using a mobile number, identity card number, passport number or business registration number, and pay using a national QR standard."),
        ("Is DuitNow free?", "When PayNet launched DuitNow in 2018 it said payments up to RM5,000 would be free for consumers and SMEs, and Bank Negara Malaysia reports that the government exempts service tax on fees for basic banking services, including DuitNow transfers. Terms can change, so check with your bank for current fees and limits."),
        ("Can DuitNow be used outside Malaysia?", "Yes, in several markets. The PayNow-DuitNow link allows transfers to and from Singapore using a mobile number, and Malaysian QR payments are interoperable with Singapore, Thailand, Indonesia, China and Cambodia, with an India link agreed in 2026."))
 + end("The Bottom Line", "DuitNow has turned Malaysia's payments system from account numbers and cheques into instant, proxy-based and QR payments that reach across Southeast Asia and beyond. For banks, the question is no longer whether to support it but how to run it safely, at scale and without interruption.")
 + sources(S_BNM_AR25_PAY, S_PAYNET_2025, S_PAYNET_2018, S_PAYNET_NAD, S_PAYNET_DNT, S_PAYNET_REQ, S_PAYNET_AD, S_ABS_PNDN, S_BT_QR, S_ENT_WISE, S_MY_JOINT)}


# ---- Daily posts, 1 January 2027 ----
S_NYDFS_RFI = ("NYDFS Industry Letter: Request for Information Regarding Consumer-Facing Agentic AI (3 December 2026)", "https://www.dfs.ny.gov/industry-guidance/industry-letters/il20261203-Request-for-Information-Regarding-Consumer-Facing-Agentic-AI")
S_NYDFS_PR = ("NYDFS press release: Acting Superintendent Asrow seeks information on the use and oversight of agentic AI in financial services (3 December 2026)", "https://www.dfs.ny.gov/reports_and_publications/press_releases/pr20261203")
S_NYDFS_API = ("NYDFS Cybersecurity Advisory: Cybersecurity risks associated with application programming interfaces (21 December 2026)", "https://www.dfs.ny.gov/industry_guidance/industry_letters/il20261221-Cyber-Alert-APIs")
S_DP_NYDFS = ("Davis Polk: NYDFS requests industry comment on consumer-facing agentic AI (11 December 2026)", "https://www.davispolk.com/insights/client-update/nydfs-requests-industry-comment-consumer-facing-agentic-ai")

LONG["nydfs-agentic-ai-request-for-information-banks"] = {"updated": "2027-01", "style": "briefing", "body": lead(
 "New York's financial regulator has asked the firms it supervises a direct question: when an AI agent moves a customer's money, who is it working for, and how would anyone prove it? On 3 December 2026 the New York State Department of Financial Services (NYDFS) published a request for information on consumer-facing agentic AI, with 26 questions and a response deadline of 16 February 2027. "
 "This briefing sets out what NYDFS is asking, why it matters beyond New York, and what it signals for banks in the US and elsewhere.")
 + brief("At a glance",
         "NYDFS issued a request for information (RFI) on consumer-facing agentic AI on 3 December 2026, addressed to all regulated entities and interested stakeholders.",
         "It asks 26 questions across five areas: background and use cases, data use and training, agent actions and controls, cybersecurity, and additional information.",
         "The focus is AI agents used for financial purposes, such as making payments, purchases and dealings with financial institutions; back-office and defensive cybersecurity uses are not its focus.",
         "Responses are due by 16 February 2027, by email to NYDFS.",
         "Eighteen days later, on 21 December 2026, NYDFS warned that agentic AI is amplifying attacks on banks' APIs.")
 + h2("What NYDFS is asking")
 + p("The RFI describes an AI agent, at a high level, as a system that can take instructions from a consumer and use tools to carry them out with little or no human involvement. That is the line between a chatbot that recommends and an agent that acts, and NYDFS is clearly interested in the second. Its scope is agents used for financial purposes, read broadly: transactions, purchases, financial advice, dealings with financial institutions and managing money.")
 + p("Most of the questions sit in one area. Eleven of the 26 deal with agent actions and controls: whether a firm can tell an agent's actions apart from a human's, how the reasoning behind an agent's action is recorded and who keeps it, how a consumer's authorisation is documented and protected from tampering, and how firms monitor their own agents, external agents and the agents embedded in their vendors' products.")
 + bars("Most of NYDFS's questions concern what agents do and how they are controlled",
        ("Agent actions and controls", 11),
        ("Background and use cases", 7),
        ("Data use and training", 3),
        ("Additional information", 3),
        ("Cybersecurity risks", 2),
        cap="Number of questions in each section of the RFI. Source: NYDFS Industry Letter, 3 December 2026.")
 + p("The data questions are pointed. NYDFS asks whether consumers' prompts are stored and used beyond the task, for example to train models or for what it calls surveillance pricing, and whether consumers can find out what is held about them, delete it and stop its future use. The risk section of the letter lists reward hacking, auditability, the question of who an agent works for, data privacy, cybersecurity, open-source agent development and systemic risk.")
 + quote("Agentic AI is changing how consumers interact with financial institutions.", "Kaitlin Asrow, Acting Superintendent, NYDFS, 3 December 2026")
 + h2("Why the timing matters")
 + p("The RFI arrives as banks and AI firms disagree openly about agents acting on customer accounts. NYDFS's letter cites Wells Fargo's revised online access agreement, effective 24 November 2026, as one market response, and notes research on agent security weaknesses and the UK's recent work on the same theme. We covered a related move in the UK in our briefing on <a href=\"hsbc-bars-third-party-ai-agents-what-banks-should-learn.html\">HSBC barring third-party AI agents</a>.")
 + p("NYDFS has also been building an AI record through existing rules rather than new ones. Its press release points to earlier guidance on AI and cybersecurity, AI in insurance pricing and customer service in virtual currency. Law firm Davis Polk reads the RFI as a sign that agents that execute payments and manage funds are a priority for NYDFS's 2027 supervisory agenda.")
 + timeline("NYDFS and AI: recent steps",
            ("16 Oct 2024", "Guidance on cybersecurity risks arising from AI"),
            ("3 Dec 2026", "RFI on consumer-facing agentic AI, 26 questions", "now"),
            ("21 Dec 2026", "API advisory warns that agentic AI amplifies attacks"),
            ("16 Feb 2027", "Deadline for responses to the RFI", "next"),
            cap="Sources: NYDFS Industry Letter and press release, 3 December 2026; NYDFS Cybersecurity Advisory, 21 December 2026; Davis Polk, 11 December 2026.")
 + callout("Case in point", "The API advisory of 21 December", "NYDFS's advisory on application programming interfaces says insecure or misconfigured APIs are increasingly targeted to reach systems and non-public information, and that tools such as agentic AI amplify these risks by helping attackers find APIs quickly. It asks regulated entities to assess their exposure promptly and lists 11 areas of control, from API inventories and authentication to automated abuse prevention and third-party security. For banks, it is the other side of the agent question: the same technology that acts for customers can be turned against the interfaces those agents use.")
 + h2("What This Means for Banks")
 + p("An RFI is not a rule, but the questions show what NYDFS expects firms to be able to answer. Banks operating in New York should expect examiners to ask whether they can distinguish agent traffic from customer traffic, evidence what a customer actually authorised, and reconstruct why an agent took an action. Those are record-keeping and control questions as much as AI questions.")
 + p("For banks outside the US, the value is in the framing. Supervisors in the UK, Singapore, the Gulf and the EU are watching the same shift, and NYDFS's five question areas are a practical map of where scrutiny is heading. Banks in the UAE, where agentic commerce pilots are already under way, and in Singapore and Malaysia, where AI governance guidance is maturing, will recognise the themes.")
 + actions("What the NYDFS request points to",
           ("Inventory", "List where AI agents touch customer money today, including agents inside vendor products."),
           ("Evidence", "Check that customer authorisation and agent reasoning can be recorded, kept and retrieved."),
           ("Distinguish", "Test whether agent activity can be told apart from customer activity in channels and APIs."),
           ("Respond", "Decide whether to answer the RFI by 16 February 2027, alone or through an industry body."))
 + faqs(("What is the NYDFS request for information on agentic AI?", "It is an industry letter issued on 3 December 2026 asking regulated entities and other stakeholders 26 questions about consumer-facing AI agents used for financial purposes, covering use cases, data, agent actions and controls, cybersecurity and other risks."),
        ("When are responses due?", "NYDFS asks for responses by 16 February 2027, sent by email with the subject line given in the letter. Firms can ask for trade secrets and security-sensitive material to be kept confidential."),
        ("Does the RFI create new rules for banks?", "No. It gathers information. But NYDFS says the information is essential to developing clear expectations, so the answers are likely to shape future guidance and examinations."))
 + end("The Bottom Line", "NYDFS has turned the debate about AI agents and customer accounts into a set of concrete questions about authorisation, evidence and control. Banks that can already answer them will find the next round of supervision easier, in New York and beyond.")
 + sources(S_NYDFS_RFI, S_NYDFS_PR, S_NYDFS_API, S_DP_NYDFS)}

S_GT_QCB = ("Gulf Times: QCB issues Open Banking Regulation (6 December 2026)", "https://www.gulf-times.com/article/739602/business/qcb-issues-open-banking-regulation")
S_CROWELL_QCB = ("Crowell: Qatar's Open Banking Regulation: market access, mandatory platform connectivity and customer protection (December 2026)", "https://www.crowell.com/en/insights/client-alerts/qatars-open-banking-regulation-market-access-mandatory-platform-connectivity-and-customer-protection")
S_TAMIMI_QCB = ("Al Tamimi & Company: QCB introduces Open Banking Regulations (13 December 2026)", "https://www.tamimi.com/news/qcb-introduces-open-banking-regulations/")
S_FF_QCB = ("FinTech Futures: Qatar Central Bank rolls out open banking framework (10 December 2026)", "https://www.fintechfutures.com/open-banking/qatar-central-bank-rolls-out-open-banking-framework")
S_TP_QCB = ("The Paypers: Qatar Central Bank issues Open Banking Regulation (8 December 2026)", "https://thepaypers.com/regulations/news/qatar-central-bank-issues-open-banking-regulation")
S_CBUAE_OF = ("CBUAE: Open Finance Regulation press release (27 June 2024)", "https://centralbank.ae/media/rxfeelkt/cbuaei-2.pdf")
S_SAMA_OB = ("SAMA: SAMA issues the Open Banking Framework (November 2022)", "https://www.sama.gov.sa/en-us/mediacenter/news/pages/news-794.aspx")
S_SAMA_LIC = ("SAMA: SAMA commences licensing of fintech companies to provide open banking services (26 March 2026)", "https://sama.gov.sa/en-US/MediaCenter/News/Pages/news-1135.aspx")

LONG["qatar-open-banking-regulation-qcb-platform-what-banks-need-to-know"] = {"updated": "2027-01", "style": "spotlight", "body": lead(
 "Qatar has chosen a different route to open banking from most of the world. Under the Open Banking Regulation announced by Qatar Central Bank (QCB) on 6 December 2026, data sharing and payment initiation between banks and fintechs in Qatar must pass through a single platform run by the central bank, not through direct connections between firms. "
 "This market spotlight explains what Qatar's rules require, how they compare with the UAE and Saudi Arabia, and what they mean for banks in Qatar and the technology firms that serve them.")
 + keys("QCB announced its Open Banking Regulation on 6 December 2026, in line with Qatar's Third Financial Sector Strategy and FinTech Strategy.",
        "In-scope data sharing and service initiation must go through the Open Banking Platform operated by QCB; direct bank-to-fintech connections are prohibited for in-scope products unless QCB grants an exemption.",
        "Third-party providers need a QCB licence, with minimum capital of QAR 500,000 for data sharing and QAR 1 million for payment initiation.",
        "Customer consent must be explicit and lasts no more than 12 months before renewal; strong authentication happens in the bank's own environment.",
        "Firms with existing direct connections must apply for a licence within three months and migrate within six months of the platform going live for each product.")
 + h2("What Qatar has decided")
 + p("QCB said the regulation sets the framework for data sharing and service initiation by financial institutions and third-party providers through its Open Banking Platform, with the customer's explicit consent. According to FinTech Futures, QCB described the aim as laying the foundation for greater interoperability across financial systems and services in Qatar. The scope is wide: law firm Crowell notes that it covers individuals and businesses, and goes beyond current and savings accounts to cards, e-wallets, prepaid cards and corporate accounts.")
 + define("Open Banking Platform (Qatar)", "A central platform operated by Qatar Central Bank through which licensed third-party providers reach banks' data and payment services. It also handles authorisation and consent management, and QCB will declare it operational product by product.")
 + p("The central platform is the defining choice. In many markets, banks publish their own APIs and fintechs connect to each bank separately. In Qatar, according to Crowell and Al Tamimi, all in-scope traffic between licensed providers and banks is routed through QCB's platform once it is live, and bilateral APIs, host-to-host links and methods that rely on customer passwords are not allowed for in-scope products. Al Tamimi notes that the platform is not yet live and that detailed technical standards will follow in a separate framework.")
 + compare("How connections change under Qatar's regulation", "Before", "Under the regulation",
           ("Route", "Bilateral links between a bank and each fintech", "One route through QCB's Open Banking Platform"),
           ("Credentials", "Some services relied on customer log-in details", "Authentication in the bank's own environment; providers may not hold credentials"),
           ("Consent", "Set by each firm", "Explicit, for a stated purpose, up to 12 months"),
           ("Fintech status", "Varied", "QCB licence or permission required"),
           cap="Sources: Crowell client alert and Al Tamimi & Company note on the QCB Open Banking Regulation, December 2026.")
 + h2("Licences, capital and deadlines in Qatar")
 + p("Third-party providers must hold a QCB licence in one or both of two categories: data sharing, which lets a provider view and combine a customer's information across institutions, and service initiation, which covers payment orders. Both FinTech Futures and Crowell report minimum capital of QAR 500,000 for data sharing and QAR 1 million for initiation. Crowell adds that applicants need a head office in Qatar, Qatar-resident key managers, professional indemnity insurance and a recent independent penetration test with critical findings fixed.")
 + stats("Qatar's open banking rules in numbers",
         ("QAR 0.5m", "minimum capital for data sharing"),
         ("QAR 1m", "minimum capital for payment initiation"),
         ("12 months", "maximum life of a customer consent"),
         ("5 years", "account history banks must share"),
         cap="Sources: FinTech Futures; Crowell; Al Tamimi & Company, December 2026.")
 + p("The obligations on banks are just as concrete. Crowell says licensed financial institutions must give consent-based, read-only access through the platform with availability and performance equal to their own online channels, and provide five years of account activity and balances for in-scope products. Banks may not charge for data customers can already access digitally, though they may charge for derived or value-added data.")
 + timeline("Key steps for Qatar's open banking regime",
            ("6 Dec 2026", "QCB announces the Open Banking Regulation", "now"),
            ("+3 months", "Firms with existing direct links apply for a licence"),
            ("Platform live", "QCB declares the platform operational, product by product", "next"),
            ("+6 months", "Existing direct connections migrated to the platform"),
            cap="Periods run from the regulation's commencement and from QCB's declaration for each product; QCB has not published calendar dates for the platform. Sources: Crowell; Al Tamimi & Company.")
 + h2("How Qatar compares across the GCC")
 + p("Qatar's neighbours have taken different paths. The UAE issued an Open Finance Regulation on 27 June 2024, covering data sharing across sectors and built on a trust framework and an API hub, with participation mandatory for institutions the CBUAE supervises. Saudi Arabia's central bank, SAMA, issued its Open Banking Framework in November 2022 and began licensing fintech firms for open banking services in March 2026, after a sandbox phase.")
 + regions("Open banking in the GCC",
           ("🇶🇦", "Qatar", "Regulation, Dec 2026", "Single QCB-run platform; direct links banned for in-scope products"),
           ("🇦🇪", "UAE", "Open finance, Jun 2024", "Cross-sector scope with a trust framework and API hub"),
           ("🇸🇦", "Saudi Arabia", "Licensing since Mar 2026", "Framework issued 2022; fintechs licensed after the sandbox"),
           cap="Sources: QCB via Gulf Times and Crowell; CBUAE press release, 27 June 2024; SAMA announcements of November 2022 and 26 March 2026.")
 + callout("Regional angle", "Why a central platform matters in Qatar", "A central platform gives QCB a single point of control over consent, security and conformance, and saves each bank from building and certifying its own set of connections to every fintech. The trade-off is dependence on one piece of national infrastructure, whose availability and product-by-product rollout now set the pace for the whole Qatari market.")
 + h2("What This Means for Banks")
 + p("For banks in Qatar, open banking is now an obligation with service standards attached, not a voluntary channel. Integration with QCB's platform, performance equal to digital banking, five years of data and clear pricing rules all need work before each product goes live. Banks that already run direct links with fintechs face a firm migration path and, in some cases, the end of those links. For banks elsewhere in the Gulf with Qatari operations, and for technology firms selling open banking services across the GCC, Qatar's model adds a third design to plan for beside the UAE and Saudi Arabia.")
 + actions("What Qatar's regulation points to for banks",
           ("Map", "List every existing direct data or payment link with a third party and its product scope."),
           ("Prepare", "Plan integration with QCB's platform at the same availability as the bank's online channels."),
           ("Price", "Separate free customer data from derived or value-added data that may carry a charge."),
           ("Track", "Follow QCB's technical framework and platform go-live notices product by product."))
 + faqs(("What is Qatar's Open Banking Regulation?", "It is a Qatar Central Bank regulation, announced on 6 December 2026, that governs data sharing and payment initiation between financial institutions and licensed third-party providers through an Open Banking Platform operated by QCB, with customers' explicit consent."),
        ("Can fintechs connect directly to banks in Qatar?", "Not for in-scope products once the platform is live, unless QCB grants a written exemption. Traffic must go through QCB's platform, and existing direct connections must be migrated or ended within the set periods."),
        ("How much capital does an open banking provider in Qatar need?", "Reports of the regulation give minimum capital of QAR 500,000 for data sharing only and QAR 1 million for payment initiation or both, which QCB may adjust."))
 + end("The Bottom Line", "Qatar has built open banking around a central bank platform rather than a web of bilateral links. That makes the rules clearer for banks and fintechs alike, but it also means QCB's platform rollout, product by product, will decide how quickly Qatar's open banking market grows.")
 + sources(S_GT_QCB, S_CROWELL_QCB, S_TAMIMI_QCB, S_FF_QCB, S_TP_QCB, S_CBUAE_OF, S_SAMA_OB, S_SAMA_LIC)}

S_EC_MR_NEWS = ("European Commission: EU temporarily amends prudential rules for banks' market risk (8 June 2026)", "https://finance.ec.europa.eu/news/eu-temporarily-amends-prudential-rules-banks-market-risk-2026-06-08_en")
S_EC_MR_QA = ("European Commission: Questions and answers on amending market risk requirements to preserve the international level playing field (4 June 2026)", "https://finance.ec.europa.eu/publications/questions-and-answers-banking-package-amending-market-risk-requirements-preserve-international-level_en")
S_RT_OJ = ("Regulation Tomorrow: Published in OJ, Delegated Regulation amending market risk requirements (September 2026)", "https://www.regulationtomorrow.com/2026/09/published-in-oj-delegated-regulation-amending-market-risk-requirements/")
S_RT_2025 = ("Regulation Tomorrow: Commission proposes to postpone by one additional year the market risk prudential requirements under Basel III (June 2025)", "https://www.regulationtomorrow.com/2025/06/commission-proposes-to-postpone-by-one-additional-year-the-market-risk-prudential-requirements-under-basel-iii/")
S_BUBA_MR = ("Deutsche Bundesbank: Market risk", "https://www.bundesbank.de/en/tasks/financial-supervision/individual-aspects/own-funds-requirements/market-risk-622884")

LONG["eu-frtb-market-risk-rules-apply-1-january-2027-multiplier"] = {"updated": "2027-01", "style": "tracker", "body": lead(
 "From today, 1 January 2027, the last major piece of Basel III in the EU finally applies: the Fundamental Review of the Trading Book (FRTB), the new market risk capital framework. But EU banks will not feel its full weight yet. After two postponements, the European Commission has wrapped the start in three years of temporary relief, including a multiplier that scales FRTB capital back to pre-FRTB levels. "
 "This tracker sets out what applies in the EU from today, how the relief works, what the UK and US are doing, and what it means for banks' market risk programmes.")
 + keys("The EU's FRTB market risk rules apply from 1 January 2027, two years after the rest of the EU's Basel III package (CRR3) started to apply in January 2025.",
        "Commission Delegated Regulation (EU) 2026/1221, adopted on 4 June 2026 and published in the Official Journal on 11 September 2026, applies temporary relief alongside FRTB.",
        "Banks may calibrate a multiplier so that FRTB capital, after the output floor, is scaled down to the level of their pre-FRTB requirements.",
        "The relief also eases internal model tests, some standardised approach requirements and the treatment of funds, sovereign and hedged equity exposures.",
        "The measures last three years, until the end of 2029, with the stated aim of keeping EU banks level with the UK and US.")
 + h2("Where the EU's market risk rules stand")
 + p("The EU's revised Capital Requirements Regulation started to apply on 1 January 2025, with one exception: the market risk requirements. The Commission delayed FRTB by a year in 2024 and by another year in June 2025, to 1 January 2027. In its words, those two delays exhausted the full two-year deferral period the law allowed, so a third outright postponement was not possible.")
 + tracker("EU market risk rules: status on 1 January 2027",
           ("Jan 2025", "CRR3 applies in the EU, except the FRTB market risk rules", "in force"),
           ("Jun 2025", "Second one-year FRTB postponement, to 1 January 2027", "final"),
           ("4 Jun 2026", "Delegated act with temporary targeted relief adopted", "final"),
           ("11 Sep 2026", "Delegated Regulation (EU) 2026/1221 published in the Official Journal", "final"),
           ("1 Jan 2027", "FRTB applies in the EU, with the temporary relief", "in force"),
           ("End 2029", "Temporary relief expires", "pending"),
           cap="Sources: European Commission news and Q&A, June 2026; Regulation Tomorrow, June 2025 and September 2026; Deutsche Bundesbank.")
 + define("FRTB", "The Fundamental Review of the Trading Book: the Basel Committee's revised framework for market risk capital, with a new standardised approach, stricter conditions for internal models and a tighter boundary between the trading book and the banking book.")
 + h2("How the EU's temporary relief works")
 + p("Instead of a further delay, the Commission used a separate power in the Capital Requirements Regulation to make targeted, temporary changes. The centrepiece is a multiplier. Banks that use it calibrate it so that, after the targeted amendments and after the output floor, their FRTB capital requirements are scaled down to the level of their pre-FRTB requirements. The Commission's Q&A says banks should take account of the output floor and its phase-in when calibrating the multiplier.")
 + compare("FRTB in the EU: the Basel design and what applies from 2027", "FRTB as designed", "EU from 1 January 2027",
           ("Capital level", "Set by the new approaches", "May be scaled to pre-FRTB levels with a multiplier"),
           ("Internal models", "Full P&amp;L attribution and risk factor eligibility tests", "Aspects of both tests temporarily relaxed"),
           ("Standardised approach", "Applies in full", "Some requirements phased in"),
           ("Trading book boundary", "New FRTB boundary", "Pre-FRTB boundary for banks using the multiplier"),
           ("Reporting", "FRTB-based reporting", "Multiplier users also report on the version in force on 8 July 2024"),
           cap="Sources: European Commission Q&A, 4 June 2026; European Commission news, 8 June 2026.")
 + p("The relief goes further than the multiplier. Specific aspects of the internal model approach are eased, including the profit and loss attribution test and the risk factor eligibility test. There is more flexible treatment of investments in funds under both approaches, flexibility on default risk capital for sovereign exposures under internal models and for hedged equity under the standardised approach, and a temporary phase-in of some standardised requirements. The Bundesbank and the Commission both point to a European Banking Authority no-action letter on continued use of the older trading book boundary during the transition.")
 + h2("Why the EU chose relief: the UK and US")
 + p("The Commission was explicit that its main concern is the competitive position of EU banks in global capital markets. It noted that the UK will implement Basel III from 1 January 2027 but delay internal models for market risk by at least a year, and that US agencies published a new proposal for consultation only in March 2026, with an unclear timeline. Applying the full standard to EU banks alone, it argued, could push trading activity to less regulated international banks.")
 + regions("Market risk rules across major markets, January 2027",
           ("🇪🇺", "EU", "Applies, with relief", "FRTB from 1 January 2027; temporary measures to end-2029"),
           ("🇬🇧", "UK", "Basel III from Jan 2027", "Internal models for market risk delayed by at least a year"),
           ("🇺🇸", "US", "Proposal stage", "New proposal consulted on from March 2026; timing unclear"),
           cap="Source: European Commission news, 8 June 2026.")
 + callout("Behind the numbers", "What the Commission did not say", "Neither the Commission's news release nor its Q&A gives an estimate of the capital effect of FRTB or of the multiplier, or the number of EU banks expected to use it. The multiplier is designed to neutralise the capital increase relative to pre-FRTB rules, so its value will differ from bank to bank.")
 + h2("What This Means for Banks")
 + p("For EU banks, 1 January 2027 is a systems date more than a capital date. FRTB calculations now apply, but the capital outcome is tied to old rules through the multiplier, which means many banks need to run both the new and the pre-FRTB calculations side by side, and report on both bases where they use the multiplier. The internal model relief buys time to pass the tests that made internal models hard to approve. For banks outside the EU with European subsidiaries, including groups from the US, the UK, the Gulf and Asia, the split between EU, UK and US timelines adds complexity to group market risk reporting until at least 2029.")
 + actions("What the EU's FRTB start points to for banks",
           ("Calibrate", "Document how the multiplier is calibrated, including the effect of the output floor and its phase-in."),
           ("Run both", "Keep FRTB and pre-FRTB calculations and reporting running in parallel where the multiplier is used."),
           ("Use the window", "Use the eased internal model tests to close gaps before relief ends in 2029."),
           ("Watch", "Follow the UK and US timelines and EBA guidance on the trading book boundary."))
 + faqs(("Does FRTB apply in the EU from 1 January 2027?", "Yes. The market risk rules under CRR3 apply from 1 January 2027, together with temporary targeted relief set out in Commission Delegated Regulation (EU) 2026/1221, which applies from the same date."),
        ("What is the FRTB multiplier?", "It is a factor that banks can calibrate so that their FRTB market risk capital, after the targeted amendments and the output floor, is scaled down to the level of their pre-FRTB capital requirements during the three-year relief period."),
        ("How long does the EU's market risk relief last?", "Three years. The Commission says banks will apply the amended rules from January 2027 until the end of 2029."))
 + end("The Bottom Line", "FRTB has finally arrived in the EU, but in a form designed to keep capital broadly unchanged while the UK and US catch up. For banks, the real work of the next three years is operational: running both frameworks, fixing internal models and being ready for the day the relief ends.")
 + sources(S_EC_MR_NEWS, S_EC_MR_QA, S_RT_OJ, S_RT_2025, S_BUBA_MR)}

S_HKMA_SAGE = ("HKMA: HKMA launches Project SAGE and establishes Expert Group for agentic finance (2 November 2026)", "https://www.hkma.gov.hk/eng/news-and-media/press-releases/2026/11/20261102-4/")
S_HKMA_FTW = ("HKMA: Hong Kong FinTech Week 2026 (2 November 2026)", "https://www.hkma.gov.hk/eng/news-and-media/press-releases/2026/11/20261102-3/")
S_CSA_HKMA = ("Cloud Security Alliance: Registering the Agent Fleet, HKMA's proposed material AI agent registry (28 November 2026)", "https://labs.cloudsecurityalliance.org/research/csa-research-note-hkma-material-ai-agent-registry-20261128-c/")

LONG["hkma-agentic-ai-governance-discussion-paper-material-ai-agent-registry"] = {"updated": "2027-01", "style": "trend", "body": lead(
 "Hong Kong's banks have one month left to tell their regulator how AI agents should be governed. The Hong Kong Monetary Authority (HKMA) published its Discussion Paper on Agentic A.I. Governance in the Banking Sector on 2 November 2026, and wants the first round of responses before 1 February 2027. "
 "The paper sets no binding rules. But it is one of the most detailed views any banking supervisor has yet given of how agents should be controlled, and it proposes something no major regulator has done so far: a central registry of material AI agents. This trend report sets out the three shifts in the paper and what they mean for banks in Hong Kong and beyond.")
 + keys("The HKMA released the discussion paper on 2 November 2026, during Hong Kong FinTech Week, alongside Project SAGE, a programme on agentic finance.",
        "Its core idea is intent-anchored accountability: each agent should act only for an approved business intent, within a defined delegation of authority.",
        "It proposes that banks keep records of material AI agents and submit them to a centralised registry, such as one maintained by the HKMA.",
        "It also proposes a risk-based Know Your Agent approach for agents that act for customers or counterparties.",
        "The paper creates no new obligations; responses are due to the HKMA's Banking Supervision Department before 1 February 2027.")
 + stats("Hong Kong's agentic AI agenda in numbers",
         ("60%+", "of use cases in the second GenAI Sandbox cohort explored agentic AI"),
         ("3", "lifecycle stages the paper uses to govern an agent"),
         ("4", "focus areas of Project SAGE"),
         ("1 Feb", "2027: first-round responses due"),
         cap="Sources: HKMA press release on the ART framework (15 October 2026); HKMA discussion paper and Project SAGE press release (2 November 2026).")
 + h2("Why Hong Kong is moving now")
 + p("The HKMA has been building towards this paper for several months. On 15 October 2026 it announced its ART framework, standing for accountability, resilience and trust, to promote responsible AI adoption, and said the paper was on its way. The same announcement noted that more than 60% of the use cases in the second cohort of its GenAI Sandbox explored agentic AI. In other words, Hong Kong banks are already testing agents in numbers that make governance a practical question, not a theoretical one.")
 + p("The paper is careful about its status. It says it does not itself introduce binding supervisory requirements, and that it creates no new obligations and does not modify or interpret existing ones. It is a request for views, organised around ten sections that run from a definition of agentic AI, through a three-band view of risk, to proposals on accountability, lifecycle governance, controls, a registry and dealings with external agents.")
 + quote("Agentic finance has the potential to transform how financial services are delivered and utilised.", "Eddie Yue, Chief Executive, HKMA, 2 November 2026")
 + h2n(1, "From the model to the agent's intent")
 + p("Most AI governance starts with the model. The HKMA starts with what the agent is for. Before an agent is deployed, the paper expects the bank to set out its approved business intent: the objective, the tasks and decisions it may take, the authority delegated to it, what is prohibited or must be escalated, its limits, who may use it and when its authority should be reviewed or withdrawn. Accountability then sits with named business, technical and control owners, and the paper says it should not be diluted by the use of external models, cloud services or other third-party components.")
 + define("Agent intent", "The HKMA's term for the approved purpose and boundaries of an AI agent. In the paper's words, an agent should operate only in pursuit of an approved business intent, within a defined delegation of authority.")
 + flow("How the paper governs an agent across its life",
        ("Design and development", "Define the intent, owners and limits; test before use."),
        ("Deployment and activation", "Switch on within the approved authority, with controls in the harness.", "key"),
        ("Operations and retirement", "Monitor, review, change or withdraw the agent, and keep the record."),
        cap="Source: HKMA, Discussion Paper on Agentic A.I. Governance in the Banking Sector, section 6.")
 + h2n(2, "From prompts to the harness and the stop button")
 + p("The second shift is about where controls live. The paper proposes a risk-integrated agent harness: the instructions, permissions, tools, velocity limits, deterministic checks and approval gates around an agent. The point is that risk appetite is turned into technical controls that the agent cannot talk its way past, rather than left to the wording of a prompt.")
 + p("The paper also describes an effective stop mechanism, often called a kill switch, that lets a bank bring an agent to a safe state promptly when risk thresholds are breached. Alongside it sit softer forms of intervention: correcting, restricting, pausing or rolling back an agent, or switching to a fallback. Human oversight, in this reading, is only real if someone can actually step in.")
 + h2n(3, "From internal inventory to a central registry")
 + p("The proposal that will draw most attention is the registry. Under the proposed approach, banks would keep up-to-date internal records of material AI agents and submit relevant information on them to a centralised registry, such as one maintained by the HKMA. The suggested fields include the agent's purpose and status, its owners and users, its capabilities and the data it reaches, its dependencies, its stop mechanism and where its logs are kept, its history of changes and suspensions, and why it was judged material.")
 + p("Materiality is tested in two steps, as the Cloud Security Alliance's analysis of the paper describes it: first, whether an agent has significant reach over positions, obligations or operations; second, whether a genuine human approval stands between each of its actions and any harm. The paper treats notification as the default and, according to the same analysis, does not intend it to become a general pre-approval process. It also lists proposed incident triggers, such as an agent acting beyond its authority or a stop mechanism failing.")
 + matrix("Which agents are likely to be 'material' (RegalWeise's view)", ("Human approves each action", "No per-action approval"), ("Limited reach", "Reach over positions or operations"),
          ("Watch closely", "Wide reach, but a person genuinely approves each step; irreversible actions may still count."),
          ("Material", "Agents that move money, take on obligations or run critical operations on their own."),
          ("Low concern", "Assistants that draft or summarise for staff who decide."),
          ("Review case by case", "Autonomous agents with narrow reach; a critical dependency can still make them material."),
          cap="RegalWeise's reading of the two-step test described in the HKMA paper and the Cloud Security Alliance analysis. A framing, not data.")
 + p("Beyond the bank, the paper turns to agents that arrive from outside: customers' own assistants, counterparties' agents and vendors' tools. It proposes a risk-based Know Your Agent approach to establish an agent's identity, its principal and its delegated authority. Project SAGE, launched the same day, takes this further with four focus areas: use cases, agent identity, interoperability standards, and legal and regulatory frameworks, supported by an Agentic Finance Expert Group of banks, technology providers, professional firms and academics.")
 + timeline("Hong Kong's path to agentic AI governance",
            ("15 Oct 2026", "ART framework announced; discussion paper promised"),
            ("2 Nov 2026", "Discussion paper and Project SAGE launched at FinTech Week", "now"),
            ("1 Feb 2027", "First-round responses due to the HKMA", "next"),
            cap="Sources: HKMA press releases of 15 October and 2 November 2026; HKMA discussion paper, section 10.")
 + h2("What This Means for Banks")
 + p("For banks in Hong Kong, the immediate question is whether to respond by 1 February, and with what evidence. The paper rewards banks that can show how they already define an agent's purpose, where its controls sit and how they would stop it. Those that cannot yet list their agents, including those inside vendor products, will find the registry proposal the hardest part.")
 + p("For banks elsewhere, the paper is a useful reference point. It sits beside the questions New York's regulator is asking in its <a href=\"nydfs-agentic-ai-request-for-information-banks.html\">request for information on agentic AI</a> and the failure patterns in the <a href=\"bank-of-england-ai-consortium-report-agentic-ai-failure-mechanisms.html\">Bank of England's AI Consortium report</a>. Three supervisors, three formats, one direction: banks will be asked to prove what an agent was allowed to do, what it did and how it was stopped.")
 + actions("What the HKMA paper points to",
           ("Define", "Write down each agent's intent, owners and limits before it goes live."),
           ("Engineer", "Put limits and approval gates in the harness, not only in prompts."),
           ("Stop", "Test that every material agent can be brought to a safe state quickly."),
           ("Record", "Keep an internal register of agents that could feed a supervisory registry."),
           ("Respond", "Decide whether to answer the HKMA by 1 February 2027, alone or through an industry body."))
 + faqs(("What is the HKMA discussion paper on agentic AI?", "It is the Discussion Paper on Agentic A.I. Governance in the Banking Sector, published on 2 November 2026. It sets out proposals on accountability, lifecycle governance, controls, a registry of material AI agents and Know Your Agent practices, and asks banks and others for views."),
        ("Does the paper create new rules for Hong Kong banks?", "No. The HKMA says it does not introduce binding supervisory requirements and creates no new obligations. The responses will inform the way forward."),
        ("When are responses due?", "The first round of responses should reach the HKMA's Banking Supervision Department before 1 February 2027."))
 + end("The Bottom Line", "The HKMA has moved the agentic AI debate from principles to plumbing: an intent for every agent, controls in the harness, a stop button that works and a registry the supervisor can see. Banks that can already show those four things will shape the rules rather than follow them.")
 + sources(S_HKMA_DPA, S_HKMA_SAGE, S_HKMA_FTW, S_HKMA_ART, S_CSA_HKMA)}

S_AAWSAT_PG = ("Asharq Al-Awsat: Saudi Arabia overhauls banking product governance to strengthen sector stability (23 December 2026)", "https://english.aawsat.com/business/5356042-saudi-arabia-overhauls-banking-product-governance-strengthen-sector-stability")
S_ARGAAM_PG1 = ("Argaam: SAMA updates banking product governance framework, eases launch requirements (24 December 2026)", "https://www.argaam.com/en/article/articledetail/id/1963357")
S_ARGAAM_PG2 = ("Argaam: SAMA eases banking product launch rules, allows bonus clawbacks (24 December 2026)", "https://www.argaam.com/en/article/articledetail/id/1963446")

LONG["sama-banking-products-services-governance-framework-saudi-banks"] = {"updated": "2027-01", "style": "briefing", "body": lead(
 "Saudi Arabia's banks are about to get more freedom to launch products, and more responsibility for getting them right. The Saudi Central Bank (SAMA) has issued a Banking Products and Services Governance Framework that, according to Argaam and Asharq Al-Awsat, removes several notice periods banks in Saudi Arabia had to observe, narrows the cases that need SAMA's prior non-objection, and in return asks for tighter internal assessment, a central product register and pay that can be clawed back. "
 "This briefing sets out what has changed, as reported in the Saudi press in late December 2026, and what it means for banks and their technology partners.")
 + brief("At a glance",
         "SAMA has directed all local banks in Saudi Arabia to implement a new Banking Products and Services Governance Framework, reported on 23 and 24 December 2026.",
         "It covers the whole life of a product, from design and approval to launch, monitoring, change, suspension and withdrawal.",
         "Argaam reports that it removes the 10-business-day pre-launch notice and the 45-business-day notice before withdrawing a product.",
         "Prior written non-objection from SAMA is kept for three cases only, including treasury products.",
         "Banks must complete at least seven assessments before launch, and bonuses of those responsible can be deferred, adjusted or clawed back.",
         "The framework takes effect 60 business days after publication.")
 + stats("The framework in four numbers",
         ("60", "business days from publication to effect"),
         ("3", "cases still needing SAMA's prior non-objection"),
         ("7", "mandatory assessments before launch, at a minimum"),
         ("10 → 0", "business days of pre-launch notice to SAMA"),
         cap="Source: Argaam, 24 December 2026.")
 + h2("What SAMA has changed")
 + p("The framework replaces SAMA's earlier instructions on new banking products, which Argaam dates to November 2023. Under the old approach, banks in Saudi Arabia notified SAMA ten business days before launching products subject to notification, gave 45 business days' notice before suspending or withdrawing a product, and needed an annual independent maturity assessment to decide whether they could rely on notification at all. Banks that fell short of the maturity requirements needed SAMA's non-objection for every product.")
 + p("Those steps have gone, as Argaam reports the framework. Prior written non-objection now applies only to three cases: products offered to retail customers for the first time, treasury products, and products covered by the implementing regulations of the Real Estate Finance Law and the Finance Lease Law. Other products move to a lighter route. The stated aim is a risk-based approach: more flexibility at launch, matched by stronger oversight inside the bank.")
 + compare("Old rules and new framework, side by side", "Before", "New framework",
           ("Launch notice", "10 business days' notice to SAMA", "Removed"),
           ("Withdrawal notice", "45 business days' notice to SAMA", "Removed"),
           ("Maturity test", "Annual independent assessment", "Removed"),
           ("Non-objection", "All products for banks below maturity", "Three cases only"),
           ("Before launch", "Bank's own process", "At least seven set assessments"),
           cap="Source: Argaam, 24 December 2026, reporting on the SAMA framework.")
 + h2("What banks must now do themselves")
 + p("The trade is clear. According to Asharq Al-Awsat, each bank needs an approved internal framework for new products, with policies, procedures and a delegation of authority matrix, defined roles and approval mechanisms, and rules for review, monitoring and escalation. Oversight must be proportionate to each product's nature, complexity, risk and scope. Banks must identify and manage credit, market and operational risk, money laundering and terrorist financing risk, fraud risk and legal risk across the product's life.")
 + p("Argaam adds three practical tools: a single central register of products, the option of a phased or limited launch, and quantitative early-warning thresholds that can trigger a review or a suspension. After launch, banks compare actual performance with their launch estimates and deal with material gaps. SAMA can still ask for reports at intervals it sets and, according to Asharq Al-Awsat, require remedial action, impose restrictions, or suspend or discontinue a product where it finds shortcomings.")
 + callout("Behind the numbers", "Why the clawback matters", "The element most likely to change behaviour is remuneration. Argaam reports that bonuses of those responsible for products must be linked to compliance with governance requirements, and that banks need ways to review, defer, adjust or claw them back if a product is launched without the required assessments and approvals, or if governance rules are breached. That turns product governance from a compliance file into something executives in Saudi Arabia will feel personally.")
 + timeline("From the 2023 instructions to the new framework",
            ("Nov 2023", "SAMA instructions on new banking products"),
            ("23–24 Dec 2026", "New framework reported in the Saudi press", "now"),
            ("+60 days", "Takes effect 60 business days after publication", "next"),
            cap="Sources: Argaam and Asharq Al-Awsat, 23 and 24 December 2026.")
 + h2("What This Means for Banks")
 + p("For banks in Saudi Arabia, speed to market should improve, but only for banks whose internal machinery is ready. The seven assessments, the register and the early-warning thresholds all need owners, data and systems. A bank that launches faster without them risks both a SAMA suspension and its own executives' bonuses.")
 + p("For the wider Gulf, the direction is familiar. Across the region regulators are giving banks more room to innovate while expecting them to prove control, as Qatar's central bank has done in a very different way with its <a href=\"qatar-open-banking-regulation-qcb-platform-what-banks-need-to-know.html\">open banking platform</a>. Technology firms that help banks in Saudi Arabia manage the product lifecycle, from risk assessment to monitoring, will find the new framework sets out their customers' requirements in unusual detail.")
 + actions("What the framework points to",
           ("Map", "Sort the current product pipeline into the three non-objection cases and the rest."),
           ("Build", "Set up the seven pre-launch assessments with named owners and evidence."),
           ("Register", "Create one product register that risk, compliance and business teams all use."),
           ("Measure", "Agree early-warning thresholds for each product before it launches."),
           ("Align", "Link product governance to remuneration policy, including clawback terms."))
 + faqs(("What is SAMA's Banking Products and Services Governance Framework?", "It is a framework from the Saudi Central Bank that sets minimum requirements and controls for banks across the life of their products and services, from design and approval to launch, monitoring and withdrawal. It replaces SAMA's earlier instructions on new banking products."),
        ("Which products still need SAMA's prior non-objection?", "According to Argaam, three cases: products offered to retail customers for the first time, treasury products, and products covered by the implementing regulations of the Real Estate Finance Law and the Finance Lease Law."),
        ("When does the framework take effect?", "Argaam reports that it takes effect 60 business days after it is published on SAMA's website."))
 + end("The Bottom Line", "SAMA is swapping notice periods for internal discipline. Banks in Saudi Arabia gain speed, but only if their own assessments, registers and pay policies can carry the weight the regulator has moved onto them.")
 + sources(S_ARGAAM_PG1, S_ARGAAM_PG2, S_AAWSAT_PG)}

S_BNM_PF = ("Bank Negara Malaysia: Policy Document on Personal Financing (issued 30 September 2025)", "https://www.bnm.gov.my/news/policy-document-on-personal-financing/")
S_FTN_PF = ("Fintech News Malaysia: BNM just tightened Malaysia's personal financing policy, here's what changed (7 October 2025)", "https://fintechnews.my/54404/regtech-fintech-regulation-malaysia/bnm-just-tightened-malaysias-personal-financing-policy-heres-what-changed/")
S_RP_PF = ("RinggitPlus: Why Bank Negara set a RM100,000 limit for personal loans (11 November 2025)", "https://ringgitplus.com/en/blog/personal-finance-news/why-bank-negara-set-a-rm100000-limit-for-personal-loans.html")

LONG["bnm-personal-financing-rules-1-january-2027-flat-rate-ban-malaysia"] = {"updated": "2027-01", "style": "explainer", "body": lead(
 "Since 1 January 2027, a personal loan in Malaysia can no longer be priced on a flat rate. On the same day, anyone applying for personal financing of more than RM100,000 must first complete a short financial education module, and property-secured borrowing used for personal spending is held to a 10-year maximum tenure. "
 "These are the parts of Bank Negara Malaysia's (BNM) Policy Document on Personal Financing that were held back until this year. This explainer sets out what changed, why BNM did it, and what it means for banks and Islamic banks in Malaysia and the technology firms that run their lending platforms.")
 + brief("At a glance",
         "BNM issued its Policy Document on Personal Financing on 30 September 2025; most of it applied at once, but paragraphs 10.3 to 10.13 and 10.17 to 10.18 took effect on 1 January 2027.",
         "Personal financing priced with a flat rate or the Rule of 78 method is now prohibited; interest or profit must be calculated on a reducing balance.",
         "Lenders must disclose the effective interest or profit rate to customers.",
         "Applicants for personal financing above RM100,000 must attend and complete a financial education module, offered through the lender or AKPK.",
         "Property-secured financing used for personal purposes is subject to a 10-year maximum tenure.")
 + define("Flat rate and Rule of 78", "A flat rate charges interest on the original loan amount for the whole term, even as the balance falls, so the true cost is higher than the quoted rate. The Rule of 78 front-loads interest into the early months, which makes early settlement expensive. Both are now banned for personal financing in Malaysia.")
 + define("Effective interest rate", "The rate that reflects the actual cost of borrowing on the reducing balance. BNM expects lenders to disclose it as the effective interest rate (EIR) or, for Islamic financing, the effective profit rate (EPR).")
 + h2("Who the rules apply to")
 + p("According to Fintech News Malaysia, the policy document covers licensed banks, licensed Islamic banks and prescribed development financial institutions that offer personal financing. It does not cover financing for property or vehicles, or credit cards, charge cards and revolving credit with no fixed tenure, but salary deduction schemes stay in scope. It replaces BNM's earlier personal financing policy of December 2023 and a January 2025 letter on consumer safeguards.")
 + h2("What changed on 1 January 2027")
 + compare("Personal financing in Malaysia, before and after", "Before 2027", "From 1 Jan 2027",
           ("Pricing", "Flat rate and Rule of 78 allowed", "Reducing balance only"),
           ("Disclosure", "Expected under earlier guidance", "Effective rate (EIR or EPR) reinforced"),
           ("Large loans", "No education step", "Module required above RM100,000"),
           ("Property top-ups", "Could run on home financing terms", "Personal use capped at 10 years"),
           cap="Sources: BNM, Policy Document on Personal Financing; Fintech News Malaysia; RinggitPlus.")
 + p("The pricing change is the largest. A flat rate looks lower than the equivalent reducing-balance rate, which makes offers hard to compare. From this year, all new personal financing has to be calculated on a reducing balance, and the cost has to be shown as an effective rate, so customers can compare offers on a like-for-like basis.")
 + p("The tenure rule closes a gap. RinggitPlus explains that when a top-up or refinancing of a property loan releases cash for personal spending, that money is now treated as personal financing with a 10-year maximum, instead of being spread over the longer tenure of a home loan. Fintech News notes that such borrowing also falls under the same debt service ratio calculations as other personal loans.")
 + h2("How the RM100,000 education step works")
 + p("The financial education requirement is new for Malaysia. RinggitPlus describes it as a short online module of about 15 minutes with a self-assessment, available through banks or AKPK, the agency that provides credit counselling and debt management. It reports that the RM100,000 threshold was chosen to match the bankruptcy threshold under the Insolvency Act 1967: a borrower who cannot repay a loan of that size is at real risk of bankruptcy.")
 + flow("A large personal financing application in Malaysia from 2027",
        ("Assess", "The lender carries out its affordability assessment, as before."),
        ("Educate", "Above RM100,000, the applicant completes the module through the lender or AKPK.", "key"),
        ("Disclose", "The offer shows the effective rate, total repayment and method of calculation."),
        ("Price", "Interest or profit is calculated on a reducing balance; flat rates are not allowed."),
        cap="RegalWeise's summary of the sequence, based on BNM's policy document, Fintech News Malaysia and RinggitPlus.")
 + timeline("How Malaysia got here",
            ("Dec 2023", "Earlier BNM policy document on personal financing"),
            ("Jan 2025", "BNM letter on consumer safeguards"),
            ("30 Sep 2025", "New policy document issued; most of it applies at once"),
            ("1 Jan 2027", "Flat-rate ban, tenure limit, disclosure and education step apply", "now"),
            cap="Sources: BNM, Policy Document on Personal Financing; Fintech News Malaysia.")
 + callout("Regional angle", "Hire purchase is next", "The same shift is coming to car loans. RinggitPlus reports that amendments to Malaysia's Hire Purchase Act 1967 will abolish the Rule of 78 for early settlement, require reducing-balance calculations and require effective-rate disclosure, once gazetted and after an 18-month transition. Banks in Malaysia that lend through both channels will end up running the same pricing logic across their personal and vehicle books.")
 + h2("What This Means for Banks")
 + p("For banks in Malaysia, 1 January was a systems date as much as a policy date. Loan origination platforms, pricing engines, offer letters and advertisements all had to move from flat-rate quotes to reducing-balance calculations and effective-rate disclosure. Early settlement calculations change too, because the Rule of 78 is gone. Islamic banks have to carry the same logic through their profit-rate structures.")
 + p("The RM100,000 module adds a new step to the customer journey, with evidence that it was completed. Banks that route applicants to AKPK need a reliable way to confirm completion before disbursement. And because property-secured personal borrowing now counts against the 10-year limit, product and credit teams need to identify the purpose of top-ups and refinancing more precisely than before.")
 + actions("What the new rules point to",
           ("Reprice", "Check every personal financing product and offer is on a reducing-balance basis."),
           ("Disclose", "Show the effective rate, total repayment and method in offers and advertising."),
           ("Evidence", "Record completion of the financial education module before disbursing above RM100,000."),
           ("Classify", "Tag property-secured top-ups used for personal purposes and apply the 10-year limit."),
           ("Prepare", "Plan for the same changes in hire purchase once the amendments are gazetted."))
 + faqs(("Are flat-rate personal loans banned in Malaysia?", "Yes, from 1 January 2027. BNM's Policy Document on Personal Financing prohibits personal financing where interest or profit is computed using a flat rate or the Rule of 78 method."),
        ("Who has to complete BNM's financial education module?", "Consumers applying for personal financing of more than RM100,000 must attend and complete a financial education module. It is offered through lenders or AKPK and takes about 15 minutes, according to RinggitPlus."),
        ("Do the rules apply to car loans and credit cards?", "No. According to Fintech News Malaysia, the policy document excludes financing for property and vehicles, and credit cards, charge cards and revolving credit. Car loans are covered by separate hire purchase reforms."))
 + end("The Bottom Line", "Malaysia has made the true cost of a personal loan visible and put a pause before the largest ones. For banks and Islamic banks in Malaysia, the work now is to prove in every offer, calculation and file that the new rules are being followed.")
 + sources(S_BNM_PF, S_FTN_PF, S_RP_PF)}
