# CRON_JOBS.md

Timezone: `Asia/Jakarta`

Use isolated cron sessions for research and digests.

## Recommended schedule

### Silent scans

| Job | Schedule |
|---|---|
| Viral general scan | minute 5 every hour |
| Crypto scan | minute 20 every hour |
| AI tools scan | minute 35 every 2 hours |
| Social pattern scan | minute 50 every 2 hours |
| AI money scan | minute 15 every 3 hours |
| Shitpost scan | minute 30 every 3 hours |
| History scan | 09:40 daily |

The staggered minutes reduce simultaneous jobs.

### Delivery

| Job | Schedule |
|---|---|
| Night digest | 00:00 WIB |
| Morning digest | 06:00 WIB |
| Midday digest | 12:00 WIB |
| Evening digest | 18:00 WIB |
| Daily summary | 23:30 WIB |

## Per-cycle idea allocation

### 00:00

- 1 short
- 1 long
- 1 article
- 2 shitposts

### 06:00

- 2 short
- 2 long
- 2 articles
- 3 shitposts

### 12:00

- 1 short
- 1 long
- 1 article
- 2 shitposts

### 18:00

- 1 short
- 1 long
- 1 article
- 3 shitposts

Daily minimum:

- 5 short;
- 5 long;
- 5 articles;
- 10 shitposts.

Quality still overrides quota.

## Delivery strategy

- Scans write to the data store and use no runner fallback delivery.
- Six-hour digests deliver to `01 — 6H BRIEF`.
- The agent should not automatically flood the specialist topics.
- Approved ideas can be developed in their relevant topic.
- Urgent alerts can be sent only when the threshold in `CONTENT_RADAR.md` is met.

## Setup

Edit:

```text
scripts/config.env
```

Then run:

```bash
bash scripts/setup-cron.sh
```

Review:

```bash
openclaw cron list
```

Test one job:

```bash
openclaw cron run <job-id> --wait
```

## First-week tuning

For the first seven days:

- review false positives;
- inspect duplicate rate;
- check how many ideas are actually usable;
- reduce source classes that create noise;
- raise urgent threshold if alerts are annoying;
- do not add more agents yet.

Success is not “many findings.”

Success is “multiple usable ideas per day with little manual cleanup.”
