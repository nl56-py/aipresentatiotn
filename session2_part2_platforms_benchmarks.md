# CLASS 2 — PART 2: The 7 Major Free AI Platforms & Benchmarks

**Audience:** Investigation Officers, National Investigation Department (NID), Nepal

**Core Objective:** Equip officers to choose the *right* free AI platform for each specific task and evaluate AI models objectively using benchmarks rather than marketing hype.

---

## 1. Deep Dive: The 7 Major Free AI Platforms

No single AI chatbot is the best at everything. An effective officer uses a **multi-tool free strategy**—matching the task to the platform's architectural strength while strictly respecting data-privacy boundaries.

### 1. Claude (Anthropic)

* **Free Features:** Access to Sonnet and Haiku models, live Web Search, **Artifacts** (dedicated side-by-side workspace for reports, tables, and code), file uploads, memory, and up to **5 Projects** (persistent folders with custom instructions and reference files). Usage is governed by rolling 5-hour and weekly message caps.
* **Operational Sweet Spot:** Formal documentation, executive intelligence briefs, redlining/comparing two documents, and nuanced analytical writing. Claude avoids the overly robotic or enthusiastic "AI tone" common in other models.
* **How Officers Should Use It:** Keep your 5 free Projects reserved for recurring departmental templates (e.g., *Daily Intel Brief*, *Statement Comparison*, *Formal English Polishing*).
* **Privacy / OPSEC Note:** Strong privacy default—Anthropic does not train on free consumer chats by default unless you explicitly opt in. Still cloud-hosted, so keep classified data out.

### 2. Google Gemini

* **Free Features:** Automatic model routing (dynamically steps up to stronger models when a query requires deeper reasoning), **Deep Research**, **Gemini Live** (real-time voice), **Canvas** (interactive drafting and code/HTML preview), image generation/editing, and deep native integration with **YouTube** and Google Workspace. Subject to rolling 5-hour and weekly limits.
* **Operational Sweet Spot:** Multimodal intelligence—especially summarizing long YouTube press briefings, synthesizing live news, and exporting drafts directly into Google Docs.
* **How Officers Should Use It:** Use Gemini as your daily media-monitoring and open-source research hub. Pair it with **NotebookLM** whenever you need strict, citation-backed analysis of up to 50 uploaded documents or audio files.
* **Privacy / OPSEC Note:** Cloud-hosted under your Google account; restrict to public OSINT, open-source media, and sanitized/non-sensitive drafts.

### 3. ChatGPT (OpenAI)

