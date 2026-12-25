# Topic: LLM infrastructure and fine-tuning

Running, serving, routing and fine-tuning models: inference engines, gateways, local apps and training toolkits.

- Entries: 49 across 15 categories
- Categories to also check: [`LLM Infrastructure & Fine-tuning`](../categories/llm-infrastructure-and-fine-tuning.md)
- Router: [ROUTER.md](../ROUTER.md)

## Start here (editor's picks for this topic)

- **Ollama** (app) Runs and manages open models such as Llama, Qwen and Mistral locally with a simple CLI and local API. _Use when:_ an agent or app needs a local model endpoint with no cloud dependency. <https://github.com/ollama/ollama> `id:ollama-ollama`
- **vllm** (framework, Apache-2.0) A high-throughput and memory-efficient inference and serving engine for LLMs _Use when:_ you serve open LLMs on GPUs with high throughput. <https://github.com/vllm-project/vllm> `id:vllm-project-vllm`
- **llama.cpp** (framework, MIT) LLM inference in C/C++: runs quantized open models (GGUF) locally on CPU and GPUs, and powers many local-LLM apps. _Use when:_ you run LLMs locally on CPU or modest GPUs. <https://github.com/ggml-org/llama.cpp> `id:ggml-org-llama-cpp`
- **litellm** (library) The fastest, litest AI Gateway. Rust core with Python SDK. Call 100+ LLM APIs in OpenAI (or native) format with cost tracking, guardrails, load balancing, and logging [Bedrock, Azure, OpenAI, Anthropic, OpenAI, VertexAI, vLLM, Nvidia NIM] _Use when:_ one OpenAI-style interface should reach 100+ LLM providers with spend tracking. <https://github.com/BerriAI/litellm> `id:berriai-litellm`
- **unsloth** (app, Apache-2.0) Local UI to run and train LLMs and diffusion models. Supports GGUF, MLX, Qwen3.8, DeepSeek-V4.1, MiniMax-H3, Gemma 4, FLUX and more. _Use when:_ you want to fine-tune and run models locally with less memory. <https://github.com/unslothai/unsloth> `id:unslothai-unsloth`

## How to use this file (do not skip)

1. Write down the task as 2-6 needs (for example: caption, animate, render, add sound).
2. Read EVERY group heading below and the full list under each group that could touch a need. Do not stop at the first match; popular tools are not always the best fit.
3. Shortlist 1-3 candidates per need. Prefer entries marked featured in the shortlist, then compare licence, kind, maintenance and fit.
4. Answer with a TOOL PLAN table: need | chosen tool (url) | why it fits | how to use it in this workflow | fallback.
5. Add a line `Considered and rejected:` naming relevant tools you did not pick and why. This proves you read the list.
6. If a need is not covered here, say so and check the related files linked at the top before searching elsewhere.
7. Links are not installed tools. Check licence, security and cost upstream and ask the user before installing, paying or running third-party code.

## Everything tagged for this topic

### MCP servers and agent tools (2)

- **dsh-our-free-model** (agent-tool) Plugin for the DeepSeek Harness (dsh) that gives access to free models such as DeepSeek and Kimi through public upstream gateways with no sign-up or key. Prompts may be logged upstream, so avoid secrets. _Use when:_ you want to try frontier models inside dsh without paying, on non-sensitive work only. <https://github.com/Ebony-Vinyl/dsh-our-free-model> `id:ebony-vinyl-dsh-our-free-model`
- **mcp-gateway** (agent-tool, MIT) Docker's MCP Gateway and CLI plugin for running and managing MCP servers in containers. _Use when:_ you want to run and secure MCP servers in containers. <https://github.com/docker/mcp-gateway> `id:docker-mcp-gateway`

### Frameworks, libraries and SDKs (18)

