# Business-development content for the blog: end-of-post calls to action, free checklists,
# priority-market pages and the stablecoin readiness self-check. build.py turns these into pages.
# Edit freely, then run `python3 build.py`. Keep everything in the firm's voice: no personal names.

CONTACT_EMAIL = "sanjayashok@consultant.com"
# Optional: a form service URL (for example a Formspree or Google Apps Script endpoint) that accepts a POST
# with an "email" field. While empty, the sign-up boxes open the reader's email app with a pre-filled request.
FORM_ENDPOINT = ""

# One call to action per consulting service: (headline, one-line offer). Used in the box after
# "What this means for banks" in every post, chosen by the post's service in build.SVC_POSTS.
SVC_CTA = {
 "sv_bian": ("Planning or delivering a core banking change?", "BIAN-aligned target architectures, API strategies and modernisation roadmaps, for banks and the technology firms that deliver for them."),
 "sv_pay": ("Modernising payments or building payment solutions?", "ISO 20022, real-time and cross-border payments expertise, from solution design to the operational controls regulators expect."),
 "sv_data": ("Facing new reporting or data demands?", "Data governance, lineage and regulatory reporting expertise for banks and their technology partners."),
 "sv_credit": ("Strengthening credit risk or IFRS 9?", "Credit risk and IFRS 9 expertise: models, staging, overlays and audit evidence, whether you run the process or build the solution."),
 "sv_market": ("Rethinking market risk or treasury?", "Market risk, valuation and treasury expertise, including the impact of digital money on treasury operations."),
 "sv_alm": ("Working on liquidity, FTP or IRRBB?", "ALM, IRRBB, liquidity and funds transfer pricing expertise to shape frameworks, products and implementations."),
 "sv_finance": ("Transforming bank finance operations?", "Expertise in bank close, reporting and controls, and in the right use of AI and automation in finance."),
 "sv_auto": ("Scaling automation or AI agents?", "Domain expertise to move automation and AI agents from pilots into governed, measurable production."),
 "sv_capital": ("Exploring tokenisation or digital assets?", "Stablecoin, tokenised deposit, tokenised securities and custody expertise, from market strategy to operating model."),
 "sv_kyc": ("Reviewing AML, KYC or onboarding?", "Financial crime, customer due diligence and onboarding expertise aligned to the latest rules in each market."),
 "sv_ai": ("Putting AI or agentic AI to work in banking?", "Use cases, guardrails, AI compliance and operating models that make AI safe for banks and credible to bank buyers."),
}
GENERIC_CTA = ("Turning this into action?", "Specialist banking expertise for banks and their technology partners: from assessment and solution design to delivery.")

