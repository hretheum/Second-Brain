# Wiki Compiler

The compiler transforms L1 data into compiled Markdown wiki pages (L3). Every page carries frontmatter with `compile_run_id`, `source_ids[]`, and `confidence`.

---

## Wiki Page Structure

```
/wiki/
│
├── {domain-a}/                      One folder per domain
│   ├── {entity-type}/[name].md      Entity profiles
│   ├── problems/index.md            Problem/solution index (optional)
│   ├── weekly/YYYY-WW.md            Weekly summaries
│   └── monthly/YYYY-MM.md           Monthly summaries
│
├── {domain-b}/
│   └── ...
│
├── entities/                        Cross-domain entity profiles
│   └── [entity-name].md             (entities present in ≥2 domains)
│
└── patterns/                        Cross-domain patterns
    ├── index.md
    └── [pattern-slug].md
```

_Design your domain's folder structure based on its entity types and compilation outputs. See `docs/domains/_example.md` for a complete example._

---

## Compilation Pipeline

See `workers/wiki_compiler.py` for implementation.

Key functions:
- `compile_all(tenant_id, domain='all', since=None)` — dispatcher
- `compile_{domain}_module()` — one per domain in your instance
- `compile_cross_domain()` — entity profiles (≥2 domains) + pattern detection

Key rules:
- **skip_unchanged:** `input_hash` comparison prevents unnecessary rewrites
- **atomic_write:** tmp → rename pattern
- **sign_all_pages:** every page carries `compile_run_id` in frontmatter

---

## Page Template — Required Frontmatter

Every compiled page must include this frontmatter:

```yaml
---
compile_run_id: {{compile_run_id}}
domain: {{domain_key}}
source_ids: [{{source_ids}}]
confidence: {{confidence}}
schema_version: {{schema_version}}
---
```

The page body is domain-specific — design your own templates in your instance. The compiler reads `config/wiki_schema.yaml` to determine which pages to generate per domain.

### Template Design Guidelines

- Every claim must be traceable via `source_ids[]`
- Include a "Contradictions" section (render even if empty)
- Never reproduce third-party text — link to sources
- Mark generated content: `*Page generated automatically by Wiki Compiler.*`

---

## wiki_schema.yaml

See `config/wiki_schema.yaml` for the configuration defining domains, compilation schedules, and editorial policy.