- **axolotl** (framework, Apache-2.0) Config-driven toolkit for fine-tuning and training open LLMs with LoRA, full fine-tunes and multi-GPU setups. _Use when:_ you want config-driven LLM fine-tuning runs. <https://github.com/axolotl-ai-cloud/axolotl> `id:axolotl-ai-cloud-axolotl`
- **litellm** (library) The fastest, litest AI Gateway. Rust core with Python SDK. Call 100+ LLM APIs in OpenAI (or native) format with cost tracking, guardrails, load balancing, and logging [Bedrock, Azure, OpenAI, Anthropic, OpenAI, VertexAI, vLLM, Nvidia NIM] _Use when:_ one OpenAI-style interface should reach 100+ LLM providers with spend tracking. <https://github.com/BerriAI/litellm> `id:berriai-litellm`
- **llama.cpp** (framework, MIT) LLM inference in C/C++: runs quantized open models (GGUF) locally on CPU and GPUs, and powers many local-LLM apps. _Use when:_ you run LLMs locally on CPU or modest GPUs. <https://github.com/ggml-org/llama.cpp> `id:ggml-org-llama-cpp`
- **LlamaFactory** (framework, Apache-2.0) Unified Efficient Fine-Tuning of 100+ LLMs & VLMs (ACL 2024) _Use when:_ you need a unified toolkit to fine-tune 100+ models. <https://github.com/hiyouga/LlamaFactory> `id:hiyouga-llamafactory`
- **peft** (library, Apache-2.0) Hugging Face library for parameter-efficient fine-tuning (LoRA and other adapters) of large models on modest hardware. _Use when:_ you fine-tune big models cheaply with LoRA and other adapters. <https://github.com/huggingface/peft> `id:huggingface-peft`
- **vllm** (framework, Apache-2.0) A high-throughput and memory-efficient inference and serving engine for LLMs _Use when:_ you serve open LLMs on GPUs with high throughput. <https://github.com/vllm-project/vllm> `id:vllm-project-vllm`
- **active_merchant** (library, MIT) Active Merchant is a simple payment abstraction library extracted from Shopify. The aim of the project is to feel natural to Ruby users and to abstract as many parts as possible away from the user to offer a consistent interface across all supported gateways. _Use when:_ a Ruby app must talk to many payment gateways. <https://github.com/activemerchant/active_merchant> `id:activemerchant-active-merchant`
- **audio.cpp** (library) An all-in-one, pure C++ inference engine for audio models, powered by ggml. Supports TTS, STT, VAD, voice conversion, music generation, and more, with highly optimized performance. No Python dependency. _Use when:_ running audio models in a single C++ engine. <https://github.com/0xShug0/audio.cpp> `id:0xshug0-audio-cpp`
- **BentoML** (framework, Apache-2.0) The easiest way to serve AI apps and models - Build Model Inference APIs, Job queues, LLM apps, Multi-model pipelines, and more! _Use when:_ packaging and serving models or AI apps as APIs. <https://github.com/bentoml/BentoML> `id:bentoml-bentoml`
- **FineTrainers (conditioning fork)** (library, Apache-2.0) storytold's copy of Hugging Face's finetrainers (formerly cogvideox-factory): accessible training of video models, with LoRA training for LTX-Video, HunyuanVideo and CogVideoX in Diffusers. _Use when:_ you want to fine-tune open video-generation models with LoRA. <https://github.com/storytold/FineTrainers-Conditioning> `id:storytold-finetrainers-conditioning`
- **gsplat** (library, Apache-2.0) CUDA accelerated rasterization of gaussian splatting _Use when:_ you want a fast CUDA gaussian splatting library for training and rendering. <https://github.com/nerfstudio-project/gsplat> `id:nerfstudio-project-gsplat`
- **lmdeploy** (framework, Apache-2.0) LMDeploy is a toolkit for compressing, deploying, and serving LLMs. _Use when:_ compressing and serving LLMs efficiently. <https://github.com/InternLM/lmdeploy> `id:internlm-lmdeploy`
- **OpenLLM** (framework, Apache-2.0) Run any open-source LLMs, such as DeepSeek and Llama, as OpenAI compatible API endpoint in the cloud. _Use when:_ running open LLMs as OpenAI-compatible endpoints. <https://github.com/bentoml/OpenLLM> `id:bentoml-openllm`
- **oumi** (framework, Apache-2.0) Easily fine-tune (SFT/RL), evaluate, and deploy Qwen, Gemma, or any open agentic LLM/VLM! _Use when:_ you fine-tune, evaluate and deploy open models in one flow. <https://github.com/oumi-ai/oumi> `id:oumi-ai-oumi`
- **ray** (framework, Apache-2.0) Ray is an AI compute engine. Ray consists of a core distributed runtime and a set of AI Libraries for accelerating ML workloads. _Use when:_ scaling training, inference or agents across many machines. <https://github.com/ray-project/ray> `id:ray-project-ray`
- **stable-audio-tools** (framework, MIT) Stability AI's generative models and training code for conditional audio generation. _Use when:_ training or running open text-to-audio models. <https://github.com/Stability-AI/stable-audio-tools> `id:stability-ai-stable-audio-tools`
- **Transformers.js** (library) Hugging Face library that runs transformer models directly in the browser or Node via ONNX Runtime with a Python-like pipeline API, covering NLP, vision, audio and multimodal tasks with no server required. _Use when:_ you need embeddings, classification, depth estimation or other transformer inference client-side in a browser app or game without a backend. <https://github.com/huggingface/transformers.js> `id:transformers-js`
- **VITS Finetuning** (library, MIT) Efficiently finetunable version of a heavily modified VITS speech-synthesis model that can be trained on Colab. _Use when:_ you want to fine-tune a VITS text-to-speech voice on modest hardware. <https://github.com/storytold/vits-finetuning> `id:storytold-vits-finetuning`

