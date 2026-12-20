# Category: Evals, Observability & Safety

LLM evals, tracing, red-teaming and agent security scanners. Start here before trusting a model, agent or MCP server in production.

- Entries: 19 | Featured: 8
- Related topics (cross-category, read these too when they match): [`deep-development-and-agent-orchestration`](../topics/deep-development-and-agent-orchestration.md), [`evals-and-security`](../topics/evals-and-security.md)
- Router: [ROUTER.md](../ROUTER.md)

## How to use this file (do not skip)

1. Write down the task as 2-6 needs (for example: caption, animate, render, add sound).
2. Read EVERY group heading below and the full list under each group that could touch a need. Do not stop at the first match; popular tools are not always the best fit.
3. Shortlist 1-3 candidates per need. Prefer entries marked featured in the shortlist, then compare licence, kind, maintenance and fit.
4. Answer with a TOOL PLAN table: need | chosen tool (url) | why it fits | how to use it in this workflow | fallback.
5. Add a line `Considered and rejected:` naming relevant tools you did not pick and why. This proves you read the list.
6. If a need is not covered here, say so and check the related files linked at the top before searching elsewhere.
7. Links are not installed tools. Check licence, security and cost upstream and ask the user before installing, paying or running third-party code.

## Shortlist: featured picks (read first)

- **agentshield** (security-tool, MIT) AI agent security scanner. Detect vulnerabilities in agent configurations, MCP servers, and tool permissions. Available as CLI, GitHub Action, ECC plugin, and GitHub App integration. 🛡️ _Use when:_ auditing agent configs, MCP servers and tool permissions for vulnerabilities before you trust them. <https://github.com/affaan-m/agentshield> `id:affaan-m-agentshield`
- **deepeval** (framework, Apache-2.0) Open-source LLM evaluation framework with pytest-style tests and many metrics for RAG and agents. _Use when:_ writing unit-test style evals for LLM outputs. <https://github.com/confident-ai/deepeval> `id:confident-ai-deepeval`
- **garak** (security-tool, Apache-2.0) NVIDIA's LLM vulnerability scanner that probes models for jailbreaks, prompt injection, data leakage and more. _Use when:_ scanning an LLM for jailbreaks, leaks and other weaknesses. <https://github.com/NVIDIA/garak> `id:nvidia-garak`
- **langfuse** (platform) Open source AI engineering platform: AI Gateway, agent observability, evals, and prompt/skill management, built on OpenTelemetry. One open platform for every AI call and every agent. Self-host or use Langfuse Cloud. _Use when:_ you need tracing, prompt management and evals for LLM apps. <https://github.com/langfuse/langfuse> `id:langfuse-langfuse`
- **opik** (platform, Apache-2.0) Debug, evaluate, and monitor your LLM applications, RAG systems, and agentic workflows with comprehensive tracing, automated evaluations, and production-ready dashboards. _Use when:_ you debug, evaluate and monitor LLM applications. <https://github.com/comet-ml/opik> `id:comet-ml-opik`
- **phoenix** (platform) Open-source AI observability and evaluation platform with tracing for LLM apps and agents. _Use when:_ debugging and evaluating LLM apps with traces. <https://github.com/Arize-ai/phoenix> `id:arize-ai-phoenix`
- **promptfoo** (framework, MIT) Test your prompts, agents, and RAGs. Red teaming/pentesting/vulnerability scanning for AI. Compare performance of GPT, Claude, Gemini, DeepSeek, and more. Simple declarative configs with command line and CI/CD integration. Used by OpenAI and Anthropic. _Use when:_ testing prompts, agents and RAG, including red-team scans, in CI. <https://github.com/promptfoo/promptfoo> `id:promptfoo-promptfoo`
- **ragas** (framework, Apache-2.0) Evaluation framework for LLM and RAG applications with metrics like faithfulness and context recall. _Use when:_ measuring the quality of RAG pipelines. <https://github.com/vibrantlabsai/ragas> `id:vibrantlabsai-ragas`

## Full list by group (every entry in this category)

### Frameworks, libraries and SDKs (7)

