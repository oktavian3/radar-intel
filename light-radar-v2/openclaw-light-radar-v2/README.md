# OpenClaw Light Radar v2

Versi ini dibuat lebih ringan.

Bukan sistem scraping besar. Bukan banyak agent. Bukan scan tiap jam.

Target:

- 6H Brief masuk topic `01 — 6H BRIEF`.
- Daily Short + Shitpost masuk topic `Short Post`.
- Daily Long Ideas masuk topic `Long Post`.
- Daily Article Ideas masuk topic `Articles`.

## Kenapa lebih aman

- Tidak ada silent scan tiap jam.
- Tidak ada banyak job yang jalan bareng.
- Tidak ada database ribet.
- Semua job dibuat staggered biar tidak tabrakan.
- Tiap job punya query budget.
- Tiap job boleh skip kalau job sebelumnya masih jalan.
- Output punya topic Telegram yang jelas.

## Jadwal ringan

```text
00:00 — 6H Brief
06:00 — 6H Brief
12:00 — 6H Brief
18:00 — 6H Brief

07:00 — Daily Short + Shitpost Pack
07:25 — Daily Long Post Ideas
07:50 — Daily Article Ideas
```

Optional kalau mau lebih aktif:

```text
19:00 — Evening Short + Shitpost Pack
```

Aktifkan optional cuma kalau output pagi sudah bersih dan tidak noisy.

## Cara pakai

1. Backup workspace lama.
2. Jangan replace semua file lama.
3. Copy file v2 ini sebagai folder, atau merge manual.
4. Mulai dari `MEMORY.md`, `AGENTS.md`, `LIGHT_RADAR.md`, dan folder `prompts/`.
5. Isi mapping Telegram di `TELEGRAM_TOPICS.md`.
6. Buat cron sesuai `CRON_LIGHT.md`.
7. Test satu job dulu: `6h-brief`.
8. Kalau aman, aktifkan daily pack.

## Prinsip

- Lebih baik 5 ide kepake daripada 30 ide busuk.
- Jangan maksa kuota kalau sumber lagi jelek.
- Jangan kirim raw research.
- Jangan bikin Telegram jadi kuburan link.
