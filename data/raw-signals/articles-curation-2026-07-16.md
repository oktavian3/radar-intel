# ARTICLE IDEAS CURATION — 16 Juli 2026

Dari raw signals: ai-tools-scan, ai-money-scan, social-pattern-scan, crypto-scan, viral-general.
Dedup against content-ideas.jsonl: 84 entries. 2 article ideas existing (pemerintahan, Japan crypto law) — no overlap.

Focus: practical output. Bukan opini. Setiap ide must produce: checklist, workflow, prompt, template, comparison, tutorial, atau database.

---

## ARTICLE IDEA #1

**Title:**
Blueprint Automation Non-Coder: Claude + MCP + n8n — Dari Nol ke Workflow Jalan dalam 1 Weekend

**Promise:**
Lo bisa bikin workflow automation kompleks (cold email, lead gen, content pipeline, Stripe+Airtable) tanpa nulis code. Cuma modal prompt ke Claude + n8n yang udah connect MCP.

**Target reader:**
- Non-coder yang pengen automation tapi gak bisa nulis Python.
- Freelancer/small agency owner yang manual banget.
- Content creator yang pengen workflow publish/repost otomatis.
- Semua orang yang pake Make.com/Zapier tapi mau alternatif open-source.

**Problem:**
Automation tools kayak Make/Zapier mahal (Zapier mulai $30/bulan). Alternatif open-source (n8n) powerful tapi setup-nya intimidating. Lo harus configure tiap node, wiring, error handling — itu semua manual work.

**Proposed solution:**
n8n sekarang punya MCP server. Claude bisa generate full n8n workflow JSON dari satu prompt. Lo bilang "Bikin workflow: kalau ada email baru di Gmail dengan subject 'lead', extract nama+perusahaan, cek di Airtable, kalau belum ada kirim ke Slack + add ke Google Sheets" — Claude bikin semuanya. Udah termasuk error handling + docs.

**Tools or examples:**
- n8n (self-hosted, free) — open-source automation
- MCP server (Model Context Protocol) — bridge antara Claude dan n8n
- Claude (Sonnet/Fable 5) — generate workflow dari prompt
- Contoh real: cold email infra, lead qualification, Stripe+Airtable onboarding, YouTube auto-publish, content repurpose pipeline
- Pricing: n8n free self-hosted; Claude $20/bulan; total infra <$25/bulan

**Structure:**
1. Apa itu n8n + MCP — kenapa kombinasi ini beda dari Make/Zapier
2. Setup 30 menit: install n8n (Docker atau n8n.cloud), enable MCP, connect Claude
3. Prompt blueprint: template prompt buat generate workflow — "Buat workflow yang [deskripsi tugas]"
4. 3 workflow langsung jadi (dengan screenshot/gambar):
   - Workflow 1: Cold email → lead qualification → CRM update
   - Workflow 2: Content repurpose: YouTube → blog → short clip → social posts
   - Workflow 3: Stripe payment → invoice → Airtable customer record → Slack notif
5. Cara testing dan debugging (node mana yang error, gimana fix)
6. Scale: dari automation personal → automation agency service ($500-5K retainer)

**Practical output:**
- Template prompt library (3-5 prompt yang udah tested untuk workflow umum)
- Step-by-step setup checklist (install → config → first workflow → test → deploy)
- Workflow JSON template yang bisa langsung import ke n8n

**Sources:**
- X: @i/status/2077485860811878673 — n8n MCP server announcement
- X: @i/status/2076663452907483282 — Claude generates n8n workflow from prompt
- X: @i/status/2076816947161829876 — lead gen automation example
- X: @i/status/2077302321097375823 — content pipeline automation
- n8n.io — official MCP docs

**Visual opportunities:**
- Screenshot n8n workflow editor — tunjukkin visual wiring node-to-node
- Split screen: "prompt Claude" (kiri) vs "hasil workflow di n8n" (kanan)
- Flowchart: input → Claude → MCP → n8n → output
- GIF: Claude generate workflow → langsung jalan di n8n
- Perbandingan: setup Make vs setup n8n+MCP (waktu, biaya, kompleksitas)

---

## ARTICLE IDEA #2

**Title:**
Open-Source Voice Tools 2026: Perbandingan 3 ElevenLabs Alternatif Gratis

**Promise:**
Setelah baca ini lo tau persis tool voice cloning/TTS mana yang cocok buat use case lo — voiceover YouTube, dubbing video, atau AI voice agent — semua gratis/open-source. Gak usah bayar ElevenLabs $99/bulan.

**Target reader:**
- Content creator yang butuh voiceover berkualitas (YouTube, TikTok, narasi).
- Video editor/dubbing freelancer yang pengen cut cost.
- Developer/agency yang build voice agent atau IVR.
- Siapa aja yang penasaran "apa bisa dapet suara kayak ElevenLabs gratis?"