# Free, ungated checklists (printable pages under /checklists/). Advice only: no dated facts or figures.
CHECKLISTS = {
 "payment-channel-cyber-alert-controls": dict(
  title="Payment Channel Controls During a Cyber Alert: A Checklist for Banks",
  short="Payment channel controls during a cyber alert",
  svcs=["sv_pay"], posts=["malaysia-cyber-alert-rm10000-transfer-cap-what-banks-should-learn"],
  intro="When the threat level rises, banks may need to slow digital channels quickly without stopping customers from paying. Use this checklist to test whether your playbook is ready before you need it.",
  groups=[
   ("Governance and triggers", [
    "Threat levels (internal and national) are linked to specific, pre-approved channel measures",
    "It is clear who can approve limits, service windows and shutdowns, including out of hours and on public holidays",
    "Decisions and their reasons are logged for later review by the board and the regulator"]),
   ("Channel measures", [
    "Per-transaction and daily limits can be changed centrally and quickly, for each channel and customer segment",
    "Cooling-off periods for limit increases, new payees and device changes can be switched on",
    "Access from overseas networks, new registrations and password resets can be restricted separately",
    "Measures are rehearsed with the payment scheme operator and other banks where an industry-wide response is likely"]),
   ("Keeping customers served", [
    "Branches, ATMs, mobile apps and high-value payment rails stay available as alternatives",
    "Corporate clients with payroll, supplier or treasury payments have a named route for urgent large payments",
    "Critical standing instructions above any temporary limit are identified in advance"]),
   ("Communication", [
    "Pre-drafted notices for retail and corporate customers explain the measure is precautionary",
    "Customers are told how the bank will and will not contact them, to reduce impersonation scams",
    "Staff in branches and contact centres receive the same briefing at the same time"]),
   ("Exit and review", [
    "Each measure has a review date and clear criteria for lifting it",
    "Fraud, complaint and payment-volume data are monitored to see the effect of each measure",
    "A post-incident review updates the playbook"])]),
 "iso-20022-readiness": dict(
  title="ISO 20022 Readiness Checklist for Banks",
  short="ISO 20022 readiness",
  svcs=["sv_bian", "sv_data"], posts=["iso-20022-deadline", "project-nexus-explained-instant-cross-border-payments"],
  intro="Sending ISO 20022 messages is only the start. The value, and much of the regulatory scrutiny, lies in using the richer data well. Use this checklist to see how far your bank has gone beyond format conversion.",
  groups=[
   ("Scope and ownership", [
    "All payment flows are mapped: cross-border, domestic high-value, instant and internal",
    "A single owner is accountable for ISO 20022 across payments, operations, compliance and IT"]),
   ("Data quality", [
    "Structured party and address data are captured at source, not reconstructed at the gateway",
    "Purpose codes, remittance information and legal entity identifiers are populated where available",
    "Truncation and data loss between ISO 20022 and legacy formats are measured and reported"]),
   ("Systems", [
    "Core banking, payment hubs and channels can store and pass the full message data end to end",
    "Translation layers have a planned retirement date",
    "Testing covers the market practice guidelines of every scheme the bank uses"]),
   ("Using the data", [
    "Sanctions screening and transaction monitoring use the structured fields",
    "Reconciliation and investigations use end-to-end identifiers",
    "Corporate clients are offered richer statements and reporting based on the new data"])]),
 "stablecoin-tokenised-deposit-readiness": dict(
  title="Stablecoin and Tokenised Deposit Readiness Checklist for Banks",
  short="Stablecoin and tokenised deposit readiness",
  svcs=["sv_capital", "sv_market", "sv_alm"], posts=["stablecoins-banks-position", "tokenized-deposits-vs-stablecoins", "stablecoin-regulation-compared", "bank-of-england-systemic-stablecoin-rules"],
  intro="Every bank now needs a clear position on digital money, even if it does not plan to issue any. This checklist covers the questions boards, regulators and clients are most likely to ask.",
  groups=[
   ("Strategy", [
    "The board has approved a stance: observe, connect, distribute or issue",
    "Target use cases are named, such as cross-border payments, treasury, trade or securities settlement",
    "The bank knows which client segments are already asking about stablecoins"]),
   ("Regulation", [
    "Applicable regimes are mapped for each market where the bank operates or has clients",
    "Licensing, reserve, redemption and disclosure rules are understood for any role the bank may take",
    "Prudential treatment of exposures and of tokenised deposits has been discussed with the regulator"]),
   ("Risk and finance", [
    "Liquidity effects of deposit outflows into stablecoins have been modelled",
    "Counterparty, custody and smart-contract risks are in the risk taxonomy",
    "Accounting treatment has been agreed with finance and the auditors"]),
   ("Operations and compliance", [
    "Wallet screening, travel rule and transaction monitoring tools cover on-chain activity",
    "Custody arrangements, key management and incident response are defined",
    "Reconciliation between on-chain records and the general ledger is designed"])]),
 "ifrs9-audit-readiness": dict(
  title="IFRS 9 Audit Readiness Checklist",
  short="IFRS 9 audit readiness",
  svcs=["sv_credit", "sv_finance"], posts=["ifrs9-audit-readiness", "irrbb-explained-eve-nii-outlier-tests"],
  intro="Most IFRS 9 audit findings come from weak evidence rather than wrong numbers. Use this checklist to check that your expected credit loss process can be explained, reproduced and defended.",
  groups=[
   ("Models", [
    "Each PD, LGD and EAD model has current documentation, validation and a list of known limitations",
    "Back-testing results and model changes are reported to the relevant committee"]),
   ("Staging", [
    "Significant increase in credit risk criteria are documented, tested and applied consistently",
    "Transfers between stages can be explained for any account or portfolio"]),
   ("Scenarios and overlays", [
    "Forward-looking scenarios and weights are approved and their sources recorded",
    "Every management overlay has a rationale, an owner, a size and an exit condition"]),
   ("Data and controls", [
    "Data lineage runs from source systems to reported provisions",
    "Reconciliations to the general ledger are performed and evidenced each period",
    "Key controls are mapped to risks and tested"]),
   ("Disclosures", [
    "Disclosure tables are produced from the same data as the provision calculation",
    "Movements in provisions can be explained by driver"])]),
}