### Apps, platforms, APIs and websites (20)

- **bifrost** (platform, Apache-2.0) Open-source, high-performance AI gateway that works as your LLM gateway, MCP gateway and agent gateway. One OpenAI-compatible API for 10,000+ models, with failover, load balancing, semantic caching, virtual keys, budgets and MCP Code Mode. Works with any SDK or agent and adds under 200µs of overhead at 5k RPS. _Use when:_ you want a high-performance open-source LLM gateway. <https://github.com/maximhq/bifrost> `id:maximhq-bifrost`
- **gateway** (platform, MIT) A blazing fast AI Gateway with integrated guardrails. Route to 1,600+ LLMs, 50+ AI Guardrails with 1 fast & friendly API. _Use when:_ you need a fast AI gateway with guardrails across many models. <https://github.com/Portkey-AI/gateway> `id:portkey-ai-gateway`
- **langfuse** (platform) Open source AI engineering platform: AI Gateway, agent observability, evals, and prompt/skill management, built on OpenTelemetry. One open platform for every AI call and every agent. Self-host or use Langfuse Cloud. _Use when:_ you need tracing, prompt management and evals for LLM apps. <https://github.com/langfuse/langfuse> `id:langfuse-langfuse`
- **Ollama** (app) Runs and manages open models such as Llama, Qwen and Mistral locally with a simple CLI and local API. _Use when:_ an agent or app needs a local model endpoint with no cloud dependency. <https://github.com/ollama/ollama> `id:ollama-ollama`
- **unsloth** (app, Apache-2.0) Local UI to run and train LLMs and diffusion models. Supports GGUF, MLX, Qwen3.8, DeepSeek-V4.1, MiniMax-H3, Gemma 4, FLUX and more. _Use when:_ you want to fine-tune and run models locally with less memory. <https://github.com/unslothai/unsloth> `id:unslothai-unsloth`
- **Blackbox AI** (platform) AI company whose site now presents secure AI infrastructure from training to inference with encrypted prompts; the reel presented it as an AI agent for builders. _Use when:_ evaluating Blackbox's current offering; confirm on the live site which product you are getting, since its positioning has changed. <https://www.blackbox.ai/> `id:blackbox-ai`
- **fluxgym** (app, MIT) Dead simple FLUX LoRA training UI with LOW VRAM support _Use when:_ you want to train a FLUX LoRA on your brand style or product with a simple UI. <https://github.com/cocktailpeanut/fluxgym> `id:cocktailpeanut-fluxgym`
- **gpustack** (platform, Apache-2.0) A GPU cluster manager for high-performance AI model serving (vLLM, SGLang) and on-demand SSH-accessible GPU instances. _Use when:_ you manage a GPU cluster that serves models. <https://github.com/gpustack/gpustack> `id:gpustack-gpustack`
- **Groq** (platform) Very fast hosted LLM inference on custom hardware. _Use when:_ latency matters, such as voice agents. <https://groq.com/> `id:groq`
- **Kiln** (app) Build, Evaluate, and Optimize AI Systems. Includes evals, RAG, agents, fine-tuning, synthetic data generation, dataset management, MCP, and more. _Use when:_ you want a desktop tool to build, evaluate and optimize AI systems. <https://github.com/Kiln-AI/Kiln> `id:kiln-ai-kiln`
- **lemonade** (app, Apache-2.0) Local AI server that discovers and runs optimized LLMs on your own GPUs and NPUs and serves them to local AI apps. _Use when:_ you want to discover and run local AI apps on your hardware. <https://github.com/lemonade-sdk/lemonade> `id:lemonade-sdk-lemonade`
- **LichtFeld-Studio** (app, GPL-3.0) Train, inspect, edit, automate, and export 3D Gaussian Splatting scenes from a single native application. _Use when:_ you want to train, inspect and export 3D Gaussian Splatting scenes in one app. <https://github.com/MrNeRF/LichtFeld-Studio> `id:mrnerf-lichtfeld-studio`
- **open-connector** (platform) Open-source auth gateway connecting 1700+ SaaS providers to AI agents through SDK, CLI, MCP, HTTP, and OpenAPI. _Use when:_ connecting agents to many SaaS apps through one auth gateway. <https://github.com/oomol-lab/open-connector> `id:oomol-lab-open-connector`
- **OpenRouter** (platform) Unified API and marketplace to call hundreds of models from many providers. _Use when:_ you want one key and API for many models. <https://openrouter.ai/> `id:openrouter`
- **OpenSecurityTraining2** (website) Free, self-paced university-style security courses covering assembly, debuggers, reverse engineering and malware analysis. _Use when:_ you want free, in-depth reverse-engineering courses rather than short tutorials. <https://ost2.fyi/> `id:opensecuritytraining2`
- **OWASP Juice Shop** (app) Intentionally insecure Node.js/Express/Angular web application covering the OWASP Top Ten and other realistic flaws, used for security trainings, awareness demos, CTFs and as a test target for security tools. _Use when:_ you need a legal, safe target to validate pentesting tools or train developers on web vulnerabilities. <https://github.com/juice-shop/juice-shop> `id:owasp-juice-shop`
- **skills-service** (platform, Apache-2.0) SkillTree is a micro-learning gamification platform supporting the rapid integration of a gamified tool training approach into new and existing applications. _Use when:_ you want a gamification platform that adds skills, points and badges to training apps. <https://github.com/NationalSecurityAgency/skills-service> `id:nationalsecurityagency-skills-service`
- **Synthesia** (platform) AI avatar video platform for presenter-style videos. _Use when:_ you need talking-avatar videos without filming. Follow consent rules for likenesses. <https://www.synthesia.io/> `id:synthesia`
- **Together AI** (platform) Cloud for running and fine-tuning open models. _Use when:_ you want hosted open-model inference or fine-tuning. <https://www.together.ai/> `id:together-ai`
- **Zeltser: Start Learning Malware Analysis** (website) Lenny Zeltser's roadmap for learning malware analysis, linking free resources for each stage from setting up a lab to reading code. _Use when:_ you are starting malware analysis and want the order to learn things in before choosing courses. <https://zeltser.com/start-learning-malware-analysis> `id:zeltser-malware-analysis-roadmap`

