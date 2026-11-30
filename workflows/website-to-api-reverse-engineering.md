# Turn a website or app into an API client or MCP server

Many sites fetch JSON from private endpoints. An agent can capture that traffic once, then call the endpoints directly, which is cheaper and faster than driving a browser every time. All tools below are in `catalog/tools.json`. None were run end to end.

## Rules first
- Only do this for sites, accounts and apps you own, or where the terms allow it. Private endpoints are not a public contract and can change or be blocked.
- Do not bypass logins, CAPTCHAs, paywalls or bot protection, and do not scrape personal data. Keep cookies, tokens and HAR files out of the repo and chat (HAR files contain secrets; redact before sharing).
- Prefer an official API when one exists.

## Pipeline
1. **Capture traffic:** a real browser with `chrome-devtools-mcp`, Playwright HAR recording, `mitmproxy` for apps and devices, or let a tool browse for you (`reverse-api-engineer`, `Spectral`, `browse2mcp`, `BrowserForge MCP`, `rever-browser`).
2. **Understand it:** `har-mcp` (query, auth and encryption analysis, replay), `mitmproxy-mcp`, `reverse-api-skill`, the Hermes HAR-derived client skill.
3. **Write a spec:** `mitmproxy2swagger` or `har-to-openapi` (no LLM), or the hosted Apify actor.
4. **Generate a client or MCP server:** `reverse-api-engineer` (typed clients in many languages), `Spectral` and `browse2mcp` (MCP tools), `openapi-mcp-generator` (spec to MCP).
5. **Fall back to reading pages:** `Crawl4AI`, `Unbrowse`, `unbrowser` when there is no usable API.

## Try first
Pick a site you control. Record one session, build the spec, generate a small client, call one read-only endpoint, and report what broke (auth expiry, signed parameters, rate limits) before building more.
