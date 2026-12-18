# Session 2 (Class 2) Master Outline — AI Usage, Workflows, Agents & Verification (90 Minutes)

## Part 1: Free Domain-Specific Workflows (00–15 min)
* Deep Research & OSINT scoping (`Perplexity`, `Gemini Deep Research`, `ChatGPT`, `Consensus`)
* Transcription workflows (`YouTube` built-in + `Ask Gemini`, `NotebookLM`, `TurboScribe`, `Local Whisper` for offline/sensitive audio)
* Documentation & report preparation (`Claude Artifacts & Projects`, `Gemini Canvas`)
* Document comparison for contradictions & redlines (`NotebookLM`, `Claude`, `Kimi`)
* Presentation preparation (`Gamma`, `Napkin AI`, `Canva`, offline HTML decks)
* `"Ask Gemini"` for news summarization and YouTube video intelligence

## Part 2: 7 Major Free AI Platforms & Benchmarks (15–25 min)
* Feature & OPSEC breakdown: `Claude`, `Gemini`, `ChatGPT`, `DeepSeek`, `Grok`, `Kimi`, and Local `Llama` (`Ollama`)
* Free-tier comparison matrix and privacy boundaries
* Reading independent benchmarks (5 dimensions: Instruction Following, Reasoning/Math, Multimodal, Multilingual/Nepali, Agentic/Coding)
* Quick `"Which Tool for What?"` officer decision cheat sheet

## Part 3: Connectors, MCP, Skills & Automations (25–40 min)
* Native app Connectors and cloud OPSEC limits
* `MCP` (Model Context Protocol) architecture (Host/Client, Server, Tools/Resources/Prompts) + local read-only demo & real-world `nexaform-cms-mcp` case study (`22` Supabase tools, `cms://overview`, `stdio` vs. Docker `HTTP/SSE`)
* Creating reusable & project-shipped AI Skills (SOPs, Python compilers, `.docx` templates — real-life `project-delivery-report` & Nepali `daily-it-brief` from `github.com/nl56-py/skills-.git`)
* Workspaces & automations: Projects, `ChatGPT Dots`, `Gemini Scheduled Tasks / Task Mode` (+ free `n8n` / Google Alerts alternatives)
* Workspace hygiene: Cross-Chat Memory vs. Temporary Chat, Canvases/Artifacts, Custom Gems, and Least-Privilege/HITL approval gates

## Part 4: Google Antigravity, Swarms, Agentic AI & Local Stack (40–55 min)
* Google Antigravity command center (`/goal`, `/run-workflow`, `/teamwork`, `/swarm` with `@verifier` & `@monitor`)
* Multi-Agent Swarms comparison: Google Antigravity vs. Moonshot AI (`Kimi K2.5/K2.6 PARL`)
* Agentic AI basics (4-part loop) & visual self-hosted workflows with `n8n` + `Ollama`
* `GPT-6.3 Astra` 24-hour persistence: why it was hard before, what is possible now, and scope-creep safety rules
* `Claude Desktop` (local `MCP`) & free local powerhouse stack (`Ollama`, `Open WebUI`, `LM Studio`, `n8n Community`)

## Part 5: Prompt Engineering, Chain of Thought & Meta-Prompting (55–70 min)
* 5-Part Officer Prompt Formula & core prompting types (`Zero-Shot`, `Few-Shot`, `Role`, `Negative Constraints`, `XML Delimiters`, `Chaining`)
* Chain of Thought (`CoT`), Guided CoT, and Tree of Thoughts (`Competing Hypotheses`)
* Meta-Prompting workflow: using `Claude` first to architect reusable prompts before executing tasks
* 3 Universal Officer Prompts: Deep Research, Information Analysis, and Formal Report Generation

## Part 6: AI Media Detection, Provenance & Answer Verification (70–90 min)
* Identifying AI-generated Text, Image, Audio (voice clones/replay attacks), and Video/Deepfakes + detection tools
* `EXIF` vs. `C2PA` Content Credentials & how to verify (`verify.contentauthenticity.org`, `Gemini` app, offline `c2patool`)
* Google `SynthID` invisible watermarks (`synthid.com` & `support.google.com/gemini?p=verify_ai`)
* 5-Step AI Answer Verification Protocol: primary-source link audit, date/jurisdiction checks, two-model cross-check, `SIFT` lateral reading, and human sign-off
