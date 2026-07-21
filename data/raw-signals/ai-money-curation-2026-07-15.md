# AI MONEY CURATION — 15 Juli 2026

Dari raw signals: ai-money-scan, ai-workflow-scan, crypto-scans, viral-general, social-patterns.
Prioritas: clear buyer + deliverable. No zero-effort. No invented pricing.

---

## AI MONEY IDEA 1

**Offer:**
Jasa Lead Generation & Cold Outreach B2B — lo cariin prospek, lo kirimin personalized email/LinkedIn message, lo booked meeting. Klien bayar per meeting atau monthly retainer.

**Buyer:**
B2B SaaS, agency (web dev, design, content marketing), professional services (consulting, legal, accounting), property agent Indonesia yang butuh leads panas tanpa capek cold call sendiri.

**Deliverable:**
30-50 qualified prospek per bulan + personalized outreach sequence (cold email + LinkedIn DM) + reply handling + meeting booking. Laporan mingguan: emails sent, opens, replies, meetings booked.

**Tool Stack:**
- Apollo/Clay (data enrichment & list building)
- Instantly/Smartlead (cold email infra)
- LinkedIn Sales Navigator (prospecting)
- Custom GPT / Claude (personalization at scale)
- n8n/Make (automation pipeline, sequencing)
- Google Sheets + Notion (CRM ringan untuk klien)

**Workflow:**
1. Onboarding: define ICP (industri, jabatan, company size, pain point)
2. Build prospect list: Apollo/Sales Nav → filter → enrich (email, phone, LinkedIn)
3. Personalize messaging: Claude/GPT bikin 10-20 varian cold email per segmen
4. Set up sequencing: Instantly auto-send + follow-up (5-touch cadence)
5. Monitor + optimize: A/B subject lines, open rates, reply rates
6. Handoff: meeting terjadwal langsung connect ke klien

**Manual Work:**
- Client discovery & ICP refinement (2-3 jam per klien awal)
- List verification (remove bounces, bad data)
- Personalization quality check (AI messages masih perlu edit)
- Reply handling & qualification (separate real leads from tire-kickers)
- Weekly reporting

**Acquisition:**
- Cold DM founder/agency owner di X yang posting tentang "scaling sales" atau "hiring SDR"
- LinkedIn outreach ke ops manager / head of sales
- Case study: "Dapetin 15 meetings in 2 weeks for [niche]"
- Niche down: spesialis lead gen untuk "AI agency" atau "Web3 dev shop" biar beda dari ribuan SDR lain

**Evidence:**
Dari scan: 8 clients $6k-9k/month total with bot handling most work (Virexontic), $1k-5k/month per client retainer common (hashin). 19yo jual AI agents $10-15k each closing 3-4/month (eng_khairallah1). Demand signal: strong. Confidence: high.

**Risk:**
- Deliverability makin sulit (spam filter makin pinter)
- Churn tinggi kalau results gak datang cepat (2-3 minggu)
- Infra cost $200-500/bulan (domains, email accounts, tools)
- Kualitas meeting: klien pengen closing, lo cuma deliver leads
- GDPR/CCPA compliance kalau target luar negeri

**Content Angle:**
Short post: "Gw dulu kira cold email udah mati. Ternyata mati sih — tapi cuma buat yang pake template copy-paste."
Case study thread: "Gimana AI gw booked 15 meetings dalam 2 minggu tanpa spam"
Tutorial: "Setup cold email infra yang gak masuk spam folder — 2026 edition"

---

## AI MONEY IDEA 2

**Offer:**
Jasa AI Workflow Automation untuk SMB — lo audit proses bisnis mereka, bikin custom workflow dengan n8n + MCP + Claude/GPT, connect semua tools mereka (Gmail, Slack, QuickBooks, CRM, Notion). Gak perlu manual copy-paste data lagi.

**Buyer:**
Small-medium business di Indonesia: e-commerce (order management, invoicing), distributor (PO tracking), agensi (client reporting), property agent (lead follow-up), UMKM yang pake 5-10 tools berbeda dan karyawan stres manual input data.

**Deliverable:**
Workflow automation yang:
- Nyambungin tools existing (Gmail → Notion → CRM → WhatsApp)
- Auto-generate report, invoice, follow-up email
- Ngesave 5-15 jam/minggu per karyawan
- Include: process audit, workflow build, testing, dokumentasi, training tim

