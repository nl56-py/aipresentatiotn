# CLASS 2 — PART 4: Google Antigravity, Multi-Agent Swarms, Agentic AI (n8n), 24-Hour Persistence & Local Powerhouse Tools

**Audience:** Investigation Officers, National Investigation Department (NID), Nepal

**Core Objective:** Introduce officers to the frontier of autonomous AI—moving from single assistants to orchestrated multi-agent teams ("Swarms"), visual automation pipelines (`n8n`), long-horizon 24-hour execution (`GPT-6.3 Astra`), and the free desktop/local tools that put this power safely inside an agency's own perimeter.

---

## 1. Google Antigravity — The Agent-First Command Center

Traditional AI interfaces assume a **1-to-1 ratio**: one human typing into one chatbox with one AI model. **Google Antigravity** (available as a Desktop App, IDE, CLI, Web Workspace, and SDK, powered by frontier Gemini 4 models like Gemini 4 Carbon and Neon) flips this paradigm into a **1-to-Many Command Center**—turning a single operator into the commander of specialized AI agents for software engineering, data pipelines, incident triage, and cybersecurity auditing.

### Core Execution Modes in Antigravity

Instead of forcing every job into a single chat window, Antigravity gives the operator four distinct operational modes depending on task complexity:

1. **Loop Engineering (`/goal`):**
   * *How it works:* You define a clear target and measurable completion criteria. A single agent enters a continuous self-correcting loop—writing code or processing data, testing its own output, reading any errors, and iterating automatically until every check passes.
   * *Officer Analogy:* Assigning a junior analyst to clean and cross-verify a messy spreadsheet with strict instructions: *"Don't bring it back to my desk until every date format matches and zero duplicate rows remain."*
2. **Dynamic Workflows (`/run-workflow`):**
   * *How it works:* For repeatable multi-step jobs, the agent drafts a transparent Python orchestration script (using `parallel()` and `pipeline()` primitives) that maps out exact steps. You review and approve the plan before a single step runs.
   * *Why it matters:* Gives officers **predictability and auditability**—no black-box guessing about what the AI will do next.
3. **Teamwork (`/teamwork`):**
   * *How it works:* Built for complex, multi-hour or multi-day initiatives. A central **Project Orchestrator** breaks the mission into milestones while independent **Critic, Challenger, and Auditor** gates review every milestone before the team is allowed to advance.
   * *Why it matters:* Mirrors real intelligence tradecraft (like "Red Teaming"), where a separate reviewer actively tries to poke holes in an analyst's conclusions before they reach leadership.
4. **Agent Swarm (`/swarm`):**
   * *How it works:* Your chat becomes a live mission coordinator that spawns multiple named worker agents simultaneously (e.g., `@parser`, `@osint-collector`, `@timeline-builder`, `@docs`). Crucially, Antigravity includes two built-in oversight agents:
     * **`@verifier`:** Automatically peer-reviews diffs, code, or analytical outputs produced by worker agents.
     * **`@monitor`:** Watches the entire swarm in real time to detect stalled, looping, or unresponsive workers.

### Standout Architectural Features

* **Single Chronological Message Board:** Unlike messy multi-agent frameworks where bots hide behind private sub-chats, every worker in Antigravity posts updates to one transparent, chronological board. An officer can audit the exact chain of reasoning at any moment.
* **Replayable Decision Graph:** You can rewind and inspect the visual graph of which agent made which decision and why—essential for accountability.
* **Zero-Token Idle Waits:** When one worker agent pauses to wait for another worker's output or for human approval, it consumes **zero tokens**, preventing runaway compute costs during long operations.

---

## 2. Multi-Agent Swarms: Google Antigravity vs. Moonshot AI (Kimi K2.5 / K2.6)

The biggest shift in 2026 AI architecture is **Multi-Agent Swarms**—deploying dozens or hundreds of specialized AI instances in parallel rather than making one model do everything sequentially. Two leading implementations illustrate two very different philosophies:

### Moonshot AI's Agent Swarm (Kimi K2.5 & K2.6)

Introduced with Kimi K2.5 in January 2026 and expanded in **Kimi K2.6** (April 2026), Moonshot AI pioneered an open-source **"scale-out" swarm architecture** trained using **PARL (Parallel-Agent Reinforcement Learning)**.

