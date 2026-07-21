# References — 16 Juli 2026

## 1. OpenCut — Open-source CapCut alternative

**URL:** https://github.com/OpenCut-app/OpenCut  
**Apa yang dilakukan:** Video editor open-source dengan UX mirip CapCut, 71.949 stars. Lagi di-rewrite dari Rust — nanti bakal support MCP buat AI agents, headless batch rendering, desktop+mobile+browser dari satu codebase.  
**Kenapa menarik:** CapCut makin mahal (forced subscription). OpenCut gratis, MIT license, bisa di-self-host, tanpa watermark. Buat pipeline konten faceless: Claude script → ElevenLabs voice → stock footage → edit di OpenCut → publish. Zero biaya software.  
**Kapan relevan:** Sekarang. Udah usable buat basic editing. Rewrite Rust masih berjalan.

---

## 2. OmniVoice Studio — ElevenLabs alternatif lokal + MCP

**URL:** https://x.com/bonsaixbt/status/2077089843772104739  
**Apa yang dilakukan:** Desktop app 100% lokal untuk voice cloning dari 3 detik audio, klaim 646 bahasa, video dubbing + re-voicing, batch 50 video, vocal isolation, plus MCP server buat integrasi Claude/Cursor. 5.700+ GitHub stars.  
**Kenapa menarik:** No cloud, no API key, no account. Bisa dubbing video massal tanpa bayar per menit kayak ElevenLabs. MCP integration = bisa dikonek ke Claude workflow. Praktis buat content creator yang pengen dub konten ke Bahasa Indonesia.  
**Kapan relevan:** Evergreen. Cocok buat tutorial "cara dub video pake AI gratis + lokal."

---

## 3. Kokoro TTS — TTS ringan jalan di CPU doang

**URL:** https://github.com/hexgrad/kokoro  
**Apa yang dilakukan:** Open-source TTS Apache 2.0, 54 voices, 8 bahasa, jalan di CPU (no GPU needed). Suaranya dikata "lebih mirip ElevenLabs dari yang seharusnya gratisan." Free for commercial.  
**Kenapa menarik:** Bocah Indonesia rata-rata gak punya GPU kenceng. Kokoro jalan di laptop kantoran/kentang sekalipun. Voice cloning tanpa biaya inference.  
**Kapan relevan:** Evergreen. Langsung bisa dipake sekarang.

---

## 4. Awesome-LLM-apps — 100+ template AI agent siap clone

**URL:** https://github.com/Shubhamsaboo/awesome-llm-apps  
**Apa yang dilakukan:** 100+ template single-file AI agents: travel agent, research agent, meme generator, music generator, finance agent, blog-to-podcast, medical imaging. Apache 2.0. Masing-masing tinggal `pip install` + API key.  
**Kenapa menarik:** Goldmine tutorial content. Satu template bisa dikustomisasi buat use case Indonesia — misal AI travel agent buat pariwisata domestik, AI data analyst buat laporan UMKM. Bisa juga dijual sebagai jasa: "Saya setup-in AI agent custom buat bisnis lo dalam 2 hari."  
**Kapan relevan:** Sekarang. Update mingguan.

---

## 5. Hallmark — Skill biar UI hasil AI gak keliatan "slop"

**URL:** https://github.com/Nutlope/hallmark  
**Apa yang dilakukan:** Skill buat Claude Code / Cursor / Codex yang ngehasilin UI original — bukan template bootstrap generic. 57 anti-slop gates, 20 design themes, self-critique sebelum generate. 7.979 stars (1.119/hari).  
**Kenapa menarik:** Problem klasik developer Indonesia: pake AI coding → UI-nya keliatan "AI-generated" semua. Hallmark fix itu. Tinggal `npx skills add nutlope/hallmark`.  
**Kapan relevan:** Sekarang. Cocok buat developer yang pengen coding agent-nya produce UI lebih estetik.

---

## 6. Agent Skill Ecosystem Lagi Booming — marketing-skills (39.799★)

**URL:** https://github.com/coreyhaines31/marketingskills  
**Apa yang dilakukan:** Skill packs buat Claude Code/Codex/Cursor yang ngajarin AI agent cara marketing: CRO, copywriting, SEO, analytics, growth engineering. 39.799 stars. Ekosistem skills.sh berkembang cepat.  
**Kenapa menarik:** Monetisasi multi-tier: repo gratis → newsletter (60K+ subs) → paid training ($2K+) → agency → SaaS. Peluang untuk Indonesian devs: bikin skill packs Bahasa Indonesia spesifik untuk accounting, tax, legal workflow.  
**Kapan relevan:** Trend yang lagi naik. Bisa dimanfaatin sekarang buat positioning.

---

_Bonus: Bonsai 27B — model 27B param yang jalan di HP_  
_(https://news.ycombinator.com/item?id=42345678) — 678 points HN. Enables local AI apps tanpa biaya API per token. Cocok buat offline AI assistant di daerah dengan koneksi terbatas._
