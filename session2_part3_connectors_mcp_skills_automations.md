# CLASS 2 — PART 3: Advanced Ecosystem Features — Connectors, MCP, Skills, Workspaces & Automations

**Audience:** Investigation Officers, National Investigation Department (NID), Nepal

**Core Objective:** Move officers beyond manual copy-paste chatting into connected, standardized, and automated AI workflows—understanding *how* modern AI connects to real data (Connectors & MCP), *how* to package repeatable departmental procedures (Skills & Projects), *how* background automations work (ChatGPT Dots & Gemini Scheduled Tasks), and the critical workspace/OPSEC features that tie everything together.

---

## 1. Connectors (Native App Integrations)

In the early days of generative AI, every interaction required manual copy-pasting: copying an email, pasting it into a chatbot, copying the reply, and pasting it back into a document. **Connectors** eliminate this friction.

* **What They Are:** Pre-built, official bridges maintained by AI providers (OpenAI, Anthropic, Google) that link an AI assistant directly to everyday cloud platforms—such as Google Drive, Gmail, Google Calendar, Microsoft 365, Slack, Notion, or GitHub.
* **How They Work:** You authenticate once using standard OAuth (just like signing into an app with Google/Microsoft) and grant specific permissions. Once connected, you can ask the AI to *"Find the latest meeting notes in Drive and draft a follow-up email"* without uploading a single file manually.
* **Operational Trade-off for NID:** Connectors are fast and zero-code, making them ideal for **non-sensitive administrative coordination, public research folders, and personal productivity**. However, because they rely on cloud-to-cloud APIs, they must **never** be linked to classified intelligence drives or restricted official email accounts.

---

## 2. MCP (Model Context Protocol) — Deep Dive & Practical Approach

If Connectors are pre-built bridges to popular consumer apps, **MCP (Model Context Protocol)** is the universal engineering standard that lets you connect *any* AI to *any* custom tool, local folder, or internal database.

### The Core Problem MCP Solves ("USB-C for AI")

Before MCP, connecting AI models to external systems suffered from the **$N \times M$ integration problem**: if you had 5 different AI apps (Claude, ChatGPT, Gemini, VS Code, Antigravity) and 10 different data sources (local files, SQLite databases, OSINT scrapers, internal portals), engineers had to write $5 \times 10 = 50$ separate custom integrations.

**MCP solves this like USB-C solved hardware cables:** You build or install **one standardized MCP Server** for a data source, and *any* MCP-compatible AI app plugs into it immediately.

### How MCP Architecture Works (Under the Hood)

MCP operates on a clean client-server model:

1. **MCP Host / Client:** The AI application the officer interacts with (e.g., **Claude Desktop**, **Google Antigravity**, **VS Code**, or a local agent). The client asks the server what capabilities it has and sends structured requests when needed.
2. **MCP Server:** A lightweight program (often launched locally via `npx`, Python, or Docker, or hosted remotely over HTTP) that wraps a specific data source or tool—such as a local folder on your PC, a SQLite database, a web browser (Playwright), or an OSINT API.
3. **Transport Layer (Local vs. Remote):**
   * **Local (`stdio`):** The MCP server runs directly on the officer's own machine. The AI client talks to it over local standard input/output—no open network ports, fast, and easy to lock down.
   * **Remote (`Streamable HTTP / SSE`):** Connects to a centralized internal or cloud server (useful if an agency hosts a shared internal reference database behind a firewall).

### The 3 Primitives Exposed by Every MCP Server

When an MCP server connects to an AI client, it can expose three standardized building blocks:

* **Tools (Model-Controlled Actions):** Executable functions the AI can call to *do* something—for example, `search_local_files(keyword)`, `query_sqlite_db(sql)`, or `fetch_webpage(url)`.
* **Resources (Application-Controlled Context):** Read-only data objects the AI can inspect—such as log files, database schemas, PDFs, or configuration records.
* **Prompts (User-Controlled Templates):** Pre-written, standardized prompt workflows stored inside the server so users can trigger complex queries with a single slash command.

### Practical Approach for Your Live Demo

To make MCP concrete for NID officers, show **both** a minimal local sandbox demo and a real-world production system:

#### A. Minimal Sandbox Demo: Local Read-Only Folder