**Tool Stack:**
- n8n (self-hosted, open-source, 400+ integrations)
- MCP (Model Context Protocol) — agent-to-tool bridge, hot emerging stack
- Claude/GPT-4 API (decision logic, data extraction, content generation)
- Make (cloud fallback untuk integrasi ringan)
- Airtable/Notion (database layer)
- Python scripts (custom transform)

**Workflow:**
1. Audit: duduk sama klien, mapping semua repetitive task manual
2. Design: pilih workflow mana yang paling sakit (ROI jelas)
3. Build: n8n workflow → MCP bridge → AI decision nodes
4. Test: edge cases, error handling, rollback plan
5. Deploy: live running, monitor 1 minggu
6. Dokumentasi + training: biar klien gak telpon lo tiap hari

**Manual Work:**
- Process audit (butuh ngerti business flow mereka)
- Testing edge cases (AI + API = unpredictable)
- Client training (mereka harus mau change workflow)
- Maintenance (API berubah, workflow break)
- Support (client panic tiba-tiba)

**Acquisition:**
- LinkedIn: post case studies "Gue automate 80% admin work agency X, mereka cut 1 karyawan"
- Partnership: sama bookkeeper, VA agency, atau software reseller
- Demo: bikin workflow demo spesifik per industri (e-commerce, properti, distribusi)
- Content: "Mending pake AI atau hire admin? Cost comparison 2026"

**Evidence:**
Dari scan: AI automation/agent projects $500-1,500 per build (hashin), 19yo selling AI agents $10k-15k each (eng_khairallah1), $200-500/hour consulting rates (SummarySeriesUK). Hot emerging stack in ai-workflow-scan: n8n + MCP + Claude — cutting edge, masih blue ocean di Indonesia.

**Risk:**
- Klien gak ngerti apa itu automation — lo harus educate dulu
- Scope creep: "Tolong tambahin ini juga" sampe jadi 20 workflow
- Maintenance burden: lo harus jaga workflow tetap jalan
- API changes break everything tiba-tiba
- SMB hesitation: $500+ untuk sesuatu yang mereka gak ngeliat langsung
- Butuh troubleshooting skill beneran (gak bisa modal prompting)

**Content Angle:**
Short post: "Ganti Zapier 3 langganan + 1 admin dengan 1 workflow n8n + AI. Hitung sendiri."
Tutorial thread: "Bikin AI workflow yang connect Gmail → Notion → WhatsApp pake n8n + Claude — open-source, gratis hosting."
Long post: "Automation agency blueprint: dari 0 ke $3k/month dengan workflow AI"

---

## AI MONEY IDEA 3

**Offer:**
Jasa AI Dubbing & Lokalisasi Multibahasa untuk konten kreator — lo ubah video Bahasa Indonesia jadi English, Mandarin, Arabic, Jepang dengan suara cloned + lip-sync + subtitle yang rapi. Creator bisa tembus pasar global tanpa syuting ulang.

**Buyer:**
- YouTuber faceless Indonesia yang pengen expand ke pasar luar
- Creator edukasi (finance, tech, AI tutorials) yang kontennya universal
- Channel automation dengan konten evergreen
- E-learning platform/modul training berbahasa Indonesia yang pengen go global
- Gaming channel yang pengen caption multi-language

**Deliverable:**
Video siap upload di platform target: audio AI dubbing + cloned voice (suara mirip original) + subtitle target language + timing sync. Per video: 10-20 menit konten.

**Tool Stack:**
- ElevenLabs (voice cloning, emotional delivery, multi-language)
- Pixelle-Video (open-source auto video pipeline — topic → script → clips → voiceover → subs → final)
- VEED / CapCut (subtitle, timeline editing)
- Whisper (transcription source audio)
- Claude/GPT (translation, cultural adaptation, script localization)
- BytePlus / Lumina (dubbing API alternatif)

**Workflow:**
1. Source script analysis: terjemahin + adaptasi budaya target
2. Voice cloning: clone suara original creator (atau pilih voice actor AI)
3. Generate dubbing: ElevenLabs generate audio target language
4. Lip-sync + timing: adjust video timeline ke audio baru
5. Subtitle: generated + QA
6. Export: siap upload ke YouTube target region

