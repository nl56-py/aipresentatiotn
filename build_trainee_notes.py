import os
import subprocess
import sys

# Script to generate the comprehensive Trainee Notes HTML and compile it to PDF using headless Chrome

html_content = """<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Artificial Intelligence: Trainee Comprehensive Study Guide & Reference Notes</title>
    <link rel="preconnect" href="https://fonts.googleapis.com">
    <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
    <link href="https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700;800&family=Inter:wght@300;400;500;600;700&family=JetBrains+Mono:wght@400;500;600&display=swap" rel="stylesheet">
    <style>
        :root {
            --primary: #0f172a;
            --primary-accent: #2563eb;
            --secondary-accent: #0284c7;
            --purple-accent: #7c3aed;
            --teal-accent: #0d9488;
            --text-main: #1e293b;
            --text-muted: #475569;
            --text-light: #64748b;
            --bg-main: #ffffff;
            --bg-subtle: #f8fafc;
            --bg-card: #f1f5f9;
            --border-light: #e2e8f0;
            --border-dark: #cbd5e1;
            --code-bg: #0f172a;
            --code-text: #f8fafc;
            --callout-bg: #eff6ff;
            --callout-border: #3b82f6;
            --warning-bg: #fffbeb;
            --warning-border: #f59e0b;
            --danger-bg: #fef2f2;
            --danger-border: #ef4444;
            --success-bg: #f0fdf4;
            --success-border: #22c55e;
        }

        * {
            box-sizing: border-box;
            margin: 0;
            padding: 0;
        }

        body {
            font-family: 'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;
            color: var(--text-main);
            background-color: var(--bg-main);
            line-height: 1.6;
            font-size: 10pt;
            -webkit-print-color-adjust: exact !important;
            print-color-adjust: exact !important;
        }

        /* Page Layout & Print Styling */
        @page {
            size: A4 portrait;
            margin: 16mm 14mm 16mm 14mm;
            @bottom-right {
                content: "Page " counter(page);
                font-size: 8pt;
                color: #94a3b8;
                font-family: 'Inter', sans-serif;
            }
            @bottom-left {
                content: "AI Comprehensive Trainee Study Guide | Reference Notes";
                font-size: 8pt;
                color: #94a3b8;
                font-family: 'Inter', sans-serif;
            }
        }

        .page-break-before {
            page-break-before: always;
            break-before: page;
        }

        .avoid-break {
            page-break-inside: avoid;
            break-inside: avoid;
        }

        /* Container */
        .document-container {
            width: 100%;
            max-width: 820px;
            margin: 0 auto;
            padding: 10px 0;
        }

        /* Typography */
        h1, h2, h3, h4, h5 {
            font-family: 'Plus Jakarta Sans', sans-serif;
            color: var(--primary);
            font-weight: 700;
            line-height: 1.25;
        }

        h1 {
            font-size: 24pt;
            letter-spacing: -0.02em;
            margin-bottom: 8px;
        }

        h2 {
            font-size: 15pt;
            letter-spacing: -0.01em;
            border-bottom: 2px solid var(--border-light);
            padding-bottom: 6px;
            margin-top: 24px;
            margin-bottom: 12px;
            color: var(--primary);
            display: flex;
            align-items: center;
            gap: 8px;
        }

        h2 .module-badge {
            background: var(--primary-accent);
            color: white;
            font-size: 8.5pt;
            font-weight: 700;
            padding: 2px 8px;
            border-radius: 4px;
            text-transform: uppercase;
            letter-spacing: 0.05em;
        }

        h3 {
            font-size: 12pt;
            margin-top: 14px;
            margin-bottom: 8px;
            color: #1e3a8a;
        }

        h4 {
            font-size: 10.5pt;
            margin-top: 10px;
            margin-bottom: 6px;
            color: #334155;
        }

        p {
            margin-bottom: 9px;
            text-align: justify;
        }

        ul, ol {
            margin-left: 20px;
            margin-bottom: 10px;
        }

        li {
            margin-bottom: 4px;
        }

        strong {
            color: #0f172a;
            font-weight: 600;
        }

        em {
            color: #334155;
        }

        code, pre {
            font-family: 'JetBrains Mono', Consolas, Monaco, monospace;
        }

        code {
            background-color: var(--bg-card);
            color: #b91c1c;
            padding: 1px 5px;
            border-radius: 4px;
            font-size: 8.5pt;
            border: 1px solid var(--border-light);
        }

        pre {
            background-color: var(--code-bg);
            color: var(--code-text);
            padding: 12px 14px;
            border-radius: 6px;
            font-size: 8.5pt;
            line-height: 1.45;
            overflow-x: auto;
            margin-bottom: 12px;
            border: 1px solid #1e293b;
        }

        /* Cover Header Banner */
        .cover-header {
            background: linear-gradient(135deg, #091224 0%, #1e3a8a 50%, #0369a1 100%);
            color: white;
            padding: 30px 28px;
            border-radius: 12px;
            margin-bottom: 22px;
            box-shadow: 0 4px 15px rgba(0, 0, 0, 0.08);
            position: relative;
        }

        .cover-header h1 {
            color: #ffffff;
            font-size: 22pt;
            margin-bottom: 6px;
        }

        .cover-header .doc-subtitle {
            font-size: 11.5pt;
            color: #bae6fd;
            font-weight: 500;
            margin-bottom: 16px;
        }

        .cover-meta-grid {
            display: grid;
            grid-template-columns: repeat(4, 1fr);
            gap: 12px;
            padding-top: 14px;
            border-top: 1px solid rgba(255, 255, 255, 0.2);
            font-size: 8.5pt;
        }

        .cover-meta-item .meta-label {
            text-transform: uppercase;
            letter-spacing: 0.05em;
            color: #93c5fd;
            font-size: 7pt;
            font-weight: 700;
            margin-bottom: 2px;
        }

        .cover-meta-item .meta-val {
            color: #ffffff;
            font-weight: 600;
        }

        /* Callout Boxes */
        .callout {
            padding: 10px 14px;
            border-radius: 6px;
            margin: 10px 0 14px 0;
            font-size: 9pt;
            border-left: 4px solid var(--callout-border);
            background-color: var(--callout-bg);
            color: #1e3a8a;
        }

        .callout-title {
            font-weight: 700;
            font-size: 9.5pt;
            margin-bottom: 4px;
            display: flex;
            align-items: center;
            gap: 6px;
        }

        .callout.tip {
            background-color: #f0fdf4;
            border-left-color: #16a34a;
            color: #14532d;
        }

        .callout.warning {
            background-color: var(--warning-bg);
            border-left-color: var(--warning-border);
            color: #78350f;
        }

        .callout.danger {
            background-color: var(--danger-bg);
            border-left-color: var(--danger-border);
            color: #7f1d1d;
        }

        .callout.takeaway {
            background-color: #faf5ff;
            border-left-color: #9333ea;
            color: #581c87;
        }

        /* Tables */
        table {
            width: 100%;
            border-collapse: collapse;
            font-size: 8.5pt;
            margin: 12px 0 16px 0;
            background: white;
        }

        th, td {
            padding: 7px 10px;
            text-align: left;
            vertical-align: top;
            border: 1px solid var(--border-light);
        }

        th {
            background-color: #f8fafc;
            color: #0f172a;
            font-weight: 700;
            font-family: 'Plus Jakarta Sans', sans-serif;
            border-bottom: 2px solid var(--border-dark);
        }

        tr:nth-child(even) td {
            background-color: #fcfdfe;
        }

        /* Cards Grid */
        .grid-2 {
            display: grid;
            grid-template-columns: 1fr 1fr;
            gap: 12px;
            margin: 10px 0 14px 0;
        }

        .grid-3 {
            display: grid;
            grid-template-columns: repeat(3, 1fr);
            gap: 10px;
            margin: 10px 0 14px 0;
        }

        .card {
            background: var(--bg-subtle);
            border: 1px solid var(--border-light);
            border-radius: 6px;
            padding: 10px 12px;
            font-size: 8.5pt;
        }

        .card-header {
            font-weight: 700;
            color: var(--primary);
            font-size: 9.5pt;
            margin-bottom: 4px;
            font-family: 'Plus Jakarta Sans', sans-serif;
        }

        .pill {
            display: inline-block;
            font-size: 7pt;
            font-weight: 700;
            padding: 1px 6px;
            border-radius: 999px;
            text-transform: uppercase;
            margin-bottom: 4px;
        }

        .pill-blue { background: #dbeafe; color: #1e40af; }
        .pill-cyan { background: #cffafe; color: #0e7490; }
        .pill-purple { background: #f3e8ff; color: #6b21a8; }
        .pill-green { background: #dcfce7; color: #15803d; }
        .pill-rose { background: #ffe4e6; color: #be123c; }
        .pill-amber { background: #fef3c7; color: #b45309; }

        /* Flow Diagrams */
        .flow-box {
            background: #0f172a;
            color: #f8fafc;
            padding: 10px 14px;
            border-radius: 6px;
            font-family: 'JetBrains Mono', monospace;
            font-size: 8.5pt;
            text-align: center;
            margin: 10px 0;
            line-height: 1.6;
        }

        .flow-arrow {
            color: #38bdf8;
            font-weight: bold;
        }

        /* TOC */
        .toc-container {
            background: #f8fafc;
            border: 1px solid var(--border-light);
            border-radius: 8px;
            padding: 14px 18px;
            margin-bottom: 22px;
        }

        .toc-title {
            font-size: 11pt;
            font-weight: 700;
            margin-bottom: 8px;
            color: var(--primary);
        }

        .toc-grid {
            display: grid;
            grid-template-columns: 1fr 1fr;
            gap: 6px 20px;
            font-size: 8.5pt;
        }

        .toc-item {
            display: flex;
            justify-content: space-between;
            border-bottom: 1px dotted #cbd5e1;
            padding-bottom: 2px;
        }

        .toc-item a {
            color: #2563eb;
            text-decoration: none;
            font-weight: 500;
        }

        .toc-item span {
            color: #64748b;
        }

        /* Prompt Template Box */
        .prompt-template {
            background-color: #f8fafc;
            border: 1px solid #cbd5e1;
            border-left: 4px solid var(--primary-accent);
            padding: 10px 14px;
            border-radius: 4px;
            font-size: 8.5pt;
            margin: 10px 0;
        }

        .prompt-template .p-section {
            margin-bottom: 6px;
        }

        .prompt-template .p-label {
            font-weight: 700;
            color: #1e3a8a;
            text-transform: uppercase;
            font-size: 7.5pt;
            letter-spacing: 0.05em;
        }
    </style>
</head>
<body>

<div class="document-container">

    <!-- COVER / HEADER -->
    <div class="cover-header">
        <h1>ARTIFICIAL INTELLIGENCE</h1>
        <div class="doc-subtitle">Comprehensive Trainee Handbook & Technical Reference Notes</div>
        <div class="cover-meta-grid">
            <div class="cover-meta-item">
                <div class="meta-label">Curriculum Track</div>
                <div class="meta-val">AI Foundations & Frontier Engineering</div>
            </div>
            <div class="cover-meta-item">
                <div class="meta-label">Target Audience</div>
                <div class="meta-val">Trainees, Analysts & Developers</div>
            </div>
            <div class="cover-meta-item">
                <div class="meta-label">Focus Areas</div>
                <div class="meta-val">Concepts, Evolution, Models, Prompting</div>
            </div>
            <div class="cover-meta-item">
                <div class="meta-label">Release Version</div>
                <div class="meta-val">Standard Reference Manual v2.4</div>
            </div>
        </div>
    </div>

    <!-- TABLE OF CONTENTS -->
    <div class="toc-container avoid-break">
        <div class="toc-title">Table of Contents & Curriculum Map</div>
        <div class="toc-grid">
            <div class="toc-item"><a href="#module-1">Module 1: What is Artificial Intelligence?</a> <span>Foundations & Types</span></div>
            <div class="toc-item"><a href="#module-2">Module 2: The Evolution of AI</a> <span>Enigma to Transformers</span></div>
            <div class="toc-item"><a href="#module-3">Module 3: Anatomy & Training of LLMs</a> <span>Tokens, SFT, RLHF</span></div>
            <div class="toc-item"><a href="#module-4">Module 4: Frontier Models & OSINT Matrix</a> <span>Model Capabilities</span></div>
            <div class="toc-item"><a href="#module-5">Module 5: System Pitfalls & Mitigations</a> <span>Hallucinations & Math</span></div>
            <div class="toc-item"><a href="#module-6">Module 6: Modern Workflows & Standards</a> <span>MCP, SynthID, Vibe Coding</span></div>
            <div class="toc-item"><a href="#module-7">Module 7: Applied Prompt Engineering</a> <span>CoT & Tactical Cheat Codes</span></div>
            <div class="toc-item"><a href="#module-8">Module 8: Trainee Reference Cheat Sheet</a> <span>Golden Rules & Checklists</span></div>
        </div>
    </div>

    <!-- MODULE 1: WHAT IS AI -->
    <div id="module-1">
        <h2><span class="module-badge">Module 1</span> What is Artificial Intelligence?</h2>

        <p><strong>Artificial Intelligence (AI)</strong> is a multidisciplinary domain of computer science dedicated to engineering machines capable of executing tasks that traditionally require biological human intelligence—including empirical learning, contextual reasoning, linguistic understanding, perceptual interpretation, and adaptive problem-solving.</p>

        <p>Rather than functioning in isolation, modern AI represents the confluence of multiple scientific fields: <strong>Computer Science & Software Architecture</strong> (computational infrastructure), <strong>Data Analytics & Statistics</strong> (probabilistic inference), <strong>Neuroscience</strong> (inspiration for connectionist architectures), <strong>Linguistics</strong> (syntactic and semantic structures), and <strong>Cognitive Psychology</strong> (models of human thought, mental schemas, and learning feedback loops).</p>

        <div class="callout avoid-break">
            <div class="callout-title">The Fundamental Paradigm Shift: Traditional Code vs. Machine Learning</div>
            <p><strong>Traditional Software Engineering:</strong> Humans write explicit, deterministic algorithms.<br>
            <code>Data + Explicit Rules (Code) &rarr; Computer &rarr; Answers</code></p>
            <p><strong>Artificial Intelligence / Machine Learning:</strong> Machines ingest input data and known outcomes to infer underlying probabilistic relationships.<br>
            <code>Data + Answers &rarr; Computer (Training Process) &rarr; Learned Model / Rules</code></p>
        </div>

        <h3>1.1 The AI Umbrella: Core Subfields</h3>
        <div class="grid-2 avoid-break">
            <div class="card">
                <span class="pill pill-cyan">Subfield 1</span>
                <div class="card-header">Machine Learning (ML)</div>
                <p>Mathematical algorithms that identify statistical patterns within data and formulate predictive hypotheses without hand-coded procedural rules. Encompasses Supervised Learning (labeled inputs), Unsupervised Learning (clustering/representation), and Reinforcement Learning (reward optimization).</p>
            </div>
            <div class="card">
                <span class="pill pill-blue">Subfield 2</span>
                <div class="card-header">Deep Learning (DL)</div>
                <p>A specialized subdiscipline of ML utilizing multi-layered <em>Artificial Neural Networks (ANNs)</em> inspired by neocortical columns. Excels at feature extraction from high-dimensional, unstructured data (e.g., pixels, raw audio frequencies, natural prose) without manual feature engineering.</p>
            </div>
            <div class="card">
                <span class="pill pill-purple">Subfield 3</span>
                <div class="card-header">Natural Language Processing (NLP)</div>
                <p>The computational processing, syntactic interpretation, semantic modeling, and automated generation of human language. Forms the theoretical foundation for translation, sentiment analysis, information retrieval, and modern Large Language Models (LLMs).</p>
            </div>
            <div class="card">
                <span class="pill pill-green">Subfield 4</span>
                <div class="card-header">Computer Vision (CV)</div>
                <p>The extraction, processing, and interpretation of visual data from digital imagery, video streams, or spatial sensors (LiDAR). Enables object detection, facial verification, spatial mapping, and autonomous navigation.</p>
            </div>
        </div>

        <h3>1.2 Taxonomy of AI Systems: Capabilities & Functionalities</h3>
        <p>To accurately assess any AI tool, trainees must classify it according to two primary taxonomic axes: <strong>operational capability</strong> and <strong>functional architecture</strong>.</p>

        <table class="avoid-break">
            <thead>
                <tr>
                    <th style="width: 25%;">Classification Axis</th>
                    <th style="width: 20%;">Tier / Category</th>
                    <th style="width: 55%;">Technical Characteristics & Real-World State</th>
                </tr>
            </thead>
            <tbody>
                <tr>
                    <td rowspan="3"><strong>By Capability</strong><br><em>(Scope of Generalization)</em></td>
                    <td><strong>ANI</strong><br><em>(Narrow Intelligence)</em></td>
                    <td><strong>The ONLY form of AI that exists today.</strong> Specialized to execute discrete tasks within constrained boundaries (e.g., spam filtering, chess engines, translation, ChatGPT). Possesses no true sentience or cross-domain generalized autonomy.</td>
                </tr>
                <tr>
                    <td><strong>AGI</strong><br><em>(General Intelligence)</em></td>
                    <td><em>Theoretical Horizon.</em> Autonomous systems possessing human-level cognitive flexibility across all domains, capable of self-directed abstract reasoning, transfer learning, and novel conceptual formulation.</td>
                </tr>
                <tr>
                    <td><strong>ASI</strong><br><em>(Superintelligence)</em></td>
                    <td><em>Hypothetical Ultimate Stage.</em> Self-improving recursive cognitive entities vastly surpassing collective human intelligence across scientific research, strategic synthesis, and creative reasoning.</td>
                </tr>
                <tr>
                    <td rowspan="4"><strong>By Functionality</strong><br><em>(Cognitive Architecture)</em></td>
                    <td><strong>Reactive Machines</strong></td>
                    <td>Stateless systems operating strictly on preprogrammed deterministic rules. Possess zero memory of past interactions and cannot learn over time (e.g., IBM Deep Blue chess engine).</td>
                </tr>
                <tr>
                    <td><strong>Limited Memory</strong></td>
                    <td><strong>Encompasses nearly all modern AI.</strong> Utilizes historical operational data and active short-term context to make real-time decisions (e.g., autonomous vehicle driving models, modern LLMs).</td>
                </tr>
                <tr>
                    <td><strong>Theory of Mind</strong></td>
                    <td><em>Research Frontier.</em> Systems possessing social-cognitive models capable of inferring human emotions, beliefs, ideological contexts, and communicative intentions to interact socially.</td>
                </tr>
                <tr>
                    <td><strong>Self-Aware AI</strong></td>
                    <td><em>Purely Hypothetical.</em> Entities possessing an internal sense of self, metacognitive self-reflection, and genuine subjective consciousness.</td>
                </tr>
            </tbody>
        </table>

        <div class="callout takeaway avoid-break">
            <div class="callout-title">Trainee Critical Rule: Myths vs. Technical Reality</div>
            <ul>
                <li><strong>Myth: AI is conscious or sentient.</strong> <br><strong>Reality:</strong> AI models are hyper-dimensional probabilistic pattern-matching engines. They simulate empathy and conversational depth mathematically without possessing inner awareness, feelings, or intent.</li>
                <li><strong>Myth: AI is neutral, objective, and infallible.</strong> <br><strong>Reality:</strong> An AI system is a direct mathematical reflection of its training dataset. If the source corpus contains historical biases, inaccuracies, or cultural blindspots, the model will reproduce them with complete statistical confidence.</li>
                <li><strong>Myth: AI eliminates all human roles.</strong> <br><strong>Reality:</strong> Frontier AI acts primarily as a <em>cognitive force multiplier</em>. It automates repetitive syntax, data ingestion, and draft synthesis, elevating professionals to strategic editors, system evaluators, and creative directors.</li>
            </ul>
        </div>
    </div>

    <!-- MODULE 2: EVOLUTION OF AI -->
    <div id="module-2" class="page-break-before">
        <h2><span class="module-badge">Module 2</span> The Evolution of AI: From Mind to Machine</h2>

        <p>The transition from mechanical logic to modern generative intelligence is not an accidental phenomenon of the 2020s. It represents an eighty-year continuum of computational mathematics, wartime cryptographic struggle, and psychological revelation.</p>

        <h3>2.1 The Genesis of Computation: Alan Turing & The Enigma Breakthrough</h3>
        <p>During World War II, the German military deployed the <strong>Enigma machine</strong>—an electro-mechanical polyalphabetic substitution cipher device invented by Arthur Scherbius. Enigma was deemed unbreakable because its internal rotor settings generated an astronomical configuration space:</p>

        <div class="flow-box avoid-break">
            Key Pressed &rarr; Steckerbrett (Plugboard) &rarr; 3 Scrambler Rotors &rarr; Reflector &rarr; Rotors (Reverse Path) &rarr; Plugboard &rarr; Lampboard
            <br>
            <span style="color: #38bdf8; font-weight: bold;">Total Daily Theoretical Combinations: 158,962,555,217,826,360,000 (~159 Quintillion)</span>
        </div>

        <p>German operators swapped cipher settings every midnight. Brute-forcing 159 quintillion configurations by human computation or conventional trial-and-error was mathematically impossible within a lifetime.</p>

        <div class="grid-2 avoid-break">
            <div class="card">
                <div class="card-header">The Cryptanalytic Breakthroughs</div>
                <p><strong>Marian Rejewski (Polish Cipher Bureau):</strong> Realized language is structurally redundant. Exploited repeated message indicator keys in the 1930s to invent the mechanical <em>Bomba</em>, later sharing all research with British intelligence in 1939.</p>
                <p><strong>Alan Turing & Gordon Welchman (Hut 8, Bletchley Park):</strong> Engineered the electro-mechanical <strong>Bombe</strong>. Instead of testing all combinations, Turing used deductive contradiction to discard trillions of impossible settings instantly.</p>
            </div>
            <div class="card">
                <div class="card-header">The Fatal Flaw & "The Crib"</div>
                <p><strong>The Reflector's Fatal Flaw:</strong> Enigma's electrical design guaranteed that <em>a letter could never encrypt to itself</em> (e.g., 'E' could never produce 'E').</p>
                <p><strong>Exploiting The "Crib":</strong> Turing knew German weather ships broadcasted forecasts at fixed morning schedules. He used known plaintext guesses (<em>"Wettervorhersage"</em>) to align ciphertext and mechanically reject any setting yielding contradictions.</p>
            </div>
        </div>

        <div class="callout warning avoid-break">
            <div class="callout-title">The Dual Nature of "The Imitation Game"</div>
            <p><strong>1. The Wartime Strategic Dilemma:</strong> Cracking Enigma created an agonizing intelligence paradox: acting on every intercepted transmission would reveal to Germany that Enigma was compromised. The British established the secret <strong>Ultra</strong> cell to fabricate plausible "cover stories" (e.g., sending deliberate scout planes to "accidentally" spot convoys) before striking targets.</p>
            <p><strong>2. The 1950 Turing Test:</strong> In <em>"Computing Machinery and Intelligence,"</em> Turing introduced the benchmark: if a human interrogator communicating purely via text terminal cannot reliably distinguish between a human and a computer, the machine is functionally performing what society defines as "thinking."</p>
        </div>

        <h3>2.2 Chronological Milestones: The Road to Modern LLMs</h3>
        <table class="avoid-break">
            <thead>
                <tr>
                    <th style="width: 10%;">Year</th>
                    <th style="width: 20%;">Milestone</th>
                    <th style="width: 70%;">Architectural Impact & Historical Significance</th>
                </tr>
            </thead>
            <tbody>
                <tr>
                    <td><strong>1950</strong></td>
                    <td><strong>The Turing Test</strong></td>
                    <td>Alan Turing defines empirical criteria for machine intelligence based on conversational behavioral indistinguishability.</td>
                </tr>
                <tr>
                    <td><strong>1966</strong></td>
                    <td><strong>ELIZA (Joseph Weizenbaum, MIT)</strong></td>
                    <td>The world's first conversational program. Built on string decomposition, regex-like parsing, and pronoun substitution (DOCTOR script). Revealed the <strong>"ELIZA Effect"</strong>: the deep psychological human vulnerability to attribute conscious empathy to superficial code scripts.</td>
                </tr>
                <tr>
                    <td><strong>1997</strong></td>
                    <td><strong>LSTM Networks</strong></td>
                    <td>Sepp Hochreiter and Jürgen Schmidhuber introduce <em>Long Short-Term Memory</em> recurrent networks, solving the <strong>Vanishing Gradient Problem</strong> via a dedicated internal "Cell State" conveyor belt. Paved the way for early commercial speech and translation systems (Siri, Google Translate).</td>
                </tr>
                <tr>
                    <td><strong>2013</strong></td>
                    <td><strong>Word2Vec (Google)</strong></td>
                    <td>Tomas Mikolov maps textual tokens into continuous vector coordinates based on co-occurrence probabilities. Established concept arithmetic: <br><code>Vector("King") - Vector("Man") + Vector("Woman") &approx; Vector("Queen")</code>. Established modern mathematical embeddings.</td>
                </tr>
                <tr>
                    <td><strong>2017</strong></td>
                    <td><strong>The Transformer Paper</strong></td>
                    <td>Vaswani et al. publish <em>"Attention Is All You Need."</em> Replaced sequential recurrence with <strong>Self-Attention</strong> and <strong>Positional Encoding</strong>. Enabled massive parallel processing across GPU clusters, creating the architectural bedrock for all generative AI.</td>
                </tr>
                <tr>
                    <td><strong>2020</strong></td>
                    <td><strong>GPT-3 (OpenAI)</strong></td>
                    <td>Scaled Transformers to 175 Billion parameters. Proved the <strong>Scaling Hypothesis</strong>: raw parameter scale and massive data ingestion cause general reasoning, coding, and translation abilities to emerge spontaneously without task-specific code.</td>
                </tr>
                <tr>
                    <td><strong>2022</strong></td>
                    <td><strong>ChatGPT (RLHF)</strong></td>
                    <td>Coupled GPT-3.5 with <strong>Reinforcement Learning from Human Feedback (RLHF)</strong>. Tamed chaotic statistical text completion into an aligned, instruction-following conversational assistant, launching the global generative AI era.</td>
                </tr>
                <tr>
                    <td><strong>2024–2026</strong></td>
                    <td><strong>The Frontier Era</strong></td>
                    <td>Transition to <strong>Native Multimodality</strong> (processing text, audio, pixels, and video natively) and <strong>System 2 Reasoning / Test-Time Compute</strong> (chain-of-thought verification models like OpenAI o1/o3, Gemini 2.0 Flash, Claude 3.5 Sonnet, DeepSeek-R1).</td>
                </tr>
            </tbody>
        </table>
    </div>

    <!-- MODULE 3: ANATOMY & TRAINING OF LLMs -->
    <div id="module-3" class="page-break-before">
        <h2><span class="module-badge">Module 3</span> The Anatomy & Training Lifecycle of Large Language Models</h2>

        <p>To use and prompt LLMs professionally, trainees must dispel the illusion of magic. At its core, an LLM is a <strong>probabilistic auto-regressive next-token prediction engine</strong>. Given an antecedent sequence of tokens, the network calculates the statistical probability distribution over its entire vocabulary to determine the next token.</p>

        <div class="flow-box avoid-break">
            Prompt: "The international court issued a formal..." &rarr; [Calculates Vocabulary Softmax Probabilities] &rarr; "warrant" (84.2%), "ruling" (12.1%), "banana" (0.00001%)
        </div>

        <h3>3.1 Core Structural Components</h3>
        <div class="grid-3 avoid-break">
            <div class="card">
                <div class="card-header">1. Self-Attention Mechanism</div>
                <p>Calculates the mathematical affinity between every token in a prompt and every other token simultaneously, regardless of sequential distance. Enables resolving ambiguous references (e.g., determining whether <em>"bank"</em> refers to a river edge or a financial institution based on context words).</p>
            </div>
            <div class="card">
                <div class="card-header">2. Tokens vs. Words</div>
                <p>LLMs do not read characters or whole words. Text is converted into numerical <strong>Tokens</strong> (approx. 4 characters or 0.75 words in English). Enables vocabulary compression and resilience to typographical errors, but creates blindspots for character counting.</p>
            </div>
            <div class="card">
                <div class="card-header">3. The Context Window</div>
                <p>The total short-term working memory capacity (input prompt + output generation) of a model per session. Modern frontier models support context windows from 128K tokens up to <strong>2 Million tokens (Gemini 1.5 Pro)</strong>, enabling ingestion of entire codebases or video files.</p>
            </div>
        </div>

        <h3>3.2 The Three-Phase Model Training Lifecycle</h3>
        <p>Developing a production-grade frontier model requires hundreds of millions of dollars in compute, specialized GPU clusters, and a rigid three-phase pipeline:</p>

        <div class="avoid-break">
            <div class="flow-box" style="text-align: left; font-size: 8pt;">
                [Phase 1: Pre-training] &rarr; Ingests Terabytes of Web Text & Code &rarr; Yields Unaligned "Base Model"<br>
                &darr;<br>
                [Phase 2: Supervised Fine-Tuning (SFT)] &rarr; Thousands of Curated Q&A Demonstrations &rarr; Teaches Assistant Persona<br>
                &darr;<br>
                [Phase 3: Alignment (RLHF / Constitutional AI)] &rarr; Human Feedback + Reward Model Scoring &rarr; Enforces Safety & Refusals
            </div>
        </div>

        <table class="avoid-break">
            <thead>
                <tr>
                    <th>Training Phase</th>
                    <th>Input Data & Process</th>
                    <th>Resulting Model State & Trainee Implications</th>
                </tr>
            </thead>
            <tbody>
                <tr>
                    <td><strong>Phase 1: Pre-Training</strong><br><em>("Ingesting the Internet")</em></td>
                    <td>Massive unsupervised corpora (Wikipedia, Common Crawl, GitHub, books, papers). The model plays trillions of iterations of predicting masked tokens, adjusting billions of internal weights/parameters.</td>
                    <td><strong>Base Model:</strong> Incredibly knowledgeable about language patterns, but chaotic to converse with. If asked <em>"How do I reset my password?"</em> it might output <em>"How do I reset my email?"</em> because it treats the prompt as a list of questions rather than an instruction.</td>
                </tr>
                <tr>
                    <td><strong>Phase 2: Supervised Fine-Tuning (SFT)</strong><br><em>("The Acting Coach")</em></td>
                    <td>Curated pairs of high-quality human demonstrations (Prompt &rarr; Ideal Response). Teaches the model conversational formatting, markdown rendering, tool syntax, and an instructional response format.</td>
                    <td><strong>Instruction Model:</strong> Understands how to converse, format answers, and follow structured tasks, but remains prone to generating dangerous recipes, toxic prose, or wildly confident falsehoods without boundaries.</td>
                </tr>
                <tr>
                    <td><strong>Phase 3: Alignment (RLHF & Constitutional AI)</strong><br><em>("Parenting & Ethics")</em></td>
                    <td>Human evaluators rank multiple model completions. A secondary <em>Reward Model</em> is trained to predict human preference scores. <em>PPO (Proximal Policy Optimization)</em> updates the LLM to maximize helpfulness and harmlessness. Anthropic's <em>Constitutional AI</em> automates this by having the AI critique its own outputs against written ethical constitutions.</td>
                    <td><strong>Production Frontier Model:</strong> Tamed, safe, helpful, capable of declining malicious requests, and formatted for enterprise deployment (ChatGPT, Claude, Gemini).</td>
                </tr>
            </tbody>
        </table>
    </div>

    <!-- MODULE 4: FRONTIER MODELS & OSINT MATRIX -->
    <div id="module-4" class="page-break-before">
        <h2><span class="module-badge">Module 4</span> Current Frontier Models & Operational Matrix</h2>

        <p>A critical error made by non-technical professionals is treating all AI models as interchangeable commodity chat boxes. Because frontier models are trained on distinct data corpora, underlying architectures, and governance philosophies, each model exhibits distinct native biases, blindspots, and specialized strategic utilities.</p>

        <h3>4.1 Comprehensive Frontier Model Tactical Matrix</h3>
        <table class="avoid-break">
            <thead>
                <tr>
                    <th style="width: 15%;">Model & Provider</th>
                    <th style="width: 25%;">Primary Data Corpus & Bias</th>
                    <th style="width: 25%;">Core Architectural Strength</th>
                    <th style="width: 35%;">Strategic Utility & Best Use Cases</th>
                </tr>
            </thead>
            <tbody>
                <tr>
                    <td><strong>Claude 3.5 Sonnet / Opus</strong><br><span class="pill pill-purple">Anthropic</span></td>
                    <td>High-quality academic literature, regulatory and legal corpora, Constitutional safety datasets.</td>
                    <td>Unmatched long-form synthesis, literary nuance, zero-shot coding, strict adherence to negative system prompt constraints.</td>
                    <td><strong>Enterprise Document Analysis:</strong> Ingesting massive legal briefs, contract audits, research synthesis, and clean software architecture without hallucinations.</td>
                </tr>
                <tr>
                    <td><strong>Gemini 1.5 Pro / 2.0 / Omni</strong><br><span class="pill pill-blue">Google DeepMind</span></td>
                    <td>Google's multimodal indexed web graph, YouTube audio/video transcripts, Google Books, scientific papers.</td>
                    <td><strong>Native Multimodality:</strong> Ingests raw audio waveforms, pixels, and video frames directly. Industry-leading <strong>2M+ token context window</strong>.</td>
                    <td><strong>Media & Geospatial Intelligence:</strong> Reviewing hours of surveillance footage, raw audio translation, cross-referencing multi-thousand-page technical archives.</td>
                </tr>
                <tr>
                    <td><strong>ChatGPT / GPT-4o / o1 / o3</strong><br><span class="pill pill-rose">OpenAI</span></td>
                    <td>Global web crawl, synthetic chain-of-thought reasoning datasets, human-annotated conversation sets.</td>
                    <td>Advanced multi-step reasoning (o1/o3 test-time compute), structured JSON output fidelity, built-in Python Code Interpreter.</td>
                    <td><strong>Threat Modeling & Analytics:</strong> Automated scripting, Python data execution, logic riddles, data visualization, structured API integrations.</td>
                </tr>
                <tr>
                    <td><strong>Grok 2 / Grok 3</strong><br><span class="pill pill-cyan">xAI</span></td>
                    <td>Real-time X (Twitter) firehose, unfiltered conversational posts, live web scrapers.</td>
                    <td>Real-time streaming event ingestion with minimal latency and minimal conversational guardrails.</td>
                    <td><strong>Crisis & Event Monitoring:</strong> Tracking breaking geopolitical unrest, cyber incidents, and public sentiment hours before coverage by mainstream media.</td>
                </tr>
                <tr>
                    <td><strong>DeepSeek-V3 / DeepSeek-R1</strong><br><span class="pill pill-teal">DeepSeek</span></td>
                    <td>Deep technical codebases, mathematical papers, competitive programming, open-weight web crawls.</td>
                    <td>Ultra-cost-efficient <strong>Mixture-of-Experts (MoE)</strong> architecture, open weights, state-of-the-art mathematical and code reasoning.</td>
                    <td><strong>Cybersecurity & Technical Intel:</strong> Reverse engineering binary protocols, auditing source code vulnerabilities, and offline, unredacted threat extraction.</td>
                </tr>
                <tr>
                    <td><strong>Qwen 2.5 / Qwen-Max</strong><br><span class="pill pill-amber">Alibaba</span></td>
                    <td>Massive non-Western web data: Chinese, Russian, Central/South Asian digital ecosystems.</td>
                    <td>Exceptional linguistic nuance and cultural idioms across non-English regional portals and dialects.</td>
                    <td><strong>Cross-Border Intelligence:</strong> Analyzing non-Western digital spaces (Weibo, Telegram), understanding regional slang, and overcoming Western sanitization bias.</td>
                </tr>
                <tr>
                    <td><strong>Kimi</strong><br><span class="pill pill-blue">Moonshot AI</span></td>
                    <td>Corporate filings, regulatory databases, long-form historical records.</td>
                    <td>Ultra-long context document retrieval and rapid search over extensive corporate documents.</td>
                    <td><strong>Dossier Cross-Referencing:</strong> Rapid comparative search across multiple multi-year financial statements or dense audit papers.</td>
                </tr>
            </tbody>
        </table>

        <h3>4.2 Key Architectural Differentiators Every Analyst Must Evaluate</h3>
        <div class="grid-2 avoid-break">
            <div class="card">
                <div class="card-header">1. Native Multimodality vs. Pipeline Translation</div>
                <p>Older models inspect images by running an external OCR tool to turn imagery into text strings, losing spatial arrangement and nuance. In contrast, <strong>Gemini</strong> is natively multimodal: its neural network directly processes visual pixels and audio frequencies alongside text, detecting audio tone shifts and background visual artifacts.</p>
            </div>
            <div class="card">
                <div class="card-header">2. Real-Time Stream vs. Static Archive</div>
                <p>Models like Claude or baseline GPT are snapshots of historical data using search API plug-ins. In contrast, <strong>Grok</strong> has an unbuffered direct data pipeline to X's real-time firehose, making it superior for ground-level crisis tracking.</p>
            </div>
            <div class="card">
                <div class="card-header">3. Constitutional Safety vs. Unredacted Analysis</div>
                <p>Heavily aligned Western models (Claude) enforce strict ethical guardrails. If you prompt Claude with a malicious forum dump containing hate speech or raw exploit code for threat analysis, it may refuse the prompt. For adversarial cyber analysis, open models like <strong>DeepSeek</strong> are essential.</p>
            </div>
            <div class="card">
                <div class="card-header">4. Western RLHF vs. Non-Western Dialects</div>
                <p>Western models often misinterpret or sanitize non-English cultural colloquialisms. When monitoring regional forums across Asia or the Middle East, <strong>Qwen</strong> provides vastly superior linguistic fidelity.</p>
            </div>
        </div>
    </div>

    <!-- MODULE 5: SYSTEM PITFALLS & MITIGATIONS -->
    <div id="module-5" class="page-break-before">
        <h2><span class="module-badge">Module 5</span> Structural Pitfalls & Engineering Realities</h2>

        <p>Trainees must understand that LLMs are not traditional relational databases. They exhibit profound technical limitations stemming directly from their mathematical architectures.</p>

        <h3>5.1 The Hallucination Phenomenon: Statistical Imitation of Authority</h3>
        <p>When an LLM does not possess specific factual information in its weights, it does not stop; it <strong>confidently invents plausible-sounding falsehoods</strong>. Why does this occur?</p>
        <ul>
            <li><strong>Statistical Mimicry of Style:</strong> In the model's training data, authoritative questions (e.g., <em>"Who is Dr. Jane Smith and what did she discover?"</em>) are overwhelmingly followed by confident biographies and clear citations.</li>
            <li><strong>Absence of Internal Ground Truth:</strong> The model optimizes for stylistic plausibility and token coherence, not empirical factual verification.</li>
        </ul>

        <div class="grid-2 avoid-break">
            <div class="card" style="border-left: 3px solid #16a34a;">
                <div class="card-header">Mitigation 1: Refusal Training</div>
                <p>Modern developers train models on ambiguous prompts paired with answers like <em>"I do not have access to that information."</em> This teaches the model to correlate internal probability uncertainty with an explicit refusal instead of confabulation.</p>
            </div>
            <div class="card" style="border-left: 3px solid #2563eb;">
                <div class="card-header">Mitigation 2: RAG & Search Tool Integration</div>
                <p>Retrieval-Augmented Generation (RAG) forces the model to pause text generation, query an external trusted vector database or web search engine, and inject verified source documents directly into the active Context Window before generating the final answer.</p>
            </div>
        </div>

        <h3>5.2 The "Swiss Cheese" Problem: Math & Spelling Blindspots</h3>
        <p>LLMs routinely pass graduate-level medical and legal board exams, yet frequently fail simple arithmetic (e.g., claiming 9.11 is larger than 9.9) or letter-counting tasks (e.g., counting the 'r's in "strawberry"). This happens due to two fundamental architectural bottlenecks:</p>

        <div class="grid-2 avoid-break">
            <div class="card">
                <div class="card-header">1. The "Compute-Per-Token" Bottleneck</div>
                <p><strong>The Bottleneck:</strong> An LLM executes a single forward pass through its neural layers per token generated. Complex arithmetic requires iterative computation. If a prompt demands an immediate numeric answer in one token, the model is forced to guess.</p>
                <p><strong>The Solution:</strong> Force the model into <strong>Chain-of-Thought (CoT)</strong> reasoning to distribute calculation across intermediate reasoning tokens, or invoke a <strong>Python Code Interpreter</strong> to run calculations deterministically.</p>
            </div>
            <div class="card">
                <div class="card-header">2. Tokenization Blindness</div>
                <p><strong>The Bottleneck:</strong> The model never sees individual letters. The word <code>"strawberry"</code> is encoded as opaque token IDs: <code>["str", "aw", "berry"]</code>. It has no physical view of individual characters.</p>
                <p><strong>The Solution:</strong> Outsource string manipulation, regex matching, and character counting to an integrated coding sandbox.</p>
            </div>
        </div>

        <div class="callout tip avoid-break">
            <div class="callout-title">Trainee Engineering Takeaway</div>
            <p><strong>Never use an LLM as a calculator or character parser directly.</strong> Use the LLM as the <em>reasoning orchestrator</em> that writes Python scripts to execute math, string splits, and statistical aggregations with 100% computational precision.</p>
        </div>
    </div>

    <!-- MODULE 6: MODERN WORKFLOWS & STANDARDS -->
    <div id="module-6" class="page-break-before">
        <h2><span class="module-badge">Module 6</span> Modern Standards, Workflows & Practical AI Usage</h2>

        <h3>6.1 The "Vibe Coding" Paradigm & AI-Assisted Architecture</h3>
        <p>The tech industry is rapidly transitioning into the era of <strong>"Vibe Coding"</strong>—a software engineering paradigm where human practitioners move from manually keying syntax to acting as <em>System Architects and Cognitive Directors</em>. Using agentic coding tools, developers translate high-level design specifications into running production software by pairing with AI across the full stack:</p>
        <ul>
            <li><strong>Programming Languages:</strong> Python for backend services, data pipelines, and agent orchestration.</li>
            <li><strong>Frontend Engineering:</strong> Modern responsive layouts, component-driven UI/UX, accessibility standards, and curated design tokens.</li>
            <li><strong>Backends & Databases:</strong> Scalable relational (PostgreSQL) and vector databases, REST/GraphQL APIs, and serverless compute.</li>
            <li><strong>Security & Scalability:</strong> Role-based access control, cryptographic verification, and rate limiting.</li>
        </ul>

        <h3>6.2 Model Context Protocol (MCP): The Universal Connector</h3>
        <p>Until recently, connecting an LLM to external enterprise databases, internal file systems, or custom tools required fragmented, fragile point-to-point API scripts. <strong>Model Context Protocol (MCP)</strong>, introduced as an open standard by Anthropic, fundamentally standardizes this integration.</p>

        <div class="flow-box avoid-break">
            [Host Application / AI Client / IDE] <br>
            &uarr;&darr; (Standardized JSON-RPC Protocol over Stdio or SSE) <br>
            [Local or Remote MCP Server] <br>
            &uarr;&darr; (Strict Permission Boundaries) <br>
            [PostgreSQL Database | GitHub Repo | Local Filesystem | Custom APIs]
        </div>

        <p><strong>Key Advantages for Trainees:</strong> Decoupled architecture (write a server once, connect to any AI client), enterprise-grade security boundaries (the user strictly approves which directories/tools the AI can touch), and standardized tool schemas.</p>

        <h3>6.3 Content Provenance & Cryptographic Watermarking: Google SynthID</h3>
        <p>As generative media reaches photo-realistic fidelity, verifying authenticity is critical. Google DeepMind developed <strong>SynthID</strong>, an imperceptible cryptographic watermarking standard:</p>
        <div class="grid-2 avoid-break">
            <div class="card">
                <div class="card-header">Industrial Scale & Adoption</div>
                <p>Applied to over <strong>100 Billion images and videos</strong> and 60,000 years of audio. Adopted across Google, OpenAI, NVIDIA, Kakao, and ElevenLabs under <strong>SynthID Two</strong> to create a unified cross-industry provenance standard.</p>
            </div>
            <div class="card">
                <div class="card-header">Browser & Search Verification</div>
                <p>Users can right-click in Google Chrome or invoke <em>Circle to Search</em> to verify whether visual media was generated or altered by AI tools, identifying digital manipulation without compromising image aesthetics.</p>
            </div>
        </div>

        <h3>6.4 Real-World Impact: Crazy Stories of AI Empowerment</h3>
        <div class="grid-3 avoid-break">
            <div class="card">
                <div class="card-header">1. Personalized Oncology</div>
                <p><strong>Sid Sijbrandij (GitLab Founder):</strong> Diagnosed with terminal cancer, fed 25TB of medical records into AI data pipelines, identified a missed German clinical approach, and developed 19 personalized DNA vaccines. Relapse-free since 2025.</p>
            </div>
            <div class="card">
                <div class="card-header">2. Genomic mRNA Customization</div>
                <p><strong>Paul Conyngham:</strong> Utilized ChatGPT and DeepMind's AlphaFold to map his terminal dog Rosie's tumor mutations, engineering a bespoke mRNA vaccine that reduced tumor volume by 74%.</p>
            </div>
            <div class="card">
                <div class="card-header">3. Autonomous Farm Automation</div>
                <p><strong>Hiroki Tomiyasu (Hokkaido):</strong> A non-technical farmer programmed $5 ESP32 microcontrollers using ChatGPT to automate vent controls, diagnose plant pathologies, and parse satellite vegetation data across 100 hectares.</p>
            </div>
        </div>
    </div>

    <!-- MODULE 7: APPLIED PROMPT ENGINEERING -->
    <div id="module-7" class="page-break-before">
        <h2><span class="module-badge">Module 7</span> Applied Prompt Engineering Masterclass</h2>

        <p>Prompt engineering is not casual typing; it is the discipline of <strong>reducing ambiguity in high-dimensional probability spaces</strong>. A prompt is the boundary condition that constrains which probability branch the LLM executes.</p>

        <h3>7.1 The Anatomy of an Enterprise Prompt: The 5-Part Framework</h3>
        <div class="prompt-template avoid-break">
            <div class="p-section"><span class="p-label">[1. Role / Persona]:</span> Explicitly declare the model's professional identity, cognitive lens, and seniority level (e.g., <em>"Act as a Principal Cloud Security Architect..."</em>).</div>
            <div class="p-section"><span class="p-label">[2. Context & Background]:</span> Provide domain situation, target audience, technical stack, and business motivations.</div>
            <div class="p-section"><span class="p-label">[3. Specific Task / Objective]:</span> Formulate the exact action verb and core deliverables required.</div>
            <div class="p-section"><span class="p-label">[4. Boundaries & Constraints]:</span> Negative constraints (what NOT to do), length limits, tone requirements, safety restrictions.</div>
            <div class="p-section"><span class="p-label">[5. Output Schema / Format]:</span> Precise layout instructions: Markdown tables, strict JSON schema, bulleted checklists, or executive summaries.</div>
        </div>

        <h3>7.2 Core Prompting Paradigms</h3>
        <div class="grid-2 avoid-break">
            <div class="card">
                <div class="card-header">Zero-Shot vs. Few-Shot Prompting</div>
                <p><strong>Zero-Shot:</strong> Asking the model to execute a task with zero prior examples. Suitable for straightforward synthesis.</p>
                <p><strong>Few-Shot:</strong> Providing 2 to 3 pristine input-output exemplars inside the prompt. Drastically reduces formatting errors and aligns edge-case handling.</p>
            </div>
            <div class="card">
                <div class="card-header">System Prompt vs. User Input</div>
                <p><strong>System Prompt:</strong> Immutable instructions that govern behavior, safety, tone, and tool availability. Inaccessible to casual user manipulation.</p>
                <p><strong>User Prompt:</strong> The dynamic runtime query or data payload submitted for processing.</p>
            </div>
        </div>

        <h3>7.3 Advanced Reasoning Frameworks</h3>
        <div class="grid-2 avoid-break">
            <div class="card">
                <div class="card-header">Chain-of-Thought (CoT) Prompting</div>
                <p>Adding the directive: <em>"Think step-by-step and write out your intermediate reasoning before stating the final answer."</em> Forces the model to allocate forward-pass compute to intermediate deduction tokens, eliminating guesswork on complex math and logic.</p>
            </div>
            <div class="card">
                <div class="card-header">The ReAct Framework (Reasoning + Acting)</div>
                <p>The standard architecture for autonomous AI agents:</p>
                <code>Thought &rarr; Action (Tool Call) &rarr; Observation (Tool Result) &rarr; Next Thought &rarr; Final Answer</code>
            </div>
        </div>

        <h3>7.4 Tactical OSINT & Analyst Shortcut Cheat Codes</h3>
        <p>Specialized analytical trigger codes used by intelligence analysts and research engineers to enforce strict cognitive discipline on model outputs:</p>

        <table class="avoid-break">
            <thead>
                <tr>
                    <th style="width: 15%;">Shortcut Code</th>
                    <th style="width: 20%;">Category</th>
                    <th style="width: 65%;">Operational Action & Mechanism</th>
                </tr>
            </thead>
            <tbody>
                <tr>
                    <td><code>TL;DR</code></td>
                    <td><span class="pill pill-cyan">Analytical</span></td>
                    <td>Instantly extracts the core thesis, high-impact findings, and essential conclusions from dense documents or data dumps.</td>
                </tr>
                <tr>
                    <td><code>red team</code></td>
                    <td><span class="pill pill-rose">Analytical</span></td>
                    <td>Commands the model to assume an adversarial mindset, actively hunting for vulnerabilities, flawed assumptions, and blindspots in your proposal.</td>
                </tr>
                <tr>
                    <td><code>truth</code></td>
                    <td><span class="pill pill-blue">Analytical</span></td>
                    <td>Suppresses the model's default pleasing bias (sycophancy). Forces objective critique, fact verification, and identification of gaps.</td>
                </tr>
                <tr>
                    <td><code>compare</code></td>
                    <td><span class="pill pill-purple">Structural</span></td>
                    <td>Ingests two entities and outputs a structured comparative matrix highlighting key differences, architectural trade-offs, and parity points.</td>
                </tr>
                <tr>
                    <td><code>strat</code></td>
                    <td><span class="pill pill-amber">Strategic</span></td>
                    <td>Forces macro-level strategic positioning, market leverage assessment, and multi-year threat modeling, stripping out tactical noise.</td>
                </tr>
                <tr>
                    <td><code>ops</code></td>
                    <td><span class="pill pill-green">Execution</span></td>
                    <td>Produces an actionable, execution-only sequence of steps without theoretical preamble. Pure operational instructions.</td>
                </tr>
                <tr>
                    <td><code>system</code></td>
                    <td><span class="pill pill-blue">Architecture</span></td>
                    <td>Synthesizes repeatable operational frameworks, process blueprints, or software architectures from raw ideas.</td>
                </tr>
                <tr>
                    <td><code>ELI5 / ELI10</code></td>
                    <td><span class="pill pill-cyan">Formatting</span></td>
                    <td>"Explain Like I'm 5 (or 10)": Strips away technical jargon and uses intuitive real-world analogies to make complex concepts clear.</td>
                </tr>
                <tr>
                    <td><code>listify</code></td>
                    <td><span class="pill pill-green">Formatting</span></td>
                    <td>Converts paragraphs of unstructured text into clean, prioritized bulleted lists.</td>
                </tr>
                <tr>
                    <td><code>jargonize</code></td>
                    <td><span class="pill pill-purple">Persona</span></td>
                    <td>Translates general explanations into industry-standard technical terminology for executive or engineering audiences.</td>
                </tr>
                <tr>
                    <td><code>humanize</code></td>
                    <td><span class="pill pill-amber">Persona</span></td>
                    <td>Eliminates sterile, mechanical AI cadence in favor of natural conversational rhythm and engaging prose.</td>
                </tr>
            </tbody>
        </table>

        <div class="callout tip avoid-break">
            <div class="callout-title">Combinatorial Prompting Power</div>
            <p>Combine shortcut codes to achieve layered responses:</p>
            <p><code>[strat] + [truth]: "Audit our current cloud migration strategy against vendor lock-in risks."</code></p>
            <p><code>[red team] + [ops]: "Evaluate our incident response plan and list mandatory immediate hardening steps."</code></p>
            <p><code>[humanize] + [listify]: "Convert these technical bug logs into a client-facing status update."</code></p>
        </div>
    </div>

    <!-- MODULE 8: TRAINEE CHEAT SHEET & GOLDEN RULES -->
    <div id="module-8" class="page-break-before">
        <h2><span class="module-badge">Module 8</span> Trainee Quick-Reference Cheat Sheet & Golden Rules</h2>

        <h3>8.1 Decision Tree: Which Frontier Model to Choose?</h3>
        <table class="avoid-break">
            <thead>
                <tr>
                    <th style="width: 30%;">Operational Goal</th>
                    <th style="width: 30%;">Recommended Frontier Model</th>
                    <th style="width: 40%;">Primary Justification</th>
                </tr>
            </thead>
            <tbody>
                <tr>
                    <td>Complex Long-Form Analysis & Clean Code Synthesis</td>
                    <td><strong>Claude 3.5 Sonnet</strong></td>
                    <td>Industry leader in code generation, literary nuance, and reliable adherence to constraints.</td>
                </tr>
                <tr>
                    <td>Video, Audio & Massive Document Ingestion</td>
                    <td><strong>Gemini 1.5 Pro / Omni</strong></td>
                    <td>Native multimodal waveform/pixel analysis with a 2M+ token context window.</td>
                </tr>
                <tr>
                    <td>Mathematical Reasoning & Code Execution</td>
                    <td><strong>OpenAI o1 / o3 / GPT-4o</strong></td>
                    <td>System 2 test-time reasoning and deterministic Python code interpreter integration.</td>
                </tr>
                <tr>
                    <td>Real-Time Breaking Events & Public Sentiment</td>
                    <td><strong>Grok 2 / Grok 3</strong></td>
                    <td>Direct low-latency ingestion of X's live firehose and unbuffered citizen reporting.</td>
                </tr>
                <tr>
                    <td>Cyber Threat Analysis & Offline Deployment</td>
                    <td><strong>DeepSeek-R1 / V3</strong></td>
                    <td>Open-weights, cost-effective Mixture-of-Experts architecture without restrictive guardrails.</td>
                </tr>
                <tr>
                    <td>Non-Western Languages & Regional Research</td>
                    <td><strong>Alibaba Qwen 2.5</strong></td>
                    <td>Dominant non-Western training corpora and superior dialect fidelity.</td>
                </tr>
            </tbody>
        </table>

        <h3>8.2 The 10 Golden Rules for AI Prompting & Usage</h3>
        <div class="grid-2 avoid-break">
            <div class="card">
                <div class="card-header">Rules 1 to 5: Prompt Formulation</div>
                <p><strong>1. Assign an Explicit Persona:</strong> Anchor the probability distribution by defining professional identity and seniority.</p>
                <p><strong>2. Provide In-Context Exemplars:</strong> Always supply 1–2 examples when requesting structured formats (JSON, YAML, Markdown tables).</p>
                <p><strong>3. Use Chain-of-Thought for Math & Logic:</strong> Always instruct the model to show intermediate reasoning steps before declaring answers.</p>
                <p><strong>4. State Negative Constraints Clearly:</strong> Explicitly declare what the model must avoid, exclude, or decline.</p>
                <p><strong>5. Use Structured Delimiters:</strong> Wrap inputs in clear tags like <code>&lt;context&gt;...&lt;/context&gt;</code> to prevent prompt injection and semantic drift.</p>
            </div>
            <div class="card">
                <div class="card-header">Rules 6 to 10: System Integration</div>
                <p><strong>6. Verify Factual Claims:</strong> Never rely on raw model parameters for recent facts without active search or RAG integration.</p>
                <p><strong>7. Delegate Math to Code:</strong> Instruct the LLM to write and run Python scripts for math and character counting.</p>
                <p><strong>8. Match Model to Task:</strong> Do not use high-latency reasoning models for simple formatting tasks, or lightweight models for complex logic.</p>
                <p><strong>9. Enforce Structured Outputs:</strong> Request explicit schemas (JSON/Markdown) to enable programmatic pipeline parsing.</p>
                <p><strong>10. Maintain Human-in-the-Loop:</strong> Treat AI outputs as high-velocity first drafts that require human review and domain expertise.</p>
            </div>
        </div>

        <div class="callout takeaway avoid-break">
            <div class="callout-title">Final Trainee Thought: From Mind to Machine</div>
            <p>Artificial intelligence is neither conscious entity nor simple calculator. It is a powerful cognitive partner that reflects human knowledge, linguistic patterns, and analytical frameworks. The ultimate capability of any AI system is determined by the clarity, domain knowledge, and prompt architecture of the human directing it.</p>
        </div>
    </div>

</div>

</body>
</html>
"""