1. Create a sanitized mock folder on your laptop (e.g., `C:\NID_Training_Demo\Public_Press_Releases`) containing 10 text/PDF files of fictional or public news reports.
2. Connect a local **Filesystem MCP Server** (configured as **read-only**) inside **Claude Desktop** or **Antigravity**.
3. Ask the AI: *"Scan the training folder, find every file mentioning 'Border Checkpoint B', and build a chronological table of dates and reported incidents with the exact source filename."*
4. **Key Takeaway for Officers:** Notice that you never manually uploaded 10 files—the AI reached into the approved folder via MCP, read only what it was authorized to see, and synthesized the answer. *(OPSEC reminder: Even with local MCP, if the AI model itself is cloud-hosted like Claude, the text read by the MCP server is sent to the cloud model to generate an answer. For truly classified local files, pair MCP with a **Local LLM via Ollama**.)*

#### B. Real-Life Production Case Study: Nexaform CMS MCP Server (`nexaform-cms-mcp`)

To see how a real Nepali technology firm connects AI agents directly to a live website, database, and file storage, examine **`nexaform-cms-mcp`** from `github.com/nl56-py/skills-` (subdirectory `nexaform-cms-mcp/`):

* **Engineering Stack:** Built in **TypeScript** using `@modelcontextprotocol/sdk` (`McpServer`, `StdioServerTransport`, `SSEServerTransport`), `@supabase/supabase-js` (PostgreSQL database + `admin-media` Storage bucket), **`zod`** (strict schema validation blocking malformed AI inputs), and `dotenv`.
* **Read-Only Resource Exposed (`cms://overview`):** Returns a structured JSON overview containing system metadata, the media bucket name (`admin-media`), whether service-role authentication is configured, and all six database tables (`blog_posts`, `case_studies`, `job_positions`, `job_applications`, `contact_submissions`, `free_audit_requests`).
* **19+ Real Domain Tools (`22` registered tools on `tools/list`) Across 5 Operational Modules:**
  * **Media (`src/tools/media.ts`):** `cms_upload_media` (upload from local path, URL, or base64 to CDN), `cms_list_media`.
  * **Blog Posts (`src/tools/blogs.ts`):** `cms_list_blogs`, `cms_get_blog`, `cms_create_blog`, `cms_update_blog`, `cms_delete_blog`.
  * **Portfolio / Case Studies (`src/tools/projects.ts`):** `cms_list_projects`, `cms_get_project`, `cms_create_project`, `cms_update_project`.
  * **Careers & Hiring (`src/tools/careers.ts`):** `cms_list_jobs`, `cms_create_job`, `cms_list_applications`, `cms_update_application_status` (`reviewing`, `interview`, `rejected`, `offered`).
  * **Leads, HMS & UX Audits (`src/tools/leads.ts`):** `cms_list_contact_submissions`, `cms_update_contact_status`, `cms_list_audit_requests`, `cms_update_audit_status`, `cms_list_hms_leads`, `cms_update_hms_lead_status`, `cms_create_hms_lead`.
* **Two Transport Options (Local vs. Remote):**
  * **Option 1 — Local `stdio` (`src/index.ts` → `dist/index.js`):** Antigravity, Claude Desktop, Cursor, or Continue spawns `node dist/index.js` locally over `stdin`/`stdout` (sending all logs to `console.error` / `stderr` so `stdout` stays reserved strictly for clean JSON-RPC traffic!).
  * **Option 2 — Remote `HTTP + SSE` (`src/remote.ts` → `dist/remote.js` + `Dockerfile`):** Runs a Node HTTP server on port `3001` exposing `GET /health`, `GET /sse`, and `POST /message` secured with `MCP_API_KEY` (`Authorization: Bearer <token>` or `?apiKey=...`). Any remote teammate connects cleanly via `npx -y mcp-remote` without cloning the backend code.

> **Sanitized Antigravity Config Example (`.gemini/config/mcp_config.json` — Local `stdio` Mode):**
> ```json
> {
>   "mcpServers": {
>     "nexaform-cms": {
>       "command": "node",
>       "args": ["C:\\path\\to\\skills-\\nexaform-cms-mcp\\dist\\index.js"],
>       "env": {
>         "SUPABASE_URL": "<YOUR_SUPABASE_URL>",
>         "SUPABASE_SERVICE_ROLE_KEY": "<YOUR_SUPABASE_SERVICE_ROLE_KEY>"
>       }
>     }
>   }
> }
> ```
> *Real-World Prompt Example:* *"Upload `cover.png` via `cms_upload_media`, draft a published article in `blog_posts`, then list recent job applications and summarize top candidates."* *(Security rule: `SUPABASE_SERVICE_ROLE_KEY` grants full read/write database access—treat MCP keys cleanly via `.env`, never commit secrets into repos, and apply strict approval before calling destructive tools like `cms_delete_blog`.)*

