# TRUMAN website: sales-readiness and conversion checklist

## LIVE AUDIT RESULTS (19 Dec 2026, ~9:30 AM BST)

**The uncomfortable answer: don't send cold outreach that links to truman.tufayelhossain.com until five things are fixed.** In its current state the site would cost you the deals the outreach creates. Everything below was checked on the live HTML and a mobile render (iPhone 13 emulation). **[Certain]** unless marked otherwise.

### 🔴 Found: deal-killers on the TRUMAN site
| # | Finding | Evidence | Fix (time) |
|---|---|---|---|
| A | **The contact email is a placeholder: `hello@truman.example`.** The `.example` domain can't receive mail, so the footer "Email" link and probably "Send a brief" go nowhere | `mailto:hello@truman.example` in the page source | Set up `hello@` on a real domain and replace every mailto (15 min + domain setup) |
| B | **The "Truman-made work" gallery and "the Truman team" are 28 random stock photos from picsum.photos** (a placeholder image service). Anyone who looks closely sees filler, not work | 28 `picsum.photos/seed/truman-N` image URLs | Remove the gallery until you have real work, or replace it with 2–3 honest proof pieces (see bottom of this file). Show the founder's real photo (1–2 h) |
| C | **LinkedIn, Instagram, Privacy Policy and Terms links are dead (`href="#"`)** | 4 links with `href="#"` | Link the real LinkedIn (`linkedin.com/in/tufayel-hossain`, which the portfolio already uses); publish privacy + terms or remove them (30 min) |
| D | **No booking link and no form. The only working contact is WhatsApp to a +880 number.** For US/UK/EU founders, WhatsApp-only reads as a freelancer, not a studio | `wa.me/8801603480838` is the only live contact | Add your existing Calendly (`calendly.com/tufayelhossain20/30min`, already on the portfolio) as the primary CTA. Keep WhatsApp as an option for Gulf/South Asia (15 min) |
| E | **No founder and no credentials anywhere on TRUMAN.** No name, no $5.2M / 111-brand track record, no link to the portfolio. That credibility exists, on tufayelhossain.com, and the TRUMAN site doesn't use it | Page text has no founder name or metric | Add a founder block: photo, name, "Before TRUMAN: 111 brands, $5.2M+ in managed spend at Eskimi/Roigen", link to the portfolio (1 h). Check employer confidentiality first |

### 🟠 Found: high-impact issues
| # | Finding | Fix |
|---|---|---|
| F | **The positioning leads with engineering, and growth comes last.** Services run product strategy → brand → UX → dev → AI → *growth & performance (6th)*. Your strongest proof is paid media. The portfolio says "Truman is all of it under one roof: strategy, media, creative, tracking, reporting", which contradicts the TRUMAN site's product-studio framing | Pick one story. Recommended: "We build the product and the engine that sells it": growth first, build second |
| G | **No analytics on TRUMAN** (no GA4/GTM/Clarity), so you can't see whether outreach recipients visit. The portfolio already has GA4 + Clarity | Copy the portfolio's GA4 + Clarity tags; add events on WhatsApp/booking/email clicks |
| H | **No Open Graph tags, no canonical, no sitemap (404)**, so links shared on LinkedIn/email show no preview image or title | Add OG title/description/image, canonical, and `sitemap.xml`; submit to Google Search Console |
| I | **Decorative claims that read as fake if someone looks closely:** the terminal block shows "tests passed 48/48", "accessibility AA", "next call ..... thursday" | Fine as a style device, but avoid anything that looks like a fabricated result |
| J | **The name collides in search** ("Truman" means Harry Truman, The Truman Show…) and the site isn't indexed for the brand + founder | Title tag: "TRUMAN by Tufayel Hossain: Product & Growth Studio"; get indexed |

### ✅ Found: what's working
- Pricing is visible and clear ("from $6k / month", "from $12k / project"); the two ways to work ("Launch" / "Grow") make sense.
- Mobile layout: no horizontal scroll at 390px. The page loaded in ~1.7s in emulation (a rough read, not a Core Web Vitals measurement).
- The copy is distinctive and human ("Scope before spend", "Plain talk, every week").
- The portfolio (tufayelhossain.com) is in far better shape: canonical, OG tags, GA4 + Clarity, Calendly, real LinkedIn/GitHub links, 6 blog posts and the "111 brands, $5.2M+" credential.

### ⚠️ Portfolio caution
tufayelhossain.com has a **"Brands & clients"** section and lists Eskimi/Roigen roles. **[Likely]** fine as personal experience, but make sure brand names you worked on as an employee are allowed to be shown, and are never presented as *TRUMAN's* clients.

### Recommended immediate sequence (about half a day)
1. Fix A (email) and D (booking): nobody can contact you properly today.
2. Remove the picsum gallery (B) and add the founder block (E).
3. Fix the dead links (C), add analytics (G) and OG/sitemap (H).
4. Only then start sending the outreach in file 05. Until the fixes are live, link to tufayelhossain.com instead of the TRUMAN site.

