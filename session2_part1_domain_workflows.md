# CLASS 2 — PART 1: Domain-Specific AI Usage & Best Free Daily Workflows

**Audience:** Investigation Officers, National Investigation Department (NID), Nepal

**Core Objective:** Transition officers from casual "chatting" with AI to executing structured, repeatable, domain-specific investigative workflows using the best free tools available—while maintaining strict operational security (OPSEC).

---

## 1. Deep Research & OSINT Scoping

In traditional intelligence work, Open-Source Intelligence (OSINT) scoping requires opening 20–30 browser tabs, skimming long articles, cross-checking dates, and manually compiling a background dossier. Modern **Deep Research** AI tools automate the initial discovery and synthesis phase, turning hours of manual browsing into a structured, cited briefing in minutes.

### Best Free Tools & How They Work

* **Perplexity (Free Tier):** Acts as an AI-powered answer engine rather than a traditional chatbot. It searches the live web in real time and attaches clickable, numbered citations to every factual claim. The free tier provides unlimited basic cited searches, 3 "Pro Searches" per day (which perform multi-step reasoning and deeper web lookups), and basic file uploads.
* **Google Gemini Deep Research (Free Tier):** Built directly into a standard Google account (subject to demand limits). Instead of doing a single search, Gemini creates a multi-step research plan, browses dozens of web pages autonomously in the background, reads them, and compiles a comprehensive, multi-section report with source links.
* **ChatGPT Search & Deep Research (Free Tier):** Combines conversational synthesis with live web search and limited Deep Research runs, useful for getting a quick secondary perspective to cross-check findings from Perplexity or Gemini.
* **Consensus (Free Tier):** A specialized AI search engine that queries over 200 million peer-reviewed academic and scientific papers (unlimited basic searches). It is invaluable when an officer needs to verify technical, medical, forensic, environmental, or cybersecurity claims without sifting through unverified blog posts.

### Operational Workflow for Officers

1. **Define the Scope Strictly:** Specify the geographic focus (e.g., Nepal / South Asia), timeframe (e.g., 2024–2026), and source types (e.g., official government gazettes, reputable news outlets, regulatory filings).
2. **Run Parallel Searches:** Run the same open-source query on **Perplexity** (for fast, granular citations) and **Gemini Deep Research** (for a broad narrative overview).
3. **Audit the Citations:** Never copy an AI's summary directly into an intelligence brief. Click the numbered links to confirm the primary source actually says what the AI claims.

> **Example Officer Prompt (Public OSINT Scoping):**
> *"Conduct a background brief on recent public regulatory changes regarding cryptocurrency and digital payment gateways in Nepal between 2024 and 2026. Cite only official Nepal Rastra Bank (NRB) notices, government press releases, and established national news outlets. Present the findings as a chronological timeline with exact dates and source URLs. If a date is unconfirmed, mark it as [UNVERIFIED]."*

---

## 2. Transcription (YouTube, Audio & Field Recordings)

Investigation officers frequently deal with long press conferences, parliamentary sessions, public speeches, social media live streams, and recorded interviews. Listening to a 90-minute video just to find one 20-second statement is a massive bottleneck. AI transcription turns audio and video into searchable, quotable text.

### Best Free Tools & Operational Methods

* **Inside YouTube (Built-in Transcript + Ask Gemini):**
  * *Method 1 (Native):* On any YouTube video, open the description box and click **Show transcript**. You can toggle timestamps off/on, press `Ctrl + F` to search for a specific name or keyword, or copy the entire text.
  * *Method 2 (Gemini Integration):* Paste the YouTube URL directly into **Google Gemini** and ask it to extract specific statements, translate key quotes, or list timestamps where a particular person or topic is mentioned.
