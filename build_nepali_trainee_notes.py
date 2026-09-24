import os
import subprocess

# Script to generate the updated comprehensive Nepali Trainee Notes HTML with NID Field Prompting & Multi-Agent Use Cases, and compile to PDF using headless Chrome

html_nepali = """<!DOCTYPE html>
<html lang="ne">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>कृत्रिम बुद्धिमत्ता (AI) : प्रशिक्षार्थी विस्तृत अध्ययन निर्देशिका तथा प्राविधिक सन्दर्भ नोटहरू</title>
    <!-- Google Fonts with full Devanagari support -->
    <link rel="preconnect" href="https://fonts.googleapis.com">
    <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
    <link href="https://fonts.googleapis.com/css2?family=Mukta:wght@300;400;500;600;700;800&family=Plus+Jakarta+Sans:wght@600;700;800&family=JetBrains+Mono:wght@400;500;600&display=swap" rel="stylesheet">
    <style>
        :root {
            --primary: #0f172a;
            --primary-accent: #1d4ed8;
            --secondary-accent: #0284c7;
            --purple-accent: #7e22ce;
            --teal-accent: #0f766e;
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
            --callout-border: #2563eb;
            --warning-bg: #fffbeb;
            --warning-border: #d97706;
            --danger-bg: #fef2f2;
            --danger-border: #dc2626;
            --success-bg: #f0fdf4;
            --success-border: #16a34a;
        }

        * {
            box-sizing: border-box;
            margin: 0;
            padding: 0;
        }

        body {
            font-family: 'Mukta', -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;
            color: var(--text-main);
            background-color: var(--bg-main);
            line-height: 1.65;
            font-size: 10.5pt;
            -webkit-print-color-adjust: exact !important;
            print-color-adjust: exact !important;
        }

        @page {
            size: A4 portrait;
            margin: 16mm 14mm 16mm 14mm;
            @bottom-right {
                content: "पृष्ठ " counter(page);
                font-size: 8.5pt;
                color: #94a3b8;
                font-family: 'Mukta', sans-serif;
            }
            @bottom-left {
                content: "कृत्रिम बुद्धिमत्ता (AI) : NID फिल्ड तथा प्राविधिक अध्ययन निर्देशिका";
                font-size: 8.5pt;
                color: #94a3b8;
                font-family: 'Mukta', sans-serif;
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

        .document-container {
            width: 100%;
            max-width: 820px;
            margin: 0 auto;
            padding: 10px 0;
        }

        h1, h2, h3, h4 {
            font-family: 'Mukta', sans-serif;
            color: var(--primary);
            font-weight: 700;
            line-height: 1.3;
        }

        h1 {
            font-size: 24pt;
            letter-spacing: -0.01em;
            margin-bottom: 6px;
        }

        h2 {
            font-size: 15pt;
            border-bottom: 2px solid var(--border-light);
            padding-bottom: 5px;
            margin-top: 22px;
            margin-bottom: 12px;
            color: var(--primary);
            display: flex;
            align-items: center;
            gap: 8px;
        }

        h2 .module-badge {
            background: var(--primary-accent);
            color: white;
            font-size: 9pt;
            font-weight: 700;
            padding: 2px 9px;
            border-radius: 4px;
            letter-spacing: 0.03em;
        }

        h3 {
            font-size: 12.5pt;
            margin-top: 14px;
            margin-bottom: 8px;
            color: #1e3a8a;
        }

        h4 {
            font-size: 11pt;
            margin-top: 10px;
            margin-bottom: 6px;
            color: #334155;
        }

        p {
            margin-bottom: 9px;
            text-align: justify;
        }

        ul, ol {
            margin-left: 22px;
            margin-bottom: 10px;
        }

        li {
            margin-bottom: 4px;
        }

        strong {
            color: #0f172a;
            font-weight: 700;
        }

        code, pre {
            font-family: 'JetBrains Mono', Consolas, Monaco, monospace;
        }

        code {
            background-color: var(--bg-card);
            color: #b91c1c;
            padding: 1px 6px;
            border-radius: 4px;
            font-size: 9pt;
            border: 1px solid var(--border-light);
        }

        pre {
            background-color: var(--code-bg);
            color: var(--code-text);
            padding: 12px 14px;
            border-radius: 6px;
            font-size: 9pt;
            line-height: 1.45;
            overflow-x: auto;
            margin-bottom: 12px;
            border: 1px solid #1e293b;
        }

        /* Cover Header */
        .cover-header {
            background: linear-gradient(135deg, #091224 0%, #1e3a8a 50%, #0369a1 100%);
            color: white;
            padding: 28px 26px;
            border-radius: 12px;
            margin-bottom: 20px;
            box-shadow: 0 4px 15px rgba(0, 0, 0, 0.08);
        }

        .cover-header h1 {
            color: #ffffff;
            font-size: 22pt;
            margin-bottom: 4px;
        }

        .cover-header .doc-subtitle {
            font-size: 12pt;
            color: #bae6fd;
            font-weight: 500;
            margin-bottom: 16px;
        }

        .cover-meta-grid {
            display: grid;
            grid-template-columns: repeat(4, 1fr);
            gap: 10px;
            padding-top: 14px;
            border-top: 1px solid rgba(255, 255, 255, 0.2);
            font-size: 9pt;
        }

        .cover-meta-item .meta-label {
            text-transform: uppercase;
            color: #93c5fd;
            font-size: 7.5pt;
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
            font-size: 9.5pt;
            border-left: 4px solid var(--callout-border);
            background-color: var(--callout-bg);
            color: #1e3a8a;
        }

        .callout-title {
            font-weight: 700;
            font-size: 10pt;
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

        .callout.takeaway {
            background-color: #faf5ff;
            border-left-color: #9333ea;
            color: #581c87;
        }

        /* Tables */
        table {
            width: 100%;
            border-collapse: collapse;
            font-size: 9pt;
            margin: 12px 0 16px 0;
            background: white;
        }

        th, td {
            padding: 7px 10px;
            text-align: left;
            vertical-align: top;
            border: 1px solid var(--border-light);
            line-height: 1.5;
        }

        th {
            background-color: #f8fafc;
            color: #0f172a;
            font-weight: 700;
            border-bottom: 2px solid var(--border-dark);
        }

        tr:nth-child(even) td {
            background-color: #fcfdfe;
        }

        /* Grids */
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
            font-size: 9pt;
        }

        .card-header {
            font-weight: 700;
            color: var(--primary);
            font-size: 10pt;
            margin-bottom: 4px;
        }

        .pill {
            display: inline-block;
            font-size: 7.5pt;
            font-weight: 700;
            padding: 1px 7px;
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

        .toc-container {
            background: #f8fafc;
            border: 1px solid var(--border-light);
            border-radius: 8px;
            padding: 14px 18px;
            margin-bottom: 22px;
        }

        .toc-title {
            font-size: 11.5pt;
            font-weight: 700;
            margin-bottom: 8px;
            color: var(--primary);
        }

        .toc-grid {
            display: grid;
            grid-template-columns: 1fr 1fr;
            gap: 6px 20px;
            font-size: 9pt;
        }

        .toc-item {
            display: flex;
            justify-content: space-between;
            border-bottom: 1px dotted #cbd5e1;
            padding-bottom: 2px;
        }

        .toc-item a {
            color: #1d4ed8;
            text-decoration: none;
            font-weight: 500;
        }

        .toc-item span {
            color: #64748b;
        }

        .prompt-template {
            background-color: #f8fafc;
            border: 1px solid #cbd5e1;
            border-left: 4px solid var(--primary-accent);
            padding: 10px 14px;
            border-radius: 4px;
            font-size: 9pt;
            margin: 10px 0;
        }

        .prompt-template .p-section {
            margin-bottom: 6px;
        }

        .prompt-template .p-label {
            font-weight: 700;
            color: #1e3a8a;
            font-size: 8pt;
            letter-spacing: 0.03em;
        }
    </style>
</head>
<body>

<div class="document-container">

    <!-- COVER / HEADER -->
    <div class="cover-header">
        <h1>कृत्रिम बुद्धिमत्ता (Artificial Intelligence)</h1>
        <div class="doc-subtitle">राष्ट्रिय अनुसन्धान विभाग (NID) का फिल्ड अधिकृत, विश्लेषक तथा प्रशिक्षार्थी विस्तृत निर्देशिका</div>
        <div class="cover-meta-grid">
            <div class="cover-meta-item">
                <div class="meta-label">पाठ्यक्रम शीर्षक</div>
                <div class="meta-val">AI आधारभूत, फ्रन्टियर मोडेल र फिल्ड प्रम्प्टिङ</div>
            </div>
            <div class="cover-meta-item">
                <div class="meta-label">लक्षित वर्ग</div>
                <div class="meta-val">NID फिल्ड स्टाफ, गुप्तचर विश्लेषक, प्राविधिक अधिकृत</div>
            </div>
            <div class="cover-meta-item">
                <div class="meta-label">विशेष जोड</div>
                <div class="meta-val">OSINT, NotebookLM, ChatGPT Research, Gemini</div>
            </div>
            <div class="cover-meta-item">
                <div class="meta-label">भाषा तथा संस्करण</div>
                <div class="meta-val">नेपाली संस्करण (v2.5)</div>
            </div>
        </div>
    </div>

    <!-- TABLE OF CONTENTS -->
    <div class="toc-container avoid-break">
        <div class="toc-title">विषयसूची तथा पाठ्यक्रम संरचना (Table of Contents)</div>
        <div class="toc-grid">
            <div class="toc-item"><a href="#module-1">मोड्युल १: कृत्रिम बुद्धिमत्ता (AI) के हो?</a> <span>परिभाषा र वर्गीकरण</span></div>
            <div class="toc-item"><a href="#module-2">मोड्युल २: AI को विकासक्रम (Evolution)</a> <span>एनिग्मादेखि ट्रान्सफर्मरसम्म</span></div>
            <div class="toc-item"><a href="#module-3">मोड्युल ३: LLM को भित्री बनावट र तालिम</a> <span>टोकन, SFT र RLHF</span></div>
            <div class="toc-item"><a href="#module-4">मोड्युल ४: वर्तमान फ्रन्टियर मोडेलहरूको तुलना</a> <span>Claude, Gemini, ChatGPT...</span></div>
            <div class="toc-item"><a href="#module-5">मोड्युल ५: AI का सीमा, कमजोरी र समाधान</a> <span>हलुसिनेसन र गणितीय कमजोरी</span></div>
            <div class="toc-item"><a href="#module-6">मोड्युल ६: आधुनिक कार्यप्रणाली र मापदण्ड</a> <span>Vibe Coding, MCP, SynthID</span></div>
            <div class="toc-item"><a href="#module-7">मोड्युल ७: प्रम्प्ट इन्जिनियरिङ सामान्य सिद्धान्त</a> <span>CoT, ReAct र चीट कोडहरू</span></div>
            <div class="toc-item"><a href="#module-8">मोड्युल ८: NID फिल्ड अधिकृत प्रम्प्टिङ र बहु-एजेन्ट प्रयोग</a> <span>NotebookLM, Research Mode</span></div>
            <div class="toc-item"><a href="#module-9">मोड्युल ९: द्रुत सन्दर्भ र १० सुनौला नियमहरू</a> <span>निर्णय तालिका र चेकलिस्ट</span></div>
        </div>
    </div>

    <!-- MODULE 1: WHAT IS AI -->
    <div id="module-1">
        <h2><span class="module-badge">मोड्युल १</span> कृत्रिम बुद्धिमत्ता (AI) के हो?</h2>

        <p><strong>कृत्रिम बुद्धिमत्ता (Artificial Intelligence - AI)</strong> कम्प्युटर विज्ञानको यस्तो बहुआयामिक विधा हो जसले मानव सरह बौद्धिक कार्यहरू—जस्तै अनुभवबाट सिक्ने, तार्किक विश्लेषण गर्ने, समस्या समाधान गर्ने, दृश्य बुझ्ने र प्राकृतिक भाषाको व्याख्या तथा सिर्जना गर्ने—सक्षम मेसिन वा कम्प्युटर प्रणालीहरूको विकास गर्दछ।</p>

        <p>AI कुनै एकल विधा मात्र होइन, यो विभिन्न वैज्ञानिक विधाहरूको शक्तिशाली संगम हो: <strong>कम्प्युटर विज्ञान र सफ्टवेयर इन्जिनियरिङ</strong> (कम्प्युटेसनल संरचना), <strong>तथ्यांकशास्त्र र डेटा एनालिटिक्स</strong> (सम्भाव्यता र ढाँचा पहिचान), <strong>न्युरोसाइन्स</strong> (मानव मस्तिष्कको स्नायु प्रणालीको प्रेरणा), <strong>भाषाविज्ञान (Linguistics)</strong> (व्याकरण र अर्थ विज्ञान), र <strong>संज्ञानात्मक मनोविज्ञान (Cognitive Psychology)</strong> (मानव चिन्तन र निर्णय प्रक्रियाका सिद्धान्तहरू)।</p>

        <div class="callout avoid-break">
            <div class="callout-title">आधारभूत वैचारिक परिवर्तन: परम्परागत कोडिङ बनाम मेसिन लर्निङ / AI</div>
            <p><strong>परम्परागत सफ्टवेयर इन्जिनियरिङ (Traditional Programming):</strong> मानिस आफैंले नियम र कोड लेख्छन्।<br>
            <code>डेटा (Data) + स्पष्ट नियम (Rules/Code) &rarr; कम्प्युटर &rarr; जवाफ (Answers)</code></p>
            <p><strong>कृत्रिम बुद्धिमत्ता / मेसिन लर्निङ (AI / Machine Learning):</strong> कम्प्युटरले डेटा र उदाहरणबाट आफैं नियम पत्ता लगाउँछ।<br>
            <code>डेटा (Data) + ज्ञात नतिजा (Answers) &rarr; कम्प्युटर (प्रशिक्षण प्रक्रिया) &rarr; सिकेको मोडेल / नियम (Rules/Model)</code></p>
        </div>

        <h3>१.१ AI छाता मुनिका चार प्रमुख स्तम्भहरू (Core Subfields)</h3>
        <div class="grid-2 avoid-break">
            <div class="card">
                <span class="pill pill-cyan">स्तम्भ १</span>
                <div class="card-header">मेसिन लर्निङ (Machine Learning - ML)</div>
                <p>कम्प्युटरलाई स्पष्ट नियम नलेखी डेटाबाट ढाँचा (patterns) चिन्न र भविष्यको अनुमान गर्न सिकाउने गणितीय एल्गोरिदमहरूको समूह। यसमा Supervised Learning (लेबल गरिएको डेटा), Unsupervised Learning (ढाँचा खोजी), र Reinforcement Learning (पुरस्कार र दण्डमा आधारित सिकाइ) पर्दछन्।</p>
            </div>
            <div class="card">
                <span class="pill pill-blue">स्तम्भ २</span>
                <div class="card-header">डिप लर्निङ (Deep Learning - DL)</div>
                <p>मेसिन लर्निङको उन्नत हाँगो, जसले मानव मस्तिष्कको जैविक स्नायु प्रणालीबाट प्रेरित <em>आर्टिफिसियल न्युरल नेटवर्कहरू (ANNs)</em> प्रयोग गर्दछ। यसले तस्बिर, आवाज, र असंगठित पाठ (unstructured text) बाट आफैं जटिल विशेषताहरू पहिचान गर्न सक्छ।</p>
            </div>
            <div class="card">
                <span class="pill pill-purple">स्तम्भ ३</span>
                <div class="card-header">प्राकृतिक भाषा प्रशोधन (NLP)</div>
                <p>कम्प्युटरलाई मानिसले बोल्ने र लेख्ने भाषा बुझ्न, विश्लेषण गर्न, अनुवाद गर्न र नयाँ सामग्री सिर्जना गर्न सक्षम बनाउने प्रविधि। यही प्रविधि आजका Large Language Models (LLMs) जस्तै ChatGPT र Claude को मुटु हो।</p>
            </div>
            <div class="card">
                <span class="pill pill-green">स्तम्भ ४</span>
                <div class="card-header">कम्प्युटर भिजन (Computer Vision - CV)</div>
                <p>डिजिटल तस्बिर, भिडियो र क्यामेरा फिडहरूबाट दृश्य डेटा प्रशोधन गरी विश्लेषण गर्ने प्रविधि। यसले अनुहार पहिचान, वस्तु ट्र्याकिङ, मेडिकल स्क्यान र स्वचालित सवारी साधनलाई बाटो हेर्न सक्षम बनाउँछ।</p>
            </div>
        </div>

        <h3>१.२ AI को प्राविधिक वर्गीकरण: क्षमता र कार्यप्रणाली</h3>
        <p>प्रशिक्षार्थीहरूले कुनै पनि AI प्रणालीलाई बुझ्न दुई प्रमुख आयामहरू बुझ्नुपर्छ: <strong>बौद्धिक क्षमताको दायरा (Capability)</strong> र <strong>आन्तरिक कार्यप्रणाली (Functionality)</strong>।</p>

        <table class="avoid-break">
            <thead>
                <tr>
                    <th style="width: 25%;">वर्गीकरण आधार</th>
                    <th style="width: 22%;">श्रेणी (Tier)</th>
                    <th style="width: 53%;">प्राविधिक विशेषता तथा वर्तमान यथार्थ</th>
                </tr>
            </thead>
            <tbody>
                <tr>
                    <td rowspan="3"><strong>क्षमताको आधारमा</strong><br><em>(Scope of Capability)</em></td>
                    <td><strong>ANI</strong><br><em>(Narrow Intelligence)</em></td>
                    <td><strong>हाल संसारमा अस्तित्वमा रहेको एकमात्र AI।</strong> निश्चित दायराभित्र तोकिएको काम मात्र गर्न सक्छ (जस्तै: ChatGPT, चेस खेल्ने Deep Blue, सिरी)। यसमा वास्तविक चेतना वा बहुक्षेत्रीय सामान्य ज्ञान हुँदैन।</td>
                </tr>
                <tr>
                    <td><strong>AGI</strong><br><em>(General Intelligence)</em></td>
                    <td><em>सैद्धान्तिक भविष्य।</em> मानव सरह कुनै पनि नयाँ बौद्धिक काम आफैं सिक्न, अनुकूलन गर्न र तर्क गर्न सक्ने बहुआयामिक सामान्य बौद्धिक क्षमता।</td>
                </tr>
                <tr>
                    <td><strong>ASI</strong><br><em>(Superintelligence)</em></td>
                    <td><em>काल्पनिक चरम विन्दु।</em> मानव जातिको समग्र बौद्धिक, वैज्ञानिक, र सिर्जनात्मक क्षमताभन्दा कैयौं गुणा अगाडि रहने आत्म-सुधार गर्न सक्ने कृत्रिम महाबुद्धि।</td>
                </tr>
                <tr>
                    <td rowspan="4"><strong>कार्यप्रणालीको आधारमा</strong><br><em>(Cognitive Architecture)</em></td>
                    <td><strong>Reactive Machines</strong><br><em>(प्रतिक्रियात्मक)</em></td>
                    <td>यसमा कुनै स्मृति (memory) हुँदैन। केवल हालको स्थितिलाई हेरेर पूर्व-निर्धारित नियम अनुसार निर्णय लिन्छ (जस्तै: १९९७ को ग्यारी कास्पारोभलाई हराउने IBM Deep Blue)।</td>
                </tr>
                <tr>
                    <td><strong>Limited Memory</strong><br><em>(सीमित स्मृति)</em></td>
                    <td><strong>अधिकांश आधुनिक AI यसैमा पर्दछन्।</strong> विगतको डेटा र अल्पकालीन सन्दर्भलाई प्रयोग गरेर वास्तविक समयमा निर्णय लिने गर्दछ (जस्तै: स्वचालित गाडी, आधुनिक LLM हरू)।</td>
                </tr>
                <tr>
                    <td><strong>Theory of Mind</strong><br><em>(मनको सिद्धान्त)</em></td>
                    <td><em>अनुसन्धानको चरणमा।</em> मानिसको मनोभाव, विश्वास, सामाजिक मूल्य र नियत बुझेर सामाजिक अन्तरक्रिया गर्न सक्ने प्रविधि।</td>
                </tr>
                <tr>
                    <td><strong>Self-Aware AI</strong><br><em>(आत्म-सचेत)</em></td>
                    <td><em>विशुद्ध काल्पनिक।</em> आफ्नै अस्तित्व, भावना र वास्तविक चेतना भएको मेसिन।</td>
                </tr>
            </tbody>
        </table>

        <div class="callout takeaway avoid-break">
            <div class="callout-title">प्रशिक्षार्थीले बुझ्नैपर्ने: भ्रम बनाम प्राविधिक यथार्थ (Myths vs. Reality)</div>
            <ul>
                <li><strong>भ्रम १: AI सचेत छ र यसमा आफ्नै भावना हुन्छ।</strong><br><strong>यथार्थ:</strong> AI केवल जटिल गणितीय र तथ्यांकीय ढाँचा-पहिचान गर्ने इन्जिन हो। यसले भावनाको केवल भाषिक नक्कल (simulation) गर्दछ, वास्तविक चेतना हुँदैन।</li>
                <li><strong>भ्रम २: AI सधैं निष्पक्ष र त्रुटिरहित हुन्छ।</strong><br><strong>यथार्थ:</strong> AI ले तालिमको क्रममा पढेको इन्टरनेट डेटाको ऐना हो। यदि डेटामा पूर्वाग्रह, विभेद वा गलत सूचना भएमा AI ले पनि त्यही आत्मविश्वासका साथ दोहोर्‍याउँछ।</li>
                <li><strong>भ्रम ३: AI ले मानिसका सबै जागिर खोस्छ।</strong><br><strong>यथार्थ:</strong> AI ले जागिर खोस्नेभन्दा पनि मानिसको क्षमतालाई वृद्धि (augment) गर्छ। AI चलाउन जान्ने मानिसले नजान्नेलाई विस्थापित गर्ने सम्भावना अधिक छ।</li>
            </ul>
        </div>
    </div>

    <!-- MODULE 2: EVOLUTION OF AI -->
    <div id="module-2" class="page-break-before">
        <h2><span class="module-badge">मोड्युल २</span> AI को विकासक्रम: मस्तिष्कदेखि मेसिनसम्म (Evolution of AI)</h2>

        <p>आधुनिक कृत्रिम बुद्धिमत्ता रातारात बनेको प्रविधि होइन। यो द्वितीय विश्वयुद्धको क्रिप्टोग्राफी (गुप्तलेखन) संघर्ष, गणितीय सिद्धान्तहरू र दशकौंका प्राविधिक कोसेढुङ्गाहरूको नतिजा हो।</p>

        <h3>२.१ कम्प्युटेसनको बीजारोपण: एलन ट्युरिङ र एनिग्मा (The Enigma Story)</h3>
        <p>दोस्रो विश्वयुद्धको समयमा नाजी जर्मनीले <strong>एनिग्मा मेसिन</strong> प्रयोग गर्दथ्यो। यो आर्थर स्चेर्बियसद्वारा निर्मित इलेक्ट्रो-मेकानिकल कोड मेसिन थियो। यसले हरेक पटक किबोर्ड थिच्दा बिजुलीको मार्ग परिवर्तन गरेर नयाँ अक्षर बाल्दथ्यो:</p>

        <div class="flow-box avoid-break">
            [अक्षर थिचियो: A] &rarr; [प्लगबोर्ड] &rarr; [३ वटा रोटरहरू] &rarr; [रिफ्लेक्टर] &rarr; [रोटरबाट फिर्ता] &rarr; [प्लगबोर्ड] &rarr; [बत्ती बल्यो: G]
            <br>
            <span style="color: #38bdf8; font-weight: bold;">दैनिक सम्भावित कन्फिगरेसन: १५८,९६२,५५५,२१७,८२६,३६०,००० (~१५९ क्विन्टिलियन)</span>
        </div>

        <p>जर्मन कमान्डलाई विश्वास थियो कि १५९ क्विन्टिलियन सम्भावनाहरू कसैले पनि जीवनभरमा क्र्याक गर्न सक्दैन। तर यो कोड कसरी फुट्यो?</p>

        <div class="grid-2 avoid-break">
            <div class="card">
                <div class="card-header">पोलिश गणितज्ञहरूको सुरुआत</div>
                <p>१९३० को दशकमा <strong>मारियन रेजेव्स्की (Marian Rejewski)</strong> को नेतृत्वमा पोलिश टोलीले सन्देशको सुरुआती ३ अक्षर दोहोर्‍याउने जर्मन बानी पत्ता लगाएर पहिलो मेकानिकल <em>"बोम्बा"</em> बनाए। १९३९ मा पोल्याण्डमाथि आक्रमण हुनुअघि उनीहरूले सम्पूर्ण अनुसन्धान बेलायतलाई हस्तान्तरण गरे।</p>
            </div>
            <div class="card">
                <div class="card-header">एलन ट्युरिङ र ब्लेट्सले पार्क (Hut 8)</div>
                <p>गणितज्ञ <strong>एलन ट्युरिङ</strong> र गोर्डन वेल्चम्यानले <strong>"बोम्बे" (The Bombe)</strong> नामक विशाल इलेक्ट्रो-मेकानिकल मेसिन बनाए। ट्युरिङले सबै १५९ क्विन्टिलियन सम्भावना जाँच्नुको सट्टा <em>तार्किक विरोधाभास (Logical Contradiction)</em> प्रयोग गरी असम्भव विकल्पहरू तुरुन्तै खारेज गर्ने विधि निकाले।</p>
            </div>
        </div>

        <div class="callout warning avoid-break">
            <div class="callout-title">एनिग्माको घातक कमजोरी र "द क्रिब" (The Crib)</div>
            <p><strong>घातक प्राविधिक कमजोरी:</strong> एनिग्मामा रहेको रिफ्लेक्टरका कारण <em>कुनै पनि अक्षर कहिल्यै आफैंमा कोड हुन सक्दैनथ्यो</em> (जस्तै: 'E' थिच्दा कहिल्यै 'E' बल्न सक्दैनथ्यो)।</p>
            <p><strong>द क्रिब (The Crib):</strong> जर्मन मौसम जहाजहरूले हरेक बिहान एउटै समयमा सन्देश पठाउँथे। ट्युरिङलाई थाहा थियो कि त्यसमा सधैं <em>"Wettervorhersage" (मौसम पूर्वानुमान)</em> शब्द हुन्थ्यो। यही अनुमानित शब्दलाई आधार बनाएर मेसिनले लाखौं असम्भव कोडहरू सेकेन्डमै रद्द गरिदिन्थ्यो।</p>
        </div>

        <h3>२.२ "द इमिटेसन गेम" (The Imitation Game) र ट्युरिङ टेस्ट (१९५०)</h3>
        <p><strong>रणनीतिक खेल (Ultra युनिट):</strong> कोड फुटेपछि पनि मित्रराष्ट्रहरूले हरेक जर्मन आक्रमण रोक्न सक्दैनथे, नत्र जर्मनहरूलाई कोड फुटेको थाहा हुन्थ्यो। उनीहरूले नक्कली विमान पठाएर "संयोगले पत्ता लागेको" जस्ता बहाना (cover stories) बनाउने निर्मम मनोवैज्ञानिक खेल खेले।</p>
        <p><strong>दार्शनिक ट्युरिङ टेस्ट (Turing Test):</strong> सन् १९५० मा ट्युरिङले प्रश्न गरे—<em>"के मेसिनले सोच्न सक्छ?"</em> यदि कुनै बन्द कोठामा बसेको मानिसले टर्मिनलमा च्याट गर्दा अर्को तर्फ मानिस छ कि कम्प्युटर छुट्याउन सक्दैन भने, त्यो मेसिनले व्यावहारिक रूपमा "सोचेको" मान्न सकिन्छ।</p>

        <h3>२.३ आधुनिक LLM सम्मका प्रमुख ऐतिहासिक कोसेढुङ्गाहरू</h3>
        <table class="avoid-break">
            <thead>
                <tr>
                    <th style="width: 10%;">वर्ष</th>
                    <th style="width: 22%;">कोसेढुङ्गा</th>
                    <th style="width: 68%;">प्राविधिक प्रभाव तथा ऐतिहासिक महत्त्व</th>
                </tr>
            </thead>
            <tbody>
                <tr>
                    <td><strong>१९५०</strong></td>
                    <td><strong>ट्युरिङ टेस्ट (Turing Test)</strong></td>
                    <td>एलन ट्युरिङद्वारा मेसिनको बौद्धिकता मापन गर्ने पहिलो सैद्धान्तिक मानक प्रस्ताव।</td>
                </tr>
                <tr>
                    <td><strong>१९६६</strong></td>
                    <td><strong>एलिजा (ELIZA)</strong></td>
                    <td>जोसेफ वेइजेनबाउम (MIT) द्वारा निर्मित विश्वको पहिलो च्याटबट। साधारण नियम र स्ट्रिङ काट्ने प्रविधिमा चले पनि मानिसहरूले यसलाई जीवित थेरापिस्ट सम्झेर मनका कुरा पोखे। यसैबाट <strong>"ELIZA Effect"</strong> (मेसिनमा मानिसले भावना देख्ने मनोवैज्ञानिक भ्रम) नामाकरण भयो।</td>
                </tr>
                <tr>
                    <td><strong>१९९७</strong></td>
                    <td><strong>LSTM नेटवर्क्स</strong></td>
                    <td>होchreiter र Schmidhuber द्वारा <em>Long Short-Term Memory</em> को आविष्कार। पुराना RNN मा लामो वाक्यमा सुरुआत बिर्सने समस्या (Vanishing Gradient) लाई <strong>Cell State कन्वेयर बेल्ट</strong> ले समाधान गर्‍यो। सिरी र गुगल ट्रान्सलेटको सुरुआती जग।</td>
                </tr>
                <tr>
                    <td><strong>२०१३</strong></td>
                    <td><strong>Word2Vec (गुगल)</strong></td>
                    <td>टोमस मिकोलोभको टोलीले शब्दहरूलाई बहुआयामिक गणितीय भेक्टर (coordinates) मा बदल्ने प्रविधि बनाए। शब्दका अर्थमा गणित सम्भव भयो: <code>King - Man + Woman = Queen</code>। आधुनिक एम्बेडिङको जन्म।</td>
                </tr>
                <tr>
                    <td><strong>२०१७</strong></td>
                    <td><strong>ट्रान्सफर्मर पेपर</strong></td>
                    <td>गुगल अनुसन्धाताहरूको <em>"Attention Is All You Need"</em>। एक-एक शब्द पढ्नुको सट्टा पूरै वाक्यलाई एकैचोटि हेर्ने <strong>Self-Attention</strong> र <strong>Positional Encoding</strong> को आविष्कार। GPU मा तीव्र तालिम सम्भव भयो; आजको जेनेरेटिभ AI को मेरुदण्ड।</td>
                </tr>
                <tr>
                    <td><strong>२०२०</strong></td>
                    <td><strong>GPT-3 (OpenAI)</strong></td>
                    <td>१७५ अर्ब प्यारामिटरको मोडेल। <strong>Scaling Hypothesis</strong> प्रमाणित भयो: मोडेललाई विशाल बनाउँदै लैजाँदा कोडिङ र तर्क गर्ने क्षमता आफैं (emergent abilities) उत्पन्न हुन्छन्।</td>
                </tr>
                <tr>
                    <td><strong>२०२२</strong></td>
                    <td><strong>ChatGPT र RLHF</strong></td>
                    <td>कच्चा GPT-3.5 लाई <strong>Reinforcement Learning from Human Feedback (RLHF)</strong> मार्फत तालिम दिएर आज्ञाकारी सहायक बनाइयो। इतिहासकै तीव्र गतिमा फैलिएको उपभोक्ता सफ्टवेयर बन्दै विश्वव्यापी AI क्रान्ति सुरु।</td>
                </tr>
                <tr>
                    <td><strong>२०२४–२०२६</strong></td>
                    <td><strong>फ्रन्टियर युग (Frontier Era)</strong></td>
                    <td><strong>नेटिभ मल्टिमोडालिटी</strong> (अडियो, भिडियो, पिक्सेल सिधै पढ्ने) र <strong>System 2 Reasoning / Test-Time Compute</strong> (सोचेर, पाइला चालेर जवाफ दिने मोडेलहरू जस्तै o1, o3, Gemini 2.0, DeepSeek-R1, Claude 3.5)।</td>
                </tr>
            </tbody>
        </table>
    </div>

    <!-- MODULE 3: ANATOMY & TRAINING OF LLMs -->
    <div id="module-3" class="page-break-before">
        <h2><span class="module-badge">मोड्युल ३</span> लार्ज ल्याङ्ग्वेज मोडेल (LLM) को भित्री बनावट र तालिम</h2>

        <p>प्रशिक्षार्थीहरूले कुनै पनि LLM प्रयोग गर्दा यो कुनै चामत्कारिक आत्मा होइन भन्ने बुझ्नुपर्छ। आधारभूत रूपमा, LLM भनेको <strong>अर्को सबैभन्दा सम्भावित शब्द/टोकन अनुमान गर्ने (Next-Token Prediction)</strong> एक विशाल तथ्यांकीय इन्जिन हो।</p>

        <div class="flow-box avoid-break">
            प्रम्प्ट: "बिरालो टेबलमाथि..." &rarr; [सम्भाव्यता गणना] &rarr; "सुत्यो" (८५%), "बस्यो" (१२%), "उफ्रियो" (२.९%), "रकेट" (०.००००१%)
        </div>

        <h3>३.१ LLM का मुख्य अवयवहरू</h3>
        <div class="grid-3 avoid-break">
            <div class="card">
                <div class="card-header">१. Self-Attention मेकानिजम</div>
                <p>वाक्यभित्रका हरेक शब्दले अर्को शब्दसँग कति सम्बन्ध राख्छ भनेर गणितीय रूपमा नाप्ने प्रविधि। जस्तै: <em>"नदीको किनार हिलाम्मे थियो, त्यसैले उनी बैंक गएनन्"</em> मा पहिलो 'किनार' ले पानी र दोस्रो 'बैंक' ले पैसा बुझाउँछ भन्ने ध्यान (Attention) यसैले छुट्याउँछ।</p>
            </div>
            <div class="card">
                <div class="card-header">२. टोकनहरू (Tokens)</div>
                <p>मोडेलले अक्षर वा पूरै शब्द नपढी पाठलाई साना टुक्रा (टोकन) मा बदल्छ। अंग्रेजीमा १ टोकन करिब ४ अक्षर वा ०.७५ शब्द हुन्छ। नेपाली वा देवनागरीमा संयुक्त अक्षरहरू धेरै टोकनमा विभाजित हुन्छन्।</p>
            </div>
            <div class="card">
                <div class="card-header">३. सन्दर्भ विन्डो (Context Window)</div>
                <p>कुनै पनि मोडेलले एक पटकमा याद राख्न सक्ने अल्पकालीन स्मरण क्षमता। पुराना मोडेलमा केही हजार टोकन हुन्थ्यो भने आजको <strong>Gemini 1.5 Pro मा २० लाख (2 Million) टोकन सम्म</strong> हुन्छ, जसमा पूरै पुस्तक वा घण्टौंको भिडियो राख्न सकिन्छ।</p>
            </div>
        </div>

        <h3>३.२ आधुनिक AI मोडेलको ३-चरणे तालिम चक्र (The 3-Phase Lifecycle)</h3>
        <p>एउटा व्यावसायिक फ्रन्टियर मोडेल बनाउन सयौं करोड डलरको बिजुली, विशाल GPU क्लस्टर र ३ वटा अनिवार्य चरणहरू पार गर्नुपर्छ:</p>

        <table class="avoid-break">
            <thead>
                <tr>
                    <th style="width: 25%;">तालिम चरण</th>
                    <th style="width: 35%;">प्रक्रिया र इनपुट डेटा</th>
                    <th style="width: 40%;">नतिजा र मोडेलको अवस्था</th>
                </tr>
            </thead>
            <tbody>
                <tr>
                    <td><strong>चरण १: प्रि-ट्रेनिंग (Pre-training)</strong><br><em>("इन्टरनेट पढ्ने चरण")</em></td>
                    <td>खर्बौं शब्दहरू (विकिपिडिया, पुस्तक, कोड, समाचार) बाट खाली ठाउँ भर्ने खेल खेल्दै अर्बौं प्यारामिटर (weights/dials) समायोजन गर्दछ।</td>
                    <td><strong>बेस मोडेल (Base Model):</strong> संसारको ज्ञान हुन्छ तर कुरा गर्न जान्दैन। यदि तपाईंले <em>"नेपालको राजधानी कहाँ हो?"</em> सोध्नुभयो भने उसले <em>"भुटानको राजधानी कहाँ हो?"</em> भनेर थप प्रश्नको सूची बनाइदिन सक्छ।</td>
                </tr>
                <tr>
                    <td><strong>चरण २: सुपरभाइज्ड फाइन-ट्युनिङ (SFT)</strong><br><em>("अभिनय सिकाउने चरण")</em></td>
                    <td>मानव विज्ञहरूले लेखेका हजारौं उत्कृष्ट प्रश्न-उत्तरका जोडीहरू (Prompts & Responses) दिएर च्याटबट जसरी बोल्ने र ढाँचा मिलाउने तालिम दिइन्छ।</td>
                    <td><strong>निर्देशन मोडेल (Instruction Model):</strong> कुरा बुझ्ने र जवाफ दिने हुन्छ, तर खतरनाक प्रश्नको जवाफ दिने वा अनियन्त्रित हुने जोखिम बाँकी नै रहन्छ।</td>
                </tr>
                <tr>
                    <td><strong>चरण ३: अलाइनमेन्ट (RLHF / Constitutional AI)</strong><br><em>("संस्कार र सुरक्षा सिकाउने")</em></td>
                    <td>मोडेलले दिएका ४ वटा उत्तरमध्ये मानिसले राम्रो र सुरक्षित उत्तर छानेर <em>Reward Model</em> बनाउँछन्। Anthropic को <em>Constitutional AI</em> ले नियमको लिखित संविधान दिएर मोडेललाई आफ्नै गल्ती आफैं सुधार्न लगाउँछ।</td>
                    <td><strong>फ्रन्टियर उत्पादन मोडेल:</strong> सुरक्षित, शिष्ट, उपयोगी र खतरनाक निर्देशन अस्वीकार गर्न सक्ने पूर्ण व्यावसायिक मोडेल (जस्तै: ChatGPT, Claude, Gemini)।</td>
                </tr>
            </tbody>
        </table>
    </div>

    <!-- MODULE 4: FRONTIER MODELS & OSINT MATRIX -->
    <div id="module-4" class="page-break-before">
        <h2><span class="module-badge">मोड्युल ४</span> वर्तमान फ्रन्टियर मोडेलहरूको तुलनात्मक म्याट्रिक्स</h2>

        <p>व्यावसायिक क्षेत्रमा सबैभन्दा ठूलो गल्ती सबै AI मोडेललाई एउटै सम्झनु हो। फरक डेटा, वास्तुकला र दर्शनमा तालिम पाएकाले प्रत्येक फ्रन्टियर मोडेलका आफ्नै शक्ति, कमजोरी र विशिष्ट उपयोगिता हुन्छन्।</p>

        <h3>४.१ फ्रन्टियर मोडेलहरूको रणनीतिक तुलनात्मक तालिका (Tactical Matrix)</h3>
        <table class="avoid-break">
            <thead>
                <tr>
                    <th style="width: 18%;">मोडेल र निर्माता</th>
                    <th style="width: 25%;">प्रशिक्षण डेटा र पूर्वाग्रह (Bias)</th>
                    <th style="width: 25%;">वास्तुकलाको प्रमुख शक्ति</th>
                    <th style="width: 32%;">रणनीतिक उपयोगिता र उत्कृष्ट क्षेत्र</th>
                </tr>
            </thead>
            <tbody>
                <tr>
                    <td><strong>Claude 3.5 Sonnet / Opus</strong><br><span class="pill pill-purple">Anthropic</span></td>
                    <td>उच्च गुणस्तरका प्राज्ञिक शोधपत्र, कानुनी दस्तावेज, कन्सिटच्युसनल सुरक्षा डेटासेट।</td>
                    <td>लामो कागजात संश्लेषणमा बेजोड शुद्धता, साहित्यिक मिठास, उत्कृष्ट कोडिङ, नियमहरूको अक्षरसः पालना।</td>
                    <td><strong>कागजात अडिट र सफ्टवेयर इन्जिनियरिङ:</strong> ठूला कानुनी सम्झौता, वित्तीय अडिट, सफ्टवेयर आर्किटेक्चर र हलुसिनेसनरहित सारांश।</td>
                </tr>
                <tr>
                    <td><strong>Gemini 1.5 Pro / 2.0 / Omni</strong><br><span class="pill pill-blue">Google DeepMind</span></td>
                    <td>गुगलको मल्टिमोडल वेब इन्डेक्स, युट्युब भिडियो/अडियो ट्रान्सक्रिप्ट, गुगल बुक्स।</td>
                    <td><strong>नेटिभ मल्टिमोडालिटी:</strong> तस्बिर, भिडियो र आवाजका फ्रिक्वेन्सी सिधै पढ्ने। उद्योगकै ठूलो <strong>२० लाख (2M+) टोकन विन्डो</strong>।</td>
                    <td><strong>मिडिया र बहु-कागजात विश्लेषण:</strong> घण्टौंको सीसीटीभी वा निगरानी भिडियो, अडियो अनुवाद, र हजारौं पृष्ठको प्राविधिक म्यानुअल एकैसाथ प्रशोधन।</td>
                </tr>
                <tr>
                    <td><strong>ChatGPT / GPT-4o / o1 / o3</strong><br><span class="pill pill-rose">OpenAI</span></td>
                    <td>विश्वव्यापी वेब डेटा, सिन्थेटिक रिजनिङ डेटासेट, मानव-निरीक्षित संवादहरू।</td>
                    <td>जटिल बहु-चरणिय तर्क (o1/o3 को विचारशील सोच), स्ट्रक्चर्ड JSON आउटपुट, भित्रै रहेको पाइथन कोड इन्टरप्रेटर।</td>
                    <td><strong>तार्किक विश्लेषण र डेटा साइन्स:</strong> पाइथन स्क्रिप्ट रन गर्ने, डेटा भिजुअलाइजेशन, तर्क र गणितका जटिल समस्या, स्वचालित स्क्र्यापिङ।</td>
                </tr>
                <tr>
                    <td><strong>Grok 2 / Grok 3</strong><br><span class="pill pill-cyan">xAI</span></td>
                    <td>X (Twitter) को रियल-टाइम लाइभ डेटा स्ट्रिम, प्रत्यक्ष जनसंवाद, सेन्सररहित टेक्स्ट।</td>
                    <td>कुनै ढिलाइ बिना रियल-टाइम घटनाक्रम इन्जेसन, खुला र स्पष्ट उत्तर, न्युनतम सेन्सरसिप।</td>
                    <td><strong>संकट अनुगमन र जनभावना:</strong> युद्ध, विपद् वा ब्रेकिङ न्युज मुख्यधारको मिडियामा आउनुभन्दा घण्टौं अगाडि नै नागरिक पोस्टबाट विश्लेषण।</td>
                </tr>
                <tr>
                    <td><strong>DeepSeek-V3 / R1</strong><br><span class="pill pill-teal">DeepSeek</span></td>
                    <td>गहिरो प्राविधिक कोडबेस, गणितीय शोध, खुला स्रोत डेटा, MoE आर्किटेक्चर।</td>
                    <td>अत्यन्तै कम लागतमा चल्ने <strong>Mixture-of-Experts (MoE)</strong>, खुला वजन (Open Weights), शीर्ष तहको गणित र कोडिङ क्षमता।</td>
                    <td><strong>साइबर सुरक्षा र प्रविधि अडिट:</strong> कोडको सुरक्षा खोट (vulnerabilities) जाँच्ने, नेटवर्क प्रोटोकल अडिट, र अफलाइन गोप्य डाटा प्रशोधन।</td>
                </tr>
                <tr>
                    <td><strong>Qwen 2.5 / Max</strong><br><span class="pill pill-amber">Alibaba</span></td>
                    <td>गैर-पश्चिमी डिजिटल स्पेस: चिनियाँ, रुसी, मध्यपूर्वी तथा एसियाली क्षेत्रीय फोरमहरू।</td>
                    <td>गैर-अंग्रेजी भाषा, स्थानीय लवज र सांस्कृतिक सन्दर्भहरूको गहिरो प्राकृतिक समझ।</td>
                    <td><strong>क्षेत्रीय अनुसन्धान:</strong> एसियाली बजार र विदेशी भाषाका फोरमहरूको स्थानीय सांस्कृतिक शुद्धताका साथ अध्ययन।</td>
                </tr>
                <tr>
                    <td><strong>Kimi</strong><br><span class="pill pill-blue">Moonshot AI</span></td>
                    <td>कर्पोरेट फाइलिङ, नियामक दस्तावेज, लामा ऐतिहासिक अभिलेखहरू।</td>
                    <td>विशाल कागजात भित्र तीव्र र सटीक खोज क्षमता।</td>
                    <td><strong>विशाल मिसिल प्रशोधन:</strong> बहुवर्षीय कानुनी फैसला, अदालती मिसिल र वित्तीय विवरणहरूको आपसी तुलना।</td>
                </tr>
            </tbody>
        </table>

        <h3>४.२ विश्लेषकले बुझ्नुपर्ने ४ प्रमुख प्राविधिक भिन्नताहरू</h3>
        <div class="grid-2 avoid-break">
            <div class="card">
                <div class="card-header">१. नेटिभ मल्टिमोडल बनाम टोकन अनुवाद</div>
                <p>पुराना मोडेलले तस्बिर हेर्दा बाहिरी OCR प्रयोग गरी पाठमा बदल्थे, जसले गर्दा सूक्ष्म दृश्य हराउँथ्यो। तर <strong>Gemini</strong> ले पिक्सेल र ध्वनिका तरङ्ग सिधै न्युरल नेटवर्कमा पठाउँछ, जसले पृष्ठभूमि आवाज र दृश्य परिवर्तन तत्काल बुझ्छ।</p>
            </div>
            <div class="card">
                <div class="card-header">२. रियल-टाइम स्ट्रिम बनाम ऐतिहासिक स्न्यापसट</div>
                <p>अधिकांश मोडेल तालिम लिइएको मितिसम्मको डेटामा स्थिर हुन्छन्। तर <strong>Grok</strong> सिधै X (ट्विटर) को लाइभ पाइपमा जोडिएको हुँदा ताजा घटनाक्रम र भूराजनीतिक संकट विश्लेषणमा अतुलनीय छ।</p>
            </div>
            <div class="card">
                <div class="card-header">३. कन्सिटच्युसनल सुरक्षा बनाम खुला एक्सट्र्याक्सन</div>
                <p>कडा नैतिक नियम भएका मोडेल (जस्तै Claude) ले मालवेयर कोड वा घृणास्पद भाषा विश्लेषण गर्न इन्कार गर्न सक्छन्। यस्तो बेला साइबर विश्लेषकहरूलाई <strong>DeepSeek</strong> जस्ता खुला मोडेल आवश्यक पर्दछ।</p>
            </div>
            <div class="card">
                <div class="card-header">४. पश्चिमी RLHF बनाम क्षेत्रीय भाषाको शुद्धता</div>
                <p>पश्चिमी मोडेलहरूले एसियाली भाषाहरूलाई अनावश्यक रूपमा अति-सफा वा गलत अनुवाद गर्न सक्छन्। यस्ता गैर-पश्चिमी डिजिटल स्पेसका लागि <strong>Qwen</strong> निकै प्रभावकारी हुन्छ।</p>
            </div>
        </div>
    </div>

    <!-- MODULE 5: SYSTEM PITFALLS & MITIGATIONS -->
    <div id="module-5" class="page-break-before">
        <h2><span class="module-badge">मोड्युल ५</span> AI का संरचनात्मक कमजोरीहरू र प्राविधिक समाधान</h2>

        <p>प्रशिक्षार्थीहरूले बुझ्नुपर्छ कि LLM कुनै प्रमाणित तथ्यहरूको डेटाबेस होइन। यसको गणितीय संरचनाका कारण यसमा केही गम्भीर प्राविधिक कमजोरीहरू हुन्छन्।</p>

        <h3>५.१ हलुसिनेसन (Hallucinations) : आत्मविश्वासपूर्ण झूट</h3>
        <p>जब कुनै LLM लाई कुनै तथ्य थाहा हुँदैन, उसले रोकिनुको सट्टा <strong>पूर्ण आत्मविश्वासका साथ काल्पनिक कुरा बनाउँछ</strong>। यो किन हुन्छ?</p>
        <ul>
            <li><strong>आधिकारिक शैलीको नक्कल:</strong> मोडेलको तालिम डेटामा कुनै पनि जीवनी वा ऐतिहासिक जवाफहरू सधैं दृढ र प्रामाणिक शैलीमा लेखिएका हुन्छन्। मोडेलले त्यही शैलीको अन्धो नक्कल गर्छ।</li>
            <li><strong>तथ्य प्रमाणीकरण संयन्त्रको अभाव:</strong> मोडेलले कुरा सत्य छ कि छैन जाँच्दैन, वाक्य सुन्दा कति प्राकृतिक र सम्भाव्य सुनिन्छ भन्ने मात्र हेर्छ।</li>
        </ul>

        <div class="grid-2 avoid-break">
            <div class="card" style="border-left: 3px solid #16a34a;">
                <div class="card-header">समाधान १: रिफ्युजल ट्रेनिङ (Refusal Training)</div>
                <p>डेभलपरहरूले मोडेललाई आफ्नो अनभिज्ञता पहिचान गर्न तालिम दिन्छन्। आन्तरिक अनिश्चितता उच्च हुँदा गफाडी बन्नुको सट्टा <em>"मलाई यो जानकारी छैन"</em> भनी अस्वीकार गर्न सिकाइन्छ।</p>
            </div>
            <div class="card" style="border-left: 3px solid #2563eb;">
                <div class="card-header">समाधान २: RAG र वेब खोज उपकरण</div>
                <p><strong>Retrieval-Augmented Generation (RAG):</strong> मोडेललाई आफ्नै स्मरणमा मात्र भर पर्न नदिई ताजा वेब सर्च वा प्रमाणित पीडीएफबाट तथ्य झिकेर Context Window मा राख्न लगाउने र त्यहीँबाट मात्र जवाफ दिन बाध्य पार्ने।</p>
            </div>
        </div>

        <h3>५.२ "स्वीस चिज" समस्या (Swiss Cheese Profile) : गणित र हिज्जेमा असफलता</h3>
        <p>LLM ले पीएचडी तहको क्वान्टम फिजिक्स हल गर्न सक्छ तर साधारण गणित (जस्तै: ९.११ ठूलो कि ९.९) वा अक्षर गन्ती (strawberry मा कतिवटा 'r' छन्) मा लड्छ। यसका दुई प्रमुख कारण छन्:</p>

        <div class="grid-2 avoid-break">
            <div class="card">
                <div class="card-header">१. कम्प्युट-प्रति-टोकन सीमा (Compute-per-Token Limit)</div>
                <p><strong>कमजोरी:</strong> मोडेलले हरेक टोकन निकाल्दा आफ्नो न्युरल तहबाट एक पटक मात्र गणना गर्न पाउँछ। यदि तुरुन्तै एकै शब्दमा गणितको जवाफ मागियो भने उसले अन्दाज लगाउँछ र असफल हुन्छ।</p>
                <p><strong>समाधान:</strong> मोडेललाई <strong>Chain-of-Thought (CoT)</strong> मार्फत चरणबद्ध हिसाब गर्न लगाउने वा <strong>पाइथन कोड इन्टरप्रेटर</strong> चलाउन दिएर हिसाब गर्न लगाउने।</p>
            </div>
            <div class="card">
                <div class="card-header">२. टोकनाइजेसन अन्धोपन (Tokenization Blindness)</div>
                <p><strong>कमजोरी:</strong> मोडेलले अक्षर देख्दैन। <code>"strawberry"</code> शब्दलाई उसले <code>["str", "aw", "berry"]</code> जस्ता अपारदर्शी टोकन आइडीको रूपमा हेर्छ। उसलाई भित्र कतिवटा 'r' छन् भन्ने प्रत्यक्ष देखिँदैन।</p>
                <p><strong>समाधान:</strong> अक्षर गन्ने वा उल्टो बनाउने काम मोडेललाई नदिई पाइथन स्क्रिप्ट लेखेर समाधान गर्न लगाउने।</p>
            </div>
        </div>

        <div class="callout tip avoid-break">
            <div class="callout-title">प्रशिक्षार्थीले सदैव सम्झनुपर्ने सुनौलो नियम</div>
            <p><strong>LLM लाई कहिल्यै सिधै क्याल्कुलेटर वा अक्षर गन्ने मेसिनको रूपमा प्रयोग नगर्नुहोस्।</strong> LLM लाई ती कामहरू गर्न पाइथन कोड लेख्न र चलाउन लगाउनुहोस्। कोडले शतप्रतिशत सही हिसाब निकाल्छ।</p>
        </div>
    </div>

    <!-- MODULE 6: MODERN WORKFLOWS & STANDARDS -->
    <div id="module-6" class="page-break-before">
        <h2><span class="module-badge">मोड्युल ६</span> आधुनिक कार्यप्रणाली, मापदण्ड र व्यावहारिक प्रयोग</h2>

        <h3>६.१ भाइब कोडिङ (Vibe Coding) र आधुनिक सफ्टवेयर अवधारणा</h3>
        <p>सफ्टवेयर उद्योगमा आज <strong>"Vibe Coding"</strong> क्रान्ति चलिरहेको छ। यसको अर्थ प्रोग्रामरले सिन्ट्याक्स र ब्र्याकेट टाइप गरेर समय खेर फाल्नुको सट्टा <em>सिस्टम आर्किटेक्ट र रणनीतिक निर्देशक</em> बनेर AI सँग सहकार्य गर्दछन्:</p>
        <ul>
            <li><strong>प्रोग्रामिङ भाषा:</strong> पाइथन (Python) को प्रयोग गरी ब्याकइन्ड लजिक, डेटा पाइपलाइन र एजेन्ट अर्केस्ट्रेसन।</li>
            <li><strong>फ्रन्टइन्ड (UI/UX):</strong> प्रयोगकर्ता-मैत्री इन्टरफेस, रेस्पोन्सिभ डिजाइन, पहुँचयोग्यता र आधुनिक डिजाइन प्रणाली।</li>
            <li><strong>ब्याकइन्ड र डेटाबेस:</strong> स्केलेबल PostgreSQL, भेक्टर डेटाबेस, REST र GraphQL एपीआई।</li>
            <li><strong>सुरक्षा र स्केलेबिलिटी:</strong> भूमिकामा आधारित पहुँच (RBAC), डेटा इन्क्रिप्शन र सिस्टम सुरक्षा।</li>
        </ul>

        <h3>६.२ मोडेल कन्टेक्स्ट प्रोटोकल (Model Context Protocol - MCP)</h3>
        <p>पहिले AI लाई आफ्नो डेटाबेस वा कम्प्युटरका फाइलसँग जोड्न हरेक पटक छुट्टाछुट्टै झन्झटिलो कोड लेख्नुपर्थ्यो। Anthropic ले ल्याएको <strong>MCP</strong> एक विश्वव्यापी खुला मानक हो:</p>

        <div class="flow-box avoid-break">
            [AI क्लाइन्ट / IDE] &hArr; (मानकीकृत MCP प्रोटोकल) &hArr; [स्थानीय MCP सर्भर] &hArr; (कडा अनुमति सीमा) &hArr; [डेटाबेस / स्थानीय फाइल / एपीआई]
        </div>

        <p><strong>फाइदाहरू:</strong> एक पटक लेखेको सर्भर जुनसुकै AI क्लाइन्टमा चल्छ; प्रयोगकर्ताले AI लाई कुन-कुन फाइल हेर्न दिने भन्ने पूर्ण नियन्त्रण राख्न पाउँछन्।</p>

        <h3>६.३ डिजिटल सत्यता र वाटरमार्किङ: गुगल सिन्थआईडी (Google SynthID)</h3>
        <p>AI बाट बनेका फेक तस्बिर र भिडियो छुट्याउन Google DeepMind ले <strong>SynthID</strong> विकास गरेको छ। यसले पिक्सेल र ध्वनिका तरङ्गभित्र आँखाले नदेखिने डिजिटल वाटरमार्क हाल्दछ। हालसम्म <strong>१ खर्बभन्दा बढी तस्बिर/भिडियो</strong> मा यो लागू भइसकेको छ र गुगल क्रोम तथा सर्चबाट सिधै परीक्षण गर्न सकिन्छ।</p>

        <h3>६.४ नेपालमा AI को विकास र वास्तविक सफलताका कथाहरू</h3>
        <div class="grid-2 avoid-break">
            <div class="card">
                <div class="card-header">नेपालको AI इकोसिस्टम र डेटा सार्वभौमिकता</div>
                <p><strong>Diyo.ai:</strong> ललितपुरमा आधारित, स्थानीय नेपाली भाषिका बुझ्ने <em>Golu</em> च्याटबटका निर्माता।</p>
                <p><strong>HimalayaAI:</strong> देवनागरी लिपिका लागि नेपालको खुला-स्रोत AI। दुर्गमका विद्यार्थीका लागि <em>ज्ञानदीप (GyanDeep)</em> AI ट्युटर।</p>
                <p><strong>Blanxer (Sambad.io):</strong> सामाजिक सञ्जालको इनबक्स व्यवस्थापन र पठाओ जस्ता कुरियरसँग ई-कमर्स इन्टिग्रेसन।</p>
                <p><strong>डेटा सार्वभौमिकता:</strong> विदेशी मोडेलमा मात्र निर्भर नभई नेपालको आफ्नै पूर्वाधार र स्थानीय डेटा संकलनको बहस।</p>
            </div>
            <div class="card">
                <div class="card-header">विश्वलाई चकित पार्ने AI का वास्तविक कथाहरू</div>
                <p><strong>सिड सिजब्रान्डिज (GitLab संस्थापक):</strong> असाध्य क्यान्सर लागेपछि २५TB मेडिकल डेटा AI पाइपलाइनमा हालेर छुटेको उपचार पत्ता लगाए र १९ वटा व्यक्तिगत DNA भ्याक्सिन बनाए। २०२५ देखि क्यान्सरमुक्त।</p>
                <p><strong>पल कोनिङ्घम:</strong> आफ्नो क्यान्सरपीडित कुकुर 'रोजी' को ट्युमर DNA लाई ChatGPT र AlphaFold बाट म्याप गरी आफ्नै mRNA भ्याक्सिन बनाए, जसले ७४% ट्युमर घटायो।</p>
                <p><strong>हिरोकी तोमियासु (जापानका किसान):</strong> कोडिङ नजान्ने किसानले ChatGPT बाट $5 को चिप प्रोग्राम गरी १०० हेक्टरको ग्रिनहाउस भेन्टिलेसन र ब्रोकाउलीको रोग नियन्त्रण स्वचालित बनाए।</p>
            </div>
        </div>
    </div>

    <!-- MODULE 7: APPLIED PROMPT ENGINEERING -->
    <div id="module-7" class="page-break-before">
        <h2><span class="module-badge">मोड्युल ७</span> प्रम्प्ट इन्जिनियरिङ सामान्य सिद्धान्त तथा चीट कोडहरू</h2>

        <p>प्रम्प्ट इन्जिनियरिङ भनेको सामान्य च्याट गर्नु होइन; यो <strong>AI को खर्बौं सम्भाव्यताहरूमध्ये आफूले चाहेको सही बाटोमा हिँडाउनु</strong> हो। प्रम्प्ट जति स्पष्ट हुन्छ, AI को नतिजा त्यति नै उच्चस्तरीय हुन्छ।</p>

        <h3>७.१ व्यावसायिक प्रम्प्टको ५-अंगीय संरचना (The 5-Part Framework)</h3>
        <div class="prompt-template avoid-break">
            <div class="p-section"><span class="p-label">[१. भूमिका / Persona]:</span> AI को व्यावसायिक परिचय र अनुभव तोक्ने (जस्तै: <em>"तपाईं १५ वर्षको अनुभव भएको साइबर सेक्युरिटी अडिटर हुनुहुन्छ..."</em>)।</div>
            <div class="p-section"><span class="p-label">[२. सन्दर्भ र पृष्ठभूमि / Context]:</span> समस्या के हो? लक्षित वर्ग को हुन्? कुन प्रविधि प्रयोग हुँदैछ?</div>
            <div class="p-section"><span class="p-label">[३. तोकिएको मुख्य कार्य / Task]:</span> ठ्याक्कै के गर्नुपर्ने हो, स्पष्ट क्रियापद प्रयोग गर्ने (जस्तै: <em>"यस कोडका शीर्ष ५ सुरक्षा जोखिमहरू विश्लेषण गर्नुहोस्"</em>)।</div>
            <div class="p-section"><span class="p-label">[४. सीमा र प्रतिबन्धहरू / Constraints]:</span> के नगर्ने? कति लामो बनाउने? कस्तो भाषा प्रयोग गर्ने?</div>
            <div class="p-section"><span class="p-label">[५. आउटपुटको ढाँचा / Format]:</span> नतिजा कसरी दिने? (Markdown तालिका, JSON, वा प्राथमिकीकरण गरिएको बुलेट पोइन्ट)।</div>
        </div>

        <h3>७.२ प्रमुख प्रम्प्टिङ विधिहरू</h3>
        <div class="grid-2 avoid-break">
            <div class="card">
                <div class="card-header">Zero-Shot बनाम Few-Shot प्रम्प्टिङ</div>
                <p><strong>Zero-Shot:</strong> कुनै उदाहरण नदिई सिधै काम अह्राउने। साधारण कामका लागि उपयुक्त।</p>
                <p><strong>Few-Shot:</strong> प्रम्प्टभित्रै २-३ वटा उत्कृष्ट उदाहरण (Input &rarr; Output) देखाउने। यसले ढाँचा र शैलीमा हुने त्रुटि शून्यमा झार्छ।</p>
            </div>
            <div class="card">
                <div class="card-header">Chain-of-Thought (CoT) प्रम्प्टिङ</div>
                <p>प्रम्प्टको अन्त्यमा <em>"सिधै जवाफ नदिनुहोस्, चरणबद्ध रूपमा सोचेर हिसाब देखाउनुहोस्"</em> भन्ने। यसले मोडेललाई सोच्ने टोकन (computation tokens) खर्च गर्न बाध्य पार्छ र तर्कमा गल्ती हुन दिँदैन।</p>
            </div>
        </div>

        <h3>७.३ विश्लेषणात्मक तथा रणनीतिक चीट कोडहरू (Analyst Shortcut Codes)</h3>
        <p>अनुसन्धाता र विश्लेषकहरूले AI बाट तीव्र र सटीक नतिजा निकाल्न प्रयोग गर्ने प्रभावकारी कोडहरू:</p>

        <table class="avoid-break">
            <thead>
                <tr>
                    <th style="width: 15%;">चीट कोड</th>
                    <th style="width: 18%;">प्रकार</th>
                    <th style="width: 67%;">कार्यप्रणाली र प्राविधिक प्रभाव</th>
                </tr>
            </thead>
            <tbody>
                <tr>
                    <td><code>TL;DR</code></td>
                    <td><span class="pill pill-cyan">विश्लेषणात्मक</span></td>
                    <td>लामो लेख, नीतिगत कागजात वा डेटा डम्पबाट मुख्य सार र निष्कर्ष तत्काल निकाल्दछ।</td>
                </tr>
                <tr>
                    <td><code>red team</code></td>
                    <td><span class="pill pill-rose">आलोचनात्मक</span></td>
                    <td>AI लाई विपक्षी (शत्रु) बन्न लगाएर तपाईंको योजना वा विचारका कमजोरी र खोटहरू खोज्न लगाउँछ।</td>
                </tr>
                <tr>
                    <td><code>truth</code></td>
                    <td><span class="pill pill-blue">सत्यनिष्ठा</span></td>
                    <td>AI को चाकडी गर्ने बानी (sycophancy) रोक्छ र कठोर तथ्य, वास्तविकता र कमीकमजोरी मात्र औंल्याउन बाध्य पार्छ।</td>
                </tr>
                <tr>
                    <td><code>compare</code></td>
                    <td><span class="pill pill-purple">तुलनात्मक</span></td>
                    <td>दुई विषय वा प्रविधि बीचका समानता, भिन्नता र प्राविधिक सम्झौता (trade-offs) लाई तालिकामा देखाउँछ।</td>
                </tr>
                <tr>
                    <td><code>strat</code></td>
                    <td><span class="pill pill-amber">रणनीतिक</span></td>
                    <td>सानातिना विवरण छाडेर दीर्घकालीन बजार प्रभाव, प्रतिस्पर्धात्मक फाइदा र ठूलो रणनीतिक योजना बनाउँछ।</td>
                </tr>
                <tr>
                    <td><code>ops</code></td>
                    <td><span class="pill pill-green">कार्यमूलक</span></td>
                    <td>कुनै सैद्धान्तिक गफ नगरी तुरुन्तै कार्यान्वयन गर्न सकिने बुलेट पोइन्ट कार्यतालिका दिन्छ।</td>
                </tr>
                <tr>
                    <td><code>system</code></td>
                    <td><span class="pill pill-blue">ढाँचागत</span></td>
                    <td>कच्चा विचारबाट दोहोर्‍याएर प्रयोग गर्न मिल्ने व्यावसायिक कार्यविधि वा सिस्टम आर्किटेक्चर बनाउँछ।</td>
                </tr>
                <tr>
                    <td><code>ELI5 / ELI10</code></td>
                    <td><span class="pill pill-cyan">सरलीकरण</span></td>
                    <td>जटिल प्राविधिक विषयलाई ५ वा १० वर्षको बच्चाले बुझ्ने गरी सरल भाषा र विम्बमा बुझाउँछ।</td>
                </tr>
                <tr>
                    <td><code>listify</code></td>
                    <td><span class="pill pill-green">ढाँचागत</span></td>
                    <td>अव्यवस्थित लामो गद्यलाई चिटिक्क परेको प्राथमिकता-क्रमयुक्त बुलेट सूचीमा बदल्छ।</td>
                </tr>
                <tr>
                    <td><code>humanize</code></td>
                    <td><span class="pill pill-amber">शैलीगत</span></td>
                    <td>रोबोटिक र कडा AI भाषा हटाई प्राकृतिक, आत्मीय र मानवीय बोलीमा रूपान्तरण गर्दछ।</td>
                </tr>
            </tbody>
        </table>

        <div class="callout tip avoid-break">
            <div class="callout-title">कम्बिनेटोरियल प्रम्प्टिङ (कोडहरू जोडेर प्रयोग गर्ने तरिका)</div>
            <p><strong>[strat] + [truth]:</strong> <em>"हाम्रो क्लाउड माइग्रेसन योजनाको जोखिम र भेन्डर लकिङबारे कठोर विश्लेषण गर्नुहोस्।"</em></p>
            <p><strong>[red team] + [ops]:</strong> <em>"हाम्रो डेटा सेक्युरिटी पोलिसीका छिद्रहरू खोज्नुहोस् र तत्काल चाल्नुपर्ने कदम मात्र लेख्नुहोस्।"</em></p>
            <p><strong>[humanize] + [listify]:</strong> <em>"यो प्राविधिक बग रिपोर्टलाई ग्राहकले बुझ्ने गरी सरल बुलेट सूचीमा बदल्नुहोस्।"</em></p>
        </div>
    </div>

    <!-- MODULE 8: PROMPT ENGINEERING FOR NID FIELD STAFF & MULTI-AGENT USE CASES -->
    <div id="module-8" class="page-break-before">
        <h2><span class="module-badge">मोड्युल ८</span> NID फिल्ड अधिकृतहरूका लागि प्रम्प्ट इन्जिनियरिङ र बहु-एजेन्ट व्यावहारिक उपयोगिताहरू</h2>

        <p><strong>राष्ट्रिय अनुसन्धान विभाग (National Investigation Department - NID)</strong> का फिल्ड अधिकृत, गुप्तचर विश्लेषक तथा अनुसन्धान टोलीका लागि AI केवल एउटा च्याटबट होइन; यो <em>सूचना संकलन, स्रोत प्रमाणीकरण, विरोधाभास पहिचान र रणनीतिक प्रतिवेदन निर्माण</em> गर्ने अत्याधुनिक बौद्धिक हतियार हो।</p>

        <h3>८.१ NID फिल्ड अधिकृतहरूका लागि ५-D प्रम्प्टिङ फ्रेमवर्क (The 5-D Operational Framework)</h3>
        <p>फिल्डमा संकलित काँचो (raw) सूचना, शंकास्पद गतिविधिको डायरी, वा प्रत्यक्षदर्शीका बयानलाई भरपर्दो गुप्तचर उत्पादनमा बदल्न ५-D संरचना प्रयोग गर्नुपर्दछ:</p>

        <div class="grid-2 avoid-break">
            <div class="card">
                <div class="card-header">१. Disclose Persona (व्यावसायिक भूमिका)</div>
                <p>AI लाई सामान्य सहायक नभनी गुप्तचर विश्लेषणमा १५ वर्षको अनुभव भएको वरिष्ठ अनुसन्धान अधिकृत तोक्नुहोस्: <em>"तपाईं राष्ट्रिय अनुसन्धान विभाग (NID) का वरिष्ठ गुप्तचर विश्लेषक र अपराध अनुसन्धान विज्ञ हुनुहुन्छ..."</em></p>
            </div>
            <div class="card">
                <div class="card-header">२. Data Ingestion (काँचो डेटा इनपुट)</div>
                <p>फिल्डबाट टिपिएका कच्चा डायरी, समय, स्थान (GPS/स्थान), शंकास्पद व्यक्तिका उपनाम (aliases), गाडी नम्बर, र फोन संवादका ट्रान्सक्रिप्टलाई स्पष्ट ट्याग <code>&lt;field_raw_data&gt;</code> भित्र राख्नुहोस्।</p>
            </div>
            <div class="card">
                <div class="card-header">३. Deductive Task (तार्किक विश्लेषण कार्य)</div>
                <p>AI लाई भावना वा अनुमानमा नबगी केवल ३ वटा काम गर्न लगाउनुहोस्: (क) प्रमाणित तथ्य र हल्ला (hearsay) छुट्याउने, (ख) विभिन्न बयानबीचको विरोधाभास पत्ता लगाउने, (ग) शंकास्पद पात्रहरूको सम्बन्ध सञ्जाल (Entity Linkage) नक्साङ्कन गर्ने।</p>
            </div>
            <div class="card">
                <div class="card-header">४. Defense Boundaries (गोपनीयता र कडाइ)</div>
                <p>कडा नकारात्मक निर्देशन (Negative Constraints) दिनुहोस्: <em>"आफ्नो मनगढन्ते कुरा नथप्नुहोस्। कुनै पनि अपुष्ट सूचनालाई स्पष्ट रूपमा [UNVERIFIED] भनेर चिन्ह लगाउनुहोस्। स्रोतको गोपनीयता कायम राख्नुहोस्।"</em></p>
            </div>
        </div>

        <div class="prompt-template avoid-break" style="margin-top: 14px;">
            <div class="p-section"><span class="p-label">फिल्ड अधिकृतका लागि वास्तविक प्रम्प्ट नमूना (Copy-Paste Ready Template):</span></div>
            <pre style="margin-top: 6px; font-size: 8.5pt;">
[भूमिका]: तपाईं राष्ट्रिय अनुसन्धान विभाग (NID) का वरिष्ठ इन्टेलिजेन्स विश्लेषक हुनुहुन्छ।
[इनपुट डेटा]: 
&lt;field_incident_report&gt;
मिति: २०८१-११-१२, समय: २१:३०, स्थान: भैरहवा नाका नजिक।
स्रोत 'क' को बयान: "कालो रंगको भारतीय नम्बर प्लेटको स्कारपियोबाट २ जना व्यक्ति झरेर होटल 'एक्स' मा छिरे। एक जनाको हातमा निलो ब्याग थियो।"
स्रोत 'ख' को बयान: "त्यो गाडी २२:०० बजे मात्र आएको हो र गाडीमा ३ जना थिए। उनीहरूले स्थानीय व्यवसायी 'शर्मा' सँग गोप्य भेट गरे।"
&lt;/field_incident_report&gt;

[कार्य]:
१. दुई स्रोतका बयानबीचका स्पष्ट विरोधाभासहरू (समय, संख्या) तालिकामा निकाल्नुहोस्।
२. प्रमाणित तथ्यहरू (Fact) र अपुष्ट दाबीहरू (Hearsay) छुट्याउनुहोस्।
३. घटनास्थलमा तत्काल थप अनुसन्धान गर्नुपर्ने ३ वटा मुख्य प्राविधिक विन्दुहरू (CCTV, कल डिटेल, सवारी रेकर्ड) सिफारिस गर्नुहोस्।
[सीमा]: मनगढन्ते अनुमान नलगाउनुहोस्। अपुष्ट पक्षलाई [UNVERIFIED] लेख्नुहोस्।
[आउटपुट]: उच्च अधिकारीलाई बुझाउने संक्षिप्त गोप्य ब्रिफिङ नोट ढाँचामा।</pre>
        </div>

        <h3>८.२ व्यावहारिक बहु-एजेन्ट AI उपयोगिताहरू (Practical Multi-Agent AI Use Cases)</h3>
        <p>एउटै AI ले सबै काम गर्न सक्दैन। आधुनिक अनुसन्धान अधिकृतले ३ वटा प्रमुख AI एजेन्टहरूलाई फरक-फरक भूमिकामा परिचालन गर्दछन्:</p>

        <div class="grid-3 avoid-break">
            <div class="card" style="border-top: 3px solid #16a34a;">
                <span class="pill pill-green">उपकरण १: भिडियो र मिसिल संश्लेषण</span>
                <div class="card-header">NotebookLM (Google)</div>
                <p><strong>स्रोत-प्रमाणित शून्य हलुसिनेसन:</strong></p>
                <ul>
                    <li><strong>भिडियो सारांश:</strong> युट्युब भिडियो, सार्वजनिक भाषण, वा स्टिङ अपरेसनको भिडियो लिंक हाल्नासाथ समय-तालिकासहित मुख्य संवाद र वक्ताहरूको सारांश निकाल्छ।</li>
                    <li><strong>बन्द स्रोतबाट मात्र उत्तर (Grounded Q&A):</strong> तपाईंले अपलोड गरेका मिसिल, बयान र अडियो ट्रान्सक्रिप्टभन्दा बाहिरबाट उसले केही पनि बोल्दैन। हरेक उत्तरको फुटनोटमा फाइलको पाना नम्बर खुलाउँछ।</li>
                    <li><strong>अडियो ओभरभ्यु (Deep Dive Podcast):</strong> पूरै फाइलको आधारमा दुई विज्ञले छलफल गरेको जस्तो अडियो पोडकास्ट बनाइदिन्छ; फिल्डमा गाडी चलाउँदा कानमा सुन्दै केस बुझ्न सकिन्छ।</li>
                </ul>
            </div>
            <div class="card" style="border-top: 3px solid #dc2626;">
                <span class="pill pill-rose">उपकरण २: खुला स्रोत अनुसन्धान (OSINT)</span>
                <div class="card-header">ChatGPT Deep Research Mode</div>
                <p><strong>स्वायत्त वेब पृष्ठभूमि अनुसन्धान:</strong></p>
                <ul>
                    <li><strong>स्वतन्त्र बहु-चरणिय खोजी:</strong> सामान्य गुगल सर्च जस्तो नभई, यो एजेन्टले इन्टरनेटका सयौं सार्वजनिक दर्ता, कम्पनी रजिस्ट्रार, विदेशी व्यापार रेकर्ड र पुराना समाचारहरू आफैं खोज्छ।</li>
                    <li><strong>शंकास्पद नेटवर्क पहिचान:</strong> शंकास्पद व्यक्तिका बेनामी कम्पनी, नक्कली सेयरधनी, पारिवारिक सम्बन्ध र डिजिटल पदचाप (digital footprints) को कडी जोड्छ।</li>
                    <li><strong>विस्तृत अनुसन्धान मिसिल:</strong> १५-२० पृष्ठको पूर्ण प्रामाणिक सन्दर्भ र लिंकसहितको विस्तृत पृष्ठभूमि प्रोफाइल प्रतिवेदन आफैं तयार गर्दछ।</li>
                </ul>
            </div>
            <div class="card" style="border-top: 3px solid #2563eb;">
                <span class="pill pill-blue">उपकरण ३: ताजा समाचार र मल्टिमोडल</span>
                <div class="card-header">Google Gemini (Gemini 2.0 / Omni)</div>
                <p><strong>ताजा समाचार र बहु-माध्यम गुप्तचरी:</strong></p>
                <ul>
                    <li><strong>समाचार सारांश र प्रोपागान्डा पहिचान:</strong> विभिन्न स्थानीय नेपाली समाचार पोर्टल र सामाजिक सञ्जालबाट ब्रेकिङ न्युज इन्जेस्ट गरी नियोजित अफवाह वा भ्रामक सूचना पत्ता लगाउँछ।</li>
                    <li><strong>मल्टिमोडल दृश्य विश्लेषण:</strong> ड्रोन फुटेज, सीसीटीभी स्न्यापसट वा सडकको भीडभाडको फोटो सिधै अपलोड गरेर संदेहास्पद वस्तु, भीडको आकार वा गाडीको नम्बर पहिचान गर्छ।</li>
                    <li><strong>स्थानीय भाषिका अनुवाद:</strong> मधेश, पहाड वा सीमावर्ती क्षेत्रका स्थानीय लवज र भाषिकाका अडियो क्लिपहरू सिधै सुनेर नेपाली/अंग्रेजीमा उल्था गर्दछ।</li>
                </ul>
            </div>
        </div>

        <h3>८.३ NID फिल्ड अपरेसनका लागि एकीकृत ४-चरणे अनुसन्धान पाइपलाइन (The 4-Stage Pipeline)</h3>
        <p>कुनै पनि ठूलो घटना, सुरक्षा संकट वा शंकास्पद गतिविधिको अनुसन्धान गर्दा यी उपकरणहरूलाई निम्न क्रममा जोडेर चलाउनुपर्दछ:</p>

        <div class="flow-box avoid-break" style="text-align: left; line-height: 1.8;">
            <strong>[चरण १: तत्काल संकेत संकलन]</strong> &rarr; <em>Gemini / Grok</em> मार्फत ताजा समाचार, स्थानीय पोर्टल र जनभावना स्क्यान गरी अशान्ति वा घटनाको संकेत पहिचान गर्ने।<br>
            <strong>[चरण २: गहिरो पृष्ठभूमि र सम्बन्ध खोजी]</strong> &rarr; <em>ChatGPT Deep Research</em> मार्फत संलग्न व्यक्ति, कम्पनी र पुरानो रेकर्डको विस्तृत OSINT अनुसन्धान गरी प्रोफाइल तयार गर्ने।<br>
            <strong>[चरण ३: बहु-स्रोत मिसिल संश्लेषण]</strong> &rarr; <em>NotebookLM</em> मा फिल्ड रिपोर्ट, भिडियो लिंक र बयान अपलोड गरी प्रमाणित विश्लेषण र हिँड्दा सुन्ने अडियो ब्रिफ तयार पार्ने।<br>
            <strong>[चरण ४: अन्तिम गोप्य प्रतिवेदन निर्माण]</strong> &rarr; <em>Claude / Local Model (MCP)</em> मार्फत कडा सुरक्षा घेराभित्र जोखिम मूल्याङ्कनसहितको अन्तिम इन्टेलिजेन्स ब्रिफिङ तयार गर्ने।
        </div>
    </div>

    <!-- MODULE 9: TRAINEE CHEAT SHEET & GOLDEN RULES -->
    <div id="module-9" class="page-break-before">
        <h2><span class="module-badge">मोड्युल ९</span> प्रशिक्षार्थी द्रुत सन्दर्भ तथा १० सुनौला नियमहरू</h2>

        <h3>९.१ कुन कामका लागि कुन मोडेल रोज्ने? (निर्णय तालिका)</h3>
        <table class="avoid-break">
            <thead>
                <tr>
                    <th style="width: 32%;">कार्य प्रकृति</th>
                    <th style="width: 30%;">सिफारिस गरिएको फ्रन्टियर मोडेल</th>
                    <th style="width: 38%;">प्रमुख कारण</th>
                </tr>
            </thead>
            <tbody>
                <tr>
                    <td>जटिल कोडिङ, सफ्टवेयर आर्किटेक्चर र लामो कागजात विश्लेषण</td>
                    <td><strong>Claude 3.5 Sonnet</strong></td>
                    <td>उत्कृष्ट कोड गुणस्तर, नियमहरूको कडा पालना र न्यूनतम हलुसिनेसन।</td>
                </tr>
                <tr>
                    <td>भिडियो, अडियो र विशाल कागजात (२ लाख शब्दभन्दा माथि)</td>
                    <td><strong>Gemini 1.5 Pro / Omni</strong></td>
                    <td>नेटिभ मल्टिमोडल अडियो/भिडियो प्रशोधन र २० लाख टोकनको विन्डो।</td>
                </tr>
                <tr>
                    <td>गहिरो पृष्ठभूमि अनुसन्धान, कम्पनी ट्र्याकिङ र OSINT</td>
                    <td><strong>ChatGPT Deep Research Mode</strong></td>
                    <td>इन्टरनेटका सयौं स्रोतहरू आफैं खोजी पूर्ण प्रामाणिक मिसिल बनाउने।</td>
                </tr>
                <tr>
                    <td>भिडियो सारांश, बयान पुष्टि र हिँड्दै सुन्ने अडियो ब्रिफिङ</td>
                    <td><strong>Google NotebookLM</strong></td>
                    <td>शून्य हलुसिनेसन स्रोत-केन्द्रित Q&A र स्वचालित Deep Dive पोडकास्ट।</td>
                </tr>
                <tr>
                    <td>ताजा ब्रेकिङ न्युज, संकट अनुगमन र जनभावना</td>
                    <td><strong>Grok 2 / Grok 3 / Gemini</strong></td>
                    <td>X (Twitter) र ताजा वेब समाचारको सिधा लाइभ स्ट्रिम।</td>
                </tr>
                <tr>
                    <td>साइबर सेक्युरिटी अडिट र अफलाइन गोप्य डेटा विश्लेषण</td>
                    <td><strong>DeepSeek-R1 / V3</strong></td>
                    <td>सस्तो, खुला वजन (Open Weights) र उत्कृष्ट प्राविधिक तर्क।</td>
                </tr>
                <tr>
                    <td>गैर-पश्चिमी भाषा, चिनियाँ र एसियाली सांस्कृतिक अध्ययन</td>
                    <td><strong>Alibaba Qwen 2.5</strong></td>
                    <td>गैर-अंग्रेजी भाषा र क्षेत्रीय डिजिटल स्पेसमा उच्च शुद्धता।</td>
                </tr>
            </tbody>
        </table>

        <h3>९.२ AI प्रम्प्टिङ र प्रयोगका १० सुनौला नियमहरू (10 Golden Rules)</h3>
        <div class="grid-2 avoid-break">
            <div class="card">
                <div class="card-header">नियम १ देखि ५: प्रम्प्ट निर्माणका नियम</div>
                <p><strong>१. स्पष्ट भूमिका (Persona) दिनुहोस्:</strong> AI लाई सुरुमै विशेषज्ञ पद तोकिदिनुहोस् ता कि उसले सही बौद्धिक दृष्टिकोण लेओस्।</p>
                <p><strong>२. उदाहरण (Few-Shot) देखाउनुहोस्:</strong> आफूलाई चाहिएको ढाँचाको १-२ वटा नमूना प्रम्प्टभित्रै राख्नुहोस्।</p>
                <p><strong>३. गणित र तर्कमा सोच्न लगाउनुहोस्:</strong> सिधै जवाफ नमागी चरणबद्ध हिसाब देखाउन निर्देशन दिनुहोस्।</p>
                <p><strong>४. के नगर्ने (Negative Constraints) प्रस्ट भन्नुहोस्:</strong> अनावश्यक भूमिका नबाँध्न वा तोकिएको विषयभन्दा बाहिर नजान स्पष्ट भन्नुहोस्।</p>
                <p><strong>५. स्पष्ट ट्याग प्रयोग गर्नुहोस्:</strong> डेटा र निर्देशनलाई <code>&lt;context&gt;...&lt;/context&gt;</code> जस्ता ट्यागमा छुट्याउनुहोस्।</p>
            </div>
            <div class="card">
                <div class="card-header">नियम ६ देखि १०: कार्यप्रणाली र सुरक्षा</div>
                <p><strong>६. तथ्य सधैं परीक्षण गर्नुहोस्:</strong> ताजा तथ्य वा तथ्यांकमा AI को स्मरणमा मात्र भर नपरी वेब सर्च वा स्रोत माग्नुहोस्।</p>
                <p><strong>७. गणित र अक्षर गन्ती कोडलाई दिनुहोस्:</strong> हिसाब र अक्षर गन्ने काम AI लाई पाइथन स्क्रिप्ट लेख्न लगाएर गराउनुहोस्।</p>
                <p><strong>८. काम अनुसारको मोडेल छान्नुहोस्:</strong> सामान्य कामका लागि महँगो मोडेल वा जटिल कामका लागि कमजोर मोडेल नचलाउनुहोस्।</p>
                <p><strong>९. ढाँचा (Format) निश्चित गर्नुहोस्:</strong> डाटा पाइपलाइनका लागि सधैं JSON वा Markdown तालिका माग्नुहोस्।</p>
                <p><strong>१०. मानिस सधैं निर्णयकर्ता रहनुहोस्:</strong> AI ले तयार पारेको सामग्रीलाई पहिलो मस्यौदा मान्नुहोस् र अन्तिम निर्णय आफ्नै विवेकले गर्नुहोस्।</p>
            </div>
        </div>

        <div class="callout takeaway avoid-break">
            <div class="callout-title">प्रशिक्षार्थीका लागि अन्तिम निष्कर्ष: मस्तिष्कदेखि मेसिनसम्म</div>
            <p>कृत्रिम बुद्धिमत्ता कुनै जादु होइन, यो मानव ज्ञान र गणितीय सम्भाव्यताको ऐना हो। AI आफैंमा जतिसुकै शक्तिशाली भए पनि यसको नतिजाको गुणस्तर यसलाई चलाउने मानिसको स्पष्ट सोच, विषयगत ज्ञान र प्रम्प्ट इन्जिनियरिङ कौशलमा निर्भर गर्दछ। राष्ट्रिय सुरक्षा र अनुसन्धानमा AI को सही प्रयोगले मानवीय त्रुटि घटाई निर्णय क्षमतालाई अद्वितीय उचाइमा पुर्‍याउँछ।</p>
        </div>
    </div>

</div>

</body>
</html>
"""

# File paths
html_path = r"D:\aipresentatiotn\trainee_notes_nepali.html"
pdf_path = r"D:\aipresentatiotn\AI_Training_Notes_Nepali.pdf"

with open(html_path, "w", encoding="utf-8") as f:
    f.write(html_nepali)

print(f"Updated Nepali HTML written to {html_path} ({len(html_nepali)} bytes)")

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

print("Compiling Updated Nepali PDF...")
res = subprocess.run(cmd, capture_output=True, text=True)
print("Return code:", res.returncode)
if res.stdout:
    print("Stdout:", res.stdout)
if res.stderr:
    print("Stderr:", res.stderr)

if os.path.exists(pdf_path):
    size = os.path.getsize(pdf_path)
    print(f"SUCCESS! Nepali PDF created at: {pdf_path} (Size: {size} bytes)")
else:
    print("ERROR: PDF was not created.")