# Write HTML file
html_path = r"D:\aipresentatiotn\trainee_notes.html"
pdf_path = r"D:\aipresentatiotn\AI_Training_Notes_Comprehensive_Guide.pdf"

with open(html_path, "w", encoding="utf-8") as f:
    f.write(html_content)

print(f"HTML written to {html_path} ({len(html_content)} bytes)")

# Compile to PDF using headless Chrome
chrome_path = r"C:\Program Files\Google\Chrome\Application\chrome.exe"
if not os.path.exists(chrome_path):
    chrome_path = r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"

print(f"Using browser: {chrome_path}")

cmd = [
    chrome_path,
    "--headless=new",
    "--disable-gpu",
    "--run-all-compositor-stages-before-draw",
    f"--print-to-pdf={pdf_path}",
    f"file:///{html_path.replace(os.sep, '/')}"
]

print("Compiling PDF...")
res = subprocess.run(cmd, capture_output=True, text=True)
print("Return code:", res.returncode)
if res.stdout:
    print("Stdout:", res.stdout)
if res.stderr:
    print("Stderr:", res.stderr)

if os.path.exists(pdf_path):
    size = os.path.getsize(pdf_path)
    print(f"SUCCESS! PDF created at: {pdf_path} (Size: {size} bytes)")
else:
    print("ERROR: PDF file was not created.")