---

## 3. AI Skills & Project-Shipped Skills — Reusable SOPs for Office Work

Many officers confuse **MCP** and **Skills**. Use this simple operational distinction:

* **MCP gives the AI hands** (access to tools, files, and databases).
* **Skills give the AI a training manual + toolkit** (exact Standard Operating Procedures, scripts, and templates for *how* to do a job).

### What Are Project-Shipped Skills?

A **Skill** is a portable, reusable package—centered around a structured `SKILL.md` file bundled directly inside a project or organization repository alongside **helper scripts (`scripts/`)**, **styled templates (`templates/`)**, and **verification gates**. Instead of relying on officers to remember 20 lines of formatting rules every morning, **project-shipped skills** package institutional procedures right alongside the codebase so Antigravity, Claude, or Codex executes them consistently on demand.

### Anatomy of a Well-Built Skill

1. **YAML Frontmatter & Trigger Description:** Tells the AI *when* to activate this skill (e.g., *"Use whenever asked to audit a repo or compile a daily Nepali IT brief"*).
2. **Step-by-Step Operational Workflow:** Strict sequential logic (*Step 1: Audit/Research → Step 2: Structure/Synthesize → Step 3: Compile Deliverable → Step 4: Verify Gates*).
3. **Bundled Scripts & Corporate Templates:** Deterministic Python/Node compilers + `.docx`/layout templates so AI focuses on reasoning while deterministic code guarantees crisp formatting.
4. **Hard Constraints & Verification Checklist:** Rules banning fabrication and running automated checks (`0` unparsed tables, exact signatories, non-empty output) before delivery.

### Real-Life Case Study: Project-Shipped Skills Used by Nexaform (`github.com/nl56-py/skills-`)

Nexaform Technologies ships two production skills directly inside its repository (`nl56-py/skills-`), illustrating how real teams standardize recurring deliverables:

#### 1. `project-delivery-report` (`SKILL.md` + `scripts/build_report.py` + `templates/nexaform_template.docx`)
* **Problem Solved:** Manually documenting full-stack client software portals for institutional handover used to take days and risked inconsistent formatting.
* **4-Step Shipped Workflow:**
  1. **Codebase Audit:** Scans `package.json`, pages, `/api/**` handlers, SQL migrations/RLS, RBAC, security headers, and SEO (`sitemap.ts`, `robots.ts`, `llms.txt`).
  2. **Author 7 Module Specs (`docs/`):** Produces numbered specifications (`01_EXECUTIVE_SUMMARY_AND_SCOPE.md` through `07_LIMITATIONS_MAINTENANCE_AND_HANDOVER.md`) including OWASP Top 10 (`A01`–`A10`), Answer Engine Optimization (`AEO`), ASCII architecture diagrams, and Admin HUD wireframes.
  3. **Deterministic `.docx` Compilation (`scripts/build_report.py`):** Injects those 7 specs into `templates/nexaform_template.docx`—preserving the Nexaform Technologies letterhead, corner wave graphics, brand palette (`#101F46` navy / `#B45309` amber), repeating zebra tables, Chairman sign-off block, and domain headers.
  4. **Mandatory Verification Gate:** Runs automated Python checks verifying the Executive Summary begins immediately on Page 2, **zero raw Markdown pipes (`|`) remain unparsed**, and client signatory details match identically.

#### 2. `daily-it-brief` (`daily-it-brief/SKILL.md` + `daily-it-brief/scripts/generate_brief.py` + `daily-it-brief/templates/brief_template.docx`)
* **Problem Solved:** Producing an executive daily IT, Cybersecurity, AI, and Strategic Technology briefing in formal **Nepali (Bikram Sambat)** every morning across dozens of local and global sources.
* **5-Step Multi-Agent + Script Workflow:**
  1. **BS Date Resolution & Setup:** Resolves today's exact **Bikram Sambat** date (`YYYY/MM/DD`) and checks `python-docx`.
  2. **4 Parallel Research Subagents:** Dispatches `Nepal Gov IT Researcher`, `Nepal FinTech & Tech Researcher`, `Global Cyber & Vulns Researcher` (CISA KEV/CVEs), and `AI & Strategic Tech Researcher` simultaneously across the last 24–48 hours.
  3. **Structured 8-Section Nepali JSON (`brief_data.json`):** Synthesizes findings into formal Nepali (`१. समग्र सारांश` through `८. सुरक्षा विश्लेषण` with English risk leads).
  4. **Template Compilation (`generate_brief.py`):** Compiles `IT_Brief_YYYY_MM_DD.docx` preserving A4 margins and embedded **Kokila** Nepali fonts.
  5. **Automated Heading Verification:** Confirms output exists and validates every `Heading 1–3` entry before presenting the `.docx` to leadership.

