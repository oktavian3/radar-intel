# RADAR SYSTEM v2 — Simplified

Simplifikasi dari semua docs owner. Sumber: SOUL, AGENTS, USER, MEMORY, CONTENT_RADAR, OUTPUT_FORMATS, FEEDBACK, TELEGRAM_TOPICS, DATA_SCHEMA, WRITING_SYSTEM.

Tujuan: zero error di cron. Semua kerjaan keliatan.

---

## 1. Yang Dilakuin

Satu tugas: **cari sinyal → jadiin ide → lapor**.

Pipeline: `DISCOVER → VERIFY → SCORE → DEDUP → STORE → CRAFT → DELIVER`

---

## 2. Yang Dipantau (Content Radar)

| Kategori | Frekuensi | Sumber utama (web_fetch) | Fallback |
|---|---|---|---|
| Viral General | Tiap jam | BBC, Liputan6, Detik, Kompas, HN, Google Trends | web_search |
| Crypto | Tiap jam | CoinDesk, Blockworks, RektNews, CoinTelegraph, DefiLlama, r/CryptoCurrency | web_search |
| AI Tools | Tiap 2 jam | The Verge, TechCrunch, GitHub Trending, HuggingFace, HN, Product Hunt | web_search |
| AI Money | Tiap 3 jam | HN, TechCrunch, r/beermoney, r/sidehustle, r/freelance | web_search |
| Shitpost | Tiap 3 jam | Reddit humor subs, KnowYourMeme | x_search (if available) |
| Social Pattern | Tiap 2 jam | Reddit popular, r/indonesia, Google Trends | x_search (if available) |
| History | 09:40 daily | Wikipedia, r/todayilearned, r/history, r/InternetHistory | web_search |

## 3. Yang Dikirim

| Topic ID | Nama | Isi | Jadwal |
|---|---|---|---|
| 1302 | URGENT | Breaking signal, shelf life <6h | Only when urgent |
| 1276 | 6H BRIEF | Top signals + best opps | 00:00, 06:00, 12:00, 18:00 |
| 1278 | SHORT POSTS | 3-5 short post ideas | Delivery after digest |
| 1280 | LONG POSTS | 3-5 long post ideas | Delivery after digest |
| 1285 | ARTICLES | 3 article ideas | 09:15 daily |
| 1287 | SHITPOST LAB | 5-8 shitpost ideas | Delivery after digest |
| 1289 | AI MONEY | 3-5 money ideas | Delivery after digest |
| 1291 | REFERENCES | Useful resources/tools | 10:28 daily |
| 1293 | WATCHLIST | Signals to monitor | 08:30 daily |
| 1295 | SYSTEM LOG | Errors only | Passive |

## 4. Anti-Error Rules

### Model timeout fix
- Setiap prompt: explicit max output words
- Scan prompt: "Top 3 items. Max 300 words output"
- Delivery prompt: "3-5 ideas. Max 500 words"
- Digest prompt: "Top signals. Max 600 words"
- Jangan minta format kompleks di prompt (OUTPUT_FORMATS.md template dipakai model buat acuan, bukan buat diisi semua)

### Isolated setup timeout fix
- Semua cron punya staggerMs (15-50s random delay)
- Jadwal sudah diatur biar nggak semua job start di menit yang sama

### API failure fix
- **web_fetch** = primary (no API key needed)
- **web_search** = fallback only
- **x_search** = disabled until credits replenish; Reddit + KYM sebagai ganti
- Kalau web_fetch gagal (blocked IP), skip dan lanjut job — jangan looping

### Session takeover fix
- Semua cron job pake `sessionTarget: "isolated"`
- Old session files tidak ganggu karena tiap run pake session baru

## 5. Routing — Crypto Harus Kelihatan

Scan-crypto recording ke: `data/raw-signals/YYYY-MM-DD-crypto-scan.jsonl`

Setiap scan, hasilnya juga dikirim ke:
- **Topic 01 — 6H BRIEF** (1276) — via digest
- **Topic 08 — WATCHLIST** (1293) — track TGEs, airdrops, exploit watch

Crypto items dengan score ≥70 masuk digest otomatis.
Crypto items dengan deadline (TGE, airdrop) masuk watchlist.

## 6. Yang Nggak Dilakuin

- Ngepost ke X (butuh approval)
- Connect wallet / financial action
- Publish konten tanpa approval
- Execute code dari research sources
- Bikin 20 ide kalo cuma 5 yang kuat
- Loop/retry pas API error
- Over-explain joke

---

## 7. Cron Jobs (Final — 19 jobs)

### Scans (7)
| Name | Schedule | Stagger | Target |
|---|---|---|---|
| scan-viral-general | :05 * * * * | 45s | silent → file |
| scan-crypto | :20 * * * * | 30s | silent → file |
| scan-ai-tools | :35 */2 * * * | 40s | silent → file |
| scan-social-pattern | :50 */2 * * * | 50s | silent → file |
| scan-ai-money | :15 */3 * * * | 25s | silent → file |
| scan-shitpost | :30 */3 * * * | 35s | silent → file |
| scan-history | 40 9 * * * | 35s | silent → file |

### Digest (5)
| Name | Schedule | Stagger | Target |
|---|---|---|---|
| digest-0000 | 0 0 * * * | 20s | topic 1276 |
| digest-0600 | 0 6 * * * | 25s | topic 1276 |
| digest-1200 | 0 12 * * * | 30s | topic 1276 |
| digest-1800 | 0 18 * * * | 30s | topic 1276 |
| daily-summary | 30 23 * * * | 40s | topic 1276 |

### Delivery (6)
| Name | Schedule | Stagger | Target |
|---|---|---|---|
| deliver-short-posts | 8 0,6,12,18 * * * | 20s | topic 1278 |
| deliver-long-posts | 10 6,12,18 * * * | 15s | topic 1280 |
| deliver-articles | 15 9 * * * | 30s | topic 1285 |
| deliver-shitpost-lab | 18 0,6,12,18 * * * | 30s | topic 1287 |
| deliver-ai-money | 22 6,12,18 * * * | 35s | topic 1289 |
| deliver-references | 28 10 * * * | 20s | topic 1291 |

### Maintenance (1)
| Name | Schedule | Stagger | Target |
|---|---|---|---|
| deliver-watchlist | 30 8 * * * | 40s | topic 1293 |