* **Free Features:** Unlimited text conversations on lighter models, plus capped access to file uploads, image generation, voice mode, Web Search, Deep Research, Projects, and **Temporary Chat** (sessions that aren't saved to history or used for memory).
* **Operational Sweet Spot:** Everyday all-rounder for rapid brainstorming, quick explanations, reformatting messy notes into structured tables, and generating quick Python/Excel formulas.
* **How Officers Should Use It:** Use **Temporary Chat** whenever running quick, one-off queries that you don't want lingering in your account history.
* **Privacy / OPSEC Note:** Smaller free context window than some competitors; never paste unredacted operational data.

### 4. DeepSeek

* **Free Features:** Effectively unlimited free web and mobile chat with strong reasoning, mathematical, and coding capabilities—without the strict 5-hour caps found on Western platforms.
* **Operational Sweet Spot:** Heavy step-by-step logical deduction, complex spreadsheet/data-cleaning scripts, financial/numeric cross-checking, and technical troubleshooting.
* **How Officers Should Use It:** Ideal when you need an AI to write a Python script to parse public CSVs, clean messy open-source datasets, or solve complex analytical logic puzzles without hitting a paywall.
* **Privacy / OPSEC Note:** **Strict Public-Data-Only Rule.** Because of data residency and retention policies, never input any internal, personal, or sensitive government information into the hosted DeepSeek web/app service.

### 5. Grok (xAI)

* **Free Features:** Free tier on `grok.com` and inside X (formerly Twitter) with tighter message rate limits, real-time web search, native X/Twitter indexing, and image generation.
* **Operational Sweet Spot:** **Real-time social media OSINT.** While other models rely on slower web crawlers, Grok sees breaking posts, trending hashtags, and public sentiment on X as events unfold.
* **How Officers Should Use It:** Track breaking public incidents, monitor viral narratives or coordinated disinformation spikes on X, and quickly gauge public reaction to major announcements.
* **Privacy / OPSEC Note:** Treat all social media summaries as unverified leads—Grok summarizes what people are *saying* on X, not necessarily what is *true*.

### 6. Kimi (Moonshot AI)

* **Free Features:** Generous free web and app access featuring web search and notably high file-upload and long-context document reading capacity.
* **Operational Sweet Spot:** Digesting massive, hundreds-of-pages-long **public** PDFs—such as national budgets, parliamentary bills, corporate annual reports, or lengthy legal gazettes—when other free tiers reject the file size.
* **How Officers Should Use It:** Upload a 250-page public policy document and ask Kimi to extract every clause mentioning a specific sector, budget allocation, or agency.
* **Privacy / OPSEC Note:** **Strict Public-Data-Only Rule.** Use exclusively for publicly available documents and open-source research.

### 7. Llama (Meta AI & Open-Weight Local Deployment)

* **Free Features:** Accessible for free via Meta AI (`meta.ai`, WhatsApp, Messenger) and free web inference hubs—but its true superpower is that it is **open-weight**, meaning anyone can download and run it **100% free and offline** on their own hardware using **Ollama** or **LM Studio**.
* **Operational Sweet Spot:** **Air-gapped / Sensitive Text Processing.** When run locally on an NID workstation, zero bytes leave the building.
* **How Officers Should Use It:** Install Ollama + Open WebUI on an internal PC to summarize confidential memos, clean sensitive notes, or run offline RAG over internal case files with zero cloud leakage.
* **Privacy / OPSEC Note:** **Gold Standard for OPSEC** *only when run locally offline*. (Note: The hosted `meta.ai` / WhatsApp version is still a cloud service and follows normal cloud OPSEC rules.)

---

## 2. Master Comparison Matrix (Free Tiers)

| Platform | Free Tier Limits | Standout Superpower | Best Investigative Use Case | OPSEC / Privacy Tier |
| --- | --- | --- | --- | --- |
| **Claude** | 5-hr & weekly caps | Best prose, Artifacts, 5 Projects | Formal reports, redlining, nuanced analysis | Cloud (No training by default) |
| **Gemini** | 5-hr & weekly caps (Auto routing) | YouTube/Workspace, Deep Research, Live | Video/news briefings, OSINT synthesis | Cloud (Public/Sanitized only) |
| **ChatGPT** | Unlimited light chat; capped tools | All-rounder, Projects, Temporary Chat | General Q&A, quick drafts, brainstorming | Cloud (Use *Temporary Chat*) |
| **DeepSeek** | Effectively unlimited free chat | Strong reasoning, math & coding | Logic puzzles, data/script generation | **Public Data Only** |
| **Grok** | Tighter free message caps | Real-time X (Twitter) integration | Breaking news & social media OSINT | Cloud (Verify all social claims) |
| **Kimi** | Generous free doc/web limits | Ultra-long PDF & file ingestion | Digesting huge public gazettes/reports | **Public Data Only** |
| **Llama (Local)** | Unlimited (hardware-bound) | Open-weight; runs **100% offline** | Sensitive/internal text processing | **Best OPSEC (Air-Gapped)** |

---

## 3. Understanding Benchmarks & The "Which Tool for What?" Guide

Every few weeks, AI companies publish flashy charts claiming their new model is "#1 in the world." Officers must know how to cut through marketing hype and read independent leaderboards (such as **BenchLM**, which aggregates independent evaluations across 200+ models).

### Why a Single "#1" Badge Is Misleading

Top frontier models (Claude, Gemini 4, GPT-6) frequently have **overlapping confidence intervals**—meaning on general tasks they are statistically tied, while differing sharply on specific skills. Instead of looking at one overall score, evaluate models across **5 operational dimensions**:

1. **Instruction Following (IF):** Does the model strictly obey negative constraints (e.g., *"Only use facts from this text; output a 4-column table; do not speculate"*)? High IF is critical for intelligence reporting.
2. **Reasoning (RE) & Math (MA):** Multi-step logical deduction, timeline consistency checks, and financial/numeric verification.
3. **Multimodal & Groundedness (MM):** Accuracy when reading charts, scanned tables, PDFs, and videos without inventing details that aren't visibly present.
4. **Multilingual Fidelity (ML):** How accurately the model handles **Nepali (Devanagari)**, Hindi, and regional idioms without distorting legal or official meaning.
5. **Agentic & Coding (AG / CO):** Reliability when calling external tools, chaining multi-step web searches, or writing quick data-cleaning scripts.

### Quick Officer Decision Cheat Sheet

* **Need cited web facts fast?** → **Perplexity** or **Gemini Deep Research**
* **Need to compare 10 PDFs or audio with citations?** → **NotebookLM**
* **Need a polished, formal intelligence report?** → **Claude**
* **Need to summarize a 1-hour YouTube press briefing?** → **Ask Gemini**
* **Need real-time X / social media pulse?** → **Grok**
* **Need heavy logic/coding on public data with no message caps?** → **DeepSeek**
* **Need to process confidential/internal notes offline?** → **Local Llama (via Ollama) + Local Whisper**
