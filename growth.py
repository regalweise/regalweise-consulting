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

# "What it means for technology leaders": ONE line per role giving RegalWeise's view of what the topic means for that role.
# A view only: no advice, ideas or solutions (those are the consulting conversation). Shown after "What this means for banks".
# LEADER_VIEW_POST[slug] gives post-specific lines (add one for each new post); otherwise LEADER_VIEW[service] is used.
LEADER_VIEW = {
 "sv_bian": [("CEO", "Core modernisation decisions at banks are shaping the next decade of technology spend in banking."),
             ("CTO", "Banks increasingly judge platforms by how cleanly they fit a standard architecture, not by feature lists."),
             ("CDO", "Data history and lineage are now as important as functionality when a bank changes core systems."),
             ("Head of Product", "Standard, well-documented banking APIs are becoming a minimum expectation."),
             ("BFSI Practice Head", "Bank architects expect partners who speak their language from the first workshop."),
             ("CISO", "Every modernisation programme reopens questions of access, integration security and third-party risk."),
             ("Chief AI Officer", "Modern, well-structured architectures are what make AI usable at scale inside banks.")],
 "sv_pay": [("CEO", "Instant and cross-border payments are reshaping where revenue sits in the payments chain."),
            ("CTO", "Rich ISO 20022 data end to end is becoming a baseline, not a differentiator."),
            ("CDO", "Payment data is turning from a by-product into a source of screening, analytics and client value."),
            ("Head of Product", "Banks expect payment controls they can change quickly, channel by channel."),
            ("BFSI Practice Head", "Payment scheme knowledge is now as valuable as technical skill on bank programmes."),
             ("CISO", "Faster payments leave less time to stop fraud, which raises the bar for real-time controls."),
             ("Chief AI Officer", "Richer payment data is opening the way for AI in fraud detection and payment repair.")],
 "sv_data": [("CEO", "Regulatory reporting change is a steady source of bank demand, whatever the economic cycle."),
             ("CTO", "Traceability from source system to reported figure is moving from good practice to expectation."),
             ("CDO", "Shared data definitions across risk, finance and reporting are becoming a supervisory focus."),
             ("Head of Product", "Reporting rules change often enough that flexibility is a buying criterion."),
             ("BFSI Practice Head", "Banks want partners who understand the rules, not only the reporting tools."),
             ("CISO", "More data shared across reporting chains means more data to protect and to account for."),
             ("Chief AI Officer", "The data foundations built for reporting are the same ones AI in banking depends on.")],
 "sv_credit": [("CEO", "Credit risk and IFRS 9 remain board-level topics at banks, with steady advisory and technology demand."),
               ("CTO", "Reproducibility and audit trails now weigh as much as model sophistication."),
               ("CDO", "Data gaps, not models, are behind many credit risk findings."),
               ("Head of Product", "Spreadsheets around the edges of credit solutions are drawing auditor attention."),
               ("BFSI Practice Head", "Model validation teams expect partners who can defend methodology, not just run it."),
             ("CISO", "Credit models and the data behind them are sensitive assets that supervisors expect to be protected."),
             ("Chief AI Officer", "AI in credit decisions draws the closest scrutiny on fairness and explainability.")],
 "sv_market": [("CEO", "Digital money and tokenised assets are starting to change what bank treasuries need."),
               ("CTO", "Round-the-clock settlement puts pressure on systems built for end-of-day processing."),
               ("CDO", "Consistent market data across front office, risk and finance is a recurring gap."),
               ("Head of Product", "Treasury users still run important workflows outside their main platforms."),
               ("BFSI Practice Head", "Deep market risk expertise is scarce and valued on bank engagements."),
             ("CISO", "Always-on settlement removes the quiet hours that security operations used to rely on."),
             ("Chief AI Officer", "AI in trading and treasury is expected to meet the same model risk standards as any other model.")],
 "sv_alm": [("CEO", "Interest rate and liquidity risk are back at the centre of bank boardroom discussions."),
            ("CTO", "Banks expect ALM runs fast enough to support decisions, not just reports."),
            ("CDO", "Supervisors increasingly test the data behind deposit behaviour assumptions."),
            ("Head of Product", "Digital money is a new scenario that ALM products will be expected to handle."),
            ("BFSI Practice Head", "Banks value partners who can explain ALM results to treasurers and boards."),
             ("CISO", "Liquidity and balance-sheet data are among a bank's most sensitive information."),
             ("Chief AI Officer", "AI is entering behavioural modelling, where explainability to supervisors is essential.")],
 "sv_finance": [("CEO", "AI is beginning to reshape bank finance functions, and buyers are watching closely."),
                ("CTO", "Control trails for automated finance processes are becoming a hard requirement."),
                ("CDO", "Finance, risk and reporting still too often work from different versions of the same data."),
                ("Head of Product", "Bank CFOs want evidence of shorter closes, not promises."),
                ("BFSI Practice Head", "Finance domain knowledge combined with automation skills is in short supply."),
             ("CISO", "Automated finance processes need the same access controls and segregation of duties as manual ones."),
             ("Chief AI Officer", "Finance is becoming one of the first places banks expect AI to show measurable returns.")],
 "sv_auto": [("CEO", "Automation in banks is now judged on resilience and control as much as on cost."),
             ("CTO", "Running automations and AI agents safely at scale is now the hard part, not building them."),
             ("CDO", "Data quality decides whether automation holds up in production."),
             ("Head of Product", "Banks expect to see what every bot and agent did, and why."),
             ("BFSI Practice Head", "Moving from pilot to production depends on winning over the bank's risk function."),
             ("CISO", "Bots and agents are new identities with access rights that must be governed like people's."),
             ("Chief AI Officer", "The line between automation and AI agents is blurring, and so is the governance around them.")],
 "sv_capital": [("CEO", "Stablecoins and tokenised deposits are moving from experiments to bank strategy decisions."),
                ("CTO", "Tokenised settlement has to work alongside, not instead of, existing bank controls."),
                ("CDO", "Reconciling on-chain records with bank ledgers is an emerging data challenge."),
                ("Head of Product", "Digital asset capability is becoming a question in bank technology selections."),
                ("BFSI Practice Head", "Banks need partners who understand custody, reserves and redemption, not just blockchain."),
             ("CISO", "Key management and custody security become core risks once a bank holds digital assets."),
             ("Chief AI Officer", "AI is set to play a role in on-chain monitoring and tokenised asset operations.")],
 "sv_kyc": [("CEO", "AML rule changes keep financial crime high on bank budgets in every major market."),
            ("CTO", "Explainable risk decisions are becoming as important as accurate ones."),
            ("CDO", "Beneficial ownership and payment data quality now sit at the heart of AML compliance."),
            ("Head of Product", "Frequent rule changes make configurability a deciding factor for bank buyers."),
            ("BFSI Practice Head", "Supervisors test whether controls work in practice, and banks want partners who can show it."),
             ("CISO", "Customer identity data is a prime target, and its protection is part of AML compliance."),
             ("Chief AI Officer", "AI in AML is welcomed by banks only when every alert and decision can be explained.")],
 "sv_ai": [("CEO", "Banks are moving from AI pilots to AI they can defend to regulators, and buying accordingly."),
           ("CTO", "Traceability of every AI decision and agent action is becoming a condition of sale to banks."),
           ("CDO", "Data permissions, lineage and bias controls now sit at the centre of AI compliance."),
           ("CISO", "AI agents widen the attack surface inside bank environments."),
           ("Head of Product", "AI compliance features are moving from optional to expected in banking products."),
           ("BFSI Practice Head", "Bank model risk and compliance teams now shape AI buying decisions."),
             ("Chief AI Officer", "AI governance in banks is moving from policy documents to evidence supervisors can test.")],
}
LEADER_VIEW_POST = {
 "hkma-agentic-ai-governance-discussion-paper-material-ai-agent-registry": [
  ("CEO", "The HKMA's proposed registry of material AI agents would give a supervisor direct sight of a bank's agent estate, making agent strategy a matter of regulatory standing."),
  ("CTO", "Placing controls in the agent harness rather than in prompts makes agent architecture, not model choice, the centre of Hong Kong's governance approach."),
  ("CDO", "The registry fields on data reached, dependencies and log locations turn agent data lineage into information a regulator may ask to see."),
  ("CISO", "Know Your Agent for inbound agents and a tested stop mechanism bring agent identity and containment firmly into the security remit."),
  ("Chief AI Officer", "Intent-anchored accountability makes the written purpose and limits of each agent the reference point against which its behaviour will be judged."),
  ("Head of Product", "Agent-enabled products in Hong Kong will be shaped by how clearly their intent, limits and stop points can be defined before launch."),
  ("BFSI Practice Head", "With vendor-provided agents in scope and accountability not diluted by third parties, suppliers' agent capabilities come under the same scrutiny as the bank's own.")],
 "sama-banking-products-services-governance-framework-saudi-banks": [
  ("CEO", "SAMA's framework moves the burden of product discipline from the regulator's desk to the bank's own governance, with executive pay now tied to it."),
  ("CTO", "A single product register, phased launches and early-warning thresholds make product governance in Saudi Arabia a systems capability as much as a policy."),
  ("CDO", "Comparing actual product performance with launch estimates requires product data that is consistent from approval through to monitoring."),
  ("CISO", "Faster product launches without a regulatory notice period place more weight on security and fraud assessment inside the bank's own process."),
  ("Chief AI Officer", "AI-driven products in Saudi Arabia will pass through the same seven pre-launch assessments, making model risk part of standard product governance."),
  ("Head of Product", "Removing the 10-day launch notice shortens time to market for most products, but only as fast as the internal assessments allow."),
  ("BFSI Practice Head", "The framework sets out in detail the lifecycle controls Saudi banks now need, defining the scope of what product governance technology must support.")],
 "bnm-personal-financing-rules-1-january-2027-flat-rate-ban-malaysia": [
  ("CEO", "Malaysia's ban on flat-rate pricing makes the true cost of personal loans visible, changing how lenders compete on price."),
  ("CTO", "Reducing-balance pricing, new early settlement logic and effective-rate disclosure touch every layer of the loan origination and servicing stack."),
  ("CDO", "Tagging the purpose of property-secured top-ups and recording completion of the education module create new data points lenders must hold."),
  ("CISO", "Links between lenders and AKPK to confirm module completion add a new external integration to protect in the lending journey."),
  ("Chief AI Officer", "Credit decisioning models in Malaysia must now work with new tenure limits and a mandatory education step for the largest personal loans."),
  ("Head of Product", "Personal financing products in Malaysia now compete on an effective rate, removing the headline advantage that flat-rate offers once carried."),
  ("BFSI Practice Head", "With hire purchase reforms to follow, Malaysian lenders face a second round of pricing and disclosure change across their vehicle books.")],
 "nydfs-agentic-ai-request-for-information-banks": [
  ("CEO", "New York's regulator now treats AI agents that move customer money as a supervisory priority, which turns agent strategy into a question of regulatory standing as well as growth."),
  ("CTO", "NYDFS's questions on telling agent traffic apart from human traffic place channel and API architecture at the centre of AI oversight."),
  ("CDO", "The focus on stored prompts, training use and consumers' rights to deletion makes agent data handling a matter supervisors will examine directly."),
  ("CISO", "NYDFS's API advisory of 21 December links agentic AI to faster discovery of weak interfaces, so agent enablement and API security are now one risk."),
  ("Chief AI Officer", "Eleven of NYDFS's 26 questions concern agent actions and controls, signalling that evidence of authorisation and reasoning is the new test of AI governance."),
  ("Head of Product", "Agent-enabled products will be judged on how clearly they show customers what they authorised and what the agent did on their behalf."),
  ("BFSI Practice Head", "The questions on agents embedded in vendor products put every technology supplier to New York's banks within the scope of the conversation.")],
 "qatar-open-banking-regulation-qcb-platform-what-banks-need-to-know": [
  ("CEO", "Qatar's choice of a single central bank platform makes open banking an obligation with service standards rather than a commercial option for banks."),
  ("CTO", "The ban on bilateral APIs and credential-based links for in-scope products redirects integration effort in Qatar towards one national platform."),
  ("CDO", "The duty to share five years of account history, and to separate free data from derived data, gives data classification a direct commercial effect."),
  ("CISO", "Moving authentication into the bank's own environment and barring providers from holding credentials reshapes where security responsibility sits."),
  ("Chief AI Officer", "Consented, standardised access to customer data across Qatari institutions creates a cleaner foundation for data-driven and AI services."),
  ("Head of Product", "With consent capped at 12 months and pricing rules set by the regulator, open banking products in Qatar are shaped as much by QCB as by the market."),
  ("BFSI Practice Head", "Qatar now adds a third open banking design to the GCC beside the UAE and Saudi Arabia, each with its own platform and licensing model.")],
 "eu-frtb-market-risk-rules-apply-1-january-2027-multiplier": [
  ("CEO", "The EU's FRTB start keeps trading book capital broadly unchanged for three years, shifting the near-term burden from capital to operations."),
  ("CTO", "Running FRTB and pre-FRTB calculations side by side adds lasting load to market risk platforms until at least the end of 2029."),
  ("CDO", "Dual reporting for banks that use the multiplier makes consistent market and risk data across two frameworks a regulatory necessity."),
  ("CISO", "Parallel calculation engines and reporting flows widen the set of critical risk systems that need protecting and testing."),
  ("Chief AI Officer", "Eased internal model tests give banks a window in which model quality, rather than capital pressure, defines the market risk agenda."),
  ("Head of Product", "Trading and treasury products in the EU keep their current capital footing for now, with the 2029 end of relief as the date that matters."),
  ("BFSI Practice Head", "Divergent EU, UK and US market risk timelines create sustained demand for multi-jurisdiction risk and reporting capability.")],
 "bank-of-england-ai-consortium-report-agentic-ai-failure-mechanisms": [
  ("CEO", "UK supervisors' advisers now frame agentic AI as a question of whether a bank can prove control, which makes the pace of AI adoption a board-level matter."),
  ("CTO", "The report shifts scrutiny from the model to the whole AI system, so prompts, tools, guardrails and integrations all come under governance."),
  ("CDO", "Replayable evidence trails turn AI logging and data lineage into something banks must be able to produce on demand."),
  ("CISO", "Control plane compromise and silent vendor drift place the infrastructure around AI agents squarely within security risk."),
  ("Chief AI Officer", "A shared failure mechanism library gives AI governance a common vocabulary that supervisors and banks are likely to adopt."),
  ("Head of Product", "Agents that act on customers' behalf will be judged by their limits, fallbacks and safe states as much as by their features."),
  ("BFSI Practice Head", "Concentration on a few model and cloud providers puts every AI supplier to banks under closer attention on transparency and switching.")],
 "mas-aml-penalties-six-payment-institutions-singapore-psn01": [
  ("CEO", "MAS's second round of remittance-firm penalties in 18 months shows that AML failures at payment partners are a live reputational risk for the banks that serve them."),
  ("CTO", "Screening and wire-transfer data gaps that ran for years point to systems that did not enforce basic controls by design."),
  ("CDO", "Missing originator information and incomplete customer addresses show that AML outcomes in Singapore depend on data completeness more than on analytics."),
  ("CISO", "Payment flows that pass through firms with weak screening widen the attack surface for financial crime in banks' payment chains."),
  ("Chief AI Officer", "Supervisors are still penalising the absence of basic screening, which sets the baseline any AI-driven monitoring has to clear."),
  ("Head of Product", "Cross-border transfer products in Singapore are being judged on the quality of the payment data they carry, not only on speed and price."),
  ("BFSI Practice Head", "MAS's systematic examination of payment institutions signals sustained demand for evidence that screening and travel-rule controls work.")],
 "what-is-duitnow-malaysia-real-time-payments-explained": [
  ("CEO", "DuitNow has made real-time payments the default in Malaysia, so availability and trust in instant payments now shape a bank's franchise there."),
  ("CTO", "Proxy lookups, near real-time settlement and ISO 20022 data make PayNet connectivity core infrastructure rather than a peripheral channel."),
  ("CDO", "Billions of instant and QR payments create a rich, near real-time data stream on how Malaysian consumers and businesses spend."),
  ("CISO", "The December 2026 transfer cap showed that instant payment rails are where cyber threats and customer impact meet first."),
  ("Chief AI Officer", "Fraud and mule detection on DuitNow has to work within the seconds an instant payment takes, which favours real-time models over batch review."),
  ("Head of Product", "QR, Request and AutoDebit give Malaysian banks building blocks for merchant, billing and cross-border products beyond simple transfers."),
  ("BFSI Practice Head", "DuitNow's regional links to Singapore, Thailand, Indonesia, China and Cambodia, with an India link agreed, extend Malaysian payment programmes across borders.")],
 "ai-powered-cyber-attacks-banks-regulators-us-malaysia-india": [
  ("CEO", "Supervisors in Singapore, the EU, the UAE, the US, Malaysia and India now treat AI-accelerated cyber attacks as a board-level resilience issue rather than a technology matter."),
  ("CTO", "AI tools that find software flaws quickly turn decades of legacy code into a live exposure, which puts patching speed under supervisory scrutiny."),
  ("CDO", "Repeated attacks and temporary service limits show that customer data and the channels around it are now the main target of AI-assisted intrusions."),
  ("CISO", "The time between a weakness being found and being exploited is shrinking from weeks to hours, and regulators are measuring banks against that new pace."),
  ("Chief AI Officer", "AI now sits on both sides of bank security, as the attacker's accelerator and the defender's tool, and both fall within AI governance."),
  ("Head of Product", "Cyber alerts are already translating into transfer caps and paused digital services, so resilience shapes the customer experience directly."),
  ("BFSI Practice Head", "The ECB's focus on third-party reliance and US moves to supervise core processors directly signal closer scrutiny of every firm that runs critical bank services.")],
 "digital-euro-agreement-what-banks-need-to-know": [
  ("CEO", "The digital euro deal turns a long policy debate into a multi-year programme whose holding limit and fee caps will shape deposit and payment economics."),
  ("CTO", "Banks will need to run wallets, onboarding and offline payments on a new Eurosystem rail alongside their existing payment infrastructure."),
  ("CDO", "Privacy by design and the ECB's lack of access to identities leave banks holding the customer data and the AML obligations that come with it."),
  ("CISO", "Offline payments and a new public payment platform add fresh fraud and device security considerations to bank threat models."),
  ("Chief AI Officer", "Centralised fraud detection on the digital euro platform sits alongside banks' own monitoring, raising questions about how the two will work together."),
  ("Head of Product", "Free basic services and capped merchant fees make the digital euro a product banks must distribute but cannot price freely."),
  ("BFSI Practice Head", "A pilot with 36 providers in 2027 and at least 24 months of preparation after an issuance decision define a long delivery window across the euro area.")],
 "australia-at1-phase-out-1-january-2027-what-changes-for-banks": [
  ("CEO", "From 1 January 2027 Australian bank capital rests on equity and Tier 2, which changes how banks plan issuance and talk to investors."),
  ("CTO", "Capital, leverage and large exposure calculations move to new bases, which touches regulatory reporting and risk engines at once."),
  ("CDO", "The March 2027 quarter is the first test of whether capital and reporting data are aligned with APRA's new definitions."),
  ("CISO", "The AT1 change is not a security matter in itself, but it arrives in a period when APRA is also pressing hard on cyber and operational resilience."),
  ("Chief AI Officer", "Capital planning models and their data feeds will need revalidation as AT1 drops out of the Tier 1 calculations they rely on."),
  ("Head of Product", "The end of bank hybrids removes a familiar retail investment product from the Australian market and leaves investors looking for alternatives."),
  ("BFSI Practice Head", "A capital framework without AT1 and a coming three-tier proportionality regime make Australia a reference point for regulators elsewhere.")],
 "hsbc-bars-third-party-ai-agents-what-banks-should-learn": [
  ("CEO", "Large banks are signalling that customer trust and liability now outweigh the convenience of letting outside AI agents act on accounts."),
  ("CTO", "The line banks are drawing runs between agents using customers' credentials and agents using access routes the bank controls, which puts APIs and consent at the centre of agent strategy."),
  ("CDO", "HSBC's concern about customer data feeding unauthorised model training makes data use by AI agents a governance issue as much as a security one."),
  ("CISO", "Credential sharing with AI agents is now treated as a fraud and security risk in its own right, alongside phishing and account takeover."),
  ("Chief AI Officer", "Banks are separating their own AI ambitions from third-party agents, with identity, delegated authority and liability as the open questions."),
  ("Head of Product", "Read-only, permissioned agent access, of the kind Wise has launched, is emerging as the acceptable first step for customer-facing agent features."),
  ("BFSI Practice Head", "Bank positions on AI agents are diverging between outright bans, liability clauses and limited access, and the FCA's agentic payments work will shape where the UK lands.")],
 "uae-cheque-decline-electronic-transfers-uaefts-data": [
  ("CEO", "The first fall in UAE cheque numbers since 2020 marks the start of a long run-off of one of the region's most entrenched payment habits."),
  ("CTO", "Value moving from cheque clearing to UAEFTS and instant payments shifts processing load onto real-time, always-on systems."),
  ("CDO", "Electronic transfers carry far richer data than cheques, which makes UAE payment flows a growing source of insight for banks."),
  ("CISO", "Faster electronic money in the UAE raises the stakes for real-time fraud detection and authorised push payment scams."),
  ("Chief AI Officer", "Rising electronic payment volumes give UAE banks larger, cleaner datasets for AI-based fraud and cash-flow models."),
  ("Head of Product", "Post-dated cheques used as security for rent and credit are the product gap that digital alternatives in the UAE still need to fill."),
  ("BFSI Practice Head", "UAE banks face a multi-year shift in payment operations, from cheque processing towards electronic, instant and data-rich services.")],
 "mas-tokenised-deposits-guide-singapore-what-banks-need-to-know": [
  ("CEO", "Singapore has given tokenised deposits the same legal footing as ordinary deposits, which removes a barrier to turning pilots into products."),
  ("CTO", "MAS's guide makes reconciliation between the ledger and core banking, and a clear authoritative record, a design requirement for any tokenised deposit platform."),
  ("CDO", "Which record prevails when ledger and core disagree is now a disclosure item, putting data lineage between the two in front of customers."),
  ("CISO", "Banks must explain what happens when the technology fails, so ledger resilience and key management become part of the deposit promise."),
  ("Chief AI Officer", "Programmable, account-based deposits in Singapore create a regulated base on which automated and agent-driven payments can later run."),
  ("Head of Product", "The deposit label is now protected in Singapore, so naming and disclosure become part of product design rather than marketing."),
  ("BFSI Practice Head", "MAS's approach applies existing deposit law to new technology, making it a likely reference for other supervisors in Southeast Asia and the Gulf.")],
 "ai-rules-for-banks-2027-tracker-fsb-mas-hkma-eu-fdic": [
  ("CEO", "AI rulebooks across the FSB, Asia, the EU and the US now share a common core, which makes AI governance a cross-border selling point rather than a local cost."),
  ("CTO", "Inventories, materiality ratings and intervention controls are becoming platform features that banks in several jurisdictions will expect as standard."),
  ("CDO", "Data governance sits inside every regime on the tracker, so data lineage for AI systems is turning into regulatory evidence."),
  ("CISO", "Supervisors are treating AI-related cyber risk and AI-enabled attacks as one topic, with the FDIC asking directly about both."),
  ("Chief AI Officer", "Agentic AI is the open question in 2027, with MAS consulting, the HKMA drafting and US examiners already asking how agents can be stopped."),
  ("Head of Product", "AI features sold to banks will increasingly be judged against dated obligations in Singapore and the EU, not only against general principles."),
  ("BFSI Practice Head", "Banks operating across several of these markets face a multi-year AI compliance programme with deadlines from January 2027 to October 2028.")],
 "bnm-rmit-explained-risk-management-in-technology-malaysia": [
  ("CEO", "RMiT makes technology resilience in Malaysia a measurable board-level obligation, with downtime limits and testing cycles that shape client expectations."),
  ("CTO", "Stand-in processing, early-warning mechanisms and the 4-hour downtime limit are turning into hard architecture requirements for Malaysian banks."),
  ("CDO", "Quarterly availability reporting from October 2027 means banks will need clean, auditable data on system performance."),
  ("CISO", "The NCII Code of Practice adds a statutory layer under the Cyber Security Act 2024, including six-hour incident reporting to NC4."),
  ("Chief AI Officer", "RMiT's prior-consultation rule for emerging technology on critical systems brings AI deployments in Malaysian banks under the same gate as public cloud."),
  ("Head of Product", "Kill switches, default limits for new customers and credential reissue after fraud are product features RMiT already expects."),
  ("BFSI Practice Head", "Two revisions in a year and 2027 deadlines put RMiT work high on Malaysian banks' technology agendas.")],
 "apra-2026-bank-stress-test-results-cet1-cyber-scenario": [
  ("CEO", "Australian supervisors now test cyber attacks alongside recessions, which puts operational resilience inside the capital conversation."),
  ("CTO", "A cyber incident at an offshore operation was part of the scenario, showing that group technology dependencies are now stress-tested."),
  ("CDO", "Stress results depend on banks' own models and data, and APRA's feedback will expose gaps in both."),
  ("CISO", "Cyber risk has moved from a separate operational exercise into the scenarios that determine how much capital banks need."),
  ("Chief AI Officer", "Reports that APRA is developing a test for AI-enabled cyber attacks point to AI threats becoming a formal stress-testing input."),
  ("Head of Product", "Repricing products was one of the levers banks modelled to rebuild capital, so pricing flexibility is part of resilience planning."),
  ("BFSI Practice Head", "Australia's major banks face closer review of recovery and exit plans and of stress-testing capability after these results.")],
 "occ-ai-supervisory-framework-generative-agentic-ai-banks": [
  ("CEO", "US bank buyers will now weigh AI products by how much autonomy they hand over, not only by what they promise."),
  ("CTO", "Logging, permissioning and kill-switch capabilities are becoming part of what examiners expect AI platforms to support."),
  ("CDO", "The ability to reconstruct every input, source and tool call behind an AI output is moving to the centre of bank scrutiny."),
  ("CISO", "Broad agent permissions and prompt injection now sit inside the examiner's view of AI resilience."),
  ("Chief AI Officer", "Consequence and reversibility, rather than model sophistication, are becoming the measure banks are judged by."),
  ("Head of Product", "Human-in-the-loop and human-on-the-loop designs are turning into features banks will ask for by name."),
  ("BFSI Practice Head", "Outsourcing AI does not move accountability away from the bank, which raises the bar on what partners must evidence.")],
 "uae-post-quantum-cryptography-banks-cbuae": [
  ("CEO", "Post-quantum readiness has become a supervisory topic in the UAE before any deadline has been set."),
  ("CTO", "Cryptography buried in payment switches, card systems and apps is now in scope for bank-wide transition plans."),
  ("CDO", "Data that must stay confidential for decades is now treated as exposed to future quantum decryption."),
  ("CISO", "A complete cryptographic inventory is becoming the first thing UAE supervisors will expect banks to have."),
  ("Chief AI Officer", "Long-lived AI training data and models share the same long-term encryption exposure as customer records."),
  ("Head of Product", "Crypto-agility is turning from an engineering preference into a product attribute banks look for."),
  ("BFSI Practice Head", "The UAE move signals multi-year transition programmes across Gulf banks, with vendors' quantum-safe roadmaps under the spotlight.")],
 "rba-payments-review-priorities-debit-amex-apple-pay": [
  ("CEO", "Australia's central bank is moving from card pricing to market structure, which reshapes where value sits in payments."),
  ("CTO", "Provisioning both debit networks in wallets and online channels is becoming a technical question with regulatory weight."),
  ("CDO", "Routing, fee and token data are likely to be requested as the RBA builds the evidence for its options."),
  ("CISO", "The RBA's call for post-quantum cryptography extends resilience expectations across terminals, switches and card systems."),
  ("Chief AI Officer", "Agentic commerce payments are now formally on a central bank's assessment list, though not yet its priority list."),
  ("Head of Product", "Wallet access terms and network choice may change, altering the economics behind card and wallet products."),
  ("BFSI Practice Head", "Australian issuers and acquirers face two to three years of regulatory change in cards, wallets and routing.")],
 "malaysia-cyber-alert-rm10000-transfer-cap-what-banks-should-learn": [
  ("CEO", "Channel controls have become a regulatory lever, and that puts service commitments to bank clients in play."),
  ("CTO", "Transaction limits, service windows and cooling-off periods are turning into platform requirements, not bank settings."),
  ("CISO", "A regional alert can now trigger action at bank clients even without a confirmed attack."),
  ("CDO", "Banks will want evidence of what each control did to fraud, complaints and payment volumes."),
  ("Head of Product", "Resilience is moving up bank buyers' priorities in the region."),
  ("Chief AI Officer", "AI-driven attacks are shaping how banks and regulators respond, and how quickly."),
  ("BFSI Practice Head", "Banks will look for partners who understand payment schemes and regulators as well as technology.")],
}

# Checklists: only the public portion (about 30%) is kept here; see checklists_public.py.
from checklists_public import CHECKLISTS, CHECKED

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
 ("🇺🇸", "United States", "Revised model risk guidance (April 2026) and the OCC's supervisory framework for AI (November 2026)", "us-ai-compliance-banks"),
 ("🇦🇪", "UAE", "CBUAE guidance note on consumer protection and responsible use of AI (February 2026)", "uae-cbuae-ai-guidance-banks"),
 ("🇲🇾", "Malaysia", "BNM discussion paper (2025) and feedback statement (November 2026); national AI Governance Bill in consultation", "malaysia-ai-compliance-banks"),
 ("🇸🇬", "Singapore", "MAS Guidelines on AI Risk Management (October 2026, effective October 2027)", "singapore-mas-ai-risk-management"),
 ("🇪🇺", "European Union", "EU AI Act: high-risk rules, including credit scoring, apply from 2 December 2027", "eu-ai-act-compliance-banks"),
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

CHECKLIST_GROUPS = ["AI regulation by market", "AI governance and risk", "Payments, risk and digital assets"]
