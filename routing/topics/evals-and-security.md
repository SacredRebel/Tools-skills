# Topic: Evals, observability and security

LLM evals, tracing, red-teaming, agent and MCP scanners, secrets and vulnerability scanning.

- Entries: 45 across 10 categories
- Categories to also check: [`Evals, Observability & Safety`](../categories/evals-observability-and-safety.md), [`Security & Compliance`](../categories/security-and-compliance.md)
- Router: [ROUTER.md](../ROUTER.md)

## Start here (editor's picks for this topic)

- **langfuse** (platform) Open source AI engineering platform: AI Gateway, agent observability, evals, and prompt/skill management, built on OpenTelemetry. One open platform for every AI call and every agent. Self-host or use Langfuse Cloud. _Use when:_ you need tracing, prompt management and evals for LLM apps. <https://github.com/langfuse/langfuse> `id:langfuse-langfuse`
- **promptfoo** (framework, MIT) Test your prompts, agents, and RAGs. Red teaming/pentesting/vulnerability scanning for AI. Compare performance of GPT, Claude, Gemini, DeepSeek, and more. Simple declarative configs with command line and CI/CD integration. Used by OpenAI and Anthropic. _Use when:_ testing prompts, agents and RAG, including red-team scans, in CI. <https://github.com/promptfoo/promptfoo> `id:promptfoo-promptfoo`
- **garak** (security-tool, Apache-2.0) NVIDIA's LLM vulnerability scanner that probes models for jailbreaks, prompt injection, data leakage and more. _Use when:_ scanning an LLM for jailbreaks, leaks and other weaknesses. <https://github.com/NVIDIA/garak> `id:nvidia-garak`
- **agentshield** (security-tool, MIT) AI agent security scanner. Detect vulnerabilities in agent configurations, MCP servers, and tool permissions. Available as CLI, GitHub Action, ECC plugin, and GitHub App integration. 🛡️ _Use when:_ auditing agent configs, MCP servers and tool permissions for vulnerabilities before you trust them. <https://github.com/affaan-m/agentshield> `id:affaan-m-agentshield`
- **gitleaks** (security-tool, MIT) Scans git repos and files for leaked secrets such as API keys, usable in pre-commit hooks and CI. _Use when:_ scanning repos for leaked keys before you push. <https://github.com/gitleaks/gitleaks> `id:gitleaks-gitleaks`

**Cautions:** Only test systems you own or are authorised to test.

## How to use this file (do not skip)

1. Write down the task as 2-6 needs (for example: caption, animate, render, add sound).
2. Read EVERY group heading below and the full list under each group that could touch a need. Do not stop at the first match; popular tools are not always the best fit.
3. Shortlist 1-3 candidates per need. Prefer entries marked featured in the shortlist, then compare licence, kind, maintenance and fit.
4. Answer with a TOOL PLAN table: need | chosen tool (url) | why it fits | how to use it in this workflow | fallback.
5. Add a line `Considered and rejected:` naming relevant tools you did not pick and why. This proves you read the list.
6. If a need is not covered here, say so and check the related files linked at the top before searching elsewhere.
7. Links are not installed tools. Check licence, security and cost upstream and ask the user before installing, paying or running third-party code.

## Everything tagged for this topic

### Agent skills and collections (3)

- **Awesome-LLMOps** (collection, CC0-1.0) An awesome & curated list of best LLMOps tools for developers _Use when:_ choosing LLMOps tools. <https://github.com/tensorchord/Awesome-LLMOps> `id:tensorchord-awesome-llmops`
- **claude-code-hooks** (collection, MIT) Claude Code hooks + an installable plugin marketplace: safety, cost, observability, productivity. _Use when:_ you want installable hooks for safety, cost control and observability. <https://github.com/karanb192/claude-code-hooks> `id:karanb192-claude-code-hooks`
- **security-audit (Cloudflare)** (agent-skill) Cloudflare's coding-agent skill that runs a six-phase security audit with isolated agents: recon, coverage-led hunting, candidate validation, structured findings, independent verification and reporting. It seeded their vulnerability-discovery harness. _Use when:_ you want an agent to audit a codebase for vulnerabilities with validated, structured findings. <https://github.com/cloudflare/security-audit-skill> `id:cloudflare-security-audit-skill`

### Frameworks, libraries and SDKs (10)

