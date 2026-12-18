# Harnessing The Brain: Localizing Artificial Intelligence
**National Investigation Department (NID) • राष्ट्रिय अनुसन्धान विभाग**

---

## 1. How to Load & Access the System

### On This Machine (Host PC)
| Service | URL | Purpose |
| --- | --- | --- |
| **NID Control Center UI** | `http://localhost:8080` | Branded NID dashboard, live Ollama status, workflow builder, and Google Alerts → NotebookLM compiler |
| **n8n Automation Engine** | `http://localhost:5678` | Visual workflow editor, 3:30 PM scheduler, and execution logs |
| **Local Ollama API** | `http://localhost:11434` | Offline LLM inference engine (`gemma3:4b`, `llama3.2:3b`) |

### On the Same Network (LAN Access for Other Officers)
Docker already binds ports `8080`, `5678`, and `11434` to `0.0.0.0`, and `N8N_SECURE_COOKIE=false` is configured so HTTP login works on the local network.

- **Wi-Fi Network URLs:**
  - **NID Control Center UI:** `http://192.168.18.33:8080`
  - **n8n Dashboard:** `http://192.168.18.33:5678`
- **Ethernet Network URLs:**
  - **NID Control Center UI:** `http://192.168.29.38:8080`
  - **n8n Dashboard:** `http://192.168.29.38:5678`

**Allow LAN Traffic in Windows Firewall (Run once in Administrator PowerShell):**
```powershell
New-NetFirewallRule -DisplayName "NID OSINT UI (8080)" -Direction Inbound -LocalPort 8080 -Protocol TCP -Action Allow
New-NetFirewallRule -DisplayName "NID n8n (5678)" -Direction Inbound -LocalPort 5678 -Protocol TCP -Action Allow
```
*(If you use a VPN like NordLynx, ensure local network discovery/LAN access is allowed or connect devices on the same Wi-Fi/Ethernet subnet.)*

---

## 2. Presentation Diagram 1: From Basic Setup to Complete Localized AI

```mermaid
flowchart LR
    S1["1. Foundation\nWSL 2 + Docker Desktop"] --> S2["2. Local Brain\nOllama + RTX 4060 GPU\ngemma3:4b & llama3.2:3b"]
    S2 --> S3["3. Automation Engine\nn8n Community Edition\n3:30 PM Daily Schedule"]
    S3 --> S4["4. Intelligence Skill\n4-Beat RSS & Web Sources\n610+ Articles Filtered"]
    S4 --> S5["5. Delivery & UI\nNepali 8-Section Email Brief\n+ NID Control Center (:8080)"]
```

---

## 3. Presentation Diagram 2: Complete Architecture & Data Flow

```mermaid
flowchart TD
    LAN["NID Officers on Local Network\n(localhost or 192.168.x.x)"] --> UI["NID Control Center UI\nnginx (:8080)"]
    LAN --> N8N["n8n Workflow Engine\n(:5678) • 3:30 PM Trigger"]

    subgraph Sources["24 Public Intelligence Sources (4 Beats)"]
        B1["Beat 1: Nepal Gov IT\nTechPana, ICTFrame, Onlinekhabar,\nSetopati, Ratopati, gov.np"]
        B2["Beat 2: Nepal FinTech & Tech\nTechSathi, Bizmandu, Clickmandu,\neSewa, Khalti, NRB, NTA"]
        B3["Beat 3: Global Cyber & CVEs\nThe Hacker News, BleepingComputer,\nCISA KEV, SecurityWeek, Krebs"]
        B4["Beat 4: AI & Strategic Tech\nTechCrunch AI, The Verge, Wired,\nCyberscoop, Reuters/Bloomberg"]
    end

    N8N --> Sources
    Sources --> Filter["Keyword & 48h Filter\n(Excludes Non-IT Politics)"]
    Filter --> Ollama["Local Ollama Brain (:11434)\ngemma3:4b on RTX 4060 (8 GB VRAM)\n100% Offline Synthesis"]
    Ollama --> Brief["8-Section Nepali Brief\n(~11,900 chars, Formal Prose)"]
    Brief --> SMTP["Gmail SMTP (465 SSL/TLS)\nmeetingnid59@gmail.com"]
    Brief -.-> Alt["Optional: Discord / Slack"]

    GA["Google Alerts (Free)\nDedicated Gmail"] --> Batch["Weekly Batch Compiler\n(n8n IMAP or NID UI)"]
    Batch --> NLM["NotebookLM (Free)\nCited Executive Briefs"]
```

---

## 4. What We Built Step-by-Step

1. **Installed Virtualization & Container Runtime:** Enabled **WSL 2** (`3.0.5`) and installed **Docker Desktop** (`29.10.1`) with `restart: unless-stopped` on all services.
2. **Localized the AI Brain (`nid-ollama`):** Deployed Ollama inside Docker with **NVIDIA GeForce RTX 4060 Laptop GPU** passthrough (`8,188 MiB` VRAM) and pulled **`gemma3:4b`** (multilingual Nepali/English synthesis) and **`llama3.2:3b`** (fast lightweight brief). Ollama automatically unloads models after 5 minutes of idle time (`0 MiB` VRAM), allowing coexistence with your Speech-to-Text model.
3. **Deployed n8n Automation (`nid-n8n`):** Self-hosted n8n Community Edition at `:5678` with persistent volume `n8n_data` and timezone `Asia/Kathmandu`.
4. **Integrated the `daily-it-brief` Skill:** Imported the 4-beat Nepali IT & Cybersecurity brief structure into [`workflows/daily-it-brief-nepali-smtp.json`](../workflows/daily-it-brief-nepali-smtp.json), fetching 24 sources (~610 articles), filtering out general politics, synthesizing each beat + Executive Summary & Security Analysis via `gemma3:4b`, and emailing via Gmail SMTP (`smtp.gmail.com:465`).
5. **Built the NID Branded Control Center (`nid-osint-ui`):** Created a zero-dependency web UI at `:8080` featuring the **Nepal Flag emblem**, **Red/Blue/White NID theme**, live Ollama status monitor, visual n8n JSON workflow generator, and client-side Google Alerts → NotebookLM batch compiler.

---

## 5. What Are the Agents & How Each Functions

| Agent | Trigger | Sources | Brain | Output |
| --- | --- | --- | --- | --- |
| **1. Daily IT Brief Agent (Nepali 8-Section)** | Daily **3:30 PM** | 24 feeds across Nepal Gov IT, FinTech, Global Cyber, and AI | Local `gemma3:4b` (5 passes: 4 beats + summary/analysis) | Formal 8-section Nepali intelligence brief emailed via SMTP |
| **2. Daily OSINT RSS Brief Agent** | Daily **3:30 PM** | Configurable RSS feeds (last 24h) | Local `llama3.2:3b` (single pass) | Concise brief delivered to Discord, Slack, or Email |
| **3. Public Web Page Monitor Agent** | Daily **3:30 PM** | Direct public web pages (no RSS needed) | Local `llama3.2:3b` (HTML-stripped text) | Summary of new notices/bulletins sent to Discord |
| **4. Weekly Google Alerts → NotebookLM Agent** | Weekly **Sun 6:00 PM** (or manual via UI) | Dedicated Gmail IMAP / `.eml` / `.txt` files | Strip tracking links → **NotebookLM** | Clean `.md` weekly batch for cited executive summaries |
