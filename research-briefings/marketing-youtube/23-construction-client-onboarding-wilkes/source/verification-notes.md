# Verification notes — video 23 / Greg Wilkes client onboarding

Verification date: **2026-12-31**. These notes record what was checked outside the video. “Verified” means existence and page substance were checked; it does not mean vendor performance claims were audited. External verification pages were used for research and are not copied into `source/` unless explicitly noted.

## Catalog cross-reference

Catalog checked: `tools-skills/catalog/tools.json`, **3,861 entries**.

- `buildertrend`: no direct entry.
- `costtracker`, `cost tracker`: no direct entry.
- `develop coaching`, `develop mastermind`: no direct entry.
- `slack`: no entry for the Slack product itself. Closest direct adjacent hit: `korotovsky-slack-mcp-server` (Slack MCP server). Other “slack” hits merely mention Slack in descriptions/use-cases.
- `whatsapp`: no entry for WhatsApp/WhatsApp Business itself. Only incidental mention inside `enescingoz-awesome-n8n-templates`.
- Relevant catalog alternatives not named in the video: `opf-openproject`, `openconstruction-erp`, `asana`.

## First-party funnel and transcript checks

### Official transcript / podcast page

URL: `https://develop-coaching.com/stop-losing-clients-after-the-sale-transcript/`

- HTTP 200 when fetched; local response body length observed: 115,555 bytes.
- Title: “Stop Losing Clients After the Sale - Transcript - Develop Coaching”.
- The text is nearly identical to the video audio, confirming that the video is a talking-head/podcast-style repost of this material.
- Used only as a correction cross-check. Differences found:
  - official page “nailed the process” vs YouTube caption “now got the process” — correction adopted;
  - official page “control interest rates” vs YouTube caption “control low rates” — correction adopted;
  - official page “costs over variation orders” vs YouTube caption “cost over variation orders” — caption wording marked awkward/compressed;
  - official page “put them in ease” vs YouTube caption “put them at ease” — YouTube caption judged idiomatic and retained.

### Scale Session / VSL application funnel

Description URL checked: `https://develop-coaching.com/vsl/?utm_source=youtube&utm_medium=organic&utm_campaign=vsl&utm_content=k_U_uP7Oqik#apply`

- HTTP 200; local response body length observed: 122,027 bytes.
- Current browser title: “Builders: better jobs, more profit | Develop Coaching”. Visible hero positioning is for UK builders turning over £750k–£5m and promises “more profit, win better jobs and get their evenings back, without taking on more work.” The earlier/stale “90 days — guaranteed” formulation was **not** present in the current HTML text.
- Instructs visitors to watch a 19-minute video and answer “5 quick questions.” The visible form sequence is:
  1. “Where does most of your work come from right now?”
  2. “What best describes your business?”
  3. “What did the business turn over in the last 12 months?” with bands under £750k, £750k–£1.5m, £1.5m–£3m, £3m–£5m and over £5m
  4. “Which sounds most like you?” with answers ranging from “Give me a clear plan and I'll put the work in” to done-for-me, fast-results/no-change and unsure
  5. “Last one. Where do we reach you?” — first name, last name, business name, email and mobile
- Application consent text says applying means Develop Coaching can call, text or email about the application and that some details are shared with Meta. This is inbound consent language; it does not prove or authorize cold outreach.
- The 15-minute call is framed as a fit check. If the company is not a fit, the page says they will point the applicant to free training; if it is a fit, they book a second call.
- FAQ text says the price is not on the VSL page and the exact figure is shown on the second call. This conflicts/segments awkwardly with the separate Mastermind page's published £15,000/£18,000 prices.
- FAQ text also mentions a paid 30-day “love it or leave it” option, with cost discussed on the call.
- The VSL page says membership covers coaching, all six software tools and three live events per year. It lists standalone monthly prices: Architect Attractor £275, CostTracker Pro £247, FlowBuild £197, Jarvis £297, SiteSafe Pro £175, and “Momentum Builder” as members-only. Those five numeric prices sum to £1,191/month before considering the members-only product. The page says these are UK list prices per month from the software page, November 2026, “No VAT to add.”
- Naming conflict: the VSL page lists “Momentum Builder,” while the homepage, Mastermind page and software page list “Muster” instead. Treat this as a current funnel/product-name inconsistency or possible rebrand artifact.
- VSL social proof includes 24 member video tiles, “300+ builders scaled,” “Rated 5.0 on Google,” member turnover stories and repeated qualifiers that members' words are self-reported and individual results vary. These are funnel claims, not audited evidence.