- **deepeval** (framework, Apache-2.0) Open-source LLM evaluation framework with pytest-style tests and many metrics for RAG and agents. _Use when:_ writing unit-test style evals for LLM outputs. <https://github.com/confident-ai/deepeval> `id:confident-ai-deepeval`
- **promptfoo** (framework, MIT) Test your prompts, agents, and RAGs. Red teaming/pentesting/vulnerability scanning for AI. Compare performance of GPT, Claude, Gemini, DeepSeek, and more. Simple declarative configs with command line and CI/CD integration. Used by OpenAI and Anthropic. _Use when:_ testing prompts, agents and RAG, including red-team scans, in CI. <https://github.com/promptfoo/promptfoo> `id:promptfoo-promptfoo`
- **agentscope** (framework, Apache-2.0) Build and run agents you can see, understand and trust. _Use when:_ you want visible, debuggable agent builds. <https://github.com/agentscope-ai/agentscope> `id:agentscope-ai-agentscope`
- **evidently** (library, Apache-2.0) Evidently is ​​an open-source ML and LLM observability framework. Evaluate, test, and monitor any AI-powered system or data pipeline. From tabular data to Gen AI. 100+ metrics. _Use when:_ monitoring ML and LLM quality and drift. <https://github.com/evidentlyai/evidently> `id:evidentlyai-evidently`
- **mastra** (framework) Mastra is the modern TypeScript framework for AI-powered applications and agents. _Use when:_ building agents and workflows in TypeScript. <https://github.com/mastra-ai/mastra> `id:mastra-ai-mastra`
- **node-potrace** (library, GPL-2.0) Potrace port for Node.js that traces bitmaps into SVG paths. _Use when:_ a Node script or agent tool needs to vectorize bitmaps. <https://github.com/iwsfg/node-potrace> `id:iwsfg-node-potrace`
- **openllmetry** (library, Apache-2.0) Open-source observability for your GenAI or LLM application, based on OpenTelemetry _Use when:_ you want OpenTelemetry-based tracing for LLM apps. <https://github.com/traceloop/openllmetry> `id:traceloop-openllmetry`
- **potrace** (library, GPL-2.0) JavaScript port of Potrace for tracing bitmaps to SVG in the browser. _Use when:_ a web page must vectorize images client-side. <https://github.com/kilobtye/potrace> `id:kilobtye-potrace`
- **potrace** (library, GPL-2.0) Mirror of the Potrace tool for tracing a bitmap into scalable vector graphics. _Use when:_ you want the reference Potrace tracer as a dependency. <https://github.com/skyrpex/potrace> `id:skyrpex-potrace`
- **pypotrace** (library) Python bindings for the Potrace library, for tracing bitmaps to vector paths from Python. _Use when:_ a Python pipeline needs Potrace vectorization. <https://github.com/flupke/pypotrace> `id:flupke-pypotrace`

### Apps, platforms, APIs and websites (22)