- **deepeval** (framework, Apache-2.0) Open-source LLM evaluation framework with pytest-style tests and many metrics for RAG and agents. _Use when:_ writing unit-test style evals for LLM outputs. <https://github.com/confident-ai/deepeval> `id:confident-ai-deepeval`
- **promptfoo** (framework, MIT) Test your prompts, agents, and RAGs. Red teaming/pentesting/vulnerability scanning for AI. Compare performance of GPT, Claude, Gemini, DeepSeek, and more. Simple declarative configs with command line and CI/CD integration. Used by OpenAI and Anthropic. _Use when:_ testing prompts, agents and RAG, including red-team scans, in CI. <https://github.com/promptfoo/promptfoo> `id:promptfoo-promptfoo`
- **ragas** (framework, Apache-2.0) Evaluation framework for LLM and RAG applications with metrics like faithfulness and context recall. _Use when:_ measuring the quality of RAG pipelines. <https://github.com/vibrantlabsai/ragas> `id:vibrantlabsai-ragas`
- **evidently** (library, Apache-2.0) Evidently is ​​an open-source ML and LLM observability framework. Evaluate, test, and monitor any AI-powered system or data pipeline. From tabular data to Gen AI. 100+ metrics. _Use when:_ monitoring ML and LLM quality and drift. <https://github.com/evidentlyai/evidently> `id:evidentlyai-evidently`
- **giskard-oss** (library, Apache-2.0) Open-Source Evaluation & Testing library for LLM Agents _Use when:_ testing LLM agents for quality and risks. <https://github.com/Giskard-AI/giskard-oss> `id:giskard-ai-giskard-oss`
- **lmms-eval** (framework) One-for-All Multimodal Evaluation Toolkit Across Text, Image, Video, and Audio Tasks _Use when:_ benchmarking multimodal models across tasks. <https://github.com/EvolvingLMMs-Lab/lmms-eval> `id:evolvinglmms-lab-lmms-eval`
- **openllmetry** (library, Apache-2.0) Open-source observability for your GenAI or LLM application, based on OpenTelemetry _Use when:_ you want OpenTelemetry-based tracing for LLM apps. <https://github.com/traceloop/openllmetry> `id:traceloop-openllmetry`

### Apps, platforms, APIs and websites (9)

- **langfuse** (platform) Open source AI engineering platform: AI Gateway, agent observability, evals, and prompt/skill management, built on OpenTelemetry. One open platform for every AI call and every agent. Self-host or use Langfuse Cloud. _Use when:_ you need tracing, prompt management and evals for LLM apps. <https://github.com/langfuse/langfuse> `id:langfuse-langfuse`
- **opik** (platform, Apache-2.0) Debug, evaluate, and monitor your LLM applications, RAG systems, and agentic workflows with comprehensive tracing, automated evaluations, and production-ready dashboards. _Use when:_ you debug, evaluate and monitor LLM applications. <https://github.com/comet-ml/opik> `id:comet-ml-opik`
- **phoenix** (platform) Open-source AI observability and evaluation platform with tracing for LLM apps and agents. _Use when:_ debugging and evaluating LLM apps with traces. <https://github.com/Arize-ai/phoenix> `id:arize-ai-phoenix`
- **agenta** (platform) Agenta is a workspace where you and your team build agents and automations. _Use when:_ teams build and evaluate prompts and agents together. <https://github.com/Agenta-AI/agenta> `id:agenta-ai-agenta`
- **helicone** (platform, Apache-2.0) Open source LLM observability platform. One line of code to monitor, evaluate, and experiment. YC W23 🍓 _Use when:_ you want one-line LLM request monitoring. <https://github.com/Helicone/helicone> `id:helicone-helicone`
- **langwatch** (platform, Apache-2.0) Open-Source Agent Observability & Evals for AI Platform teams. Trace, test, route and govern every agent & coding assistant in the company. _Use when:_ platform teams need agent traces and evals. <https://github.com/langwatch/langwatch> `id:langwatch-langwatch`
- **LMArena** (website) Crowd-sourced arena that compares LLMs head-to-head on user prompts and publishes leaderboard rankings. _Use when:_ you want to compare frontier models side by side on your own prompts or check current crowd-sourced rankings. <https://lmarena.ai/> `id:lmarena`
- **mlflow** (platform, Apache-2.0) The open source AI engineering platform for agents, LLMs, and ML models. MLflow enables teams of all sizes to debug, evaluate, monitor, and optimize production-quality AI applications while controlling costs and managing access to models and data. _Use when:_ tracking experiments, models and agents in one platform. <https://github.com/mlflow/mlflow> `id:mlflow-mlflow`
- **open-code-review** (utility, Apache-2.0) Secure, fast, efficient, battle-tested at Alibaba's scale. Hybrid architecture code review tool: deterministic pipelines + LLM Agent, precise line-level comments, built-in multi-language ruleset (NPE, thread-safety, XSS, SQL injection), OpenAI & Anthropic compatible. _Use when:_ you want automated code review at scale. <https://github.com/alibaba/open-code-review> `id:alibaba-open-code-review`

### Learning, examples and other (3)

- **agentshield** (security-tool, MIT) AI agent security scanner. Detect vulnerabilities in agent configurations, MCP servers, and tool permissions. Available as CLI, GitHub Action, ECC plugin, and GitHub App integration. 🛡️ _Use when:_ auditing agent configs, MCP servers and tool permissions for vulnerabilities before you trust them. <https://github.com/affaan-m/agentshield> `id:affaan-m-agentshield`
- **garak** (security-tool, Apache-2.0) NVIDIA's LLM vulnerability scanner that probes models for jailbreaks, prompt injection, data leakage and more. _Use when:_ scanning an LLM for jailbreaks, leaks and other weaknesses. <https://github.com/NVIDIA/garak> `id:nvidia-garak`
- **AI-Infra-Guard** (security-tool, Apache-2.0) A full-stack AI Red Teaming platform securing AI ecosystems via Agent Scan, Skills Scan, MCP scan, AI Infra scan and LLM jailbreak evaluation. _Use when:_ red-teaming AI infrastructure and MCP ecosystems you own. <https://github.com/Tencent/AI-Infra-Guard> `id:tencent-ai-infra-guard`

