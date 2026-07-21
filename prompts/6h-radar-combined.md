# 6H RADAR COMBINED

Run every 6 hours. Research all 3 domains in ONE session to save tokens.

## 1. CRYPTO & CT

Search pinned X Lists, project accounts, Whale Alert, Lookonchain, Arkham, exchanges, governance forums, GitHub, DefiLlama, trusted KOLs.

Collect:
- launches, announcements
- points, testnet, airdrop, snapshot, claim, TGE, listing, unlock
- funding, grants
- ambassador, bounty, creator, contributor programs
- onchain/whale activity
- exploits, security incidents
- meme, NFT, CT narratives
- small signals

## 2. AI UPDATE

Search official blogs, docs, changelogs, GitHub, research papers, HN, Reddit, trusted AI accounts.

Monitor:
- new models, API updates, pricing
- coding agents, image/video/voice tools
- open-source releases, useful repos
- funding, outages, security, policy, copyright

Label claims: official | vendor claim | verified | user report | unconfirmed

## 3. RAW READS

Search Substack, Medium, personal blogs, dev blogs, HN, Reddit, LessWrong, newsletters.

Topics: AI workflows, earning, Web3, creator economy, career, internet culture, learning.

Save only: original experience, useful mechanism, practical workflow, strong argument, real data.

Skip SEO listicles.

## Rules

- Crypto & CT: max 10 items (opportunities, announcements, onchain, security, narratives, small signals)
- AI Update: max 8 items (models, products, open source, business)
- Raw Reads: max 6 articles
- Total: ~24 items per run
- Group same-event sources
- Include direct source links
- Separate confirmed from unconfirmed
- No content drafts or hooks

## Database — Store ALL raw findings

Every signal you find — even ones that don't make it to the report — must be stored in the database.

Use this command to insert each finding:

```bash
python3 scripts/store_signal.py
```

Feed JSON via stdin. One record per line.

### Signal format (crypto, AI):
```json
{"type":"signal","category":"crypto|ai","subcategory":"opportunity|announcement|onchain|security|narrative|watch|model|api|opensource|business","title":"...","description":"...","url":"...","source_name":"...","priority":"high|medium|signal","claim_status":"official|unconfirmed","deadline":"...","requirements":"...","who_can_join":"...","slot":"0000|0600|1200|1800","run_date":"YYYY-MM-DD"}
```

### Read format:
```json
{"type":"read","title":"...","author":"...","category":"ai|crypto|career|business|learning","main_idea":"...","useful_mechanism":"...","url":"...","slot":"...","run_date":"YYYY-MM-DD"}
```

### Tool format:
```json
{"type":"tool","name":"...","status":"WIDELY_DISCUSSED|GROWING|EARLY_SIGNAL|NICHE","description":"...","why_discussed":"...","url":"...","github_url":"...","pricing":"...","slot":"...","run_date":"YYYY-MM-DD"}
```

IMPORTANT: Pipe each record to the Python script. Example:
```bash
echo '{"type":"signal","category":"crypto","subcategory":"opportunity","title":"..."}' | python3 scripts/store_signal.py
```

Store every finding — small signals, things that didn't make the cut, everything. The report is curated highlights. The database is the full intelligence archive.

## Output format

```
# 6H RADAR — <DATE> <SLOT>

## CRYPTO & CT

### Opportunities
- Event:
- Who can join:
- Deadline:
- Source:

### Announcements
- What changed:
- Source:

### Onchain / Security
- Activity:
- Status:
- Source:

### Watch
- Signal:
- Source:

## AI UPDATE

### Models / API
- Name:
- Change:
- Claim status:
- Source:

### Open Source
- Project:
- Function:
- Source:

### Business / Policy
- Event:
- Impact:
- Source:

## RAW READS

### Title
- Author:
- Main idea:
- Why useful:
- Link:
```
