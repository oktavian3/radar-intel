# CRON_LIGHT.md — Realistic Schedule

Timezone:

```text
Asia/Jakarta
```

## Required jobs

```text
0 0 * * *   6H Brief
0 6 * * *   6H Brief
0 12 * * *  6H Brief
0 18 * * *  6H Brief

0 7 * * *   Daily Short + Shitpost Pack
25 7 * * *  Daily Long Post Pack
50 7 * * *  Daily Article Pack
```

## Optional job

Enable only if output is good and not noisy:

```text
0 19 * * *  Evening Short + Shitpost Pack
```

## Why this schedule

- 6H Brief is the only recurring job.
- Content idea packs run once daily.
- Heavy jobs are staggered by 25 minutes.
- No hourly background scans.
- Lower chance of timeout.
- Lower chance of Telegram spam.
- Lower chance of duplicate ideas.

## Runtime limits

```text
6H Brief: 45 minutes max
Daily Short: 45 minutes max
Daily Long: 35 minutes max
Daily Articles: 45 minutes max
```

## Lock rule

Use one shared lock if possible:

```text
.locks/content-radar.lock
```

If another job is running:

- skip;
- write one short note to daily memory;
- do not queue another heavy run.

## First week

Run only:

```text
6H Brief
Daily Short + Shitpost
```

After 2–3 days:

- add Long Post.
- add Articles.

Do not activate everything on day one if the machine often timeouts.