* **NotebookLM / Gemini Notebook (Free):** One of the most powerful free tools for intelligence work. You can upload raw audio files (MP3, WAV) or paste YouTube URLs directly into a Notebook (up to 50 sources per notebook). NotebookLM automatically transcribes the audio, lets you ask questions across multiple recordings simultaneously, provides clickable citations back to the exact segment, and can even generate an **Audio Overview** (a two-host podcast-style summary) so senior officers can listen to a briefing while commuting.
* **TurboScribe (Free Tier):** Powered by Whisper, TurboScribe offers 3 free transcriptions per day (up to 30 minutes per file). Its standout advantage for Nepal is strong accuracy with **Nepali (Devanagari)**, Hindi, and mixed Nepali-English ("code-switched") speech.
* **Meeting Assistants (Fathom / Tactiq — Free Tiers):** Useful for non-sensitive administrative or inter-agency online coordination meetings (Zoom/Google Meet) to automatically generate transcripts and action items.
* **OpenAI Whisper — Local / Offline (100% Free & OPSEC-Safe):** For **confidential, sensitive, or internal audio recordings**, cloud tools must never be used. Officers can run OpenAI's open-source **Whisper** model locally on a Windows PC or Mac (via free wrappers like Whisper Desktop or Python). The audio never leaves the computer, yet still delivers high-accuracy multilingual transcription.

### Crucial Accuracy Check for Nepal

AI transcription models occasionally misspell local Nepali surnames, district/municipality names, and regional dialects. Officers must always do a **targeted human verification** on proper nouns, numbers, dates, and quoted admissions before citing any transcript.

---

## 3. Documentation & Report Preparation *(Best Tool: Claude)*

Writing clear, objective, well-structured intelligence briefs, memos, and analytical reports is a core daily requirement. Many AI chatbots default to overly enthusiastic, repetitive, or "marketing-style" language that is unsuitable for official government and intelligence documentation.

### Why Claude (Free Tier) Is the Top Pick

* **Superior Formal Tone:** Claude consistently produces the cleanest, most natural, and most objective prose—requiring far less manual editing to sound like a professional officer's report.
* **Artifacts:** When you ask Claude to draft a long report, memo, or structured table, it opens the document in a dedicated side-by-side window (**Artifact**). You can ask it to revise Section 3 without regenerating the entire document, and copy or download the clean output immediately.
* **Projects (Up to 5 Free):** Officers can create a dedicated Project (e.g., *"Standard NID Briefing Format"*), upload a blank, sanitized template of their department's memo structure, and set custom instructions (*"Always use neutral, third-person language; separate confirmed facts from analyst assessments"*). Every new draft inside that Project automatically follows the exact house style.

### Strong Free Alternatives

* **Google Gemini (Canvas):** Ideal if your office workflow relies heavily on **Google Docs**. You can draft and refine a report interactively in Gemini's **Canvas** workspace and export it directly to Google Docs with one click.
* **ChatGPT (Free Tier):** Strong backup for rapid outlining, restructuring messy bullet points into tables, or translating rough notes into formal English.

### Operational Rule for Report Drafting

Never ask AI to *"write a report about [Incident X]"* from scratch—that invites hallucination. Instead, **supply your own verified bullet points** and use AI strictly as a **structural editor and formatter**.

> **Example Officer Prompt (Report Structuring):**
> *"Act as a senior intelligence analyst editor. Convert the following raw, verified field notes into a formal 1-page Executive Briefing structured into four sections: (1) Executive Summary, (2) Key Chronology, (3) Confirmed Facts, and (4) Open Questions / Intelligence Gaps. Use objective, neutral language. Do not add any external facts, assumptions, or names that are not explicitly present in my notes."*

---

## 4. Document Comparison (Contradictions, Redlines & Multi-Source Diff)

A classic investigative task is comparing multiple documents: two versions of a contract or procurement tender, a suspect's initial statement versus their follow-up statement, or overlapping reports from different field offices. Humans easily miss subtle date changes, omitted names, or quiet wording shifts buried on page 42. AI excels at high-speed textual comparison.

### Best Free Tools & Workflows

* **NotebookLM (Best for Multi-Document Comparison):** Upload up to 50 sanitized PDFs, Word docs, or text files into a single Notebook. Because NotebookLM is strictly grounded in your uploaded sources, it will compare them and provide clickable citations pointing to the exact paragraph in each document where a discrepancy occurs.
* **Claude (Best for Side-by-Side Tables):** Upload two documents (e.g., `Policy_2024.pdf` and `Policy_2026.pdf`) and instruct Claude to generate a clean, side-by-side Markdown comparison table inside an **Artifact** highlighting every added, deleted, or modified clause.
* **Kimi (Best for Ultra-Long Public PDFs):** When dealing with massive public documents—such as a 300-page national budget, legal gazette, or corporate annual report—other free tiers may hit file-size or context limits. Kimi's free tier offers notably generous long-document ingestion for public files.