# Priority markets. Regulators are those the blog follows; services are the most relevant for the market.
MARKETS = {
 "malaysia": dict(name="Malaysia", emoji="🇲🇾", seo="Malaysia Banking Insights and Consulting",
  keywords=["Malaysia", "Bank Negara", "Kuala Lumpur", "Labuan", "PayNet", "DuitNow"],
  regulators=["Bank Negara Malaysia (BNM)", "Securities Commission Malaysia (SC)", "Labuan Financial Services Authority (Labuan FSA)", "Payments Network Malaysia (PayNet), as the national payments operator"],
  intro="Malaysia combines a large Islamic finance market, a fast-growing real-time payments system and an active central bank agenda on digital assets and operational resilience. We follow these developments closely for banks, fintechs and the international institutions that work with them.",
  svcs=["sv_pay", "sv_capital", "sv_kyc", "sv_ai"]),
 "uae": dict(name="the UAE", emoji="🇦🇪", seo="UAE Banking Insights and Consulting",
  keywords=["UAE", "United Arab Emirates", "Emirates", "Dubai", "Abu Dhabi", "CBUAE", "VARA", "ADGM", "DFSA"],
  regulators=["Central Bank of the UAE (CBUAE)", "Virtual Assets Regulatory Authority (VARA), Dubai", "Dubai Financial Services Authority (DFSA)", "ADGM Financial Services Regulatory Authority (FSRA)"],
  intro="The UAE has several financial regulators, two international financial centres and one of the most active digital-asset and payments agendas in the world. We follow these changes for banks, fintechs and institutions entering or expanding in the market.",
  svcs=["sv_capital", "sv_pay", "sv_ai", "sv_kyc"]),
 "singapore": dict(name="Singapore", emoji="🇸🇬", seo="Singapore Banking Insights and Consulting",
  keywords=["Singapore", "MAS", "Monetary Authority of Singapore"],
  regulators=["Monetary Authority of Singapore (MAS)", "Association of Banks in Singapore (ABS), as the industry body"],
  intro="Singapore is a regional hub for banking, payments and tokenisation, with a regulator that often sets the pace on technology risk, digital assets and AI. We follow these developments for banks and fintechs in Singapore and across Southeast Asia.",
  svcs=["sv_capital", "sv_pay", "sv_ai", "sv_market"]),
 "australia": dict(name="Australia", emoji="🇦🇺", seo="Australia Banking Insights and Consulting",
  keywords=["Australia", "AUSTRAC", "APRA", "ASIC", "Reserve Bank of Australia", "RBA"],
  regulators=["Reserve Bank of Australia (RBA)", "Australian Prudential Regulation Authority (APRA)", "Australian Securities and Investments Commission (ASIC)", "AUSTRAC, the financial intelligence agency and AML/CTF regulator"],
  intro="Australia is reshaping its AML/CTF regime, its payments system and its rules for digital assets, while APRA keeps a close focus on operational resilience and risk management. We follow these changes for banks, fintechs and the international institutions that work with them.",
  svcs=["sv_kyc", "sv_alm", "sv_pay", "sv_capital"]),
}

MARKETS.update({
 "us": dict(name="the US", emoji="🇺🇸", seo="US Banking Insights and Consulting",
  keywords=["United States", "US", "U.S.", "Federal Reserve", "OCC", "FDIC", "GENIUS Act", "FinCEN", "SEC"],
  regulators=["Federal Reserve", "Office of the Comptroller of the Currency (OCC)", "Federal Deposit Insurance Corporation (FDIC)", "Securities and Exchange Commission (SEC)", "Financial Crimes Enforcement Network (FinCEN)"],
  intro="The United States is writing new rules for stablecoins, digital-asset custody and bank charters, while its supervisors keep a close watch on AML, risk management and technology. We follow these changes for US institutions and for banks and fintechs abroad that deal with them.",
  svcs=["sv_capital", "sv_kyc", "sv_pay", "sv_market"]),
 "eu": dict(name="the EU", emoji="🇪🇺", seo="EU Banking Insights and Consulting",
  keywords=["EU", "European Union", "ECB", "EBA", "ESMA", "MiCA", "euro area", "AMLA", "European Commission"],
  regulators=["European Central Bank (ECB) and the Single Supervisory Mechanism", "European Banking Authority (EBA)", "European Securities and Markets Authority (ESMA)", "EU Anti-Money Laundering Authority (AMLA)", "European Commission"],
  intro="The European Union is reshaping bank reporting, crypto-asset regulation, AML supervision and the digital euro debate, with rules that reach well beyond its borders. We follow these changes for EU banks and for institutions elsewhere that serve EU clients.",
  svcs=["sv_data", "sv_capital", "sv_kyc", "sv_credit"]),
})

# One-page consulting overview (consulting.html while the full consulting section is hidden)
CONSULT_HERO = ("Banking domain expertise", "for bank and technology leaders")
CONSULT_INTRO = ("RegalWeise works between banks and their technology partners. We help bank leaders make sound decisions on change, "
                 "and help technology firms win and deliver banking work: AI and agentic AI, AI compliance, payments, core banking architecture, risk, regulation and digital assets.")
