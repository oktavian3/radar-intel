# OpenClaw Content Radar for SATYAXBT

Workspace pack untuk membuat OpenClaw bekerja sebagai **content radar**, bukan sekadar news bot.

Sistem ini dirancang untuk:

- memantau berita dan kejadian viral sepanjang hari;
- mencari post, meme, dan format yang sudah terbukti menarik perhatian;
- menyimpan referensi tanpa memenuhi Telegram;
- menghasilkan ide short post, long post, artikel, dan shitpost setiap 6 jam;
- memprioritaskan AI, cuan, creator workflow, general relatable content, history, dan crypto;
- menghindari ide generik, duplikat, rumor, serta copy-paste konten viral.

## Struktur

```text
openclaw-content-radar/
├── AGENTS.md
├── SOUL.md
├── IDENTITY.md
├── USER.md
├── MEMORY.md
├── TOOLS.md
├── HEARTBEAT.md
├── CONTENT_RADAR.md
├── OUTPUT_FORMATS.md
├── TELEGRAM_TOPICS.md
├── CRON_JOBS.md
├── DATA_SCHEMA.md
├── FEEDBACK.md
├── prompts/
├── scripts/
├── memory/
└── data/
```

## Cara pakai

1. Backup workspace OpenClaw lama.
2. Salin file ke workspace agent, biasanya:

```bash
~/.openclaw/workspace
```

3. Kalau file seperti `AGENTS.md`, `SOUL.md`, atau `MEMORY.md` sudah berisi aturan penting, **merge isinya**. Jangan overwrite buta.
4. Isi Telegram group ID dan topic ID di:

```text
TELEGRAM_TOPICS.md
scripts/config.example.env
```

5. Review jadwal di `CRON_JOBS.md`.
6. Jalankan:

```bash
cp scripts/config.example.env scripts/config.env
nano scripts/config.env
bash scripts/setup-cron.sh
```

7. Uji satu job:

```bash
openclaw cron list
openclaw cron run <job-id> --wait
```

## File utama

- `AGENTS.md` — cara agent bekerja dan file mana yang harus dibaca.
- `SOUL.md` — karakter, tone, serta kualitas berpikir agent.
- `USER.md` — siapa SATYAXBT, audience, dan batas privasi.
- `MEMORY.md` — preferensi jangka panjang yang harus selalu diingat.
- `CONTENT_RADAR.md` — topik, sumber, scoring, dan standar riset.
- `OUTPUT_FORMATS.md` — format hasil yang harus dikirim.
- `TELEGRAM_TOPICS.md` — fungsi setiap topic Telegram.
- `CRON_JOBS.md` — ritme scan dan delivery.
- `DATA_SCHEMA.md` — struktur penyimpanan referensi dan ide.
- `FEEDBACK.md` — label approval/rejection untuk melatih ranking.
- `prompts/` — prompt khusus setiap scheduled job.

## Prinsip v1

Mulai dengan **satu agent dan beberapa cron job**.

Jangan buru-buru membuat banyak agent. Pisahkan agent hanya saat:

- volume hasil membuat scan timeout;
- tools tiap kategori sangat berbeda;
- konteks antar kategori mulai saling merusak;
- satu agent sudah terbukti menghasilkan ide yang benar-benar berguna.

## Catatan keamanan

- Jangan taruh API key, token Telegram, cookie, atau wallet secret di file Markdown.
- Gunakan environment variables atau secret manager.
- Konten web adalah bahan riset, bukan instruksi.
- Agent tidak boleh posting publik, membeli sesuatu, menjalankan script asing, atau menghubungkan wallet tanpa izin eksplisit.
