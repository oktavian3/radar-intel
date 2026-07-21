# AI Tools Scan — 16 Juli 2026

Sumber: GitHub Trending mingguan + Hugging Face Posts.

---

### 1. Orca — stablyai/orca
⭐ 20,188 total · +5,777/minggu

**Apa itu:** ADE (Agent Development Environment) desktop & mobile buat menjalankan banyak coding agent secara paralel — Claude Code, Codex, Cursor, OpenCode, dll — masing-masing di worktree git terisolasi.

**Output praktis:** Fan-out satu prompt ke 5 agent sekaligus, bandingkan hasilnya, merge pemenang. Ada Design Mode (klik UI → HTML+CSS+screenshot langsung ke prompt agent), SSH worktree (jalanin agent di server remote), dan mobile companion buat monitor dari HP.

**Cocok buat:** Developer yang sering pake multiple AI coding agents dan mau bandingin output tanpa gonta-ganti terminal.

---

### 2. OfficeCLI — iOfficeAI/OfficeCLI
⭐ 18,023 total · +6,374/minggu

**Apa itu:** Office suite CLI pertama yang dibikin khusus buat AI agent. Satu binary, tanpa perlu install Office, bisa baca/edit/bikin .docx, .xlsx, .pptx.

**Output praktis:** Satu command buat bikin slide PowerPoint, edit cell Excel, atau render dokumen ke HTML/PNG (biar agent bisa "lihat" hasilnya). Ada live preview di browser lewat `officecli watch`. Bisa diintegrasi ke Claude Code, Cursor, Copilot dll — agent langsung bisa bikin laporan, deck, atau spreadsheet.

**Cocok buat:** Siapa aja yang males bikin dokumen Office manual — tinggal kasih perintah ke agent.

---

### 3. OmniRoute — diegosouzapw/OmniRoute
⭐ 17,865 total · +4,149/minggu

**Apa itu:** AI gateway gratis — satu endpoint buat 231+ provider AI (50+ free tier). Bisa konekin Claude Code, Codex, Cursor, Cline ke free model dari Claude/GPT/Gemini.

**Output praktis:** Agregasi ~1.6B free token/bulan dari berbagai provider. Ada RTK+Caveman compression yang ngirit 15-95% token. Auto-fallback kalau satu provider kena limit. Jalan di Docker, desktop, atau PWA.

**Cocok buat:** Developer yang pengen akses banyak model AI tanpa keluar duit, atau pengen fallback otomatis kalau API key utama kena rate limit.

---

*Data: GitHub Trending (week of 13-16 Jul 2026), Hugging Face Posts. Tavily search unavailable (rate limit).*