> **Example Officer Prompt (Contradiction & Gap Analysis):**
> *"Compare Document A (Initial Public Statement) and Document B (Follow-up Press Release). Create a 4-column table: [Topic/Claim | Document A Says | Document B Says | Discrepancy Type: Contradiction / Omission / Timeline Shift]. Quote exact phrases where differences occur. Do not speculate on why the differences exist."*

---

## 5. Presentation Preparation

Officers regularly need to brief senior leadership, present case timelines, or deliver training sessions on short notice. AI presentation tools eliminate the hours spent manually aligning boxes and formatting slides.

### Best Free Tools & Use Cases

* **Gamma (`gamma.app` — Free Starter Credits):** Paste a structured text brief, outline, or report into Gamma, select a clean corporate/briefing theme, and it generates a complete, editable slide deck with layouts, icons, and visual hierarchy in under two minutes. You can export it to PowerPoint (`.pptx`) or PDF.
* **Napkin AI (`napkin.ai` — Free Tier):** Instead of full slide decks, Napkin AI specializes in **visualizing concepts**. Paste a paragraph describing an operational timeline, a command hierarchy, or a money-flow sequence, and it instantly generates clean, editable flowcharts, mind maps, and diagrams that you can drop into Word reports or PowerPoint slides.
* **Canva (Free Tier):** Best when you need high visual polish, custom bilingual (Nepali + English) typography, official emblems/headers, or clean 1-page printable handouts.
* **Claude Artifacts / Gemini Canvas (Interactive HTML Presentations):** For technical briefings or offline projection rooms where PowerPoint fonts often break, you can ask Claude or Gemini to generate a **self-contained HTML/CSS/JS slide deck** that opens directly in any web browser with zero external dependencies.

---

## 6. "Ask Gemini" for News Summarization & Video Intelligence

Tracking daily national, regional, and international news—especially long video broadcasts, press briefings, and televised interviews—consumes significant officer time. Google Gemini's native integration with **YouTube** and live web search makes it uniquely effective for rapid media monitoring.

### How It Works

* **Direct URL Ingestion:** On the Gemini web app or mobile app, you can paste a YouTube link (or enable the YouTube extension) and ask specific questions about the video without watching it end-to-end.
* **Agentic Video Understanding:** Newer Gemini models don't just read a flat text transcript; they can inspect specific time windows of a video to locate exact visual or spoken moments ("needle-in-a-haystack" retrieval).
* **Cross-Lingual News Synthesis:** Officers can feed English, Hindi, or Nepali news articles and video links into Gemini and request a unified summary in either English or Nepali.

### Practical Officer Workflow (Pre-Briefing Media Triage)

1. Collect 2–3 key YouTube links from the day's major press conferences, parliamentary debates, or news panels.
2. Paste the link into Gemini and run a structured extraction prompt:

> *"Summarize this press briefing in 5 concise bullet points with exact timestamps `[MM:SS]`. List every named individual, organization, and specific date mentioned. Clearly separate (A) Confirmed statements made by officials from (B) Speculation or commentary by journalists."*

3. Jump directly to the flagged timestamps in YouTube to verify the exact tone, context, and wording of the most critical 1–2 minutes.

---

### Part 1 Golden OPSEC Rule (Mandatory Reminder for Officers)

Every cloud-based free tool covered in Part 1—Perplexity, Gemini, Claude, ChatGPT, NotebookLM, TurboScribe, Gamma, Napkin AI, and Kimi—processes data on **external servers**.

* **GREEN ZONE (Safe for Free Cloud Tools):** Public news, YouTube videos, official gazettes, open-source (OSINT) research, anonymized/sanitized templates, and general drafting.
* **RED ZONE (Strictly Prohibited on Free Cloud Tools):** Classified intelligence, active investigation case files, unredacted personal data (citizenship numbers, phone logs, informant identities), and confidential internal memos. For Red Zone tasks, officers must use **local, offline tools** (such as **Local Whisper** for audio and **Local Llama/Ollama** for text).