### Develop Coaching homepage / social proof surface

URL: `https://develop-coaching.com/`

- HTTP 200; local response body length observed: 231,072 bytes.
- Positions Develop Coaching for established UK and Australian builders, generally £750k–£5m, and headlines “Grow a £1M–£5M+ construction company.”
- Homepage says the coaching includes six pieces of software free for members: CostTracker Pro, FlowBuild, Architect Attractor, SiteSafe Pro, Muster and Jarvis.
- Visible homepage lead magnets/entry points: free Scale Session, 24 free builder tools, up to 10 local approved residential planning jobs every Monday free for 3 months, free Five Pillars training hub, and a free ebook download of *Building Your Future*.
- Homepage says the Develop Mastermind is a minimum 12-month programme, paid monthly or annually, with a bespoke plan, first-90-day wins, Right Next Thing implementation, P&L monitoring/review and ongoing accountability.
- Homepage proof/authority claims include Greg's #1 Amazon bestseller and SME News UK Enterprise Awards “Best Construction Training Company 2024.” It also makes outcome-oriented work/life claims such as earning over £150k+ per year and working only four days per week; these are marketing claims, not independently verified results.
- The earlier noted “4.9 Google Rating” was not found in the current homepage text during recheck. The VSL page instead says “Rated 5.0 on Google”; treat exact rating/schema as dynamic and company-controlled unless checked on Google directly.
- Current navigation exposes coaching, software, free tools, Five Pillars, client wins, About Greg and contact surfaces.

### Additional first-party free layers checked

- `https://tools.develop-coaching.com/` — HTTP 200, 76,309 bytes. Public “Free tools for UK builders” page lists 24 tools including margin check, quote checker, contract reading guide, 2026 UK Cost Guide, FIRE calculator, Builder Freedom calculator, true day rate, cash-flow squeeze, stage payment planner, hidden site costs, late-payment chaser, hiring affordability, job post-mortem, scale scorecard, CIS/subbie risk, payment notice deadlines, price-rise letter, review request, RAMS voice note, snagging photos, enquiry qualifier, variation voice note, website trust check and tender answer polisher. The page explicitly says the visitor sees the result before being asked for email; email/turnover band are used for the full report.
- `https://leads.develop-coaching.com/free-monday-jobs` — HTTP 200, 12,804 bytes. Architect Attractor lead magnet: up to 10 approved local planning jobs at 7am UK time every Monday for 3 months, within 10 miles, £50k+ extensions/lofts/new builds. Requires UK postcode, UK mobile starting 07 for SMS code, email and turnover band. Says one email every Monday for 3 months, unsubscribe any time, no card needed.
- `https://develop-coaching.com/5-pillars-free-trainings/` — HTTP 200, 98,155 bytes. Free resource hub organized around Plan, Attract, Convert, Deliver and Scale, linking to the Mastermind.
- `https://develop-coaching.com/download-book/` — HTTP 200, 80,022 bytes. Free ebook download page for *Building Your Future*; the visible static text is thin because the download experience appears dynamic.
- `https://develop-coaching.com/schedule-a-call/` — HTTP 200, 181,293 bytes. Alternate Scale Session page uses stronger marketing language: “fastest way to grow your business correctly,” review of marketing/sales/operations systems, next-90-day possibilities, #1 bottleneck and a free three-step action plan; it positions scaling from/about £1m–£5m+, a slightly different entry band from the £750k–£5m positioning elsewhere.

### Develop Mastermind current offer

URL: `https://develop-coaching.com/courses/mastermind-course/`

