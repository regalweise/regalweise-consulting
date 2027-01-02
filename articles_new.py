# New articles. Edit freely; run `python3 tools/build.py` afterwards.
# Each: slug, cat, emoji, date (YYYY-MM), title, lead, sections[(h2, para, [bullets])], end=(heading, text)

NEW = [
dict(slug="hkma-agentic-ai-governance-discussion-paper-material-ai-agent-registry", cat="Agentic AI", emoji="🇭🇰", date="2027-01",
 title="HKMA's Agentic AI Discussion Paper: A Registry of Material AI Agents and One Month to Respond",
 lead="The Hong Kong Monetary Authority proposes intent-anchored accountability, controls in the agent harness, a kill switch and a central registry of material AI agents. Responses are due before 1 February 2027.",
 sections=[
 ("What the HKMA Proposed", "Published on 2 November 2026 with Project SAGE.", [
  "Each agent tied to an approved business intent",
  "Controls in the agent harness and a tested stop mechanism",
  "A centralised registry of material AI agents",
  "Know Your Agent for external agents"])],
 end=("The Bottom Line", "Banks will be asked to prove what an agent may do, what it did and how it was stopped.")),
dict(slug="sama-banking-products-services-governance-framework-saudi-banks", cat="Compliance", emoji="🇸🇦", date="2027-01",
 title="Saudi Arabia's New Product Governance Framework: SAMA Trades Notice Periods for Internal Control",
 lead="SAMA's Banking Products and Services Governance Framework removes launch and withdrawal notice periods for banks in Saudi Arabia, keeps prior non-objection for three cases and adds seven assessments, a product register and bonus clawbacks.",
 sections=[
 ("What SAMA Changed", "Reported in the Saudi press on 23 and 24 December 2026.", [
  "10-day launch and 45-day withdrawal notices removed",
  "Prior non-objection for three cases only",
  "At least seven assessments before launch",
  "Bonuses can be deferred, adjusted or clawed back"])],
 end=("The Bottom Line", "Banks in Saudi Arabia gain speed if their own controls can carry the load.")),
dict(slug="bnm-personal-financing-rules-1-january-2027-flat-rate-ban-malaysia", cat="Risk Management", emoji="🇲🇾", date="2027-01",
 title="Malaysia's Personal Financing Rules from 1 January 2027: Flat Rates Banned and a Pause Above RM100,000",
 lead="From 1 January 2027, Bank Negara Malaysia bans flat-rate and Rule of 78 pricing for personal financing, reinforces effective-rate disclosure, caps property-secured personal borrowing at 10 years and requires a financial education module above RM100,000.",
 sections=[
 ("What Changed in Malaysia", "Parts of BNM's Policy Document on Personal Financing took effect on 1 January 2027.", [
  "Reducing-balance pricing only",
  "Effective interest or profit rate disclosed",
  "Financial education module above RM100,000",
  "10-year limit on property-secured personal borrowing"])],
 end=("The Bottom Line", "Malaysian lenders must now prove the true cost of every personal loan.")),
dict(slug="nydfs-agentic-ai-request-for-information-banks", cat="Agentic AI", emoji="🗽", date="2027-01",
 title="NYDFS Asks 26 Questions on Agentic AI: What New York's Request Means for Banks",
 lead="New York's financial regulator has issued a request for information on consumer-facing AI agents, with 26 questions on authorisation, evidence, data and control. Responses are due by 16 February 2027.",
 sections=[
 ("What NYDFS Asked", "Issued on 3 December 2026 to all regulated entities and interested stakeholders.", [
  "26 questions across five areas",
  "Eleven questions on agent actions and controls",
  "Focus on agents used for financial purposes",
  "Responses due by 16 February 2027"])],
 end=("The Bottom Line", "Banks should be able to show what a customer authorised, what an agent did and why.")),
dict(slug="qatar-open-banking-regulation-qcb-platform-what-banks-need-to-know", cat="Payments Transformation", emoji="🇶🇦", date="2027-01",
 title="Qatar's Open Banking Regulation: Why QCB's Central Platform Changes the Model for Banks",
 lead="Qatar Central Bank's Open Banking Regulation routes data sharing and payment initiation through a single QCB-run platform and bans direct links for in-scope products. What it requires and how it compares across the GCC.",
 sections=[
 ("What Qatar Decided", "Announced by Qatar Central Bank on 6 December 2026.", [
  "All in-scope traffic through QCB's Open Banking Platform",
  "Licences for data sharing and payment initiation",
  "Minimum capital of QAR 500,000 and QAR 1 million",
  "Consent valid for up to 12 months"])],
 end=("The Bottom Line", "QCB's platform rollout, product by product, will set the pace of open banking in Qatar.")),
dict(slug="eu-frtb-market-risk-rules-apply-1-january-2027-multiplier", cat="Risk Management", emoji="📉", date="2027-01",
 title="FRTB Applies in the EU from 1 January 2027: A Tracker of the Market Risk Rules and the Multiplier",
 lead="The EU's FRTB market risk rules apply from 1 January 2027, with three years of temporary relief including a multiplier that scales capital back to pre-FRTB levels. Where the rules stand and what they mean for banks.",
 sections=[
 ("What Applies in the EU", "FRTB applies from 1 January 2027 under CRR3.", [
  "Delegated Regulation (EU) 2026/1221 adds temporary relief",
  "Multiplier scales capital to pre-FRTB levels",
  "Eased internal model tests and phased standardised rules",
  "Relief lasts until the end of 2029"])],
 end=("The Bottom Line", "FRTB has arrived in the EU in a capital-neutral form; the operational work now begins.")),
dict(slug="bank-of-england-ai-consortium-report-agentic-ai-failure-mechanisms", cat="Agentic AI", emoji="🧭", date="2026-12",
 title="How Agentic AI Fails in Banks: Three Shifts in the Bank of England's AI Consortium Report",
 lead="The Bank of England and FCA's AI Consortium Report 2026 proposes a failure mechanism library for AI that acts, and says deployment should advance only as fast as firms can show control. Three shifts for banks.",
 sections=[
 ("What the Report Says", "Published on 3 December 2026 by the Bank of England and the FCA.", [
  "Govern the whole AI model system, not just the model",
  "A failure mechanism library for agents that act",
  "Concentration on a few AI providers can leave the sector exposed",
  "Voluntary sharing of AI failures and near misses suggested"])],
 end=("The Bottom Line", "Banks will need to prove what their AI did, stop it safely and survive a failure at a shared provider.")),
dict(slug="mas-aml-penalties-six-payment-institutions-singapore-psn01", cat="Compliance", emoji="🔎", date="2026-12",
 title="MAS Fines Six Payment Firms S$1.32 Million: What Singapore's AML Penalties Show Banks",
 lead="MAS fined six cross-border remittance firms S$1.32 million on 23 December 2026 for AML/CFT failures under Notice PSN01. The data on what failed, and what it means for banks in Singapore.",
 sections=[
 ("What Happened", "MAS imposed composition penalties on six major payment institutions.", [
  "S$1,320,000 in total; largest penalty S$430,000",
  "Five of six firms failed screening; five failed wire-transfer originator data",
  "Second round after five firms were fined S$960,000 in June 2025",
  "MAS to publish an information paper on common issues"])],
 end=("The Bottom Line", "Basic screening and complete payment data are not optional, and MAS is checking the remittance sector firm by firm.")),
dict(slug="what-is-duitnow-malaysia-real-time-payments-explained", cat="Payments Transformation", emoji="📲", date="2026-12",
 title="What Is DuitNow? Malaysia's Real-Time Payment System Explained for Banks",
 lead="DuitNow is Malaysia's national real-time payment brand, run by PayNet. How proxies, QR, Request and AutoDebit work, the 2025 numbers, cross-border links and what it means for banks.",
 sections=[
 ("DuitNow in Brief", "Malaysia's instant payments, explained.", [
  "Pay to a mobile number, identity card or business registration number",
  "Four services: Transfer, QR, Request and AutoDebit",
  "DuitNow QR volumes doubled to 3 billion in 2025",
  "QR links with Singapore, Thailand, Indonesia, China and Cambodia"])],
 end=("The Bottom Line", "DuitNow is now core infrastructure that banks must run safely, at scale and without interruption.")),
dict(slug="ai-powered-cyber-attacks-banks-regulators-us-malaysia-india", cat="Risk Management", emoji="🛡️", date="2026-12",
 title="AI-Powered Cyber Attacks on Banks: How Regulators in Six Markets Are Responding",
 lead="In December 2026 regulators in Singapore, the EU, the UAE, the US, Malaysia and India all responded to AI-driven cyber attacks on banks. How their responses compare and what banks should do.",
 sections=[
 ("What Happened", "Six regulators responded to AI-era cyber risk in one month.", [
  "MAS puts Singapore's financial sector on heightened alert (3 December 2026)",
  "ECB collects AI cyber action plans from all supervised banks (10 December 2026)",
  "US Senate Banking Committee hearing on bank cyber risk (15 December 2026)",
  "Bank Negara Malaysia instructs institutions to heighten vigilance (18 December 2026)",
  "UAE Cyber Security Council: report attacks without delay (26 December 2026)",
  "India's finance ministry meets public sector bank heads (28 December 2026)",
  "AI shortens the time from finding a weakness to exploiting it"])],
 end=("The Bottom Line", "Supervisors are converging on one message: AI has shortened the time banks have to fix weaknesses.")),
dict(slug="digital-euro-agreement-what-banks-need-to-know", cat="Digital Assets", emoji="💶", date="2026-12",
 title="The EU Agrees the Digital Euro: A Tracker of What Is Settled and What Banks Still Don't Know",
 lead="The Council and Parliament agreed the digital euro law on 10 December 2026. Holding limits, free basic services, capped fees, an 18-month acceptance window and a 2027 pilot: what is settled and what is still open for banks.",
 sections=[
 ("What Was Agreed", "Political agreement reached on 10 December 2026.", [
  "Holding limit set by the ECB within a Council ceiling",
  "Free basic services for consumers; capped merchant fees",
  "18 months for most businesses to accept it after launch",
  "ECB pilot with 36 payment service providers in the second half of 2027"])],
 end=("The Bottom Line", "The EU wants a digital euro; how big it will be and what banks will earn from it are still to be set.")),
dict(slug="australia-at1-phase-out-1-january-2027-what-changes-for-banks", cat="Risk Management", emoji="🏦", date="2026-12",
 title="Australia Ends AT1 Bank Capital on 1 January 2027: What Changes for Banks",
 lead="APRA's removal of Additional Tier 1 capital takes effect on 1 January 2027. The new capital stack, the 3.25% leverage ratio, March 2027 reporting and the run-off of existing hybrids to 2032.",
 sections=[
 ("What Changes", "APRA's new standards take effect on 1 January 2027.", [
  "1.5% AT1 replaced by 1.25% Tier 2 and 0.25% CET1 at large banks",
  "Minimum leverage ratio of 3.25% on a CET1 basis",
  "Updated reporting from the March 2027 quarter",
  "Bank-issued AT1 expected to be phased out by 2032"])],
 end=("The Bottom Line", "Australia's bank capital will rest on equity and Tier 2, not hybrids.")),
dict(slug="hsbc-bars-third-party-ai-agents-what-banks-should-learn", cat="Agentic AI", emoji="🚫", date="2026-12",
 title="HSBC Shuts Out Third-Party AI Agents: What It Means for Banks and Their Customers",
 lead="HSBC has barred third-party AI agents from customer accounts, BBVA is changing its terms and the FCA says responsibility stays with firms. What banks should settle now.",
 sections=[
 ("What Happened", "Banks are drawing a line on AI agents that use customers' credentials.", [
  "HSBC bars third-party AI agents from accounts (16 December 2026)",
  "BBVA password clause takes effect on 24 February 2027",
  "FCA: firms stay responsible when an agent is involved",
  "Open Banking Limited interim guidance on AI agents (18 December 2026)"])],
 end=("The Bottom Line", "Agents acting on customers' credentials are being shut out; agents acting through bank-controlled routes are where standards are heading.")),
dict(slug="uae-cheque-decline-electronic-transfers-uaefts-data", cat="Payments Transformation", emoji="🧾", date="2026-12",
 title="UAE Cheques Fall for the First Time Since 2020: The Payments Shift in Numbers",
 lead="Central Bank of the UAE data show cheque numbers down 4.8% in the first ten months of 2026 while UAEFTS transfers rose about 19% to Dh23.85 trillion. The numbers and what they mean for banks.",
 sections=[
 ("What the Data Show", "The UAE payments mix is shifting from cheques to electronic transfers.", [
  "18.14 million cheques settled, January to October 2026, down 4.8%",
  "Cheque value down 7.9% to Dh1.11 trillion",
  "UAEFTS transfers up to Dh23.85 trillion from Dh20.05 trillion",
  "Aani instant payments passed 12.5 million users"])],
 end=("The Bottom Line", "Cheques are finally falling in the UAE while electronic transfers grow by close to a fifth a year.")),
dict(slug="mas-tokenised-deposits-guide-singapore-what-banks-need-to-know", cat="Digital Assets", emoji="🪙", date="2026-12",
 title="Singapore Defines the Tokenised Deposit: Three Shifts in MAS's New Guide for Banks",
 lead="MAS's Guide on the Tokenisation of Bank Deposits settles when a digital token is a deposit in Singapore. Three shifts: a substance test, naming discipline and on-chain record keeping.",
 sections=[
 ("What the Guide Says", "MAS issued the guide on 18 November 2026.", [
  "Tokenisation does not change a product's legal nature",
  "Tokenised deposits must stay account-based; no bearer tokens",
  "Do not call a product a deposit unless it qualifies",
  "Reconciled on-chain records and clear disclosures"])],
 end=("The Bottom Line", "In Singapore a tokenised deposit is a deposit, with the same protections and the same obligations.")),
dict(slug="ai-rules-for-banks-2027-tracker-fsb-mas-hkma-eu-fdic", cat="Agentic AI", emoji="🧭", date="2026-12",
 title="AI Rules for Banks in 2027: A Tracker of What Is Final, Delayed and Still Open",
 lead="The FSB, MAS, the HKMA, the EU and US examiners have all set out AI expectations for banks. What is final, which dates are running and what remains open on agentic AI.",
 sections=[
 ("Where the Rules Stand", "Most AI rulebooks for banks were written in the second half of 2026.", [
  "FSB: 12 sound practices finalised on 15 October 2026",
  "MAS: AI risk management guidelines take effect on 7 October 2027",
  "EU: Annex III high-risk obligations apply from 2 December 2027",
  "US: FDIC comments on IT examinations due 15 January 2027"])],
 end=("The Bottom Line", "AI regulation for banks is converging on the same few controls, even as dates and legal forms differ.")),
dict(slug="bnm-rmit-explained-risk-management-in-technology-malaysia", cat="Risk Management", emoji="🛡️", date="2026-12",
 title="Bank Negara Malaysia's RMiT Explained: What the Technology Risk Rules Require of Banks",
 lead="A guide to Bank Negara Malaysia's Risk Management in Technology policy: who it covers, the downtime limits, cyber testing, cloud and digital services rules, the 2025 and 2026 changes and the 2027 deadlines.",
 sections=[
 ("What RMiT Requires", "RMiT is Bank Negara Malaysia's main policy document on technology and cyber risk.", [
  "No more than 4 hours of unplanned downtime a year on critical systems",
  "Quarterly vulnerability assessments and annual penetration tests",
  "A Code of Practice for critical infrastructure entities since September 2026",
  "Stand-in processing required by 30 September 2027"])],
 end=("The Bottom Line", "RMiT turns technology resilience in Malaysia into measurable obligations: hours of downtime, testing cycles and reporting deadlines.")),
dict(slug="apra-2026-bank-stress-test-results-cet1-cyber-scenario", cat="Risk Management", emoji="📉", date="2026-12",
 title="APRA's Toughest Bank Stress Test in Numbers: What the 2026 Results Tell Banks",
 lead="Australia's five largest banks came through APRA's most severe stress test, with CET1 falling from 12.2% to 8.3% in a scenario of recession, a housing slump and a cyber attack. The numbers and the lessons.",
 sections=[
 ("What the Test Found", "APRA published the results of its 2026 trans-Tasman bank stress test on 18 December 2026.", [
  "Five banks, about 80% of Australian bank lending",
  "Aggregate CET1 fell from 12.2% to 8.3% before mitigating actions",
  "Modelled credit losses of $153 billion over five years",
  "A cyber attack was built into the scenario"])],
 end=("The Bottom Line", "Operational and cyber shocks now sit inside the stress scenarios that determine how much capital is enough.")),
dict(slug="occ-ai-supervisory-framework-generative-agentic-ai-banks", cat="Agentic AI", emoji="🤖", date="2026-12",
 title="How US Examiners Will Judge Bank AI: The OCC's Framework for Generative and Agentic AI",
 lead="The OCC has given its examiners a risk-based framework for generative and agentic AI. Three shifts for banks: consequence-based supervision, autonomy as a risk factor, and human oversight that must be real and provable.",
 sections=[
 ("What the OCC Issued", "OCC Bulletin 2026-54 of 4 November 2026 guides examiners on banks' use of generative and agentic AI.", [
  "Examiners scale their work to each use's consequences, autonomy and human oversight",
  "No new expectations or enforceable standards for banks",
  "Covers national banks, federal savings associations and federal branches of foreign banks",
  "Fills the gap left by the April 2026 model risk guidance"])],
 end=("The Bottom Line", "The more an AI system can do on its own, and the more harm it could cause, the more evidence of control examiners will look for.")),

dict(slug="uae-post-quantum-cryptography-banks-cbuae", cat="Risk Management", emoji="🔐", date="2026-12",
 title="UAE Banks and the Quantum Threat: What the CBUAE's Post-Quantum Push Means",
 lead="The CBUAE and the UAE Cyber Security Council have started preparing the financial sector for post-quantum cryptography, beginning with an inventory of cryptographic assets. What was announced, why it matters and how the UAE compares.",
 sections=[
 ("What Was Announced", "On 11 December 2026 the CBUAE and the UAE Cyber Security Council announced joint work on post-quantum readiness.", [
  "Covers banks, insurers, finance companies, payment firms and exchange houses",
  "A common framework spanning planning, implementation and verification",
  "Phase one: an inventory of cryptographic assets and a risk assessment",
  "No migration deadline announced yet"])],
 end=("The Bottom Line", "The UAE has made post-quantum cryptography a supervisory topic before setting a deadline: time to plan, but no reason to delay.")),

dict(slug="rba-payments-review-priorities-debit-amex-apple-pay", cat="Payments Transformation", emoji="💳", date="2026-12",
 title="Australia's Payments Review: Debit Competition, Amex and Apple Pay Top the RBA's List",
 lead="The Reserve Bank of Australia will prioritise debit network competition, American Express and access to Apple's contactless technology, with consultation from mid-2027. What it decided and what it means for banks.",
 sections=[
 ("What the RBA Decided", "On 9 December 2026 the RBA named three priority issues in its Review of Payments System Regulation.", [
  "Competition across debit card networks",
  "Competition between American Express and four-party networks",
  "Access to contactless functions on Apple devices",
  "Public consultation on options expected from mid-2027"])],
 end=("The Bottom Line", "Australia's central bank is turning from card prices to market structure: who controls the routing, the wallet and the network.")),
dict(slug="malaysia-cyber-alert-rm10000-transfer-cap-what-banks-should-learn", cat="Risk Management", emoji="🔒", date="2026-12",
 title="Malaysia's Cyber Alert: What the RM10,000 Transfer Cap Means for Banks",
 lead="After Malaysia raised its national cyber threat level, all banks capped instant transfers at RM10,000 and several narrowed online banking hours. What happened, how Singapore responded, and what banks elsewhere should learn.",
 sections=[
 ("What Happened", "A joint statement by Malaysia's banking associations and PayNet on 19 December 2026 capped instant transfers at RM10,000 per transaction until further notice.", [
  "Applies to DuitNow Transfer, DuitNow QR and Shared ATM Network transfers",
  "Covers retail and corporate customers at all banks",
  "Larger payments can use IBG or RENTAS",
  "BNM says the banking system remains on a sound footing"])],
 end=("The Bottom Line", "Plan in advance how to slow digital channels during a threat, who decides, how customers keep paying, and when normal service returns.")),

dict(slug="australia-aml-ctf-reforms-explained-what-banks-must-do", cat="Compliance", emoji="🛡️", date="2026-12",
 title="Australia's AML/CTF Reforms Explained: What Banks Must Do",
 lead="Australia's AML/CTF Amendment Act 2024 has rebuilt how banks run their anti-money-laundering programs and, from 1 July 2026, brought lawyers, accountants, real estate businesses and precious-metal dealers under AUSTRAC regulation. This guide explains what changed, when, and what banks should do next.",
 sections=[
 ("What Changed for Banks", "The main changes for current reporting entities took effect on 31 March 2026.", [
  "One AML/CTF program instead of Part A and Part B",
  "Risk assessment now covers proliferation financing",
  "Explicit duty to appoint a fit and proper AML/CTF compliance officer",
  "Initial and ongoing customer due diligence; travel rule for value transfers"])],
 end=("The Bottom Line", "Banks must now show their controls work. Focus on accountability, customer and payment data, and an early start on the 2029 reporting changes.")),

dict(slug="eba-supervisory-reporting-overhaul-53-percent-fewer-data-points", cat="Risk Management", emoji="📊", date="2026-12",
 title="The EBA Cuts Bank Reporting by 53%: What Changes and When",
 lead="On 18 December 2026 the EBA sent the European Commission its final revised standards on supervisory reporting. They remove 53% of data points on a net basis, mostly by folding stress-test and benchmarking data into standard reporting, with first reports due for 31 December 2027.",
 sections=[
 ("What the EBA Published", "Final revised ITS on supervisory reporting and a draft technical package.", [
  "53% net cut in reporting data points",
  "Stress-testing data down 55%; benchmarking data down up to 65%",
  "Most templates apply from the 31 December 2027 reference date",
  "Feedback on the technical package open until 1 February 2027"])],
 end=("The Bottom Line", "The savings come from integration, not fewer questions. Banks should use 2027 to clean up credit risk and IFRS 9 data and test the new taxonomy early.")),

dict(slug="stripe-bridge-national-trust-bank-occ-approval", cat="Digital Assets", emoji="🏦", date="2026-12",
 title="Stripe's Bridge Opens a National Trust Bank: What the OCC Approval Means for Banks",
 lead="On 18 December 2026 the OCC gave final approval to Bridge National Trust Bank, the stablecoin trust bank of Stripe's Bridge, and authorised it to open on 21 December. It starts with digital-asset custody only, with stablecoin issuance and reserve services to follow under strict conditions.",
 sections=[
 ("What the OCC Approved", "A national trust bank for stablecoins and custody, opening in stages.", [
  "Final conditional approval on 18 December 2026; authorised to open 21 December",
  "Fiduciary digital-asset custody from day one",
  "Stablecoin issuance to move in from an affiliate; reserve services for other issuers need 60 days' notice",
  "Uninsured, with at least $45 million of Tier 1 capital"])],
 end=("The Bottom Line", "Stablecoin infrastructure is becoming regulated banking business. Banks should choose their position on custody, client issuance and reserve services before the GENIUS Act takes effect.")),

dict(slug="project-nexus-explained-instant-cross-border-payments", cat="Payments Transformation", emoji="🌏", date="2026-12",
 title="Project Nexus Explained: How Instant Cross-Border Payments Will Work in Asia",
 lead="Nexus links national instant payment systems through one shared hub, so money can move between countries in seconds. Six Asian central banks now own it, a technical operator is building it, and go-live is targeted for 2027. This guide explains how it works and what banks need to prepare.",
 sections=[
 ("What Nexus Is", "A multilateral hub for domestic instant payment systems, designed by the BIS and now run by Nexus Global Payments.", [
  "Members: India, Indonesia, Malaysia, the Philippines, Singapore and Thailand",
  "Each payment system connects once and reaches every other member",
  "Account-to-account payments by mobile number or account details",
  "Go-live targeted for 2027"])],
 end=("The Bottom Line", "Nexus will make cross-border account-to-account payments as quick as domestic ones. Banks in member markets should plan their role, FX pricing and compliance checks now.")),

dict(slug="fatf-us-mutual-evaluation-2026-what-banks-should-do", cat="Compliance", emoji="🔎", date="2026-12",
 title="FATF's Verdict on US Anti-Money Laundering: What the 2026 Evaluation Means for Banks",
 lead="On 1 December 2026 the FATF published its assessment of the United States' anti-money-laundering system. It rates US financial intelligence and asset recovery highly but finds gaps in company ownership transparency and in rules for lawyers, accountants and real estate agents, and places the US in enhanced follow-up.",
 sections=[
 ("What the FATF Found", "Strong results on enforcement, weak spots in transparency and gatekeepers.", [
  "Four effectiveness outcomes rated high, five substantial and two low",
  "Low ratings on preventive measures and on transparency of companies and trusts",
  "Three Recommendations on non-financial professions rated non-compliant",
  "Enhanced follow-up, with key actions due within three years"])],
 end=("The Bottom Line", "US banks remain the main line of defence while gaps close. Build a documented, risk-based programme now, ready for FinCEN's proposed rules.")),

dict(slug="emirates-nbd-agentic-commerce-ai-shopping-agents", cat="Agentic AI", emoji="🛒", date="2026-12",
 title="Emirates NBD Lets AI Agents Shop With Your Card: What It Means for Card Issuers",
 lead="On 14 December 2026 Emirates NBD became the first bank in the Gulf to let cardholders connect AI shopping agents to their cards and control them from its app, with monthly and per-transaction limits and payment passkeys for Visa and Mastercard credit cards.",
 sections=[
 ("What Was Launched", "Customers can link AI agents to their cards and keep control of them in the ENBD X app.", [
  "An Agentic Control Centre to review linked agents and monitor their purchases",
  "Monthly and per-transaction spending limits for each agent",
  "Payment passkeys that replace passwords and SMS passcodes with device biometrics",
  "Tokenised card credentials, in line with Mastercard Agent Pay and Visa Intelligent Commerce"])],
 end=("The Bottom Line", "Card issuers should own the controls for AI shopping agents: tokenised credentials, customer-set limits, strong authentication and a clear record for disputes.")),

dict(slug="irrbb-explained-eve-nii-outlier-tests", cat="Risk Management", emoji="📉", date="2026-12",
 title="IRRBB Explained: How Banks Measure Interest Rate Risk With EVE and NII",
 lead="Interest rate risk in the banking book (IRRBB) is the risk that rate changes hurt a bank's earnings or the value of its balance sheet. This guide explains EVE and NII, the six Basel shock scenarios, the supervisory outlier tests and how rules differ across the EU, the US, Saudi Arabia and the UAE.",
 sections=[
 ("How IRRBB Is Measured", "Banks look at the same risk through two lenses and test it against prescribed shocks.", [
  "Change in economic value of equity (EVE) across six prescribed rate shocks",
  "Change in one-year net interest income (NII)",
  "Basel outlier test: a fall in EVE of more than 15% of Tier 1 capital",
  "EU earnings test: a fall in NII of more than 5% of Tier 1 capital"])],
 end=("The Bottom Line", "Measure both value and earnings, test deposit assumptions hard, and prepare for closer supervision as the Basel Committee consults on new guidance until 9 February 2027.")),

dict(slug="banque-de-france-euroclear-tokenised-commercial-paper", cat="DLT", emoji="💶", date="2026-12",
 title="Tokenised Commercial Paper Goes Live in Paris: What Pythagore and Pontes Mean for Banks",
 lead="On 15 December 2026 the Banque de France and Euroclear launched the operational infrastructure for tokenised Negotiable European Commercial Paper (NEU CP), with the first issuances scheduled for the same week. Settlement runs through Pontes, the Eurosystem's link between DLT platforms and central bank money.",
 sections=[
 ("What Was Launched", "Project Pythagore moves from design into production for a market of about €300 billion outstanding.", [
  "Eight first-wave issuers, including Crédit Agricole, BPI France and Caisse des Dépôts",
  "Delivery-versus-payment settlement in tokenised central bank money through Pontes",
  "Tokenised paper sits inside the existing NEU CP market, not a separate one",
  "2027 set as a ramp-up year, with market migration to Euroclear's new infrastructure by 2028"])],
 end=("The Bottom Line", "Tokenisation in Europe is moving into a core funding market. Banks should plan their connection to Pontes and their role in tokenised money markets now.")),

dict(slug="bank-of-england-systemic-stablecoin-rules", cat="Stablecoins", emoji="🇬🇧", date="2026-12",
 title="Bank of England Finalises Its Stablecoin Rules: What Changed and What Banks Should Do",
 lead="On 15 December 2026 the Bank of England published its final policy statement and Code of Practice for sterling-denominated systemic stablecoins. The final regime drops per-person holding limits, lowers the share of reserves that must sit at the Bank, and confirms a central bank liquidity backstop.",
 sections=[
 ("What the Bank Has Decided", "The Bank will supervise systemic sterling stablecoin issuers for prudential risk, with the FCA covering conduct.", [
  "Holding limits replaced by a temporary £40 billion issuance guardrail",
  "Up to 70% of backing assets in short-term UK government debt, at least 30% in unremunerated Bank deposits",
  "Access to a central bank liquidity facility as a backstop",
  "Redemption within 24 hours of a full request"])],
 end=("The Bottom Line", "The UK now has a usable rulebook for sterling stablecoins. Banks should decide their role before the first systemic issuers arrive.")),

dict(slug="stablecoins-banks-position", cat="Stablecoins", emoji="🪙", date="2026-10",
 title="Stablecoins Are Becoming Payment Infrastructure — Banks Need a Position",
 lead="Stablecoins have moved from a crypto-trading tool to a serious settlement option for cross-border payments, treasury and e-commerce. Banks do not have to issue one, but every bank needs a clear stance on how it will interact with them.",
 sections=[
 ("Why the Conversation Has Changed", "Regulation has given institutions something they lacked: a legal route to participate. Clear rules on reserves, redemption and licensing turn stablecoins from a risk topic into a product and infrastructure topic.", [
  "Faster, always-on settlement outside correspondent banking cut-off times",
  "Programmable money that can be embedded in treasury and supply-chain workflows",
  "Pressure on cross-border payment margins as corporates ask for alternatives"]),
 ("The Four Positions a Bank Can Take", "Most banks will land on one of four postures, and the choice should be deliberate rather than reactive.", [
  "<strong>Observe:</strong> monitor regulation and client demand, with no exposure",
  "<strong>Connect:</strong> on/off-ramp, custody and banking services for issuers and corporates",
  "<strong>Distribute:</strong> offer client access to regulated stablecoins within existing channels",
  "<strong>Issue:</strong> launch a bank-branded stablecoin or tokenized deposit"])],
 end=("The Bottom Line", "Doing nothing is also a position, and it is the one most likely to be decided by someone else. Start with a capability assessment: liquidity impact, compliance readiness, and which client segments will ask first.")),

dict(slug="stablecoin-regulation-compared", cat="Stablecoins", emoji="⚖️", date="2026-10",
 title="Stablecoin Regulation Compared: GENIUS Act, MiCA, Hong Kong and India's Cautious Path",
 lead="Stablecoin rules are arriving jurisdiction by jurisdiction, and they are not identical. For banks operating across borders, the differences in reserves, licensing and permitted issuers shape product design.",
 sections=[
 ("The Major Frameworks", "The headline regimes share a common philosophy — fully backed, redeemable, supervised — but diverge in the detail. Check each regulator's current text before acting, as implementation rules continue to evolve.", [
  "<strong>United States:</strong> the GENIUS Act, signed in 2025, creates a federal framework for payment stablecoins with reserve and disclosure requirements",
  "<strong>European Union:</strong> MiCA regulates e-money tokens and asset-referenced tokens, with authorisation and reserve rules",
  "<strong>Hong Kong:</strong> a licensing regime for fiat-referenced stablecoin issuers administered by the HKMA",
  "<strong>India:</strong> no dedicated stablecoin framework; the RBI has publicly voiced caution and favours its own CBDC"]),
 ("What This Means for Indian and APAC Banks", "Even where a home regulator is cautious, banks with global clients face foreign stablecoin rules indirectly through correspondent relationships, treasury clients and group entities.", [
  "Map which stablecoins your clients and counterparties already touch",
  "Build a jurisdiction matrix for permitted activities and reporting duties",
  "Align AML, sanctions and liquidity policies before demand arrives"])],
 end=("The Takeaway", "Regulatory divergence is a design constraint, not a blocker. Banks that document it now will move faster when their own regulator acts.")),

dict(slug="tokenized-deposits-vs-stablecoins", cat="Digital Assets", emoji="🏦", date="2026-09",
 title="Tokenized Deposits vs Stablecoins: Which Model Wins for Banks?",
 lead="Banks have two routes to on-chain money: tokenize their own deposits, or participate in stablecoin ecosystems. They are often presented as rivals; in practice they solve different problems.",
 sections=[
 ("How They Differ", "A tokenized deposit is a bank liability represented on a ledger, carrying deposit insurance treatment and the bank's credit risk. A stablecoin is issued by a separate entity against reserve assets.", [
  "Tokenized deposits stay on the balance sheet and keep the interest-bearing, regulated deposit relationship",
  "Stablecoins offer wider public-network reach but sit outside the banking perimeter",
  "Interoperability between the two is the unresolved design question"]),
 ("Where Each Fits", "Tokenized deposits suit closed-loop and interbank use: intraday liquidity, wholesale settlement and corporate treasury. Stablecoins suit open ecosystems, such as payments to non-bank counterparties and digital marketplaces.", [
  "Wholesale and treasury flows: tokenized deposits",
  "Open-network consumer and merchant payments: regulated stablecoins",
  "Cross-border corridors: likely both, linked through shared standards"])],
 end=("Our View", "The strategic question is not which wins, but how a bank keeps customers' money inside its balance sheet while still reaching the networks where they want to spend it.")),

dict(slug="servicenow-agentic-ai-enterprise", cat="ServiceNow", emoji="⚙️", date="2026-09",
 title="ServiceNow and Agentic AI: From Workflow Automation to Autonomous Operations",
 lead="ServiceNow built its franchise on workflows. Its agentic AI push extends that foundation: AI agents that reason, decide and act across IT, customer and risk processes, using the same platform data and controls.",
 sections=[
 ("What Changes with Agents", "Traditional workflow automation follows a predefined path. Agents work toward a goal, selecting tools and steps as they go, then escalating to humans when confidence or authority runs out.", [
  "Goal-driven resolution of incidents, requests and cases",
  "Orchestration across multiple agents and existing workflows",
  "Platform-native context: CMDB, case history and knowledge in one place"]),
 ("Why the Platform Matters", "An agent is only as safe as the system it acts inside. ServiceNow's advantage is that agents run on the same permissions, audit trail and process definitions that already govern enterprise work.", [
  "Role-based access and approvals apply to agent actions",
  "Every action is logged against a ticket or case",
  "Central visibility and governance of the AI estate is becoming a core capability"])],
 end=("Where to Start", "Pick a high-volume, well-documented process, measure baseline resolution time, and deploy an agent with human approval gates. Widen autonomy only as evidence accumulates.")),

dict(slug="servicenow-ai-agents-banking-use-cases", cat="ServiceNow", emoji="🤖", date="2026-08",
 title="Where ServiceNow AI Agents Fit in a Bank: Five High-Value Use Cases",
 lead="Banks already run large parts of operations, risk and service management on ServiceNow. That makes it a practical place to deploy AI agents where governed workflow and clean data already exist.",
 sections=[
 ("Five Use Cases Worth Piloting", "These are chosen for volume, clear process boundaries and measurable outcomes.", [
  "<strong>IT incident triage:</strong> classify, enrich and route incidents, proposing fixes from knowledge and past tickets",
  "<strong>Customer case resolution:</strong> summarise history and draft responses for service agents",
  "<strong>Onboarding and KYC case orchestration:</strong> coordinate document checks and escalations",
  "<strong>Third-party and operational risk:</strong> collect evidence, flag control gaps and prepare assessments",
  "<strong>Regulatory change tracking:</strong> map new obligations to policies, controls and owners"]),
 ("Guardrails Banks Must Add", "Banking adds obligations beyond a typical enterprise deployment.", [
  "Human-in-the-loop for decisions that affect customers or capital",
  "Model risk management applied to agent behaviour and prompts",
  "Data residency, privacy and explainability documented for auditors"])],
 end=("The Bottom Line", "Treat agents as digital staff with defined roles, limits and supervisors. That framing makes governance conversations with risk and audit far more productive.")),

dict(slug="dlt-capital-markets-production", cat="DLT", emoji="🔗", date="2026-08",
 title="DLT in Capital Markets: Moving from Proof of Concept to Production",
 lead="After years of pilots, distributed ledger technology is delivering in production in specific corners of capital markets, notably repo, collateral mobility and tokenized funds. The lesson is that it works best where multiple parties need a shared, synchronised record.",
 sections=[
 ("Where DLT Is Proving Its Value", "The strongest cases remove reconciliation and settlement friction between institutions rather than replacing internal systems.", [
  "Intraday and term repo with atomic delivery-versus-payment",
  "Collateral transfer and mobility across venues",
  "Issuance and servicing of digital bonds and fund units"]),
 ("What Still Holds Projects Back", "Technology is rarely the blocker. Adoption depends on network effects and integration with existing market infrastructure.", [
  "Legal certainty on finality and ownership of tokenized instruments",
  "A settlement asset — tokenized cash or central bank money — on the same ledger",
  "Integration with front-to-back systems, custody and reporting"])],
 end=("Our Advice", "Start with a multi-party problem you already pay to reconcile, secure a consortium of counterparties, and design the interface to legacy platforms first.")),

dict(slug="tokenized-real-world-assets", cat="Digital Assets", emoji="🏛️", date="2026-07",
 title="Tokenizing Real-World Assets: Funds, Bonds and Private Credit On-Chain",
 lead="Tokenization represents ownership of traditional assets as digital tokens on a ledger. The appeal is operational: faster settlement, fractional access, automated servicing and 24/7 transferability.",
 sections=[
 ("The Asset Classes Leading the Way", "Tokenized money market funds and government securities have attracted the most institutional interest, followed by private credit, real estate and commodities.", [
  "Money market funds used as on-chain collateral and cash management",
  "Bonds issued natively on distributed ledgers",
  "Private credit and fund interests with automated distributions"]),
 ("Design Questions to Settle Early", "A token is a wrapper; its value depends on the legal and operational structure behind it.", [
  "Is the token the legal record of ownership or a mirror of it?",
  "Who is the transfer agent, and how are corporate actions handled?",
  "What secondary liquidity exists, and under which transfer restrictions?"])],
 end=("The Bottom Line", "Tokenization pays off when it removes real cost or unlocks real distribution. Test each candidate asset against that standard before building.")),

dict(slug="cbdc-india-digital-rupee", cat="Digital Assets", emoji="🇮🇳", date="2026-06",
 title="CBDCs and India's e₹: Where Retail and Wholesale Digital Currency Stand",
 lead="Central bank digital currencies are central bank money in digital form. India's Reserve Bank launched pilots for wholesale and retail versions of the digital rupee (e₹) in late 2022, and the programme has continued to evolve.",
 sections=[
 ("Two Models, Two Purposes", "Wholesale CBDCs target interbank and institutional settlement. Retail CBDCs target the public as a digital form of cash.", [
  "Wholesale: settlement of government securities and interbank transactions",
  "Retail: person-to-person and merchant payments through bank-provided wallets",
  "Programmability and offline capability remain active areas of exploration"]),
 ("What Banks Should Be Doing", "Banks are the distribution layer for e₹, which makes readiness a practical matter.", [
  "Integrate wallets and ledgers with core and payments systems",
  "Plan liquidity and reconciliation between deposits and CBDC",
  "Decide where CBDC fits beside UPI and existing instant payment rails"])],
 end=("The Takeaway", "CBDC is less a competitor to existing rails than a new settlement asset. Banks that build the plumbing early will shape how it is used.")),

dict(slug="digital-asset-custody-institutions", cat="Digital Assets", emoji="🔐", date="2026-05",
 title="Digital Asset Custody: What Institutions Need Before They Hold Tokens",
 lead="Custody is the gate through which institutional capital enters digital assets. Holding a private key safely is a different problem from holding a security in a depository, and the controls need to reflect that.",
 sections=[
 ("Core Custody Capabilities", "An institutional-grade solution combines technology, operations and legal structure.", [
  "Key management using hardware security modules or multi-party computation",
  "Segregation of client assets and clear legal ownership",
  "Governance workflows: approvals, whitelisting, transaction limits",
  "Independent assurance, such as SOC reports and insurance arrangements"]),
 ("Build, Buy or Partner", "Few banks will build the full stack. Most will select a specialist provider or a hybrid model.", [
  "Assess provider resilience, jurisdiction and regulatory status",
  "Test disaster recovery and key-recovery procedures, not just policy documents",
  "Integrate positions into existing risk, accounting and reporting systems"])],
 end=("Our View", "Custody decisions are hard to reverse. Run due diligence the way you would for a new securities depository or core banking vendor.")),

dict(slug="aml-digital-assets-travel-rule", cat="Compliance", emoji="🕵️", date="2026-04",
 title="AML for Digital Assets: Travel Rule, On-Chain Analytics and the Bank's Role",
 lead="Digital assets create financial-crime risk, but also unusually transparent data. Banks that serve crypto businesses or hold tokens need controls designed for public ledgers rather than borrowed from card or wire monitoring.",
 sections=[
 ("The Regulatory Baseline", "Global standards from the FATF extend AML obligations to virtual asset service providers, including the Travel Rule for sharing originator and beneficiary information. In India, VASPs were brought under PMLA obligations in 2023.", [
  "Customer due diligence on VASPs and their ownership",
  "Travel Rule data exchange between institutions",
  "Suspicious transaction reporting on digital asset activity"]),
 ("Using On-Chain Analytics", "Blockchain analytics tools trace fund flows and score wallet risk. Combined with traditional transaction monitoring, they give a fuller picture.", [
  "Screen counterparties and wallet addresses against risk and sanctions exposure",
  "Trace source of funds beyond the first hop",
  "Document alert handling for regulators and audit"])],
 end=("The Bottom Line", "Treat digital asset AML as an extension of your KYC and monitoring architecture, with extra data sources, not a separate silo.")),
]