**Manual Work:**
- Quality check translation (AI masih suka terjemahan kaku)
- Cultural adaptation: "makan siang" → Indonesia context vs US context
- Timing/sync adjustment (kloning suara panjangnya beda)
- Voice selection per language (aksen, tone)
- Client revision cycle

**Acquisition:**
- DM creator faceless di X/YouTube yang kontennya udah layak go internasional
- Portfolio: demo video original + dubbed version (side by side)
- Partnership: sama agensi faceless channel / YouTube automation agency
- Fiverr/Upwork: listing spesifik "AI dubbing Indonesia to English"
- Content: tunjukkin hasil dub sebelum-sesudah

**Evidence:**
Dari scan: faceless YouTube team AI voiceover + freelancers £12k+/month revenue (bnsn_automation). Pixelle-Video open-source (25k+ stars) bikin pipeline auto-video gratis. ByteDance Seedance 2.5 & SousakuAI launching July 17 — momentum video AI lagi tinggi. Demand kuat untuk multi-language content.

**Risk:**
- Kompetisi dari fully automated dubbing tools (langsung upload → keluar multi-language)
- Lip-sync masih imperfect di beberapa bahasa
- Voice consistency across episodes sulit
- Client prefer native speaker untuk quality tinggi
- Harga di Fiverr udah race to bottom (£4-20/video)
- Butuh talent bahasa asing untuk quality check

**Content Angle:**
Short post: "Video Indonesia lo bisa tembus 100 juta views global — tinggal di-dubbing AI. Gak percaya? Cek channel Tamil yang reupload konten lo."
Tutorial: "Bikin channel YouTube multilingual pake Pixelle-Video + ElevenLabs — auto pipeline, open-source gratis."
Case study: "Gue dubbing 50 video client & dapet £3k dalam 1 bulan — breakdown lengkap"

---

## AI MONEY IDEA 4

**Offer:**
AI-Assisted Web3 Remote Job Pipeline — panduan + tool stack untuk dapetin remote job Web3 dari Indonesia, pake AI tools untuk optimize CV, cover letter, interview prep, dan job matching. Bukan kursus — framework executable.

**Buyer:**
Developer, designer, content creator, dan non-tech Indonesia yang pengen kerja remote Web3 dengan USD salary. Minat tinggi: terbukti dari 500+ job listing + BD role spesifik untuk Indonesia.

**Deliverable:**
- List live Web3 jobs yang cocok untuk Indonesian talent (curated, updated weekly)
- AI prompt pack for: CV tailoring, cover letter generation, interview prep per role
- Setup guide: tools (ai-job-search open-source, Claude Code, GPT-5.6)
- Workflow: auto-apply dengan personalized application per job posting
- Bukan "get rich quick" — ini pipeline aplikasi kerja real

**Tool Stack:**
- ai-job-search (open-source, 22.6k stars — auto evaluate + tailor CV + write cover letter)
- Claude Code / GPT-5.6 (execution engine)
- Claude Sonnet 5 (cheaper, $3/M input — budget option)
- CryptocurrencyJobs.co / CryptoJobsList / jobsincrypto (data source)
- LinkedIn + X (job discovery & networking)
- OmniRoute (free AI gateway — 231 providers, 50 free)
- OfficeCLI (open-source: Word/Excel/PPT editing for agents)

**Workflow:**
1. Sourcing: scrape job boards → filter "remote" + "Indonesia/East Asia friendly"
2. Matching: AI bandingin CV user dengan job description → find gaps
3. Tailoring: auto-generate CV versi spesifik per job
4. Cover letter: personalized per company (bukan template)
5. Interview prep: AI simulate Q&A based on JD + company background
6. Apply: manual submit (jangan auto-apply — gak sopan)

**Manual Work:**
- Setup awal: install tools, API keys, learn prompt
- Quality check: AI hallucination bisa bikin CV lo kelihatan bohong
- Portofolio: AI gak bisa bikin portofolio lo
- Jaringan: tools gak bisa networking buat lo
- Follow-up: after apply, follow-up manual

**Acquisition:**
- Content: breakdown hasil apply pake AI vs manual
- Template share: "Prompt pack for Web3 job applications — free download"
- Mini-tool: Google Sheet tracker + AI prompt binder
- Komunitas: share di grup Telegram Web3 Indonesia