- HTTP 200; local response body length observed: 155,298 bytes.
- Current page positions the program for builders around £750k–£5m turnover.
- Exclusions stated on the page: not for sole traders without teams, start-ups with no trading history, people seeking a silver bullet, or companies selling services to builders.
- Minimum term visible: 12 months.
- Current investment visible: **£15,000 paid in full or £18,000 annually by instalments**.
- Page says six software products are included: CostTracker Pro, FlowBuild, Architect Attractor, SiteSafe Pro, Muster and Jarvis.
- Page also advertises live events, bespoke planning, accountability, training/templates and a private builder community.
- Member stories and large growth examples are company-controlled funnel proof unless independently verified; the briefing treats them as claims, not facts.

### Software pricing surface

URLs checked:

- `https://develop-coaching.com/software/` — HTTP 200, 64,673 bytes.
- `https://develop-coaching.com/software/costtracker-pro/` — HTTP 200, 34,630 bytes.

Verified substance:

- Software page says all six products are free for Develop Coaching members and self-serve signup is available otherwise: no setup fees, free onboarding/data migration, monthly or annual billing, UK/Australia region selection, per-business pricing rather than per-seat pricing.
- Product list on software page: CostTracker Pro, FlowBuild, Architect Attractor, SiteSafe Pro, Muster and Jarvis; AI Takeoff add-on coming soon.
- CostTracker Pro capabilities checked: unlimited users across roles (admin/project manager/team/subcontractor/worker/architect/client), shareable Gantt programme, RFI workflow with architect access, daily site logs/GPS check-in, progress billing, Xero/QuickBooks connection, client e-sign variations, meeting-note filing, ChatGPT/Claude connection, public API and a Buildertrend migration wizard.
- CostTracker page advertises AI Takeoff as a coming-soon +£50/month add-on for 150 sheets/month.
- Bundle/entry pricing text visible: single products plus Projects & Ops and Marketing Lite start at £1/A$1 for the first 30 days; other bundles carry a 30-day money-back guarantee. Full Suite includes all six products. Exact recurring bundle prices are dynamic/region-dependent in the HTML text and were not treated as fully verified from static text.
- UK prices are marked B2B/reverse-charge/VAT-excluded on the software page, whereas the VSL summary says “No VAT to add” for its list-price comparison. Treat VAT wording carefully and page-specifically.
- This verifies the current marketing surface. It does not prove what the product did in August 2023, when the YouTube video was uploaded.

### Book

Amazon description URL: `https://www.amazon.co.uk/Building-Your-Future-%C2%A31million-construction-ebook/dp/B07VXZ2NX2/ref=tmm_kin_swatch_0?_encoding=UTF8&qid=1598448214&sr=8-1`

- Existence verified on Amazon UK: *Building Your Future: A step by step guide to building a £1million+ construction business*, Greg Wilkes, publisher Rethink Press, publication date 1 Aug. 2019. The Amazon page also showed Kindle format, 4.6/5 stars and 66 ratings at check time; those marketplace numbers are dynamic.
- `https://develop-coaching.com/download-book/` exists as a free-ebook page, but its static HTML is thin and no direct PDF link was visible.
- A guessed/direct PDF URL `/wp-content/uploads/2025/12/Building-your-future_book.pdf` returned HTTP 403 even with browser-like headers/referer. Therefore no public PDF was verified; do not cite it as reachable evidence.
- No affiliate tag was visible in the copied Amazon URL. Treat as direct first-party book promotion, not proven affiliate monetization.

## Third-party product checks

### Buildertrend

URLs checked:

- `https://buildertrend.com/`
- `https://buildertrend.com/communication/construction-client-portal/`

Both returned HTTP 200 in direct checks; observed local response body lengths were about 505,501 and 471,774 bytes respectively.

Verified substance:

- Construction management software for contractors/builders/remodelers.
- Official site describes scheduling, financial tools, daily logs, messages/chat, file/photo/document management, change orders and client communication.
- Client-portal page says clients can track progress, view schedules/photos/documents, make selections, send messages and approve decisions.
- Homepage advertises “20,000+ builders”; this is vendor-reported and not independently audited.
- The video names Buildertrend but never shows its interface. No feature inference comes from the video itself.

### Slack

URLs checked:

- `https://slack.com/` — HTTP 200; local response body length observed: 249,512 bytes.
- `https://slack.com/features` — HTTP 200; local response body length observed: 212,444 bytes.

