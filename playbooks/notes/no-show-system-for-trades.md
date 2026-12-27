---
name: no-show-system-for-trades
title: No-show system for a trade business
description: An automated confirm, remind, on-the-way and refill loop for booked visits, pitched as a service to sell to electricians and other local trades.
status: documented
captured: 2026-12-27
---
# No-show system for a trade business

## Summary
A booked visit triggers a short chain of messages that confirms the time, asks the customer to reply, tells them who is coming, and frees the slot early when they cannot make it. The source presents it as something you can build once and sell again to cleaners, pest control, plumbers and home inspectors.

## When to use
- A business books visits or appointments and loses time to people who forget or cancel late.
- You want a first automation service that a small business owner understands in one picture.

## The working system
1. **Booked**: a visit is entered, by phone or online.
2. **Confirm it**: a text and email go out with date, time, address, who is coming and how to prepare, plus links to add it to a calendar or reschedule.
3. **Remind them**: 24 hours before, a reminder asks the customer to reply C to confirm.
4. **Update the CRM**: the reply marks the visit confirmed; the others stay waiting.
5. **On the way**: one to two hours before, a message says the technician is coming, with name and photo.
6. **Cannot make it**: the customer replies; an AI reads it and offers new times.
7. **Fill the slot**: the team is told the slot is open so someone else can take it.

Try it: [the breaker-panel demo](../demos/no-show-board.html).

## Tools
- `n8n-io-n8n` to run the triggers, waits and branches.
- `calcom-cal-diy` for booking and reschedule links.
- `resend` for the confirmation email.

## Claims
| Claim | Verdict | Why |
|---|---|---|
| Text reminders reduce missed appointments | partly | A Cochrane review found modestly higher attendance with text reminders (risk ratio 1.14 against none), in healthcare, not trades. |
| This is a system you can sell for $5,000 | unverifiable | A price with no sales shown. |
| The same build works for other trades | partly | The chain is generic; wording, timing and software differ per business. |

## Not seen
- The list of 29 automations is behind a comment prompt and was not collected.
- Consent handling is not in the reel. We added it below.
- We built a demo with made-up data; no real message was sent.

## Agent instructions
1. Ask which calendar or CRM and which messaging provider the business already uses.
2. Before any text is automated (US rules): record consent from each customer for service texts; keep reminders free of offers, because marketing texts need written consent; honour STOP and other opt-outs; register 10-digit sending numbers (A2P 10DLC). Rules differ by country. This is not legal advice.
3. Build against test data and the owner's own phone first.
4. Add a fallback: a reply the AI cannot read goes to a person.
5. Measure the no-show rate for a few weeks before and after; report both, including no change.
6. Ask the owner before connecting accounts, buying numbers or messaging a real customer.

## Check
On a test booking every message arrives once, in the right order and time zone; STOP stops them; an unreadable reply reaches a person.

## Sources
- https://www.instagram.com/reel/DhaoKvaIyyd/ (agenticmarketer, seen 2026-12-27, on-screen captions and diagrams)
- https://pmc.ncbi.nlm.nih.gov/articles/PMC6485985 (Cochrane review of phone message reminders, 2013)
- https://feedback-studios.com/guides/tcpa-text-message-rules/ (secondary guide to US text consent rules)
- https://www.twilio.com/docs/messaging/compliance/a2p-10dlc (number registration)