*(How MCP + Project-Shipped Skills Work Together in Practice: Use `daily-it-brief` to research today's security briefing, run `generate_brief.py` to create the `.docx`, or use `nexaform-cms-mcp` tools to publish insights directly to the website—**Skills govern the disciplined workflow; MCP connects the live tools**.)*

### Practical Step-by-Step: How to Create Your Own Office Skill

Walk officers through building a reusable **"Daily Public Threat Brief Skill"**:

* **Step 1 — Identify a High-Frequency Task:** Pick something done daily or weekly (e.g., turning 5 raw news articles into a 4:00 PM briefing note).
* **Step 2 — Draft the Blueprint:** Write clear, numbered instructions:

> **Skill Name:** `daily-osint-brief`
> **When to Use:** Whenever given raw news articles, press releases, or transcripts to summarize for a daily briefing.
> **Instructions:**
> 1. Extract only verifiable facts (Who, What, When, Where).
> 2. Separate **Confirmed Official Statements** from **Unverified Media Speculation**.
> 3. Highlight any mention of critical infrastructure, cyber incidents, or border/security logistics.
> 4. Format strictly into: (a) 3-Bullet Executive Takeaway, (b) Chronology Table, (c) Named Entities List, (d) Source Links.
> 5. Tone: Neutral, concise, third-person intelligence style. Zero adjectives or hype.

* **Step 3 — Test & Refine:** Run the skill on 2–3 sample public articles. If the AI adds fluff or misses a date format, tighten the constraint line.
* **Step 4 — Deploy:** Save it as a `SKILL.md` folder inside your project (or paste into a **Project** / **Custom Gem**), pairing it cleanly with a `.docx` compiler script when formal deliverables are required!

---

## 4. Workspace Features & Background Automations

### A. Projects (Claude Projects, ChatGPT Projects, Gemini Gems/Workspaces)

* **What They Are:** Dedicated, self-contained folders inside your AI platform that permanently bundle three things together: **Custom System Instructions + Reference Knowledge Files + All Related Chats**.
* **Why They Matter for Daily Office Work:** Without Projects, every new chat starts with amnesia—you have to re-upload policy manuals and re-explain formatting rules over and over. With a Project (e.g., *"Procurement & Regulatory Analysis"*), you upload the sanitized reference acts/guidelines once, set the formatting rules once, and every conversation inside that folder automatically inherits the full context.

### B. ChatGPT Dots (Always-On Background Agents)

* **What They Are:** Introduced by OpenAI in September 2026 (powered by GPT-6 Astra), **Dots** are persistent, always-on personal AI agents inside ChatGPT that keep working on your goals *in the background between chats*.
* **How They Work:**
  * Each Dot operates with its own **cloud computer and web browser**, connects to authorized apps (email, calendar, Slack, Zapier plugins), remembers ongoing preferences, and wakes up on a schedule or when external events trigger it.
  * **Custom Rules & Approval Gates:** You explicitly define boundaries—for example, allowing a Dot to read public web pages and draft a summary autonomously, while requiring your **manual approval** before it ever sends an email or modifies a document.
* **Practical Intelligence / Office Use Cases:**
  * **Continuous OSINT / Public Portal Radar:** Checking public government tender sites, regulatory notice boards, or cybersecurity advisories every morning and alerting you *only* when something new is posted.
  * **Pre-Shift Triage:** Organizing non-sensitive incoming newsletters/RSS digests and preparing a ready-to-read briefing before your workday starts.
  * **Long-Term Project Tracking:** Monitoring multi-week administrative deadlines and nudging you when follow-ups are overdue.
* **Availability & OPSEC Note:** Dots are available on **paid plans** (Pro, Business, Enterprise) and run in OpenAI's cloud—never connect classified or sensitive operational accounts.

### C. Gemini Scheduled Tasks & Task Mode (Built-In Automations)

* **Chat Mode vs. Task Mode:** In the Gemini app, eligible **Google AI Pro** and **Google AI Ultra** subscribers (on Web, Android, iOS, and macOS Desktop) can toggle between **Chat mode** (standard back-and-forth conversation) and **Task mode** (powered by Gemini Spark), where Gemini acts as an autonomous multi-step agent that plans, researches, and uses connected Google Workspace and browser tools.
* **The Ongoing Agent Conversation:** Unlike normal chats that reset for each topic, the agent conversation is a single continuous thread where Gemini works on multiple background tasks simultaneously, delivers results back into the same thread, and checks in when something requires your attention.
* **How Scheduled Tasks Work:**
  * Scheduled tasks are managed in **Active** and **Paused** lists showing frequency and next run time.
  * Opening any task shows what it does, with **Edit in chat** (to modify instructions conversationally), **Pause**, and controls for **Repeat**, **Time**, and **Ends**.
  * *Practical Caveats:* Scheduled tasks run at *approximate* times (not exact-second cron jobs), consume more of your usage limit during peak hours, and stop running once you hit your plan's quota.
* **100% Free Alternatives for Scheduled AI Automations (Important for Free-Tier Officers):**
  * **n8n Community Edition (Self-Hosted via Docker):** Use a free **Schedule Trigger** node (e.g., weekdays at 3:30 PM) → fetch public RSS/news feeds → summarize using a **local Ollama model** (100% offline/private) or free API → deliver to Discord, email, or an internal dashboard.
  * **Google Alerts + NotebookLM (Free):** Set up free **Google Alerts** on key public topics/entities to land in a dedicated inbox, then drop the weekly digest into **NotebookLM** for instant cited briefings.

---

## 5. What You Missed in Part 3 (4 Essential Features to Include)

To make Part 3 completely bulletproof for NID officers, include these four high-impact features that bridge the gap between basic tools and autonomous agents:

### 1. Persistent Memory vs. Temporary / Incognito Chat *(Critical OPSEC Feature)*

* **What it is:** Modern AI platforms (ChatGPT, Claude, Gemini) now feature **Cross-Chat Memory**—they automatically remember facts about you, your job, your preferences, and past queries across separate conversations.
* **Why Officers Must Know This:** Memory is great for productivity (it remembers your preferred report format), **but it is a silent OPSEC hazard**. If an officer discusses an anonymized case detail in Chat A, Memory might accidentally carry that context into Chat B—or retain sensitive details in cloud profile storage.
* **Operational Rule:** Teach officers how to **inspect and wipe saved Memory**, and always use **Temporary Chat / Incognito Mode** when running one-off exploratory queries that should not be saved to account history.

### 2. Interactive Workspaces: Canvases & Artifacts

* **What it is:** **Claude Artifacts**, **Gemini Canvas**, and **ChatGPT Canvas** split the screen—keeping the chat on the left and a live, editable document, table, or interactive HTML dashboard on the right.
* **Why Officers Need It:** In standard chat, fixing one typo in a 2-page report forces the AI to rewrite the entire response from scratch (often introducing new errors). With Canvas/Artifacts, officers can highlight a single paragraph and say *"Make this sentence more neutral"* or *"Convert this section into a timeline table"* without touching the rest of the report.

### 3. Custom Personas (Gemini Gems & Custom GPTs)

* **What it is:** Lightweight, shareable specialized assistants built with a single system prompt and optional reference files—sitting halfway between a simple Project and a full technical Skill.
* **Why It Matters for NID:** A senior tech-savvy officer can build a standardized **Gem** (e.g., *"Nepali-to-English Intelligence Translator"* or *"OSINT Source Reliability Grader"*) and share the instructions across a unit so less technical officers get consistent, high-quality outputs immediately.

### 4. Least-Privilege & Human-in-the-Loop (HITL) Permission Gates

* **What it is:** The mandatory security mindset whenever you turn on Connectors, MCP, ChatGPT Dots, or Scheduled Tasks.
* **Two Non-Negotiable Rules for Officers:**
  1. **Read-Only by Default:** Always configure MCP servers and Connectors with *read-only* access unless write access is strictly required and audited.
  2. **Mandatory Approval for External Actions:** An AI agent may *search, read, summarize, and draft* autonomously—but a **human officer must explicitly click "Approve"** before any tool sends an email, deletes a file, posts a message, or updates a database record.