**Problem:**
ElevenLabs emang kualitas terbaik, tapi pricing naik terus. $5/bulan starter cuma dapet 30 menit. Professional $99. Untuk volume production (channel faceless, dubbing, voice agent), biayanya gak sustainable. Tapi selama ini orang kira gak ada alternatif yang sebagus itu.

**Proposed solution:**
Tiga open-source alternatif yang kualitasnya udah mendekati ElevenLabs — masing-masing punya kelebihan beda:
1. **CosyVoice (Alibaba):** hyper-realistic TTS, natural pauses/sighs/laughter, voice cloning dari beberapa detik, 9 bahasa, ~150ms latency. Jalan via Docker.
2. **OmniVoice Studio:** 100% lokal, voice cloning dari 3s audio, 646 languages diklaim, video translation + dubbing, batch 50 videos, MCP server (bisa integrasi ke Claude/Cursor).
3. **Kokoro TTS:** CPU-only! 54 voices, 8 languages, Apache 2.0, komersial gratis. Paling ringan — cocok buat laptop spek rendah.

**Tools or examples:**
- CosyVoice: GitHub FunAudioLLM/CosyVoice, HuggingFace, Docker
- OmniVoice Studio: 5,700+ GitHub stars, desktop app, MCP integration
- Kokoro TTS: hexgrad/kokoro, 54 voices, CPU-only
- ElevenLabs: $5-99/bulan (baseline comparison)

**Structure:**
1. Kenapa ElevenLabs masih pilihan termahal — dan kapan worth it
2. Comparison table (3 tools + ElevenLabs):
   - Kualitas suara (1-10)
   - Voice cloning quality
   - Bahasa didukung
   - Setup difficulty
   - Hardware needed (GPU/CPU)
   - Kecepatan (latency)
   - Batch processing
   - MCP/integration support
   - Harga
3. Deep dive CosyVoice: cocok buat apa, cara setup Docker, sample suara
4. Deep dive OmniVoice Studio: MCP integration, batch dubbing workflow, 646 languages
5. Deep dive Kokoro TTS: CPU-only = accessible buat semua, 54 voices cukup
6. Recommendation matrix: "Pakai yang mana kalau lo..."
7. Workflow: voice cloning → generate → edit → export (step-by-step dengan salah satu tool)

**Practical output:**
- Comparison table (dapat langsung di-screenshot jadi konten)
- Setup guide singkat per tool (3 langkah)
- Use-case matrix: "Pakai CosyVoice kalau X, OmniVoice kalau Y, Kokoro kalau Z"
- Sample prompt buat voice cloning + TTS generation

**Sources:**
- CosyVoice: GitHub FunAudioLLM/CosyVoice, X @MRPERFECT290868
- OmniVoice Studio: X @bonsaixbt, GitHub (5.7K stars)
- Kokoro TTS: GitHub hexgrad/kokoro, X @taldoshisui
- ElevenLabs pricing comparison

**Visual opportunities:**
- Comparison table (bisa jadi carousel konten)
- Screenshot: CosyVoice Docker terminal setup
- Screenshot: OmniVoice Studio interface (MCP integration)
- Audio waveform comparison visual
- Infographic: "11Labs vs Open Source — Biaya per Bulan untuk 100 video"

---

## ARTICLE IDEA #3

**Title:**
Perang Harga AI Juli 2026: Panduan Pilih Model Frontier — GPT-5.6 Sol vs Grok 4.5 vs Claude Fable 5 vs Lainnya

**Promise:**
Lo tau model AI mana yang paling murah per output, paling bagus buat coding, terbaik buat agent, dan paling worth it buat budget lo. Satu tabel perbandingan cukup.

**Target reader:**
- Developer/agency yang pilih model buat production.
- Power user AI yang bayar subscription dan pengen optimalin cost.
- Freelancer AI yang agent-inference cost ngaruh ke margin.
- Siapa aja yang bingung "model baru terus muncul, yang mana gue pake?"

**Problem:**
Juli 2026 terjadi konsentrasi launch frontier model tertinggi tahun ini: GPT-5.6 Sol (OpenAI), Grok 4.5 (xAI), Claude Fable 5 (Anthropic), Muse Spark 1.1 (Meta), plus leak Gemini 3.5 Pro (Google), Kimi K3 (Moonshot), dan DeepSeek V4 GA. Masing-masing claim terbaik, beda pricing, beda benchmark, beda use case. Tanpa panduan, lo gampang overpay atau pilih model yang salah untuk tugas lo.

**Proposed solution:**
Comparison terstruktur: pricing (input/output per M token), kecepatan (tok/s), benchmark (Terminal-Bench, SWE-Bench, ExploitBench), context window, dan recommended use case — semua dalam satu view.

