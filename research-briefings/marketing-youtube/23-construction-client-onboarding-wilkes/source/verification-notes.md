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
- Current page headline: “Builders! Systemise & Scale Your Construction Company in 90 days - GUARANTEED!”
- Instructs visitors to watch a 19-minute video, answer 5 questions and then enter first name, last name, business name, email and mobile.
- Qualification questions visible:
  1. Where does the majority of your work come from?
  2. What type of construction business do you run?
  3. What is your current business turnover?
  4. Are you willing to invest time and resources into implementing systems?
  5. Can you implement changes without needing anyone else's approval?
- Application consent text says applying means Develop Coaching can contact the person by phone, text and email about the application and that some details are shared with Meta. This is inbound consent language; it does not prove or authorize cold outreach.
- Button text: “APPLY FOR YOUR FREE SCALE SESSION NOW”. Repeated qualifiers call it zero cost, no obligation and roughly 15 minutes.
- Page positions the session for established UK builders, especially companies around £750k–£5m turnover.

### Develop Coaching homepage / social proof surface

URL: `https://develop-coaching.com/`

- HTTP 200; local response body length observed: 231,072 bytes.
- Positions Greg Wilkes as a construction business coach for established UK builders.
- Self-reported funnel claims visible: “300+ builders” in one headline area, “4.9 Google Rating,” “No. 1 Amazon Best Seller,” and “2024 Best Construction Training Company.” These establish what the funnel claims; they were not independently audited.
- Current navigation exposes About/Podcast/Book/Free Training/Client Login/contact surfaces and connects the content library to coaching/software.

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

### CostTracker Pro

URL: `https://develop-coaching.com/software/costtracker-pro/`

- HTTP 200; local response body length observed: 34,630 bytes.
- Current page verifies the product exists and is part of the Develop software ecosystem.
- Current claimed capabilities checked: unlimited users across roles (admin/project manager/team/subcontractor/worker/architect/client), shareable Gantt programme, RFI workflow with architect access, daily logs, progress billing, Xero/QuickBooks connection, client e-sign variations, meeting-note filing, ChatGPT/Claude connection, public API and a Buildertrend migration wizard.
- Current page advertises no setup fees plus free onboarding and data migration.
- This verifies the current marketing surface. It does not prove what the product did in August 2023, when the YouTube video was uploaded.

### Book

Amazon description URL: `https://www.amazon.co.uk/Building-Your-Future-%C2%A31million-construction-ebook/dp/B07VXZ2NX2/ref=tmm_kin_swatch_0?_encoding=UTF8&qid=1598448214&sr=8-1`

- Existence verified: *Building Your Future: A step by step guide to building a £1million+ construction business*, Greg Wilkes, Rethink Press, 2019.
- A PDF is also publicly reachable on the current Develop Coaching domain at `/wp-content/uploads/2025/12/Building-your-future_book.pdf`.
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

URL checked: `https://slack.com/`

- HTTP 200; local response body length observed: 249,512 bytes.
- Official documentation/site verifies channels, direct messages, file sharing, Slack Connect for external partners/customers, huddles, clips, workflow automation and integrations.
- Slack is only a named possible communication channel in the video. The video does not analyze pricing, retention, client access friction, data ownership or suitability.

### WhatsApp Business

URL checked: `https://whatsappbusiness.com/products/business-app/`

- HTTP 200; local response body length observed: 193,571 bytes.
- Official page verifies WhatsApp Business exists for small businesses and includes business profiles, quick replies/away messages, labels and catalog features.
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
