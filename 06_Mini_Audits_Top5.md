# TRUMAN: five mini-audits / solution proposals

Each one is built to be sent *after* a prospect replies, or attached as a one-pager to a follow-up. It shows we did the thinking before asking for a meeting.

**Honest limits.** I couldn't open any of these companies' websites, ad libraries or apps: this session's network blocks them. Every point below comes from public news and job listings found through search, and is marked as a fact (with source) or a hypothesis. **Before sending, spend 15 minutes on each live site and Meta Ad Library page and replace or confirm the hypotheses.** A wrong observation in an audit does more damage than no audit at all.

Prices are recommendations pending founder approval. No outcome is guaranteed.

---

## 1. Citizens of Soil: US launch test plan (one-pager)

**Facts (sources: Dealroom 9 Dec 2026; Retail Times; BusinessCloud)**
- Raised about £3M (one outlet says €3.5M), partly to fund a US launch through its own DTC channel, starting with subscriptions (the Olive Oil Club).
- More than half of its historical organic website traffic has come from the US (company statement in coverage).
- Previous £1.8M seed in 2025; revenue reported as more than doubling.

**What we'd check first (hypotheses to verify on the live site)**
1. Does the site detect US visitors and show USD prices, US shipping times and a US-specific subscription offer? If US visitors land on a UK-first store, the paid test measures the wrong thing.
2. Does the subscription page sell the *club* (story, farmers, delivery cadence, cancel anytime) rather than a product grid? Subscription pages convert on reassurance.
3. Tracking: are Meta Conversions API and GA4 configured with separate US and UK conversion events and currency?
4. Meta Ad Library: is the brand already running US-targeted ads? If so, what angles are they testing?

**Proposed 30-day US launch test**
| Week | Work | Output |
|---|---|---|
| 1 | US landing page for the Olive Oil Club (USD, US shipping, US proof); tracking split by market | Live page, conversion events verified |
| 2–4 | Paid test on Meta (+ Google branded/competitor search) with 3 creative angles: provenance/regenerative farming, taste/chef use, gifting | Weekly readout: CPA, trial-to-subscription, 30-day retention proxy |
| 4 | Stop/scale decision memo | Recommended budget and channel mix for Q2 |

**Stop-or-scale rules (set them before spend starts):** agree a maximum cost per new subscriber based on expected subscription lifetime. Scale angles below it, cut angles above it after a fixed spend threshold per angle.

**Engagement:** Startup Growth Sprint, $12,000–$15,000 + ad spend (billed direct to their ad accounts). Upsell: Fractional Growth Team from month 2.

**Verify before sending:** current site US experience; whether they already have a US agency; Sarah Vachon's title on LinkedIn.

---

## 2. adyn: first-90-days paid acquisition plan

**Facts (source: YC job listing for Performance Marketer; YC company page; CB Insights)**
- 7-person company; the Performance Marketer role is explicitly its **first** performance marketing hire, covering paid acquisition and retention across channels.
- Product sold direct to consumers: the "Birth Control Test". Founder: Dr. Elizabeth Ruzzo.
- Seed funding from Lux Capital and M13 (2021, per agent research; verify the current funding position).

**What we'd check first (hypotheses)**
1. **Ad policy risk.** Reproductive and sexual health is a restricted category on major ad platforms. **[Likely]**, so verify Meta's and Google's current health and prescription policies. Disapprovals and limited targeting can stall a first hire for weeks.
2. **Conversion path.** Is purchase direct on the site, or via a clinician consult step? Each extra step needs its own conversion event, or the platforms optimise for the wrong action.
3. **Search demand.** Branded vs non-branded search volume for "birth control test" / "which birth control is right for me" style queries. This tells us whether Google can carry the first test.

**Proposed 90 days**
| Phase | Focus | Deliverables |
|---|---|---|
| Days 1–14 | Foundations | Tracking audit and fix (GA4, platform conversion APIs, consent), policy-safe creative and landing variants, account structure |
| Days 15–60 | Channel tests | Google Search (intent-led) + Meta (education-led creative) + 1 test channel (e.g. Reddit or podcasts). Fixed budgets per channel with stop rules |
| Days 61–90 | Scale + handover | Scale the winning channel, write the playbook, build a dashboard, hand over to the new hire |

**Engagement:** start with a Paid Media & Growth Audit ($2,500, 7–10 days), credited toward a Fractional Growth Team ($6,000–$9,000/mo, 3-month minimum).

**Verify before sending:** that the role is still open; the current product and price on adyn.com; whether health-data marketing restrictions (e.g. US state health-privacy laws) affect tracking. **[Guessing]**: get legal input; don't advise on it ourselves.

---

## 3. Wiki Education: rebrand proposal outline

**Facts (sources: O'Dwyer's, 15 Dec 2026; wikiedu.org staff page; Wiki Education 2027–2029 General Support Fund proposal on Meta-Wiki)**
- Seeking a rebranding partner as it moves beyond its traditional higher-education focus toward a broader, scalable model of learning and sustained engagement.
- Proposals due 15 Jan 2027 (year inferred from the posting date), submitted as a PDF by email. An optional preliminary call is offered.
- Budget $80k–$100k per O'Dwyer's summary (confirm in the full RFP). Contact: Colleen McCoy, Communications and Outreach Manager.

