# Category: LLM Infrastructure & Fine-tuning

Running, serving, routing and fine-tuning models: inference engines, gateways, local apps, training toolkits.

- Entries: 32 | Featured: 11
- Related topics (cross-category, read these too when they match): [`rag-memory-documents`](../topics/rag-memory-documents.md), [`llm-infrastructure`](../topics/llm-infrastructure.md)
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

- **axolotl** (framework, Apache-2.0) Config-driven toolkit for fine-tuning and training open LLMs with LoRA, full fine-tunes and multi-GPU setups. _Use when:_ you want config-driven LLM fine-tuning runs. <https://github.com/axolotl-ai-cloud/axolotl> `id:axolotl-ai-cloud-axolotl`
- **bifrost** (platform, Apache-2.0) Open-source, high-performance AI gateway that works as your LLM gateway, MCP gateway and agent gateway. One OpenAI-compatible API for 10,000+ models, with failover, load balancing, semantic caching, virtual keys, budgets and MCP Code Mode. Works with any SDK or agent and adds under 200µs of overhead at 5k RPS. _Use when:_ you want a high-performance open-source LLM gateway. <https://github.com/maximhq/bifrost> `id:maximhq-bifrost`
- **gateway** (platform, MIT) A blazing fast AI Gateway with integrated guardrails. Route to 1,600+ LLMs, 50+ AI Guardrails with 1 fast & friendly API. _Use when:_ you need a fast AI gateway with guardrails across many models. <https://github.com/Portkey-AI/gateway> `id:portkey-ai-gateway`
- **gpt4all** (app, MIT) GPT4All: Run Local LLMs on Any Device. Open-source and available for commercial use. _Use when:_ you want local LLMs on a normal computer with a simple app. <https://github.com/nomic-ai/gpt4all> `id:nomic-ai-gpt4all`
- **litellm** (library) The fastest, litest AI Gateway. Rust core with Python SDK. Call 100+ LLM APIs in OpenAI (or native) format with cost tracking, guardrails, load balancing, and logging [Bedrock, Azure, OpenAI, Anthropic, OpenAI, VertexAI, vLLM, Nvidia NIM] _Use when:_ one OpenAI-style interface should reach 100+ LLM providers with spend tracking. <https://github.com/BerriAI/litellm> `id:berriai-litellm`
- **llama.cpp** (framework, MIT) LLM inference in C/C++: runs quantized open models (GGUF) locally on CPU and GPUs, and powers many local-LLM apps. _Use when:_ you run LLMs locally on CPU or modest GPUs. <https://github.com/ggml-org/llama.cpp> `id:ggml-org-llama-cpp`
- **LlamaFactory** (framework, Apache-2.0) Unified Efficient Fine-Tuning of 100+ LLMs & VLMs (ACL 2024) _Use when:_ you need a unified toolkit to fine-tune 100+ models. <https://github.com/hiyouga/LlamaFactory> `id:hiyouga-llamafactory`
- **open-webui** (app) User-friendly AI Interface (Supports Ollama, OpenAI API, ...) _Use when:_ you want a self-hosted chat interface for Ollama and OpenAI-compatible models. <https://github.com/open-webui/open-webui> `id:open-webui-open-webui`
- **peft** (library, Apache-2.0) Hugging Face library for parameter-efficient fine-tuning (LoRA and other adapters) of large models on modest hardware. _Use when:_ you fine-tune big models cheaply with LoRA and other adapters. <https://github.com/huggingface/peft> `id:huggingface-peft`
- **unsloth** (app, Apache-2.0) Local UI to run and train LLMs and diffusion models. Supports GGUF, MLX, Qwen3.8, DeepSeek-V4.1, MiniMax-H3, Gemma 4, FLUX and more. _Use when:_ you want to fine-tune and run models locally with less memory. <https://github.com/unslothai/unsloth> `id:unslothai-unsloth`
- **vllm** (framework, Apache-2.0) A high-throughput and memory-efficient inference and serving engine for LLMs _Use when:_ you serve open LLMs on GPUs with high throughput. <https://github.com/vllm-project/vllm> `id:vllm-project-vllm`

## Full list by group (every entry in this category)

### Frameworks, libraries and SDKs (15)

