---
name: test-your-ai-agents
title: Test your own AI agents for weaknesses
description: A defensive order for checking AI services, chat features, agent skills and model files you own, with a legal practice lab.
status: documented
captured: 2026-12-31
---
# Test your own AI agents for weaknesses

## Summary
Check what you expose, test the AI features, review the skills and model files you installed, then fix and repeat. Only test systems you own or have written permission to test.

## When to use
- Before putting a chat, voice or agent feature in front of customers.
- Before installing third-party skills, MCP servers or model files.
- Offering an AI security check to a client who authorises it in writing.

## The working system
1. **Agree the scope**: write down which systems, which dates and who approved it.
2. **Practise**: learn on the deliberately weak lab, on your own machine.
3. **Find exposed services**: check which AI servers answer on your network and close what need not be open.
4. **Test the model and app**: run prompt injection and data leak tests with invented data.
5. **Check image and file inputs**: hidden text in pictures and unsafe model files.
6. **Review skills and servers**: read them first, then scan.
7. **Fix**: limit what the agent can do, require approval for sending, paying and deleting.
8. **Retest**: repeat after each change to model, prompt or tools.

## Tools
| Job | Start with |
|---|---|
| Practice lab | `opena2a-damn-vulnerable-ai-agent` |
| Find AI services | `praetorian-inc-julius` |
| Test models | `nvidia-garak`, `praetorian-inc-augustus`, `microsoft-pyrit` |
| Test apps | `reversec-spikee`, `portswigger-burp-suite`, `promptfoo-promptfoo` |
| Images and model files | `trailofbits-anamorpher`, `trailofbits-fickling` |
| Skills and MCP servers | `snyk-agent-scan` |

## Claims
| Claim | Verdict | Why |
|---|---|---|
| These tools show how to hack any AI | misleading | They test weaknesses; testing others without permission can be illegal. |
| A clean scan means the system is safe | misleading | Scanners find known patterns only. |

## Not seen
- No tool was installed or run.
- The video's free link list was not requested.

## Agent instructions
- Never test a system without the owner's written permission.
- The skill scanner sends skill content and server details to Snyk and can start local server commands; ask first.
- Run the practice lab only on an isolated machine.
- Do not use real customer data.

## Check
A short report lists what was tested, what failed, what was fixed and who authorised the test.

## Sources
- https://www.instagram.com/reel/Dhko2ZEvMBA/
- https://github.com/snyk/agent-scan
- https://github.com/microsoft/PyRIT
- https://github.com/opena2a-org/damn-vulnerable-ai-agent
