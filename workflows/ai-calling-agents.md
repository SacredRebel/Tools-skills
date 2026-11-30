# Guide: AI calling agents (phone agents, outbound and inbound)

For agents and the owner. Goal: choose, build and run AI agents that talk on real phone calls, such as lead qualification, appointment setting, follow-ups and receptionist work. Every tool named is in `catalog/tools.json`. Descriptions come from each project's own pages; none were run here. This is general information, not legal advice.

## Read this before dialing anyone

Automated and AI-voice calls are regulated. In the US, the TCPA treats AI-generated voices as artificial or prerecorded voices. Per ElevenLabs' TCPA guide (catalog id `elevenlabs-agents-tcpa`) and Vapi's docs:
- Marketing calls with an AI voice need prior express written consent. Pre-checked boxes do not count.
- Honor opt-outs fast (the agent must recognize "stop calling me" and end and record it), keep consent records, call only 8 am to 9 pm in the recipient's local time, and scrub Do-Not-Call lists.
- Register caller identity and watch number reputation; new numbers can take weeks to be trusted. Some platforms require KYC before outbound calls.
- State laws, other countries (GDPR, local rules) and B2B vs consumer differences vary. Ask a lawyer before any cold-calling campaign. Prefer warm lists: people who asked to be contacted.
The agent should never place calls to a new list, change a script's claims or turn on bulk dialing without the owner's explicit approval.

## Pick a route

| Route | Tools | Trade-off |
|---|---|---|
| Managed platform (fastest) | Vapi, Retell, Bland, ElevenLabs Agents | Pay per minute; MCP or API lets Claude create agents and calls |
| Self-hosted open source platform | Dograh, Patter, Fonoster, Aplisay, Unpod | You run it; cheaper at scale; more setup |
| Build with a framework | LiveKit Agents, Pipecat, Vocode, Bolna | Most control; you pick STT, LLM, TTS and telephony |
| Speech-to-speech model on a phone line | OpenAI Realtime + Twilio demo, Ultravox | Lowest latency; fewer knobs |
| Telephony layer | Twilio (`twilio-labs/mcp`), jambonz, Routr, FreeSWITCH-based `easycallcenter365` | Numbers, SIP, caller ID |

## Managed platforms with MCP or API
- Vapi: MCP server (`VapiAI/mcp-server`, docs `docs.vapi.ai/sdk/mcp-server`), `create_call` places real calls now or scheduled; outbound needs a number imported from Twilio, Vonage or Telnyx. Docs: `docs.vapi.ai/calls/outbound-calling`.
- Retell: outbound docs `docs.retellai.com/deploy/outbound-call`, API overview `retellai.com/features/voice-ai-api`, bring-your-own LLM over WebSocket (`RetellAI/retell-custom-llm-node-demo`), community MCP `abhaybabbar/retellai-mcp-server`. KYC may be required before outbound calls.
- Bland: Send Call API `docs.bland.ai/api-v1/post/calls`, pathways for scripted flows. The Bland comparison page is vendor-authored.
- ElevenLabs Agents: campaigns, voicemail detection, 90+ languages; MCP `elevenlabs/elevenlabs-mcp`, SDK `elevenlabs/elevenlabs-python`; Twilio outbound endpoint; ready sample `Barty-Bart/elevenlabs-twilio-ai-caller`.

## Typical setup (outbound appointment or lead-qualification agent)
1. Write the goal, one-paragraph script, objections, and hard rules (identify as an AI if asked, offer opt-out, never claim facts you do not have).
2. Choose route and connect a phone number (Twilio, Telnyx or the platform's). Complete caller registration.
3. Test with your own phone and a few consenting contacts. Add a transfer-to-human step.
4. Connect tools: calendar booking, CRM updates (see `TuguiDragos/ghl-n8n-ai-calling-agent` for a GoHighLevel + n8n pattern), SMS follow-up.
5. Log every call: transcript, outcome, consent source. Analyze with `DrDroidLab/voicesummary` or the platform's call analysis.
6. Start small (tens of calls), review recordings, then scale only with owner approval.

## Inbound receptionist agents
`kirklandsig/AIReceptionist`, `lobbystack/lobbystack`, `codewithmuh/ai-voice-agent` (Claude SDK + Vapi) answer calls and book appointments. Inbound avoids most outbound consent rules, but recording disclosure laws still apply.

## Building blocks
- Frameworks: `livekit/agents` (+ starters `agent-starter-python`, `-node`, `-react`), `pipecat-ai/pipecat` (+ `pipecat-examples`), `vocodedev/vocode-core`, `bolna-ai/bolna`.
- Models and speech: Ultravox (`fixie-ai/ultravox`), Kokoro TTS and Whisper-style STT entries elsewhere in the catalog.
- Orchestration examples: `ahmad2b/langgraph-voice-call-agent`, `den-vasyliev/voice-mcp-agent`.