---

## Original checklist (still valid for the remaining items)

The items below were written before the live audit. Items 1–10 are now largely answered by the table above.

---

## 🔴 Urgent blockers (fix before any outreach)

| # | Check | How to test | Why it blocks a sale |
|---|---|---|---|
| 1 | **Site is indexable and findable** | Search `site:truman.tufayelhossain.com` on Google. Check for `noindex` in page source and robots.txt. Submit to Google Search Console + Bing Webmaster. | Every cold prospect Googles you. Today they find nothing. **[Certain]** on search results. |
| 2 | **Contact form actually delivers** | Submit a test from mobile and desktop to an inbox you don't own. Check spam. | A dead form silently kills inbound deals. |
| 3 | **A booking link (Cal.com / Calendly) above the fold and in the nav** | Click it on mobile. Is there a 20-min "intro call" event type with buffer times and the time zones set? | Founders want to book, not fill a form. |
| 4 | **A real business email on a custom domain** (e.g. hello@…) | Send to it, check reply-from. Set up SPF/DKIM/DMARC. | Gmail addresses and failed auth land outreach in spam. |
| 5 | **Proof exists on the page**: at least 2 case studies or "selected work" | If there are none: publish 2 honest proof pieces this week (see below). | No proof means a $12k ask with no evidence. |
| 6 | **Founder credential stated correctly** | Read the about/hero copy. Does it say "our clients" for employer work? | Misattributing employer clients is a legal and trust risk. Use "Before TRUMAN, I managed ~$5.2M in paid media at…" |
| 7 | **Placeholder content removed** | Search the page for "lorem", "client name", "testimonial here", dummy logos. | One placeholder makes the whole page look fake. |
| 8 | **Social links resolve to active profiles** | Click every icon. Dead or empty profiles are worse than none. | Prospects check LinkedIn next. |
| 9 | **Mobile works**: no horizontal scroll, tap targets fine, form usable | Open on a phone. Run PageSpeed Insights (mobile). | Most cold-email clicks happen on phones. **[Likely]** |
| 10 | **Founder LinkedIn matches the site** | Headline names TRUMAN, links to the site, featured section shows offers. | It's the second thing every prospect checks. |

## 🟠 High-impact improvements (this week)

11. **One-sentence positioning in the hero.** Replace a service list with an outcome. Suggested: *"Product, design and growth under one roof: we build what you sell and the engine that sells it."* Name 2–3 lead offers right under it.
12. **Productized offer cards with "from" prices** (see `02_Productized_Offers.md`). Showing "Audit from $2,500" filters out non-buyers and makes the first step easy. Founder approval needed.
13. **A "How we work" section:** discovery → fixed quote → sprint → handover. Explain the time-zone coverage (UAE/SG same-day, UK morning overlap, US async + early calls).
14. **Risk reversal language** without guarantees: "Fixed price. Fixed scope. Pilot fees credited." **Never promise results.**
15. **Founder section with photo, name, 3 credential bullets, LinkedIn link.** Studios this small sell the founder.
16. **Case study template** for each proof piece: challenge → approach → what shipped → measurable result (only real numbers, with permission) → screenshot.
17. **Analytics:** GA4 or Plausible + conversion events on form submit and booking click. Without these you can't measure outreach-to-site conversion.
18. **Open Graph / meta tags** so links in LinkedIn/email previews show a title, description and image.
19. **Page speed:** aim for LCP < 2.5s on mobile (Google's "good" threshold; **[Likely]**, verify in the current Core Web Vitals docs).
20. **Legal basics:** privacy policy, terms, company/trading entity, location. Agencies and procurement teams check these.

## 🟢 Optional / later

21. Blog or "teardowns" section (publish the mini-audits anonymized, with permission or for public sites only).
22. A Clutch / GoodFirms / DesignRush profile. Reviews come later; the listing adds findability now.
23. A separate `/partners` page for white-label agencies (NDA, non-solicit, process, rates).
24. Case-study videos (Loom walkthroughs).
25. A clearer brand: pair "TRUMAN" with a descriptor everywhere to avoid search collisions.

---

## How to create honest proof this week (if there are no client case studies yet)
1. **Founder track record page:** anonymized results from your previous roles ("Managed ~$X/month across N markets for an AdTech platform; built Y reporting system"). Only if your contracts allow it, and **clearly labelled as founder experience, not TRUMAN client work.**
2. **Two public teardowns:** pick two of the top-5 prospects and publish a short CRO/paid-media teardown of their *public* site and ads. Send it to them first as the outreach hook.
3. **One owned build:** a small product, tool or template you shipped (e.g. a free "Meta Ads audit checklist" or a calculator). It shows build capability.
4. **First 1–2 discounted pilots, in exchange for a written testimonial and case-study permission.** Founder decision.