- **axolotl** (framework, Apache-2.0) Config-driven toolkit for fine-tuning and training open LLMs with LoRA, full fine-tunes and multi-GPU setups. _Use when:_ you want config-driven LLM fine-tuning runs. <https://github.com/axolotl-ai-cloud/axolotl> `id:axolotl-ai-cloud-axolotl`
- **litellm** (library) The fastest, litest AI Gateway. Rust core with Python SDK. Call 100+ LLM APIs in OpenAI (or native) format with cost tracking, guardrails, load balancing, and logging [Bedrock, Azure, OpenAI, Anthropic, OpenAI, VertexAI, vLLM, Nvidia NIM] _Use when:_ one OpenAI-style interface should reach 100+ LLM providers with spend tracking. <https://github.com/BerriAI/litellm> `id:berriai-litellm`
- **llama.cpp** (framework, MIT) LLM inference in C/C++: runs quantized open models (GGUF) locally on CPU and GPUs, and powers many local-LLM apps. _Use when:_ you run LLMs locally on CPU or modest GPUs. <https://github.com/ggml-org/llama.cpp> `id:ggml-org-llama-cpp`
- **LlamaFactory** (framework, Apache-2.0) Unified Efficient Fine-Tuning of 100+ LLMs & VLMs (ACL 2024) _Use when:_ you need a unified toolkit to fine-tune 100+ models. <https://github.com/hiyouga/LlamaFactory> `id:hiyouga-llamafactory`
- **peft** (library, Apache-2.0) Hugging Face library for parameter-efficient fine-tuning (LoRA and other adapters) of large models on modest hardware. _Use when:_ you fine-tune big models cheaply with LoRA and other adapters. <https://github.com/huggingface/peft> `id:huggingface-peft`
- **vllm** (framework, Apache-2.0) A high-throughput and memory-efficient inference and serving engine for LLMs _Use when:_ you serve open LLMs on GPUs with high throughput. <https://github.com/vllm-project/vllm> `id:vllm-project-vllm`
- **BentoML** (framework, Apache-2.0) The easiest way to serve AI apps and models - Build Model Inference APIs, Job queues, LLM apps, Multi-model pipelines, and more! _Use when:_ packaging and serving models or AI apps as APIs. <https://github.com/bentoml/BentoML> `id:bentoml-bentoml`
- **litgpt** (framework, Apache-2.0) 20+ high-performance LLMs with recipes to pretrain, finetune and deploy at scale. _Use when:_ you want clean recipes to pretrain, fine-tune and deploy 20+ LLMs. <https://github.com/Lightning-AI/litgpt> `id:lightning-ai-litgpt`
- **lmdeploy** (framework, Apache-2.0) LMDeploy is a toolkit for compressing, deploying, and serving LLMs. _Use when:_ compressing and serving LLMs efficiently. <https://github.com/InternLM/lmdeploy> `id:internlm-lmdeploy`
- **OpenLLM** (framework, Apache-2.0) Run any open-source LLMs, such as DeepSeek and Llama, as OpenAI compatible API endpoint in the cloud. _Use when:_ running open LLMs as OpenAI-compatible endpoints. <https://github.com/bentoml/OpenLLM> `id:bentoml-openllm`
- **oumi** (framework, Apache-2.0) Easily fine-tune (SFT/RL), evaluate, and deploy Qwen, Gemma, or any open agentic LLM/VLM! _Use when:_ you fine-tune, evaluate and deploy open models in one flow. <https://github.com/oumi-ai/oumi> `id:oumi-ai-oumi`
- **outlines** (library, Apache-2.0) Library for structured generation: forces LLM output to follow a JSON schema, regex or grammar so results are always valid. _Use when:_ an LLM must return strictly valid JSON or a fixed schema. <https://github.com/dottxt-ai/outlines> `id:dottxt-ai-outlines`
- **ray** (framework, Apache-2.0) Ray is an AI compute engine. Ray consists of a core distributed runtime and a set of AI Libraries for accelerating ML workloads. _Use when:_ scaling training, inference or agents across many machines. <https://github.com/ray-project/ray> `id:ray-project-ray`
- **transformers** (framework, Apache-2.0) Transformers: the model-definition framework for state-of-the-art machine learning models in text, vision, audio, and multimodal models, for both inference and training. _Use when:_ you need the standard library to load and run or train open models. <https://github.com/huggingface/transformers> `id:huggingface-transformers`
- **Transformers.js** (library) Hugging Face library that runs transformer models directly in the browser or Node via ONNX Runtime with a Python-like pipeline API, covering NLP, vision, audio and multimodal tasks with no server required. _Use when:_ you need embeddings, classification, depth estimation or other transformer inference client-side in a browser app or game without a backend. <https://github.com/huggingface/transformers.js> `id:transformers-js`

### Apps, platforms, APIs and websites (15)

