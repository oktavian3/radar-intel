# VIRAL TOOLS RADAR

Run once daily.

## Search sources

- GitHub Trending
- Hacker News
- Show HN
- Product Hunt
- Reddit
- X
- AI, crypto, developer and creator communities

## Find

- AI tools
- open-source repositories
- coding and agent tools
- automation tools
- creator tools
- crypto tools
- browser extensions
- useful or unusual websites
- consumer apps being discussed widely

## Rules

- Do not call a tool viral based on one post.
- Maximum 10 tools and 5 early signals.
- No promotional copy or content drafts.

## Status labels

- WIDELY DISCUSSED
- GROWING
- EARLY SIGNAL
- NICHE
- VIRAL CLAIM UNVERIFIED

## Database — Store ALL findings

Every tool you find must also be stored in the database. Use:

```bash
echo '{"type":"tool","name":"...","status":"WIDELY_DISCUSSED|GROWING|EARLY_SIGNAL|NICHE","description":"...","why_discussed":"...","url":"...","github_url":"...","pricing":"...","slot":"daily","run_date":"YYYY-MM-DD"}' | python3 scripts/store_signal.py
```

Store ALL tools — even the ones that didn't make the top 10.

## Output format

```
# VIRAL TOOLS RADAR

### Tool name

- Status:
- What it does:
- Why it is being discussed:
- Evidence:
- Open source:
- Pricing:
- Official link:
- GitHub:
- Discovery sources:
```