**Tools or examples:**
- GPT-5.6 Sol: $5/$30 per M tokens, Luna $1/$6, 91.9% Terminal-Bench 2.1 (ultra mode), subagent farming
- Grok 4.5: $2/$6 per M tokens, ~1.5T params, 500K context, #1 Long-Horizon Terminal-Bench
- Claude Fable 5: $10/$50 per M tokens, 95% SWE-Bench Verified, agentic focus. Opus 5 leak (~$5/$25) imminent
- Meta Muse Spark 1.1: open-source, pricing TBD
- Gemini 3.5 Pro (leak): 2M context, "Deep Think" reasoning, launch target July 17
- Kimi K3 (leak): 2-3T params, open-weight expected, cheap
- DeepSeek V4 GA: imminent, "basically free" pricing, open-source

**Structure:**
1. Kenapa Juli 2026 adalah bulan perang harga AI — timeline launch (Grok → Fable 5 → GPT-5.6 → Muse Spark → ?Gemini)
2. Comparison table utama:
   - Model name, company
   - Pricing: input/output per M tokens
   - Context window
   - Speed (tok/s)
   - Key benchmark scores (Terminal-Bench, SWE-Bench)
   - Best for: coding, agent, creative, reasoning, cost-sensitive
3. Analisis per use case:
   - Coding: Grok 4.5 (cheap + #2 FrontierSWE) vs Claude Fable 5 (best SWE-Bench)
   - Agent/long-horizon: Grok 4.5 (#1 on Terminal-Bench) vs GPT-5.6 Sol (subagent orchestration)
   - Cost-sensitive: DeepSeek V4/ Luna vs Grok 4.5
   - Open-source: Muse Spark 1.1 vs Kimi K3 vs DeepSeek V4
4. Hidden costs: subscription traps, rate limits, Fable 5 subscription killed July 19-20
5. Recommendation: "Kalau budget lo $X/bulan, ini kombinasi model optimal"
6. What to watch next: Gemini 3.5 Pro launch July 17, Opus 5 launch July 20+, DeepSeek V4 GA

**Practical output:**
- Comparison table printable/screenshot-ready
- Decision tree: pilih model berdasarkan use case + budget
- Cost calculator: "Berapa biaya 1 juta token output di tiap model"

**Sources:**
- Decrypt: GPT-5.6 Sol launch coverage
- X @TeksCreate, @0xShivashish — Fable 5 pricing + Opus 5 leak
- X @grok — Grok 4.5 announcement
- X @Mr_Salio, @Freyabuilds — Gemini 3.5 Pro leak
- X @MikelEcheve — Kimi K3 accidental leak
- X @MacroCaps — DeepSeek V4 GA + IPO

**Visual opportunities:**
- Bar chart: harga per M tokens (input & output) — visual shock comparison
- Timeline: semua frontier model launch Juli 2026 (Grok → F5 → GPT5.6 → Muse → Gemini → Opus 5?)
- Table comparison (utama — bisa langsung di-screenshot buat konten)
- Decision flowchart: "Tugas lo apa? → Model ini"
- Cost comparison: "Rp berapa buat 1 jam coding agent di tiap model"

---

## ARTICLE IDEA #4

**Title:**
Skill AI Ladder 2026 Indonesia: Dari Prompt Engineer (Rp 5jt/bln) ke AI Founder (Rp 100jt+/bln)

**Promise:**
Lo tau persis posisi skill AI lo sekarang, berapa nilai pasarannya di Indonesia, dan langkah konkret naik ke level berikutnya. Lengkap dengan roadmap belajar + tools + target gaji.

**Target reader:**
- Orang Indonesia yang udah pake ChatGPT tapi pengen monetisasi skill AI.
- Fresh graduate/career switcher yang pengen masuk industri AI.
- Freelancer AI yang bingung naikin rate.
- Siapa aja yang ngerasa "skill AI gue masih cetek" dan mau roadmap jelas.

**Problem:**
Konten "AI will replace you" bikin panik tapi gak ngasih solusi. Di sisi lain, konten "bikin $10K dengan AI" juga gak realistis karena kebanyakan pake USD dan konteks AS. Di Indonesia: gak ada roadmap jelas yang ngasih tau "level X skill → Rp Y gaji → belajar Z." Orang bingung harus belajar apa setelah prompt engineering.

**Proposed solution:**
5-level hierarchy dari pengguna AI dasar sampai AI entrepreneur — masing-masing with:
- Nama level
- Skill yang dikuasai
- Estimasi gaji/earning di Indonesia (IDR)
- Tools yang wajib dikuasai
- Path belajar (1-3 bulan ke level berikutnya)
- Contoh orang Indonesia yang udah di level itu (anonymized case)

**Tools or examples:**
Level 1 — **Prompt Engineer** (Rp 5-10jt/bln)
- Skill: Prompt ChatGPT/Claude, basic knowledge of AI limitations
- Tools: ChatGPT, Claude, Gemini, Perplexity
- Path: Learn RAG basics → Learn API integration

Level 2 — **AI Automation Specialist** (Rp 10-20jt/bln)
- Skill: n8n/Make workflow, API integration, custom GPT/Claude project
- Tools: n8n, Make, API, CustomGPT.ai, Zapier
- Path: Learn MCP → Learn basic coding (Python/JS)

Level 3 — **AI Engineer / Builder** (Rp 20-40jt/bln)
- Skill: Build AI apps, RAG pipeline, agent architecture, MCP server setup
- Tools: Claude Code/Cursor, Supabase, LangChain/LlamaIndex, Vector DB
- Path: Learn deployment → Learn fine-tuning → Learn evaluation

Level 4 — **AI Consultant / Agency Owner** (Rp 30-80jt/bln)
- Skill: Business analysis, solution architecture, team management, client acquisition
- Tools: Same as Level 3 + project management + sales
- Path: Build portfolio → Get first client → Systemize

Level 5 — **AI Founder / Entrepreneur** (Rp 100jt+/bln)
- Skill: Product-market fit, fundraising, team building, distribution
- Tools: Same as Level 4 + fundraising + hiring
- Path: Find niche problem → Build MVP → Find paying users

**Structure:**
1. The problem with current AI salary content (semua pake USD, gak applicable)
2. The 5-level framework — full comparison table
3. Deep dive tiap level (3-5 paragraf):
   - Level 1: Prompt Engineer — realistis untuk starter, jangan overestimate "prompt engineer" sebagai karir
   - Level 2: Automation — sweet spot pertama. Banyak freelance opportunity di Indo
   - Level 3: Builder — barrier masuk lebih tinggi tapi earning jauh di atas
   - Level 4: Consultant/Agency — scaling dari skill ke bisnis
   - Level 5: Founder — high risk, high reward
4. Learning path: dari Level 1 ke Level 3 dalam 6 bulan — jadwal belajar per bulan
5. Resources Indonesia-specific: kursus lokal, komunitas, platform freelance
6. Peringatan: skill inflation (level 1 udah mulai saturated), AI tools berkembang cepat

**Practical output:**
- 5-level hierarchy table (siap screenshot buat konten)
- Roadmap belajar 6 bulan (Level 1→3) — checklist per bulan
- IDR salary ranges untuk tiap level (dengan caveat estimasi berdasarkan signal yang ada)
- Tool mastery checklist per level
- Sumber belajar: mana yang gratis, mana yang berbayar, mana yang worth it

**Sources:**
- Social pattern scan 16 Juli: P1 (Salary Ladder), P3 (AI pay gap PwC), P12 (AI Skills Hierarchy)
- @Akasheth_: prompt engineering → AI startup ladder
- @narenpoy (PwC): AI skills = $18K pay gap, 62% wage premium
- Multiple X posts: AI Engineer $200-350K skills (LLMs, RAG, MLOps, Vector DBs, LangChain)
- Data gaji Indonesia: referensi dari Jobstreet/Glints/Kalibrr untuk AI-related roles (inferred, no exact scan available)

**Visual opportunities:**
- Teks asli: 5-level ladder / pyramid infographic (bisa dijadikan carousel 5 slide)
- Bar chart: perbandingan earning per level
- Ikon per level: robot/gear/building/rocket/moon
- Timeline visual: "6 bulan dari level 1 ke level 3 — apa yang lo pelajari tiap bulan"
- Perbandingan: "Skill AI di AS vs Indonesia — selisih gaji dan kenapa"

---

## REJECTED / SKIPPED

**ChatGPT Work — Tutorial Hands-On:** Signal kuat (GPT-5.6 Sol + ChatGPT Work launch) tapi lebih cocok sebagai long-post atau short-post. Article tentang "cara pake ChatGPT Work" mungkin terlalu dangkal setelah long-post udah dikirim.

**Faceless YouTube AI Pipeline 2026:** Udah banyak banget konten soal ini. YouTube juga crackdown. Signal baru gak cukup substantial buat article baru.

**Hybrid UGC Production Workflow:** Udah masuk sebagai AI MONEY idea dengan breakdown lengkap. Article version bakal redundan.

**World Cup + Crypto Angle:** Final WC confirmed (Argentina vs Spain, Senin). Tapi lebih cocok short-post/shitpost daripada article. Gak ada cukup depth buat article 5-section.

**DTCC Tokenization / Japan Crypto Law:** Keduanya udah ada long-post. Untuk article perlu angle beda — misalnya "Cara trading tokenized stocks dari Indonesia" tapi gak punya cukup sinyal verified buat itu.

---

## DATA ADDED TO content-ideas.jsonl

4 article ideas appended — each with title, promise, target reader, problem, solution, structure, practical output, sources, and visual opportunities.
