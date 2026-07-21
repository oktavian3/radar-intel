# Daily Content Briefing Workflow

## What It Does
3 automated briefings delivered to your Telegram daily:
- **AI Brief** (07:00) - AI news, tools, model updates
- **Tech Brief** (08:30) - Gadgets, hardware, chip news  
- **Web3 Brief** (09:30) - Crypto, DeFi, L2 updates

Each briefing includes:
- Headline (1 line)
- Why it matters (1 sentence)
- Content angle for X post (hook suggestion)
- Source URL

## Files
- `briefing.js` - Main script that spawns agent sub-sessions
- `crontab.txt` - Cron schedule (Asia/Jakarta timezone)

## Setup

1. **Add to crontab** (runs as your user):
```bash
crontab -e
```

Paste the contents of `crontab.txt`:
```
# AI Brief - 07:00
0 7 * * * cd /root/.openclaw/workspace && /usr/bin/node cron/briefing.js ai >> /tmp/briefing-ai.log 2>&1

# Tech Brief - 08:30  
30 8 * * * cd /root/.openclaw/workspace && /usr/bin/node cron/briefing.js tech >> /tmp/briefing-tech.log 2>&1

# Web3 Brief - 09:30
30 9 * * * cd /root/.openclaw/workspace && /usr/bin/node cron/briefing.js web3 >> /tmp/briefing-web3.log 2>&1
```

2. **Test manually**:
```bash
node cron/briefing.js ai
```

## Logs
- `/tmp/briefing-ai.log`
- `/tmp/briefing-tech.log`
- `/tmp/briefing-web3.log`

## How It Works
1. Cron triggers at scheduled time
2. `briefing.js` spawns an agent sub-session
3. Agent searches web, fetches articles, summarizes
4. Agent generates X content angles
5. Agent sends formatted briefing to Telegram