CONSULT_AI = [
 ("🧠", "AI in banking solutions", "Where AI creates real value in banking, and how to build it into bank operations, products and platforms."),
 ("🤖", "Agentic AI", "Banking use cases for AI agents, with the guardrails, human oversight and operating model that bank buyers need before they go live."),
 ("⚖️", "AI compliance and governance", "Model risk management, explainability, data protection, AI risk assessments and readiness for AI rules in the US, the UAE, Malaysia, Singapore and the EU."),
]
# AI rules and guidance shown on the consulting page (checked against official pages, December 2026).
AI_RULES = [
 ("🇺🇸", "United States", "Revised model risk management guidance from the OCC, Federal Reserve and FDIC (April 2026)"),
 ("🇦🇪", "UAE", "CBUAE guidance note on consumer protection and responsible use of AI (February 2026)"),
 ("🇲🇾", "Malaysia", "Bank Negara Malaysia's work on AI in the financial sector: discussion paper (2025) and feedback statement (November 2026)"),
 ("🇸🇬", "Singapore", "MAS Guidelines on AI Risk Management for financial institutions (October 2026, effective October 2027)"),
 ("🇪🇺", "European Union", "The EU AI Act and its requirements for high-risk AI systems"),
]
CONSULT_FOR = {
 "Banks": [
  ("Bank CEOs, CIOs and CTOs", "Independent advice on AI, AI compliance, payments and modernisation decisions, and on choosing and overseeing technology partners."),
  ("Heads of risk, compliance and payments", "Practical help turning new rules, AI governance and payments change into plans your teams can deliver."),
 ],
 "Technology partners": [
  ("CEOs and founders", "Sharpen your banking proposition, choose the right markets and products, and speak credibly to bank buyers."),
  ("CTOs and product leaders", "Shape banking products and architectures around BIAN, ISO 20022 and the latest regulation."),
  ("BFSI practice heads", "Strengthen bids, solution design and delivery quality, and build domain capability in your teams."),
  ("IT services and product companies", "Add specialist banking expertise when you need it, without building it all in-house."),
 ],
}
ENGAGEMENTS = [
 ("Per opportunity", "Solution and Bid Support", "Domain input for RFP responses, solution designs, demos and client workshops, so your proposal answers the questions banks actually ask."),
 ("Short, focused", "Domain Advisory Sprint", "Focused work on one question: an AI or agentic AI use case, an AI compliance review, a vendor selection, a product roadmap, a market entry or a target architecture."),
 ("Flexible, ongoing", "Practice and Delivery Support", "Subject-matter expertise alongside your teams on live programmes: design authority, quality assurance, requirements, vendor oversight and team enablement."),
]
CONSULT_REGIONS = ("Our expertise covers banking markets across the Middle East and North Africa, Southeast Asia, Australia, the United Kingdom, the European Union and the United States, "
                   "with a particular focus on Malaysia, the UAE, Singapore and Australia.")

# Stablecoin readiness self-check: 10 questions, scored Yes = 2, Partly = 1, No = 0.
SELF_CHECK = dict(
 slug="stablecoin-readiness",
 title="Stablecoin Readiness Self-Check for Banks",
 seo="Stablecoin Readiness Self-Check for Banks",
 desc="Ten questions to test how ready your bank is for stablecoins and tokenised deposits, with an instant score and next steps. Free; nothing is stored.",
 intro="Answer ten questions to see how ready your bank is for stablecoins and tokenised deposits. It takes about two minutes. Your answers stay in your browser: nothing is stored or sent.",
 questions=[
  "Has the board approved a clear position on stablecoins (observe, connect, distribute or issue)?",
  "Have you named the use cases that matter most, such as cross-border payments, treasury or securities settlement?",
  "Have you mapped the stablecoin rules in every market where you operate or have major clients?",
  "Have you modelled the liquidity effect of deposits moving into stablecoins?",
  "Is the capital and accounting treatment of digital-asset exposures agreed with finance and the auditors?",
  "Can your AML tools screen wallets and monitor on-chain transactions?",
  "Can you meet travel rule obligations for digital-asset transfers?",
  "Do you have a custody and key-management model, either in-house or through a partner?",
  "Have you assessed tokenised deposits as an alternative or complement to stablecoins?",
  "Is there a funded roadmap with an accountable executive?"],
 bands=[
  (0, 7, "Early stage", "Start with a board-level position and a short list of use cases. A focused review of regulation, liquidity and compliance gaps will show what to fix first."),
  (8, 14, "Developing", "You have the foundations. The next step is to close gaps in compliance tooling, custody and finance, and to turn the strategy into a funded roadmap."),
  (15, 20, "Advanced", "You are well prepared. Focus on execution: partner selection, pilots with clients and regulators, and the operating model to run digital money at scale.")],
 checklist="stablecoin-tokenised-deposit-readiness",
)
