"""Render the top-20 prospects + outreach markdown from outreach.json and leads_scored.json.

Usage: python3 tools/render_outreach_md.py <outreach.json> <leads_scored.json> <out.md>
"""
import json
import re
import sys

olist = json.load(open(sys.argv[1]))
leads = json.load(open(sys.argv[2]))


def norm(n):
    return re.sub(r"[^a-z0-9]", "", (n or "").lower().replace("ltd", "").replace("inc", ""))


def short(c):
    c = re.split(r" \((?:per|CB|YC|single|name|role|Burbank|IT Brief|Entrepreneur|Unite|earlier|Product Hunt|who|not)", c)[0]
    return re.split(r"\. (?:A VP|staff@|Company|Verify)", c)[0].strip()


by = {norm(r["Company name"]): r for r in leads}
L = []
w = L.append

w("# TRUMAN: Top 20 prospects, top 10 immediate opportunities, and outreach drafts\n")
w("Prepared 19 Dec 2026. **Every message below is a draft. Nothing has been sent.** Review, personalise further, and send only from your own accounts.\n")
w("## How these 20 were picked (and why the order differs from the raw score)\n")
w("The spreadsheet ranks by the 100-point score. I re-ranked the top 20 by adding two things the score underweights for a new, remote studio: "
  "**(1) how winnable the deal is** (US municipal RFPs that need local registration or insurance dropped; anonymous Upwork clients dropped below named founders), and "
  "**(2) whether a named decision-maker exists**. Scores were assigned from search results only (company sites couldn't be opened from this session). **[Likely]** they're directionally right; **verify each signal on the live site before sending.**\n")
w("**Before any send, check three things:** (a) the signal is still live (job still open, RFP still accepting), (b) the person's name and title on LinkedIn, (c) one fact from their own website you can add to the opener.\n")

w("## Top 20 at a glance\n")
w("| # | Lead ID | Company | Contact | Country | Score | Offer | Est. value |")
w("|---|---|---|---|---|---|---|---|")
for o in olist:
    r = by.get(norm(o["company"]), {})
    w(f"| {o['rank']} | {r.get('Lead ID','')} | {o['company']} | {short(o['contact'])} | {r.get('Country','')} | {r.get('Lead score','')} | {r.get('Proposed offer','')} | ${o['deal_value']:,} |")
w("")
tot = sum(o["deal_value"] for o in olist[:10])
w(f"Top-10 estimated deal value: **${tot:,}**. Top-20: **${sum(o['deal_value'] for o in olist):,}**. **[Guessing]**: these are list-price estimates. Expect to close a small fraction of them.\n")

w("## Top 10 immediate outreach opportunities: briefs\n")
for o in olist[:10]:
    r = by.get(norm(o["company"]), {})
    w(f"### {o['rank']}. {o['company']}  ({r.get('Lead ID','')}, score {r.get('Lead score','')}, {r.get('Priority','')})\n")
    w(f"- **Why this company?** {o['why_company']}")
    w(f"- **Why now?** {o['why_now']}")
    w(f"- **What should we sell?** {o['sell']}")
    w(f"- **Who should we contact?** {o['contact']}")
    w(f"- **How should we approach them?** {o['approach']} Channel: {o['channel']}")
    w(f"- **Estimated deal value:** ${o['deal_value']:,} (first engagement, list price; **[Guessing]**)")
    w(f"- **Immediate next action:** {o['next_action']}")
    w(f"- **Evidence:** {r.get('Evidence URL','')} (signal date {r.get('Buying signal date','') or 'not visible'})")
    w(f"- **Score breakdown:** {r.get('Score breakdown','')}\n")

w("### Why the hot lead scored 85+\n")
r = by.get(norm("Wiki Education"), {})
w(f"**Wiki Education ({r.get('Lead score','')})**: intent is maximal because it's a published RFP actively asking for a rebranding partner (30/30). Budget is stated at $80–100k in O'Dwyer's summary (20/20). Fit is strong: brand identity and creative direction is a core TRUMAN service, with web rollout likely to follow. A contact is named (Colleen McCoy, Communications and Outreach Manager) and there's an optional preliminary call (high access). The deadline is 15 Jan 2027 (timing). Caveats: the budget figure comes from a trade-press summary and the full RFP is paywalled, and a branding RFP will attract agencies with deep case studies. That is TRUMAN's main competitive risk.\n")
w("No other lead reached 85. That's honest: most signals are inferred (funding, hiring), not explicit requests for an agency.\n")

w("## Outreach packs: all 20\n")
w("Each pack has a cold email, a LinkedIn connection request (under 300 characters), a LinkedIn DM, two follow-ups and a short discovery-call pitch. Suggested cadence: Day 0 email → Day 2 LinkedIn connect → Day 4 follow-up 1 → Day 9 follow-up 2. **Over the holiday, hold the follow-ups until 4–5 Jan.**\n")
for o in olist:
    r = by.get(norm(o["company"]), {})
    w(f"### {o['rank']}. {o['company']}  ({r.get('Lead ID','')})\n")
    w(f"**To:** {o['contact']}  \n**Channel:** {o['channel']}\n")
    w(f"**Personalised opening line:** {o['opener']}\n")
    w(f"**Cold email**: Subject: *{o['subject']}*\n")
    w("```text\n" + o["email"] + "\n```\n")
    w("**LinkedIn connection request**\n")
    w("```text\n" + o["li_connect"] + "\n```\n")
    w("**LinkedIn DM (after they accept)**\n")
    w("```text\n" + o["li_dm"] + "\n```\n")
    w("**Follow-up 1 (Day 4, adds one useful idea)**\n")
    w("```text\n" + o["followup1"] + "\n```\n")
    w("**Follow-up 2 (Day 9, closes the loop)**\n")
    w("```text\n" + o["followup2"] + "\n```\n")
    w(f"**Discovery-call pitch (30 seconds):** {o['call_pitch']}\n")

w("## Reusable templates\n")
w("### Warm network message (former colleagues, contacts at brands/agencies)\n")
w("Check employment contracts for non-solicit clauses before contacting anyone connected to a current or former employer.\n")
w("```text\nHi [Name],\n\nIt's been a while. I hope [specific thing you know about them] is going well.\n\nQuick news: I've started TRUMAN, a small product, design and growth studio. We build websites and products and run the paid media behind them. I'm looking for the first few teams to work with and I'd rather start with people I know.\n\nIf you or anyone you know is wrestling with paid acquisition, a website that doesn't convert, or a product that needs building, I'd be grateful for an intro. No pressure at all.\n\nTufayel\n```\n")
w("### White-label agency cold email (generic, personalise the first line)\n")
w("```text\nSubject: Extra build capacity for [Agency]\n\nHi [Name],\n\n[One specific line: a recent project, a job post, a new service they launched.]\n\nTRUMAN is a white-label design, build and automation partner for agencies. We deliver WordPress, Webflow, Shopify and Next.js builds, UI design and automations under your brand, with an NDA and a written non-solicit. Fixed quotes within 48 hours.\n\nWould you be open to a small paid test project on your next brief?\n\nTufayel Hossain\nFounder, TRUMAN\n```\n")

open(sys.argv[3], "w").write("\n".join(L))
print("written", sys.argv[3])
