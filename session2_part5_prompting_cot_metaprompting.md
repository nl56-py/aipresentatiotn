# CLASS 2 — PART 5: Prompt Engineering Mastery, Chain of Thought & Meta-Prompting

**Audience:** Investigation Officers, National Investigation Department (NID), Nepal

**Core Objective:** Shift officers from asking casual questions to engineering precise, auditable, low-hallucination prompts—mastering core prompting techniques, Chain of Thought (CoT) reasoning, and the **Meta-Prompting workflow** (using **Claude** first to architect expert prompts before executing any task).

---

## 1. The Core Mental Model: Prompting Is Structured Interrogation

A common mistake beginners make is treating an AI like a mind-reading colleague (*"Summarize this report"*). Because LLMs are probabilistic prediction engines, a vague prompt forces the model to guess your intent, your audience, your formatting standards, and how much speculation is allowed—which is where hallucinations and generic fluff creep in.

In intelligence work, **prompting is structured interrogation**: you control the scope, the evidence base, the rules of engagement, and the exact output format.

### The 5-Part Officer Prompt Formula

Every high-stakes investigative prompt should contain five clear blocks:

1. **Role & Framing:** Who should the model act as? *(e.g., "Senior Intelligence Analyst specializing in objective briefing synthesis.")*
2. **Context & Source Material:** What exact text, transcript, or data is it allowed to use?
3. **Specific Task:** What exact analytical operation must it perform? *(Extract, compare, classify, summarize, translate.)*
4. **Hard Constraints & Negative Guardrails:** What is strictly forbidden? *(e.g., "Do not invent dates. Do not infer motive. Mark missing data as `[UNVERIFIED]`.")*
5. **Output Format:** Exact structure required *(4-column Markdown table, 5 bullet points, formal memo sections)*.

---

## 2. Core Types of Prompt Engineering (With Intelligence Use Cases)

Officers do not need dozens of academic buzzwords—just **six operational prompting techniques** and knowing when to deploy each one.

| Technique | How It Works | Best Intelligence / Office Use Case |
| --- | --- | --- |
| **1. Zero-Shot Prompting** | Giving a direct instruction with zero examples. | Quick translations, basic definitions, simple reformatting of short notes. |
| **2. Few-Shot Prompting** | Providing **1 to 3 "golden examples"** of the exact input $\rightarrow$ output format you want before giving the real data. | Locking in strict departmental memo styles, entity-extraction tables, or Nepali-to-English terminology consistency. |
| **3. Role / Persona Prompting** | Assigning a specific professional lens and tone (*"Act as a skeptical forensic auditor"*). | Shifting the model away from polite chatbot fluff toward strict, neutral, adversarial, or executive-grade analysis. |
| **4. Negative & Constraint Prompting** | Explicitly stating what the AI **must not** do (*"Use ONLY the attached text; if a fact is absent, state 'Not Mentioned'"*). | Preventing hallucinations, blocking speculation, and keeping reports legally/factually defensible. |
| **5. Structured Delimiters (XML Tags)** | Wrapping different parts of your prompt in clear tags like `<instructions>`, `<rules>`, and `<source_text>`. | Separating your instructions from untrusted external documents (reduces confusion and helps defend against **Prompt Injection**). |
| **6. Prompt Chaining / Decomposition** | Breaking one giant request into 3–4 sequential prompts (Step 1: Extract $\rightarrow$ Step 2: Verify $\rightarrow$ Step 3: Draft). | Complex multi-document investigations where asking for everything in one prompt causes the AI to skip details. |

### Why Structured Delimiters (XML Tags) Matter for Officers

When you paste a messy 5-page public report directly under your instructions, the model can blur where your rules end and where the document begins. Wrapping sections clearly fixes this:

```xml
<role>You are an objective intelligence analyst.</role>
<rules>
- Rely ONLY on the text inside <source_document>.
- Never speculate on intent or motive.
- If a date or location is missing, write [MISSING].
</rules>
<task>Extract all named individuals, organizations, and dates into a Markdown table.</task>
<source_document>
[Paste public report or transcript here]
</source_document>
```

---

## 3. Chain of Thought (CoT) & Advanced Reasoning Techniques

### What Is Chain of Thought (CoT)?

Normally, if you ask an LLM a complex question, it tries to jump straight to the final answer in one pass—just like a person blurting out a guess without doing the math on paper. **Chain of Thought (CoT)** forces the model to **write out its intermediate reasoning steps before delivering the final conclusion**.

Because LLMs generate one token at a time, writing out each logical step gives the model "scratchpad space" to catch contradictions, verify timelines, and avoid jumping to false conclusions.

### Three Practical Variations for Investigation Officers

#### A. Zero-Shot CoT (Quick Method)

Simply adding *"Think step-by-step before giving your final answer"* at the end of a prompt significantly improves accuracy on timeline puzzles, financial calculations, and logic checks.

#### B. Structured / Guided CoT (Best for Intelligence Rigor)

Instead of letting the AI wander through its own steps, **you dictate the exact analytical chain**:

> *"Before giving your final assessment, work through these four steps explicitly:*
> *Step 1: List every explicit date and event mentioned in Statement A and Statement B.*
> *Step 2: Align both timelines side-by-side chronologically.*
> *Step 3: Flag any physical impossibilities, overlapping locations, or omitted timeframes.*
> *Step 4: Summarize only the verified discrepancies in a final 3-bullet table."*