Verified substance:

- Official features page verifies channels/chat, Slack Connect for external partners, meetings/video, file sharing, huddles, clips, workflow automation and app integrations. Direct one-to-one messaging is implied by chat/messaging but the exact phrase “direct messages” was not separately relied on.
- Slack is only a named possible communication channel in the video. The video does not analyze pricing, retention, client access friction, data ownership or suitability.

### WhatsApp Business

URLs checked:

- `https://whatsappbusiness.com/products/business-app/` — HTTP 200; local response body length observed: 193,571 bytes.
- `https://whatsappbusiness.com/products/business-app-features/` — HTTP 200; local response body length observed: 241,859 bytes.

Verified substance:

- Overview page positions the WhatsApp Business app for small-business owners, one-to-one customer communication, business profile trust, product showcase and automated greeting/away responses.
- Features page verifies WhatsApp Business Profile, greeting messages, away messages, quick replies, labels and catalog/catalog-link features.
- Wilkes does **not** recommend WhatsApp as the default project channel; he warns about all-night interruption unless a separate phone exists. Business features do not solve the system-of-record/contractual-decision problem.

## Legal verification — narrow, not legal advice

### UK off-premises/distance consumer rules

Official sources checked:

- `https://www.gov.uk/doorstep-selling-regulations`
- `https://www.legislation.gov.uk/uksi/2013/3134`
- `https://www.legislation.gov.uk/uksi/2013/3134/regulation/4`

Verified narrow facts:

- GOV.UK says door-to-door sellers must provide specified pre-contract information and tell consumers they can cancel up to 14 days after the contract was made.
- GOV.UK lists exceptions, including construction of new buildings but not extensions.
- Legislation.gov.uk regulation 4 defines “consumer” as an individual acting wholly or mainly outside that individual's trade, business, craft or profession.
- Therefore these rules are trader/consumer law, not a general B2B cancellation regime. They do not justify Wilkes's broad sentence that “generally there's a 14-day cooling-off period on many contracts” across contract types or jurisdictions.

### US federal cooling-off rule

Official source checked through the eCFR API:

- `https://www.ecfr.gov/api/versioner/v1/full/2026-12-28/title-16.xml?part=429`

Verified narrow facts:

- 16 CFR Part 429 defines a covered “Door-to-Door Sale” as a sale/lease/rental of **consumer goods or services** personally solicited and agreed away from the seller's place of business, subject to thresholds/exclusions.
- Threshold language in the XML: $25 or more if made at the buyer's residence, $130 or more at other covered locations.
- The cancellation form says the buyer may cancel “within THREE BUSINESS DAYS.”
- This is not a generic 14-day rule and is not a B2B materials-supply default.

### California home-improvement cancellation guidance

Official source checked:

- `https://cslb.ca.gov/Consumers/Hire_A_Contractor/Home_Improvement_Contracts/Warnings_And_Exceptions.aspx`

Verified narrow facts:

- California Contractors State License Board says consumers receive a “Notice to Owner” warning about mechanics liens.
- Unless the contract is negotiated at the contractor's place of business and/or the contract price is under $25, the buyer qualifies for a three-day right to cancel.
- “Service and Repair” contracts are a major exception; the page says the right to a three-day notice is canceled when such a contract is signed and work begins, with total labor/materials under $750.
- Since 2021, seniors aged 65+ have five days to cancel listed transaction types including home-improvement contracts.
- This is consumer home-improvement law, not a B2B construction-materials default.

Conclusion used in briefing: cancellation/deposit/change terms for the target supplier must be written explicitly in B2B contracts and reviewed for the actual jurisdiction/transaction. Do not copy a consumer cooling-off slogan.

## Additional low-cost alternatives checked in catalog only

- `opf-openproject` — OpenProject, open-source project/Gantt/work-management platform.
- `openconstruction-erp` — OpenConstruction ERP, open-source construction ERP/takeoff/cost system.
- `asana` — hosted work-management platform.

These were not verified as fits for this company and are not evidence for Wilkes. They are listed only as possible later software alternatives after the manual spreadsheet/email system works.
