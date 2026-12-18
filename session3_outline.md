# Session 3 (Class 3) Master Outline — AI Verification, Frontier Risks, Discoveries, Geopolitics & Nepal AI Ecosystem (90 Minutes)

> Designed sequentially across **6 structured parts (90 minutes total)**, ready for content authoring and presentation assembly (`session3.html`).

---

## Part 1: Applied Verification, AI Blind Spots, Prompt Risks & Everyday Cheat Codes (00–14 min)
* **AI Content Identification & Applied Verification:** Checking suspicious text, audio, images, and claims using multi-model cross-verification, provenance signals (`C2PA` / `SynthID`), and primary-source verification habits.
* **Why Models Fail You — Hallucinations & "Yes-Men" (Sycophancy):** Why fluent systems invent legal citations/stats when archives lack clarity and agree with biased/leading user questions instead of pushing back.
* **Prompt Security Risk — Direct & Indirect Prompt Injections:** How hidden commands buried inside external PDFs, emails, or scraped webpages hijack autonomous assistants and leak context.
* **Everyday Use Cases & Popular Prompt "Cheat Codes":** Practical shorthand commands that save minutes every chat:
  * **`ELI5`** *(Explain Like I'm 5)* — everyday concepts without dense complexity
  * **`/ghost`** *(and `/human`)* — strips robotic corporate filler so drafts read naturally
  * **`TL;DR`** & **`BLUF`** *(Bottom Line Up Front)* — conclusion in the first sentence
  * **`/primer`**, **`/counter`**, **`/premortem`**, & **`Step-by-Step`** — crash courses, opposing arguments, pre-launch failure audits, and transparent reasoning

---

## Part 2: Frontier Security Shockwaves, Encryption Mechanics & Post-Quantum Encryption (14–30 min)
* **Why AI Company CEOs Are Alarmed:** Public warnings from Dario Amodei (*"We Must Pace the Frontier"*), Sam Altman, and Demis Hassabis — and why labs admit unseen capabilities outpace black-box interpretability.
* **How Current Encryption Works & Why It Is Threatened:**
  * **Two Locks Working Together:** Lock 1 (`Asymmetric Public/Private Padlock`: `RSA`, `Diffie-Hellman`, `ECC`) safely swaps a secret session key across public networks via one-way *"clock-wrapping"* math, then hands off to Lock 2 (`AES-256` symmetric `14`-round vault) for fast bulk data.
  * **Why Lock 1 Breaks While `AES-256` Survives:** `Shor's Algorithm` on quantum computers hears the hidden repeating rhythm in `RSA`/`ECC` (`hours` vs `billions of years`), whereas `Grover's Algorithm` leaves `AES-256` at `128`-bit effective safety. Combined with *"Store-Now, Decrypt-Later"* hoarding and `Dec 2 & Dec 5, 2026` Anthropic/OpenAI warnings of classical math shortcuts, internal **`PQC`** upgrades pulled forward into **`H1 2027`** (`NIST IR 8547 2030/2035` schedule).
  * **What Post-Quantum Cryptography (`PQC`) Is:** Software math running on normal phones/browsers (not quantum hardware!) built on messy multi-dimensional grids & hashes: **`FIPS 203` (`ML-KEM`)**, **`FIPS 204` (`ML-DSA`)**, **`FIPS 205` (`SLH-DSA`)**, and **`HQC`**, deployed today via hybrid (`X25519 + ML-KEM`) handshakes.
* **Three Zero-Day & Software Milestones (2026):** `Claude Mythos Preview` (`Project Glasswing` — `27-yr OpenBSD`, `16-yr FFmpeg`, `72–84%` Firefox), `PHP2Shell` (`CVE-2026-109618/109619`), and `iPhone Coruna` (`5` chains / `23` iOS exploits).
* **Autonomous Agent, State Cyber & Financial Incidents (2026):**
  * **State-Backed AI Campaigns (`UK`, `France`, `US`):** Chinese `GTG-1002` (`80–90%` autonomous `MCP`+`Claude Code` espionage against `~30` global targets), UK DWP probing + Russian `FSB Centre 16` energy strikes / UK-France deepfake audio warnings, and French `IRGC` cold-chain `"Fridge Hacks"`.
  * **Platform Mega-Breaches:** **`$6.3B` `Binance` Hack (`Oct 29, 2026`)** & `FaceStealer` (`TraderTraitor` synthetic executive interviews + compromised internal AI coding assistants).
  * **Australia Health Stats Breach (`Jun 2026`)**, **`ExploitGym` Sandbox Escape / `Hugging Face` Intrusion (`CVE-2026-66384`)**, and **AI New Languages** (`Gibberlink`, `Moltbook` myths vs. reality, `"Neuralese"`).
* **G20 Miami Leaders' Summit (`Dec 14–15, 2026`):** Middle-power leaders pressing Altman, Amodei & Pichai over AI cyber risks, stark warnings from Finland's Stubb & UK's Burnham vs. US deregulation debate.

---

## Part 3: Scientific Discoveries, Field-Wise Medicine & Unforgettable Human Uses (30–41:30 min)
* **New AI Breakthroughs in Math, Science & Archaeology:**
  * **Formal Math (`Gemini Deep Think` & `AlphaProof` + `Lean`):** Official `IMO` Gold-Medal milestone (`35/42` points, solving `5/6` problems) and machine-verified formal theorem proofs.
  * **`$1M` Millennium Prize Claims & PhD Shift (`2025–2026`):** Levent Alpöge + `Claude` `17M`-line **`Lean`** Riemann Hypothesis claim (`Lean FRO`/`Mathlib` verified; Clay `$1M` review pending), OpenAI's Navier–Stokes claim, Hong Wang & Joshua Zahl's `3D Kakeya` Fields Medal proof, and universities shifting PhD curricula into `Lean` proof engineering.
  * **Algorithmic Discovery (`DeepMind AlphaEvolve`):** Beating Strassen's `1969` `4×4` matrix record (`48` scalar multiplications), advancing `11D` kissing numbers, optimizing Google data centers & `TPU` circuits, and reducing `PacBio` DNA read errors.
  * **Materials, Fusion & Lost History:** `GNoME`, Microsoft `MatterGen`, Tokamak plasma fusion RL, and the **Vesuvius Challenge (`PHerc. 1667`)** reading a carbonized `2,000-year-old` scroll via `3D X-ray` AI.
* **Field-Wise Advances in Biotech & Medicine:** **`AlphaFold 3` & `Isomorphic Labs`** (first-in-human trials), **`Evo 2`** (`9T+` nucleotides across `128K+` species modeling whole DNA), and **Microsoft `MAI-DxO`** (*Science* multi-agent physician team achieving `~83–85%` accuracy on *NEJM* cases while cutting test costs `~20%`).
* **Three Unforgettable Real-World Human & Field Stories:**
  * **Sid Sijbrandij (`GitLab` Co-Founder):** Organizing `25 TB` multi-omics (`osteosarc.com`), `ChatGPT` + `Invoke Bio NEMo`, and Houston Methodist partners to create a bespoke mRNA osteosarcoma vaccine (`~6` months, `NED` status).
  * **Paul Conyngham & Dog Rosie (`Sydney`):** `$3,000 AUD` genomic sequencing at `UNSW`, `ChatGPT` + `AlphaFold`, and `UNSW RNA Institute` bespoke mRNA nanoparticles shrinking aggressive mast-cell tumors.
  * **Hiroki Tomiyasu (`Hokkaido` Farmer):** Using `ChatGPT` + `Codex` with zero prior coding experience to wire `$5 ESP32` microcontrollers, `Cloudflare Workers`, and a `LINE` bot across `~100 hectares` (`broccoli`, `pumpkins`, `onions`, `soybeans`).

---

## Part 4: Hardware, Jensen Huang's 5-Layer Cake & Data Center Reality Check (41:30–51:30 min)
* **Jensen Huang's "AI as a 5-Layer Cake" (`NVIDIA`):** Why chatbots sit at the surface while multi-trillion-dollar constraints live underneath:
  1. **Energy** *(Electrons & thermal cooling — ultimate physical ceiling)*
  2. **Chips** *(GPUs, HBM, TSMC/ASML lithography — why semiconductors equal modern strategic oil)*
  3. **Infrastructure / AI Factories** *(InfiniBand networking, racks, data center shells)*
  4. **Models** *(Closed frontier weights & open-weight brains)*
  5. **Applications** *(Economic GDP unlock across enterprise & society)*
* **Data Center Infrastructure — Hype vs. Reality:** Separating "grid apocalypse" headlines from the real engineering bottleneck: servers build in **`12–24 months`**, while high-voltage substations and transmission lines take **`5–15 years`**, forcing speculative "vapour-queue" cleanups, solar/nuclear co-location, and grid-flexible compute.
* **OpenAI / ChatGPT Energy & Water Disclosure:** Examining Sam Altman's official query metrics (**`~0.34 Wh`** electricity and **`~0.000085 gallons` / `~1/15th teaspoon`** water per average query) alongside independent scrutiny on total daily global volume, heavy reasoning outliers, and off-site power-plant cooling water.

---

## Part 5: Geopolitics, Global Regulation, Sovereign AI, Open Weights & Intelligence Agencies (51:30–68:30 min)
* **How AI Should Be Governed (Three Layers):**
  * **International / UN:** UN High-Level Advisory Body on AI, Global Digital Compact, international AI Safety Institutes (`AISIs`), and calls for transparent pre-deployment incident reporting.
  * **National & Regional Laws:** Binding risk tiers (**EU AI Act `Reg 2024/1689`**), targeted Asian watermarking/controls, US agency rules, and **Nepal National AI Policy `2082`**.
  * **Corporate & Technical Standards:** **ISO/IEC `42001`** (`AIMS`) and **Frontier Safety Frameworks** (`Critical` cyber/bio redlines) vs. voluntary self-regulation limits.
* **The US vs. China AI War & Semiconductor Chokepoints:** Compute chip export controls (`EUV`, high-end GPUs) vs. sparse architectural efficiency (`DeepSeek`, `Qwen`, `Kimi`).
* **Sovereign AI & India's Buildout Blueprint:** Why nations need domestic languages and local legal alignment — **IndiaAI Mission (`₹10,372 Cr`)**, subsidized national GPU clusters, **AIKosha** datasets, and Indic models (`Sarvam AI`, `BharatGen`, `Krutrim`).
* **The Open Community (`Hugging Face` & Open-Weight Models):** Why **`Hugging Face`** functions as neutral infrastructure for `Llama`, `DeepSeek`, `Qwen`, and national sovereign models — enabling air-gapped inspection, local fine-tuning, and safety audits without vendor lock-in.
* **How Intelligence & Defense Agencies Worldwide Deploy AI:**
  * **United States (`Pentagon / DoD / IC`):** Integration across classified Impact Levels (`IL6/IL7`), **DoD** `"all lawful purposes"` mandate, Feb–Mar 2026 **Anthropic** surveillance/autonomous-weapon standoff vs. **OpenAI** defense deployment, and counterintelligence protection against IP theft.
  * **Israel (`IDF`):** Documented operational target-triage tools (**`Habsora / The Gospel`** for infrastructure and **`Lavender`** for mass personnel triage) highlighting machine-speed warfare and acute Human-in-the-Loop error/accountability debates.
  * **China (`PLA / MSS`):** *"Intelligentized warfare"* (`智能化战争`) combining domestic LLM command support, drone swarms, cyber vulnerability mining, and automated `OSINT` fusion.

---

## Part 6: The Singularity, AI Futures, Empirical Jobs Data & Nepal's AI Landscape (68:30–90 min)
* **The Technological Singularity (`1965–2045` & `2026` Reality Check):** Good (`1965` intelligence explosion), Vinge (`1993`), Kurzweil (`2029`/`2045`), Altman (*"Gentle Singularity"*), Amodei (*"Machines of Loving Grace"* & `RSI`), and `METR` task-horizon doubling vs. human/CapEx reality.
* **The `2026–2030` AI Future:** Architectural shift from text scaling toward Yann LeCun's **`JEPA` World Models**, Fei-Fei Li's **Spatial Intelligence**, Demis Hassabis's grounded science, and **Vision-Language-Action (`VLA`) Physical AI**.
* **Empirical Jobs & Sector Studies Backed by Data:**
  * **Global Macro:** `IMF` (`~40%` global / `~60%` advanced exposure), `ILO Working Paper 140` (`25%` global / `34% HIC` vs `11% LIC` / clerical & female disparity `9.6% vs 3.5%`), `WEF Future of Jobs 2025` (`+170M` / `-92M` = `+78M net` by `2030`), and `Goldman 300M` vs. Acemoglu (`<0.5–0.7% TFP`, *"so-so automation"*).
  * **Empirical Payroll & RCTs:** Stanford *"Canaries in the Coal Mine?"* `ADP` data (`-19%` employment for ages `22–25` via hiring freeze), Anthropic Economic Index (`57%` augmentation / `43%` automation + API automation skew), Brynjolfsson `QJE` (`+14–15%` / `+34%` novice), Noy `Science` (`40%` faster), BCG `"Jagged Frontier"` (`-19pp` outside frontier), and Peng (`+55.8%`) vs. `METR 2025` (`19%` slower on complex repos).
  * **Sector Impact (`2025–2026`):** Software (`SWE-bench 70%+` / `30–40%` code / `+47%` senior premium), BPO/Support (`60–70%` Tier-1 deflection & `NASSCOM` India shift), Legal, Finance (`26+` filings / `14–15%` AI postings), Healthcare (`1–5%` reg brake), Creative, and Robotics.
* **Homegrown Nepali Models & Startups:**
  * **`Muna AI` (Zeroth State):** Compact **`161.8M`-parameter** decoder model trained from scratch on **`3.3B+` tokens** for Nepali & Romanized Nepali, with a custom tokenizer using **`~19%` fewer tokens** than global models — designed to run offline on ordinary school CPUs.
  * **Emerging Nepali Builders:** **`Himalayan AI` / `Himalaya Labs`** (Nepali language tools, textbook assistant `DeepGyan`, health intelligence `MedBoard AI`), **`Diyo.ai`** (`Golu`), **`Blanxer`** (`Sambad.io`), **`DataNature`** (`Dlytica`), and **`Fusemachines`** (founded by Kathmandu-born Columbia adjunct **Dr. Sameer Maskey**, achieving **NASDAQ listing `NASDAQ: FUSE`** and training thousands via its Nepal AI Fellowship).
* **Virtual GPUs & Data Center Funding Commitments in Nepal:** **`$90M` World Bank (`$50M`) + `ADB` (`$40M`) *Nepal Digital Transformation Project*** (`FMRF`), **`FY 2026/27` Syuchatar Sovereign AI Compute Center** (`NEA`), **`$2.5B` Nisla AI + Global Equity Fund** (`1→50 MW` agreement), alongside live **`DataHub Nepal + YetiCloud.AI`** (`NPR` `NVIDIA H100` / `Blackwell`), **Ncell `Tier III`**, and **WorldLink `3.5 MW`** — benchmarked against India's Google **`$15B` Vizag** & Microsoft **`$17.5B+`**.
* **AI Summit Nepal — Data Center Reality Check:** Balancing Nepal's clean **hydropower + cool Himalayan climate** promise against `4` real bottlenecks debated by engineers:
  1. **The Winter Hydro Paradox** *(dry-season power deficits vs. `99.999%` tier-1 continuous AI cluster uptime)*
  2. **Fiber Transit & Latency** *(cross-border international bandwidth and backbone redundancy gaps)*
  3. **Hardware CapEx & Talent** *(importing depreciating billion-rupee GPU racks plus MLOps scarcity)*
  4. **Himalayan Logistics & Hazards** *(earthquakes, landslides, and GLOF risks for high-altitude cold-cooling sites)*
* **Nepali Diaspora Global Spotlight (`Forbes 30 Under 30`):** **Aaditya Subedi** (19, Kathmandu — Aksharaa & Ullens alumni, left full Harvard CS/Math scholarship) co-founding Palo Alto AI chip-design startup **`Architect Labs`** (**`$24M` seed** backed by Jeff Dean & Aravind Srinivas) and earning **`Forbes 30 Under 30 (Class of 2027)`** recognition for automating semiconductor design.