*Why officers love this:* Even if the AI makes a mistake in Step 3, **you can see exactly where its logic broke down**, making the output auditable instead of a black box.

#### C. Tree of Thoughts (ToT) & Competing Hypotheses

In intelligence tradecraft, officers use **Analysis of Competing Hypotheses (ACH)** to avoid confirmation bias. **Tree of Thoughts (ToT)** brings this into prompting: instead of asking for *one* explanation, you instruct the AI to generate **three distinct hypotheses**, argue the evidence *for* and *against* each one independently, and identify what missing evidence would disprove each theory.

*(2026 Technical Note: Newer frontier "thinking" models like Gemini 4, Claude Sonnet/Opus with extended thinking, and DeepSeek Reasoner already perform internal Chain of Thought automatically. However, **Guided CoT** remains essential whenever you want the model to follow a **specific departmental checklist** rather than its own hidden reasoning path.)*

---

## 4. Meta-Prompting: Using an LLM First to Create the Prompt *(Best Tool: Claude)*

Most people waste time staring at a blank screen trying to write the "perfect" prompt manually. **Meta-Prompting** flips the workflow: **you use an LLM first as a Prompt Architect to design the prompt for you, and then you use that engineered prompt to execute the actual task.**

### Why Meta-Prompting Works So Well

* You know *what* you want operationally, but you might forget to specify edge cases (like handling missing dates, bilingual Nepali/English terms, or strict formatting).
* A top-tier LLM knows exactly what ambiguities confuse AI models and will automatically build in role framing, XML structure, Chain of Thought steps, and anti-hallucination guardrails.

### Why Claude Is the Best Tool for Creating Prompts

Among all major platforms (ChatGPT, Gemini, DeepSeek, Grok), **Claude (Anthropic)** is widely considered the gold standard for **prompt creation and refinement** for four specific reasons:

1. **Mastery of Structure & XML Tags:** Claude natively thinks in clean hierarchies (`<role>`, `<instructions>`, `<constraints>`, `<output_format>`). A prompt architected by Claude doesn't just work great in Claude—it dramatically improves output quality when pasted into **ChatGPT, Gemini, DeepSeek, or Local Llama (Ollama)**.
2. **Superior Negative-Constraint Discipline:** Claude excels at writing tight, unambiguous guardrails (*"Do not extrapolate," "Separate direct quotes from summaries"*) without bloated, repetitive filler words.
3. **Anticipates Edge Cases:** When asked to design a prompt, Claude naturally asks clarifying questions or builds fallback rules (e.g., *"What should the model do if the uploaded document is partially illegible?"*).
4. **Artifacts for Clean Iteration:** Claude outputs the engineered prompt inside a dedicated **Artifact** box with a one-click copy button, allowing you to tweak one rule without re-reading a wall of chat text.

### The 4-Step Pro Workflow (Demo This Live in Class)

1. **Step 1 — Dump Your Messy Goal into Claude:** Don't worry about wording. Just explain the task plainly (e.g., *"I need to regularly compare public procurement notices against company registry filings to spot red flags and build a briefing table."*).
2. **Step 2 — Run the "Prompt Architect" Meta-Prompt (Below):** Instruct Claude to build a production-grade prompt for that exact job.
3. **Step 3 — Review & Tighten:** Read the generated prompt in Claude's Artifact. Check that the OPSEC rules, tone, and table columns match NID standards.
4. **Step 4 — Deploy & Reuse:** Copy that Master Prompt and use it to execute the task—either in a fresh chat, inside a **Claude/ChatGPT Project**, as a reusable **Skill**, or inside a **Local Ollama/Open WebUI** workspace for sensitive work.

> **Copy-Paste "Master Meta-Prompt" (Run This in Claude First):**
> "Act as an expert Prompt Engineer specializing in intelligence analysis and formal government reporting. I want to accomplish the following recurring task: **[DESCRIBE YOUR ROUGH TASK HERE]**.
> Before writing the final prompt, ask me 3 brief clarifying questions if anything is ambiguous—or if the goal is clear, directly engineer a complete, reusable Master Prompt using clean XML tags (`<role>`, `<context>`, `<workflow_steps>`, `<constraints>`, `<output_format>`).
> Ensure the prompt includes: (1) Guided Chain of Thought steps, (2) strict anti-hallucination guardrails that forbid speculation and require marking gaps as `[UNVERIFIED]`, and (3) a clear placeholder where I will paste my source text each time. Output the final prompt inside a clean copyable block."

---

## 5. Ready-to-Use Investigative Prompt Patterns (Officer Quick-Reference)

* **Pattern 1 — Fact vs. Inference Separator:**

> *"Read the text below. Output a 2-column table. Column A: **Explicit Facts** (only statements directly present in the text, with direct quotes). Column B: **Analyst Inferences / Open Questions** (logical implications or missing details that require field verification). Never mix the two."*

* **Pattern 2 — Chronology & Entity Extractor:**

> *"Extract every date, time, location, individual, and organization from the following public reports. Sort strictly in chronological order. If an event has no confirmed date, place it in a separate section titled 'Undated Claims'."*

* **Pattern 3 — Adversarial "Red Team" Critique (Before Submitting a Report):**

> *"Act as a skeptical senior director reviewing my draft intelligence brief below. Do not rewrite it yet. Instead, identify: (1) any unsupported assumptions, (2) any loaded or non-neutral adjectives, (3) any timeline gaps, and (4) the strongest alternative explanation I failed to consider."*
