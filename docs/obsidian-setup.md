# Obsidian Setup

## Folder Structure

```
obsidian-vault/
│
├── wiki/                    ← L3: READ-ONLY — never edit directly
│   ├── {domain-a}/          ← One folder per domain
│   │   ├── sessions/        ← or entries/, logs/, etc.
│   │   ├── weekly/
│   │   └── monthly/
│   ├── {domain-b}/
│   ├── entities/            ← Cross-domain entity profiles
│   └── patterns/            ← Cross-domain pattern pages
│
├── inbox/                   ← L0: the ONLY file you edit manually
│   └── sessions_raw.md
│
└── _templates/              ← Templater templates (one per domain)
    └── {domain}_draft.md
```

_Replace `{domain-a}`, `{domain-b}` with your actual domain keys._

---

## Required Plugins

| Plugin | Purpose | Priority |
|--------|---------|----------|
| **Templater** | Draft templates | Required |
| **Dataview** | Dashboards and analytical views | Required |
| **QuickAdd** | Fast draft creation via hotkey | Recommended |
| **Calendar** | Visual history | Optional |
| **Graph Analysis** | Visualise cross-domain connections | Optional |

---

## Dataview Queries — Examples

### Recent entries by domain

```dataview
TABLE thought_type, confidence, file.ctime AS "Date"
FROM "wiki/{your-domain}"
WHERE file.ctime >= date(today) - dur(7 days)
SORT file.ctime DESC
```

### Cross-domain entities

```dataview
TABLE domains_present, thought_count
FROM "wiki/entities"
WHERE length(domains_present) >= 2
SORT thought_count DESC
```

### Domain activity overview

```dataview
TABLE length(rows) AS "Count", max(rows.file.ctime) AS "Latest"
FROM "wiki"
GROUP BY domain
SORT length(rows) DESC
```

_Add domain-specific queries in your instance (e.g. filter by quality score, status, or custom frontmatter fields)._

---

## Review Cycles

### Weekly Per-domain Review
**Trigger:** Friday or Saturday · Duration: ~10 minutes

Suggested rotating questions:
1. What was the most notable entry this week, and why?
2. Did I notice any recurring pattern?
3. Which area of this domain am I neglecting?
4. What decision did this week's entries influence?

### Weekly Cross-domain Review
**Trigger:** Saturday or Sunday · Duration: ~10 minutes

Rotating questions:
1. Did the same problem appear in ≥2 domains?
2. A solution from one domain applicable in another?
3. Which domain is growing fastest vs stagnating?
4. One mental pattern across all domains — name it.

### Monthly Synthesis
**Trigger:** First Monday, 09:00 · Duration: ~45 minutes

Read compiler-generated per-domain summaries. Add one cross-domain note:
1. One surprise connecting ≥2 domains
2. One pattern confirmation
3. One change for next month

### Quarterly Deep Review
*After 3+ months · Duration: ~90 minutes*

1. Which assumptions repeat across ALL domains regardless of context?
2. Where did knowledge from one domain help in another?
3. Which domains are over-invested vs under-invested?
4. How has understanding of a cross-domain concept changed?