### Models, research and datasets (6)

- **CosyVoice** (model, Apache-2.0) Multi-lingual large voice generation model, providing inference, training and deployment full-stack ability. _Use when:_ generating multilingual speech with an open model. <https://github.com/QwenAudio/CosyVoice> `id:qwenaudio-cosyvoice`
- **FinGPT** (model, MIT) FinGPT: Open-Source Financial Large Language Models! Revolutionize 🔥 We release the trained model on HuggingFace. _Use when:_ you need open financial language models. For research only, not financial advice. <https://github.com/AI4Finance-Foundation/FinGPT> `id:ai4finance-foundation-fingpt`
- **Focal Frequency Loss** (research) Frequency-domain loss function for image reconstruction and synthesis. _Use when:_ training image-reconstruction or synthesis models and you want a frequency-domain loss function. <https://github.com/EndlessSora/focal-frequency-loss> `id:focal-frequency-loss`
- **joycaption** (model, Apache-2.0) JoyCaption is an image captioning Visual Language Model (VLM) being built from the ground up as a free, open, and uncensored model for the community to use in training Diffusion models. _Use when:_ you need captions for images, for example to prepare LoRA training data. <https://github.com/fpgaminer/joycaption> `id:fpgaminer-joycaption`
- **LTX-2** (model, Apache-2.0) Audio and video generation model with inference and LoRA trainer code. _Use when:_ a strong graphics card or rented GPU is available for consistent video shots. <https://github.com/Lightricks/LTX-2> `id:lightricks-ltx-2`
- **Practical Malware Analysis (book)** (research) No Starch Press textbook on static and dynamic malware analysis, debugging and hands-on labs. _Use when:_ you want the classic structured textbook for learning defensive malware analysis; some tools in it are dated but the method holds. <https://nostarch.com/malware> `id:practical-malware-analysis-book`

### Learning, examples and other (3)

- **llama-cookbook** (repository, MIT) Welcome to the Llama Cookbook! This is your go to guide for Building with Llama: Getting started with Inference, Fine-Tuning, RAG. We also show you how to solve end to end problems using Llama model family and using them on various provider services _Use when:_ building with Llama models using official examples. <https://github.com/meta-llama/llama-cookbook> `id:meta-llama-llama-cookbook`
- **Music-Source-Separation-Training** (repository, MIT) Repository for training models for music source separation. _Use when:_ you want to train or run state-of-the-art source separation models. <https://github.com/ZFTurbo/Music-Source-Separation-Training> `id:zfturbo-music-source-separation-training`
- **PMAT Labs** (repository, unknown) Lab files for the Practical Malware Analysis & Triage course by HuskyHacks (TCM Security). _Use when:_ you want hands-on malware-triage practice labs to pair with the PMAT course. <https://github.com/HuskyHacks/PMAT-labs> `id:huskyhacks-pmat-labs`