**Proposal structure we'd submit**
1. **Understanding**: their shift from classroom programmes to broader learning, in their own words from the RFP and the GSF proposal.
2. **Approach (4 phases, ~16 weeks)**
   - Discovery (3 weeks): stakeholder interviews (staff, instructors, student editors, Wikimedia partners, funders), brand audit, audience map.
   - Strategy (3 weeks): brand architecture (one brand or a family of programmes?), positioning, naming review if needed, messaging framework.
   - Identity (6 weeks): logo system, typography, colour, illustration/photo direction, motion basics, accessibility checks.
   - Rollout (4 weeks): guidelines, templates (slides, social, reports), website design system and key page designs. Full web build can be a separate phase.
3. **Team & way of working**: founder-led, senior team; a weekly check-in plus async updates. Time zones: Dhaka is ~13–14 hours ahead of US Pacific, so propose a fixed early-morning PT / evening Dhaka slot.
4. **Budget**: fit within the stated range, with phase-by-phase pricing so they can stop after strategy if they need to.
5. **Relevant work**: the weak spot. Show the best brand work you have, and be explicit about what was done at TRUMAN vs in previous roles.

**Risks to manage honestly:** a branding RFP from a US nonprofit tends to attract US agencies with nonprofit case studies. **[Likely]** Our edge is senior attention, a clear process and price flexibility within budget.

**Verify before sending:** full RFP terms (eligibility, insurance, IP, payment), and the evaluation criteria.

---

## 4. Block LLP: AI automation opportunity map for a PI firm

**Facts (sources: Workable listing "AI Implementation Specialist", Built In LA, Burbank Chamber, Cornell LII profile)**
- Burbank personal injury firm, described as rapidly growing. Co-founders Alex Safarian (managing partner) and Ryan Block.
- Posted (June 2026) for one AI Implementation Specialist ($70–90k) to build department-specific AI assistants across intake, litigation, HR and finance, with Zapier/Make experience. A later "AI Developer" listing was also seen.

**Opportunity map (ranked by payback vs effort; hypotheses to validate on a call)**
| # | Workflow | What the automation does | Effort | Why it pays back |
|---|---|---|---|---|
| 1 | New-enquiry intake | Answers web/phone-form enquiries 24/7, asks screening questions, logs to case management, alerts intake staff, drafts follow-up for approval | Medium | Faster response to new enquiries means fewer lost cases |
| 2 | Medical records requests | Generates and tracks records requests, chases providers on schedule | Medium | Removes a repetitive paralegal task |
| 3 | Client status updates | Sends plain-English case status updates from case data, so fewer "what's happening?" calls | Low | Saves staff time; better client experience |
| 4 | Document intake & classification | Extracts key fields from uploaded documents into the case file | Medium | Less manual data entry |
| 5 | HR onboarding | Checklists, document collection, account requests | Low | Quick win for ops |
| 6 | Finance reporting | Weekly case pipeline and settlement reports from existing systems | Low–Medium | Partner visibility |

**Proposed first sprint (4–6 weeks): intake assistant**
- Map the current intake process and response times.
- Build the assistant in their existing stack (case management system + Zapier/Make + an LLM). Every client-facing message gets human approval at first.
- Measure response time to new enquiries and the share of enquiries qualified within one business day, before and after.
- Handover documentation for their eventual hire.

**Guardrails to state up front:** client data stays within approved systems; no legal advice generated without attorney review; compliance with California bar guidance on AI use. **[Guessing]** on the specifics: the firm's counsel decides.

**Engagement:** AI Automation Sprint, $12,000–$20,000 (start with a $2,000 Automation Audit, credited).

**Verify before sending:** that the role/initiative is still active (the signal is from June); which case management system they use; the firm's website and team page.

---

## 5. telli: interim growth + design pod proposal

**Facts (sources: YC job listings; Built In; TechCrunch via agent research)**
- Berlin AI voice-agent startup for B2C companies (lead qualification and conversion calls). YC-backed; ~17 employees per Built In; co-founders Finn zur Mühlen (CEO), Philipp (COO), Seb (CTO).
- Hiring a **Founding Growth Marketer** (described as the first marketing hire, owning inbound across organic and paid) and a **Founding Designer**.
- Funding: $3.6M pre-seed reported (Cherry Ventures + YC). A larger seed is mentioned in one source; unverified.

**What we'd check first (hypotheses)**
1. Does telli.com have use-case pages (e.g. lead qualification, appointment booking, reactivation) with their own proof and CTA, or one generic homepage?
2. Is there a demo-booking flow with tracked conversion events tied to the CRM?
3. Are customer logos and case studies used? B2C enterprise buyers need peer proof.

**Proposed 3-month pod**
| Month | Growth | Design |
|---|---|---|
| 1 | Tracking + CRM attribution; 3 use-case landing pages; paid search on high-intent terms | Landing page and case-study templates; component library for marketing pages |
| 2 | LinkedIn ads to target accounts; outbound support assets; first case studies live | Sales deck and one-pagers; product marketing visuals |
| 3 | Scale the winning use case; write the inbound playbook; hand over | Design system handover to the founding designer |

**Engagement:** Fractional Growth Team with design included, $8,000–$12,000/mo, 3-month minimum. Ad spend separate.

**Verify before sending:** whether the roles are on-site-only (some listings say Berlin 5 days/week, which suggests they value in-person work; be ready for that objection); current site structure; recent funding.
