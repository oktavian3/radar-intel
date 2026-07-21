# DATA_SCHEMA.md

Use append-only JSONL where practical.

## Suggested files

```text
data/
├── raw-signals.jsonl
├── watchlist.jsonl
├── viral-posts.jsonl
├── content-ideas.jsonl
├── published-content.jsonl
├── rejected-ideas.jsonl
├── feedback.jsonl
├── source-performance.jsonl
└── errors.jsonl
```

For large volume, rotate by date:

```text
data/raw-signals/2026-07-12.jsonl
```

## Raw signal schema

```json
{
  "id": "source-platform-date-slug",
  "title": "",
  "url": "",
  "platform": "",
  "author": "",
  "author_followers": null,
  "published_at": "",
  "discovered_at": "",
  "language": "",
  "country_context": "",
  "category": "",
  "subtopics": [],
  "summary": "",
  "claim_type": "fact|opinion|allegation|parody|unknown",
  "engagement": {
    "views": null,
    "likes": null,
    "comments": null,
    "shares": null,
    "bookmarks": null
  },
  "cross_platform_evidence": [],
  "viral_score": null,
  "viral_score_range": null,
  "content_fit_score": null,
  "confidence": "high|medium|low",
  "shelf_life": "6h|24h|3d|evergreen",
  "content_pattern": "",
  "why_it_worked": "",
  "possible_formats": [],
  "verification_sources": [],
  "duplicate_of": null,
  "status": "new|watch|selected|discarded"
}
```

## Content idea schema

```json
{
  "idea_id": "",
  "created_at": "",
  "type": "short|long|article|shitpost|ai-money",
  "title": "",
  "hook": "",
  "core_thesis": "",
  "target_audience": "",
  "reader_output": "",
  "sources": [],
  "pattern_references": [],
  "originality_note": "",
  "priority": "high|medium|low",
  "shelf_life": "",
  "confidence": "",
  "status": "proposed|approved|developing|posted|saved|rejected",
  "rejection_reason": null
}
```

## Published content schema

```json
{
  "content_id": "",
  "published_at": "",
  "platform": "X",
  "url": "",
  "type": "",
  "topic": "",
  "hook": "",
  "source_idea_id": "",
  "performance": {
    "views": null,
    "likes": null,
    "replies": null,
    "reposts": null,
    "bookmarks": null
  },
  "lessons": []
}
```

## Feedback schema

```json
{
  "timestamp": "",
  "idea_id": "",
  "label": "",
  "comment": "",
  "scope": "idea|format|topic|source|timing",
  "durability": "one-off|temporary|long-term"
}
```

## Error schema

```json
{
  "timestamp": "",
  "job": "",
  "tool": "",
  "query": "",
  "error": "",
  "fallback_attempted": "",
  "result": "",
  "consecutive_failures": 1
}
```

## Storage rules

- Use `null` for unavailable numbers.
- Never use zero when the value is unknown.
- Preserve original URLs.
- Normalize timestamps to ISO 8601.
- Add `Asia/Jakarta` display time only in reports.
- Do not store full copyrighted articles.
- Store summaries and short excerpts only when necessary.
- Deduplicate by URL, source post ID, topic, and semantic similarity.