- **bifrost** (platform, Apache-2.0) Open-source, high-performance AI gateway that works as your LLM gateway, MCP gateway and agent gateway. One OpenAI-compatible API for 10,000+ models, with failover, load balancing, semantic caching, virtual keys, budgets and MCP Code Mode. Works with any SDK or agent and adds under 200µs of overhead at 5k RPS. _Use when:_ you want a high-performance open-source LLM gateway. <https://github.com/maximhq/bifrost> `id:maximhq-bifrost`
- **gateway** (platform, MIT) A blazing fast AI Gateway with integrated guardrails. Route to 1,600+ LLMs, 50+ AI Guardrails with 1 fast & friendly API. _Use when:_ you need a fast AI gateway with guardrails across many models. <https://github.com/Portkey-AI/gateway> `id:portkey-ai-gateway`
- **gpt4all** (app, MIT) GPT4All: Run Local LLMs on Any Device. Open-source and available for commercial use. _Use when:_ you want local LLMs on a normal computer with a simple app. <https://github.com/nomic-ai/gpt4all> `id:nomic-ai-gpt4all`
- **open-webui** (app) User-friendly AI Interface (Supports Ollama, OpenAI API, ...) _Use when:_ you want a self-hosted chat interface for Ollama and OpenAI-compatible models. <https://github.com/open-webui/open-webui> `id:open-webui-open-webui`
- **unsloth** (app, Apache-2.0) Local UI to run and train LLMs and diffusion models. Supports GGUF, MLX, Qwen3.8, DeepSeek-V4.1, MiniMax-H3, Gemma 4, FLUX and more. _Use when:_ you want to fine-tune and run models locally with less memory. <https://github.com/unslothai/unsloth> `id:unslothai-unsloth`
- **Blackbox AI** (platform) AI company whose site now presents secure AI infrastructure from training to inference with encrypted prompts; the reel presented it as an AI agent for builders. _Use when:_ evaluating Blackbox's current offering; confirm on the live site which product you are getting, since its positioning has changed. <https://www.blackbox.ai/> `id:blackbox-ai`
- **cherry-studio** (app, AGPL-3.0) Your AI workspace for models, agents, and productivity. _Use when:_ you want a desktop AI workspace that talks to many models and agents. <https://github.com/CherryHQ/cherry-studio> `id:cherryhq-cherry-studio`
- **gpustack** (platform, Apache-2.0) A GPU cluster manager for high-performance AI model serving (vLLM, SGLang) and on-demand SSH-accessible GPU instances. _Use when:_ you manage a GPU cluster that serves models. <https://github.com/gpustack/gpustack> `id:gpustack-gpustack`
- **Groq** (platform) Very fast hosted LLM inference on custom hardware. _Use when:_ latency matters, such as voice agents. <https://groq.com/> `id:groq`
- **Hugging Face** (platform) Hub for open models, datasets and demo Spaces. _Use when:_ you need to find or host open models and datasets. <https://huggingface.co/> `id:hugging-face`
- **Kiln** (app) Build, Evaluate, and Optimize AI Systems. Includes evals, RAG, agents, fine-tuning, synthetic data generation, dataset management, MCP, and more. _Use when:_ you want a desktop tool to build, evaluate and optimize AI systems. <https://github.com/Kiln-AI/Kiln> `id:kiln-ai-kiln`
- **lemonade** (app, Apache-2.0) Local AI server that discovers and runs optimized LLMs on your own GPUs and NPUs and serves them to local AI apps. _Use when:_ you want to discover and run local AI apps on your hardware. <https://github.com/lemonade-sdk/lemonade> `id:lemonade-sdk-lemonade`
- **OpenRouter** (platform) Unified API and marketplace to call hundreds of models from many providers. _Use when:_ you want one key and API for many models. <https://openrouter.ai/> `id:openrouter`
- **Replicate** (platform) Platform to run open models through a simple API. _Use when:_ you want to call image, video or audio models without hosting them. <https://replicate.com/> `id:replicate`
- **Together AI** (platform) Cloud for running and fine-tuning open models. _Use when:_ you want hosted open-model inference or fine-tuning. <https://www.together.ai/> `id:together-ai`

### Models, research and datasets (2)

- **DeepSeek** (model) Chinese AI lab offering open-weight models (the DeepSeek-V and R series), a chat app and a low-cost API. _Use when:_ you want low-cost API inference or open-weight models to self-host; check data-residency requirements before sending sensitive data. <https://www.deepseek.com/> `id:deepseek`
- **Kimi** (model) Moonshot AI's Kimi models and chat app, positioned for coding, agentic tasks and long-context work. _Use when:_ evaluating alternative frontier models for coding or agent tasks; check data-residency requirements before sending sensitive data. <https://www.kimi.com/> `id:kimi`