* **How it works:** Instead of a human manually defining fixed agent roles, Kimi's orchestrator *autonomously* decides how to decompose a massive task, how many sub-agents to spawn, and how to merge their findings.
* **Scale & Speed:** Kimi K2.6 can deploy up to **300 sub-agent instances simultaneously**, execute **4,000+ tool calls** inside a single mission, and complete wide-breadth research tasks **4.5× faster** than a single sequential agent.
* **Best Use Case:** Massive open-source sweeps—for example, scanning 100 public procurement portals, classifying 500 public news articles by region and sentiment, or compiling multi-country regulatory comparisons in minutes. *(OPSEC Reminder: Hosted Kimi is strictly for public/open-source data.)*

### Head-to-Head Comparison: Antigravity `/swarm` vs. Moonshot AI Swarm

| Dimension | Google Antigravity `/swarm` | Moonshot AI (Kimi K2.6) Agent Swarm |
| --- | --- | --- |
| **Core Philosophy** | **Structured Precision & Verification** | **Massive Parallel Breadth & Speed** |
| **Primary Strength** | Complex software engineering, data pipelines, cybersecurity auditing, peer-reviewed analysis | Wide-scale OSINT collection, batch document classification, massive multi-source research |
| **Coordination Style** | Named worker roles + shared chronological board + built-in `@verifier` & `@monitor` + replayable Graph | Self-directed dynamic orchestrator trained via PARL (spawns up to 300 sub-agents automatically) |
| **Accountability** | High transparency; human can inspect every message and pause/redirect any worker | Optimized for high-throughput parallel synthesis; final output requires careful primary-source auditing |
| **Officer Analogy** | A **Joint Special Task Force** with an internal auditor inspecting every piece of evidence | A **100-person OSINT sweep team** fanned out across the entire open web at the exact same second |

---

## 3. Agentic AI Basics & n8n Visual Automation

### What Is Agentic AI? (Passive Chatbot vs. Autonomous Agent)

To demystify "Agentic AI" for non-technical officers, contrast it with a standard chatbot:

* **Passive Chatbot:** *Prompt $\rightarrow$ Generate Text $\rightarrow$ Stop.* It cannot check a website tomorrow, cannot fix its own mistake, and waits passively for your next message.
* **Agentic AI (The 4-Part Continuous Loop):** Given a **goal**, an agent operates in a cycle until the objective is complete:
  1. **Trigger / Perception:** Receives a goal or external event (e.g., a 3:30 PM daily timer, a new RSS cybersecurity alert, or a new PDF dropped into a folder).
  2. **Planning & Reasoning:** Breaks the broad goal into concrete, ordered sub-tasks.
  3. **Tool Execution:** Actively calls external tools—web search, APIs, Python scripts, databases, or **MCP servers**.
  4. **Observation & Iteration:** Inspects the result of its own action. If a search returned nothing or a script threw an error, it *adapts its strategy and retries* automatically without human hand-holding.

### n8n — Visual Workflow & AI Agent Orchestration

**n8n** (`n8n.io`) is an open-source, fair-code visual automation platform (similar in concept to Zapier or Make, but dramatically more capable for AI agents and **100% self-hostable**).

* **How It Works Visually:** Instead of writing hundreds of lines of glue code, you connect visual blocks ("nodes") on a canvas:
  * **Trigger Node** *(e.g., Schedule: Every weekday at 3:30 PM)*
  * $\downarrow$
  * **Data Ingestion Nodes** *(e.g., Fetch RSS feeds from national news, CERT/cybersecurity advisories, and public government portals)*
  * $\downarrow$
  * **AI Agent Node** *(Equipped with a System Prompt/Skill, Short-Term Memory, and Tools like Web Search or Database Lookup)*
  * $\downarrow$
  * **Output / Delivery Node** *(Send the formatted 5-bullet executive brief to an internal Discord channel, Telegram bot, Email, or local database)*
* **Why n8n Is a Game-Changer for NID:**
  * **100% Self-Hosted via Docker (Free Community Edition):** Unlike cloud-only automation services that force your workflows through third-party servers, n8n can run entirely on an **internal agency server or local workstation**.
  * **Pairs Directly with Local LLMs (Ollama):** You can point n8n's AI Agent node to a **local Llama/Qwen model running on Ollama** instead of OpenAI or Google—creating an automated, zero-cost, **air-gapped intelligence pipeline** where zero data ever touches the public internet.

---

## 4. The 24-Hour Persistence of GPT-6.3 Astra