- **dagster** (platform, Apache-2.0) An orchestration platform for the development, production, and observation of data assets. _Use when:_ orchestrating data pipelines and assets. <https://github.com/dagster-io/dagster> `id:dagster-io-dagster`
- **gateway** (platform, MIT) A blazing fast AI Gateway with integrated guardrails. Route to 1,600+ LLMs, 50+ AI Guardrails with 1 fast & friendly API. _Use when:_ you need a fast AI gateway with guardrails across many models. <https://github.com/Portkey-AI/gateway> `id:portkey-ai-gateway`
- **Grafana** (platform) Open-source observability platform for querying, visualising and alerting on metrics, logs and traces from many data sources; an alternative to Datadog dashboards. _Use when:_ you need dashboards and alerts over infrastructure and application metrics. <https://github.com/grafana/grafana> `id:grafana-grafana`
- **langfuse** (platform) Open source AI engineering platform: AI Gateway, agent observability, evals, and prompt/skill management, built on OpenTelemetry. One open platform for every AI call and every agent. Self-host or use Langfuse Cloud. _Use when:_ you need tracing, prompt management and evals for LLM apps. <https://github.com/langfuse/langfuse> `id:langfuse-langfuse`
- **phoenix** (platform) Open-source AI observability and evaluation platform with tracing for LLM apps and agents. _Use when:_ debugging and evaluating LLM apps with traces. <https://github.com/Arize-ai/phoenix> `id:arize-ai-phoenix`
- **vtracer** (app, MIT) Fast raster-to-vector converter that traces color images to SVG with a CLI, web app and Rust library. _Use when:_ you need the best open-source color image-to-SVG tracer. <https://github.com/visioncortex/vtracer> `id:visioncortex-vtracer`
- **agenta** (platform) Agenta is a workspace where you and your team build agents and automations. _Use when:_ teams build and evaluate prompts and agents together. <https://github.com/Agenta-AI/agenta> `id:agenta-ai-agenta`
- **autotrace** (utility, GPL-2.0) Long-standing command-line bitmap-to-vector converter that traces images into SVG, EPS and other vector formats. _Use when:_ you want a classic scriptable bitmap tracer in a pipeline. <https://github.com/autotrace/autotrace> `id:autotrace-autotrace`
- **claude-code-hooks-multi-agent-observability** (utility) Real-time monitoring for Claude Code agents through simple hook event tracking. _Use when:_ you want real-time monitoring of many Claude Code agents through hook events. <https://github.com/disler/claude-code-hooks-multi-agent-observability> `id:disler-claude-code-hooks-multi-agent-observability`
- **coltrace** (utility) convert color image to vector graphics, based heavily on potrace and Imagemagick _Use when:_ you want another image-to-SVG tracer to compare against vtracer and Potrace for logo and artwork quality. <https://github.com/arnehilmann/coltrace> `id:arnehilmann-coltrace`
- **Doppler** (platform) Secrets-management platform that syncs and secures environment secrets across cloud, on-prem and AI-agent workloads. _Use when:_ you need hosted secrets sync across environments; infisical-infisical is the open-source alternative. <https://www.doppler.com/> `id:doppler`
- **goku-image-to-svg-tool** (utility, MIT) A Streamlit image-to-vector tool powered by the Vecto engine upload PNG/JPG and get clean, editable SVG with live side-by-side preview. Vecto SVG : , , SVG/PNG _Use when:_ you want another image-to-SVG tracer to compare against vtracer and Potrace for logo and artwork quality. <https://github.com/goku-open/goku-image-to-svg-tool> `id:goku-open-goku-image-to-svg-tool`
- **helicone** (platform, Apache-2.0) Open source LLM observability platform. One line of code to monitor, evaluate, and experiment. YC W23 🍓 _Use when:_ you want one-line LLM request monitoring. <https://github.com/Helicone/helicone> `id:helicone-helicone`
- **inkdrop** (utility, MIT) Artsy pixel image to vector graphics converter _Use when:_ you want another image-to-SVG tracer to compare against vtracer and Potrace for logo and artwork quality. <https://github.com/matze/inkdrop> `id:matze-inkdrop`
- **Kiln** (app) Build, Evaluate, and Optimize AI Systems. Includes evals, RAG, agents, fine-tuning, synthetic data generation, dataset management, MCP, and more. _Use when:_ you want a desktop tool to build, evaluate and optimize AI systems. <https://github.com/Kiln-AI/Kiln> `id:kiln-ai-kiln`
- **langwatch** (platform, Apache-2.0) Open-Source Agent Observability & Evals for AI Platform teams. Trace, test, route and govern every agent & coding assistant in the company. _Use when:_ platform teams need agent traces and evals. <https://github.com/langwatch/langwatch> `id:langwatch-langwatch`
- **potrace** (utility, GPL-3.0) Potrace algorithm to convert bitmap image to vector in the Canvas _Use when:_ you want another image-to-SVG tracer to compare against vtracer and Potrace for logo and artwork quality. <https://github.com/cmisenas/potrace> `id:cmisenas-potrace`
- **vecto** (utility) Vecto Image to Vector. Free, open-source tracer turning PNG and JPG into clean, editable SVG with exact circles, true straight lines and sub-pixel edges. C# .NET 8 WPF app + CLI. _Use when:_ you want another image-to-SVG tracer to compare against vtracer and Potrace for logo and artwork quality. <https://github.com/danielmevit/vecto> `id:danielmevit-vecto`
- **vectorizer.ai-automation** (utility) Automate image-to-vector conversion using vectorizer.ai with Puppeteer browser emulation. _Use when:_ you want another image-to-SVG tracer to compare against vtracer and Potrace for logo and artwork quality. <https://github.com/ramyodev/vectorizer.ai-automation> `id:ramyodev-vectorizer-ai-automation`
- **VectorMagic** (utility) A small app with a nice UI for batch converting bitmap images to vector using AI _Use when:_ you want another image-to-SVG tracer to compare against vtracer and Potrace for logo and artwork quality. <https://github.com/MatthewBlam/VectorMagic> `id:matthewblam-vectormagic`
- **voicesummary** (utility, MIT) Open-source database for voice agent transcripts with call analysis and insights. _Use when:_ you want to score and analyze what your calling agents said. <https://github.com/DrDroidLab/voicesummary> `id:drdroidlab-voicesummary`
- **zoetrope** (utility, MIT) Watch a Claude Code or Codex session as a live flow graph, in your terminal or your browser. _Use when:_ you want to watch an agent session as a live flow graph. <https://github.com/furkankly/zoetrope> `id:furkankly-zoetrope`