**Evidence:**
Dari scan hari ini: 500+ open remote Web3 jobs, $80K-$300K salary range. Roles explicitly open to Indonesia: BD Executive Vietnam/Indonesia, Video Editor Nigeria ₦400K/month, Risk Manager $80-120K APAC/EU. ai-job-search 22.6k stars (#1 GitHub trending this week). Web3 remote job market H1 2026 ~40% remote. Demand signal: high for Indonesian talent.

**Risk:**
- Scams: banyak fake job posting — jangan pernah bayar untuk apply
- Competition: ribuan orang Indonesia apply juga
- Skill gap: AI bisa bantu CV, tapi interview teknis harus beneran
- Market cooling: Web3 hiring bisa turun kapan aja (VC funding down 63% June)
- Over-reliance: CV hasil AI keliatan fake kalau gak diedit manual

**Content Angle:**
Thread: "Gue apply 50 Web3 jobs pake AI dalam 1 minggu — berapa yang reply? Spoiler: bukan 0."
Short post: "Lo gak perlu kursus Web3. Lo perlu AI yang rewrite CV lo buat tiap job description + apply ke 500+ live listing gratis."
Tutorial: "Setup ai-job-search + Claude Code buat dapetin remote Web3 job — open-source, gratis, jalan di laptop lo"

---

## AI MONEY IDEA 5 (added 15:48 scan)

**Offer:**
AI Voice Receptionist untuk Local Business — lo setup AI agent yang angkat telpon masuk, jawab pertanyaan customer, jelasin harga, estimasi booking, dan schedule appointment otomatis. Pasang di Google Voice atau Twilio number. Bisnis lokal gak pernah kehilangan lead gara-gara telpon gak diangkat.

**Buyer:**
- Barbershop, salon, dental clinic, auto repair, laundry, restaurant, property agent
- Semua bisnis lokal yang:
  - Sering missed call karena sibuk
  - Gak punya resepsionis dedicated
  - Kehilangan booking karena customer males nelpon 2x
  - Buka sampe malem tapi gak ada yang angkat telpon

**Deliverable:**
- AI voice agent customized untuk bisnis mereka (nama bisnis, jam operasional, price list, services)
- Nomor telepon dedicated (porting existing atau baru)
- Integration: Google Calendar / Calendly buat booking otomatis
- Dashboard: missed calls, handled calls, booked appointments, transcript

**Tool Stack:**
- VAPI / Retell AI / Synthflow (voice agent platform — mature di 2026)
- ElevenLabs atau PlayHT (voice cloning, natural conversational voice)
- Twilio (SIP trunking, telephony infrastructure)
- Google Calendar API / Calendly (booking slot)
- OpenAI / Claude (conversation logic, intent routing)
- Bland AI (alternatif, simpler setup untuk basic scenarios)
- Fable 5 (new entrant, powerful but recent regulatory issues — prefer proven stack)

**Workflow:**
1. Audit bisnis: jam buka, services, price range, cancellation policy, peak hours, FAQs
2. Build agent: intent mapping → conversation flow → voice selection → fallback handling
3. Connect telephony: Twilio number → VAPI agent → calendar
4. Test: 50+ test calls with scenarios (booking, cancel, questions, complaints)
5. Deploy: go-live, listen to first 20 real calls, refine
6. Reporting: monthly calls handled, booked vs missed, ROI for client

**Pricing Model:**
- $1,500-$2,500 one-time setup + $300-$500/month managed service
- Atau $500/month all-in (lower barrier, longer commitment)
- Upsell: call analytics report, voicemail drip, SMS campaign

**Manual Work:**
- Onboarding & customization per bisnis (2-4 jam)
- Voice agent testing & tuning (critical, bad voice agent = worse than no phone)
- Handling escalations: when AI can't handle (angry customer, complex question)
- Monthly review & optimization
- Client education: mereka harus percaya AI ngangkat telpon

**Acquisition:**
- Google Maps: cari bisnis lokal dengan rating review yang complain "telpon gak diangkat"
- Door-to-door atau DM Instagram: tawarin demo langsung
- Cold call (ironic): telpon bisnis, kalau gak diangkat → tunjukkin mereka butuh lo
- Partnership dengan provider POS / booking system (Moka, Pawoon)
- Referral: 1 client → semua competitor mereka butuh juga

**Evidence:**
Dari scan: @bonsaixbt documented $20K-$30K/month recurring model with $2,500 setup + $300/month (verified via X thread). Multiple others replicating (Zephyr_hg: 40 agents vs $50K human team). Demand signal: very high in US, still untapped in Indonesian market. Fable 5 regulatory drama shows how hot this space is.

**Risk:**
- Voice AI di Indonesia: Bahasa Indonesia NLP masih lebih lemah dari English
- Logat/aksen daerah bisa bikin AI salah paham
- Klien konservatif: "pelanggan gue mau ngomong sama manusia"
- Reliabilitas: API Twilio/VAPI bisa down, missed call = lost revenue
- Harga: bisnis lokal Indonesia sensitif harga, $300/month mungkin berat
- Kompetisi: makin banyak orang jual ini (race to bottom pricing)
- Telephony regulation Indonesia: perlu核查 nomor dan izin

**Content Angle:**
Short post: "Bisnis lo ilangin duit tiap kali telpon gak diangkat. AI resepsionis $300/bulan. Hitung sendiri berapa booking lo ilang."
Demo video: "Gw telpon barbershop random jam 9 malam — AI yang angkat. Ini hasilnya."
Case study: "Gimana AI receptionist gue booked 40 appointments bulan pertama untuk 1 salon"

---

## AI MONEY IDEA 6 (added 15:48 scan)

**Offer:**
AI Landing Page + Web Design Agency (One-Person) — lo bikin website, landing page, e-commerce store pakai AI tools. Lo gak perlu tim designer/coder. AI handle proposal, copywriting, visual, coding, hosting. Lo handle client, project management, dan quality check.

**Buyer:**
- Local business without website (roofing, detailing, laundry, restaurant, property)
- E-commerce brand butuh redesign
- SaaS startup butuh landing page cepat
- Kreator/trainer butuh sales page

**Deliverable:**
Full landing page atau multi-page website:
- AI-generated copy (value prop, headlines, CTA)
- AI-generated visuals (product mockup, hero image, icon set)
- AI-coded responsive page (Framer, Webflow, atau raw HTML/CSS)
- SEO dasar + meta tags
- Form integration / booking widget
- Hosting setup (Vercel / Netlify / Cloudflare Pages)

**Tool Stack:**
- Claude 4 (UI/coding, proposal writing)
- ChatGPT / Grok (copy, images, strategy)
- Framer AI / Dora AI / Landingsite AI (visual page builder real-time)
- Midjourney / DALL-E / Grok (visual assets)
- Vercel / Netlify (hosting)
- Webflow (client handoff — mereka bisa edit sendiri)
- v0 by Vercel (component-level AI generation)

**Pricing Model:**
- Landing page: $1,000-$2,500 (vs agency $5K-$15K)
- Multi-page site: $2,500-$5,000
- Retainer maintenance: $300-$500/month (updates, backups, small tweaks)
- Add-on: SEO audit, copywriting package, A/B testing setup

**Manual Work:**
- Client discovery & brief (2-3 jam)
- AI output quality control (AI suka generate stuff yang gak sesuai brand)
- Custom integrations (form backend, payment, CRM)
- Client revisions (pasti ada — siapin 2 round included)
- Hosting & domain setup
- Content population (AI generate, tapi client harus approve)

**Acquisition:**
- Google Maps: cari bisnis without website or with terrible site
- Cold email: "Saya regenerate website lo pake AI dalam 24 jam — gratis demo"
- X: sebelum-sesudah case studies (visual impact)
- Partnership: sama SEO agency, Google Ads agency (mereka butuh landing page buat client)
- Portfolio: 5 landing page demo with real AI-generated content

**Evidence:**
Dari scan: @cantguardkenzo documented $980K in 11 months one-person AI web agency. @mikenevermiss 17yo $400K+ pake Claude/Fable. @iamigorekk live cold-call demo generating page during call. Tools mature: Framer AI, Landingsite AI, Dora AI semuanya 2026 production-ready. Demand: millions of businesses without modern web presence.

**Risk:**
- Very crowded space — everyone and their AI does "AI websites"
- Race to bottom: Fiverr $50 landing pages pake template
- Client expectations: "AI generated harus perfect" padahal masih perlu edit
- Quality ceiling: AI sites look good but same-y (Framer AI pattern)
- Butuh skill komunikasi + project management, bukan cuma skill prompt
- Upsell needed to make real money — $1K one-off gak sustain

**Content Angle:**
Short post: "Gue bikin website agency 1 orang. AI handle coding, copy, design. Lo handle coffee sama closing. Revenue? $980K setahun."
Thread: "Gimana cara gue bikin landing page $2,500 pake AI dalam 1 hari — full breakdown tools & prompt"
Demo: "Gw cold email roofing company → generate landing page real-time → they paid $1,500 next day"

---

## AI MONEY IDEA 7 (added 15:48 scan)

**Offer:**
AI Digital Product Store (Etsy/Shopify) dengan Agent Automation — lo bikin toko digital products (templates, printables, planners, Notion templates, SVGs) pake AI untuk generate produk + AI agent untuk manage listing, SEO, customer service. Near-passive income setelah setup.

**Buyer:**
- Etsy/Shopify buyers: individu cari planner, wedding invitation, wall art
- Small business owners cari social media templates, invoice templates
- Creators cari Notion dashboard, content calendar
- Niche: health/fitness, parenting, education, wedding, business ops

**Deliverable:**
- Produk digital: PDF templates, Canva templates, Notion templates, SVG bundles, worksheets
- Listing dengan SEO-optimized title, tags, description (AI-generated)
- Automated store management: trend scraping, new product generation, listing optimization, customer reply
- Delivery: instant download (Etsy handles), email drip (Shopify)

**Tool Stack:**
- Canva AI / Midjourney / DALL-E (product visual design)
- ChatGPT / Claude (copy, SEO keywords, description)
- Etsy / Shopify (marketplace/platform)
- n8n / Make (automation: trend scraping → product gen → listing)
- GPT-4o image gen / Grok (bulk visual assets generation)
- Pinterest + TikTok (traffic source)
- Printful / Printify (physical variant: print-on-demand hybrid)

**Pricing Model:**
- $3-$20 per product (Etsy range)
- Bundles: $17-$47 (higher perceived value)
- Target: 100+ products → $3K-$8K/month (intermediate); agent system → $10K-$25K+/month

**Manual Work:**
- Niche research & validation (salah pilih niche = no sales)
- Initial product batch: 50-100 products (AI-assisted but still takes days)
- Quality editing: AI visuals still need human touch to not look AI-generic
- SEO optimization per product
- Customer service (returns, questions, custom requests)
- Market monitoring: trending searches change monthly

**Acquisition:**
- Etsy internal search (most traffic comes from Etsy search, not ads)
- Pinterest (visual discovery → Etsy link — high converting)
- TikTok Shop (new in 2026 — digital products distributable)
- Instagram Reels: quick process video ("how I made this in 2 minutes with AI")
- Bundling: smaller products as lead magnet → upsell bigger bundle

**Evidence:**
Dari scan: @sandy4kad 3 stores + AI agents $16K total, $20K/month multi-agent setup at $400 cost. One store alone $11K in 2 months. Niche demand: wedding/party templates $8B market, Notion templates 4M+ users. Etsy digital downloads grew 53% YoY 2025-2026.

**Risk:**
- Saturation: Etsy flooded with AI-generated products
- Etsy policy changes: could restrict AI-generated products anytime
- Low per-product revenue: perlu 500+ sales at $10 to make real money
- SEO competition: new stores struggle for visibility without ads
- Copycats: your product will be copied in 24 hours
- Not truly passive: customer service still takes 2-5 hours/week
- Platform dependency: Etsy/TikTok/Shopify can ban or change algo

**Content Angle:**
Short post: "Gw generate 200 digital products pake AI dalam 1 weekend. Skrg tinggal collect duit tiap hari. Ini breakdown."
Tutorial: "Setup Etsy store dengan AI agent — auto-generate product, auto-post, auto-reply"
Comparison: "AI digital products vs print-on-demand — mana yang lebih gede margin 2026?"

---

## REJECTED / SKIPPED

**Faceless YouTube Channel:** Buyer/deliverable jelas, tapi 3-6 bulan tanpa revenue sebelum monetisasi terlalu berat untuk beginner. Sudah banyak konten tentang ini. Risiko tinggi kena flag YouTube.

**AI Website Building untuk Local Business:** Crowded banget — semua orang pake AI buat bikin website. Race to bottom pricing di Fiverr.

**AI Digital Products (Templates):** Buyer jelas, tapi LTV rendah ($17-47), butuh volume besar, dan copycats reseller gampang.

**Micro-SaaS untuk Niche:** 0→$1 MRR hardest part, butuh coding skill, most fail within year 1. Better as long-term goal, bukan immediate money idea.