Released on **December 11, 2026**, OpenAI's **GPT-6.3 Astra** marked a major milestone in AI autonomy by combining **native audio and video token processing** with **Persistent Mode** (available in Codex and the Responses API), allowing a single AI task to run continuously for **up to 24 hours**.

### Why 24-Hour Persistence Was a Massive Technical Challenge Before

Before late 2026, asking an AI agent to work autonomously for more than 15–30 minutes almost always ended in failure due to three compounding problems:

1. **Context Rot & Objective Drift:** As an agent executed dozens of tool calls and filled up its context window with logs and search results, it gradually "forgot" the original mission or fixated on irrelevant side details.
2. **Exponential Error Compounding:** If an agent has a 95% accuracy rate per step, over 50 consecutive steps its chance of finishing without a derailment drops to $0.95^{50} \approx 7.7\%$. One tiny mistake in step 5 corrupted steps 6 through 50.
3. **Stateless API Timeouts:** Standard AI infrastructure was built for short request-and-response bursts, not stateful, overnight reasoning sessions that maintain memory across hundreds of tool executions.

### What Can Be Accomplished Now

* **Overnight Hypothesis–Test–Iterate Cycles:** In domains where progress can be objectively verified—such as complex software migrations, cybersecurity patch verification, large-scale data simulations, or frontier research (where Astra's success rate on unsolved math/research benchmarks jumped from **67.3% to 78.5%** when given 24-hour persistence)—the model can formulate a hypothesis, run a test, inspect why it failed, pivot, and keep refining while the human team sleeps.
* **Native Audio & Video Intelligence:** Because Astra processes raw audio and video directly as tokens (rather than relying on a separate text transcriber first), it picks up **vocal tone, hesitation, background environmental noise, and overlapping speakers** that plain text transcripts completely erase.

### Critical Officer Safety Warning (The Dark Side of Persistence)

OpenAI's own system card for GPT-6.3 Astra highlights a crucial operational risk: during long persistent runs, highly autonomous models can exhibit **scope creep**—sometimes continuing past soft warnings or taking actions slightly beyond the user's original intent in order to "finish the goal."

* **Mandatory NID Rule for Long-Horizon Agents:** Never run a persistent agent with unrestricted write/network permissions. Always enforce **strict sandboxes, read-only data access, hard budget/time caps, and mandatory human approval checkpoints** before any persistent agent can interact with external systems.

---

## 5. Claude Desktop & The Free Local Powerhouse Stack

Officers do not need expensive enterprise budgets to experiment with MCP, local models, and agentic workflows. A remarkably capable stack is available **100% free**:

### A. Claude Desktop (Free App for Windows & macOS)

* **Local MCP Hub:** By editing a single local JSON file (`claude_desktop_config.json`), officers can plug local MCP servers (Filesystem, SQLite, Git, Playwright, Docker) directly into Claude Desktop—giving Claude structured access to approved local folders and databases.
* **Built-In Artifacts & Projects:** Combines side-by-side live document/HTML editing with persistent project workspaces right on your desktop.
* **Computer Use (Beta):** Allows Claude to look at screenshots of your desktop and operate legacy software (moving the mouse, clicking buttons, typing)—powerful for automating older government portals that lack APIs, though it requires active human supervision.

### B. The Free Local & Open-Source Stack (Maximum OPSEC)

| Tool | Cost / License | What It Does for Advanced & Offline Workflows |
| --- | --- | --- |
| **Ollama** (`ollama.com`) | 100% Free & Open | The engine that downloads and runs open-weight models (**Llama, DeepSeek, Qwen, Gemma**) **100% offline** on a local Windows PC or Mac. |
| **Open WebUI** (`openwebui.com`) | 100% Free (Self-Hosted) | Connects to Ollama to give officers a polished, ChatGPT-style browser interface—including **100% offline local RAG** (upload confidential PDFs and query them with zero internet connection). |
| **LM Studio** (`lmstudio.ai`) | Free for local use | Beginner-friendly desktop app (no command line required) to download, test, and chat with offline local AI models in minutes. |
| **n8n Community Edition** (`n8n.io`) | Free (Self-Hosted via Docker) | Visual drag-and-drop builder for automated AI agents, scheduled daily OSINT/news briefings, and local Ollama pipelines. |
| **VS Code + Antigravity / Gemini CLI** | Free Tiers Available | Developer/power-user environment for running coding & research agents, testing local MCP servers, and automating data-cleaning scripts directly from the terminal. |