### Learning, examples and other (10)

- **agentshield** (security-tool, MIT) AI agent security scanner. Detect vulnerabilities in agent configurations, MCP servers, and tool permissions. Available as CLI, GitHub Action, ECC plugin, and GitHub App integration. 🛡️ _Use when:_ auditing agent configs, MCP servers and tool permissions for vulnerabilities before you trust them. <https://github.com/affaan-m/agentshield> `id:affaan-m-agentshield`
- **garak** (security-tool, Apache-2.0) NVIDIA's LLM vulnerability scanner that probes models for jailbreaks, prompt injection, data leakage and more. _Use when:_ scanning an LLM for jailbreaks, leaks and other weaknesses. <https://github.com/NVIDIA/garak> `id:nvidia-garak`
- **gitleaks** (security-tool, MIT) Scans git repos and files for leaked secrets such as API keys, usable in pre-commit hooks and CI. _Use when:_ scanning repos for leaked keys before you push. <https://github.com/gitleaks/gitleaks> `id:gitleaks-gitleaks`
- **trivy** (security-tool, Apache-2.0) Find vulnerabilities, misconfigurations, secrets, SBOM in containers, Kubernetes, code repositories, clouds and more _Use when:_ scanning containers, dependencies and infrastructure code for vulnerabilities. <https://github.com/aquasecurity/trivy> `id:aquasecurity-trivy`
- **trufflehog** (security-tool, AGPL-3.0) Finds, verifies and analyzes leaked credentials across git history, files and cloud sources. _Use when:_ finding and verifying leaked credentials in code and history. <https://github.com/trufflesecurity/trufflehog> `id:trufflesecurity-trufflehog`
- **agentic-engineering-handbook** (repository, MIT) The definitive OpenAI, Claude, MCP, Harness, Evals, and Production Agent Systems learning roadmap. _Use when:_ you want a learning handbook covering Claude, MCP, harnesses, evals and production agents. <https://github.com/keyuchen21/agentic-engineering-handbook> `id:keyuchen21-agentic-engineering-handbook`
- **AI-Infra-Guard** (security-tool, Apache-2.0) A full-stack AI Red Teaming platform securing AI ecosystems via Agent Scan, Skills Scan, MCP scan, AI Infra scan and LLM jailbreak evaluation. _Use when:_ red-teaming AI infrastructure and MCP ecosystems you own. <https://github.com/Tencent/AI-Infra-Guard> `id:tencent-ai-infra-guard`
- **Augustus** (security-tool, Apache-2.0) Scanner that tests language models against prompt injection, jailbreak and data leak attacks. _Use when:_ Use to test your own AI features before release, as one program with no Python. <https://github.com/praetorian-inc/augustus> `id:praetorian-inc-augustus`
- **AWS Observability Accelerator (Terraform fork)** (repository, Apache-2.0) storytold's copy of upstream aws-observability/terraform-aws-observability-accelerator: the AWS Observability Accelerator for Terraform, a set of opinionated modules for observability setup on AWS. _Use when:_ you want opinionated Terraform modules for AWS monitoring; for current releases prefer the upstream repository. <https://github.com/storytold/terraform-aws-observability-accelerator> `id:storytold-terraform-aws-observability-accelerator`
- **Snyk Agent Scan** (security-tool, Apache-2.0) Scans installed agents, MCP servers and skills for hidden instructions and risky capabilities. _Use when:_ Use to review third-party skills; it sends component details to Snyk and can run server commands. <https://github.com/snyk/agent-scan> `id:snyk-agent-scan`

