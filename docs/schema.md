# Database Schema Reference

**Layer 1 — Open Brain Append-Only Store**

See `schema/` directory for executable SQL files.

---

## Base Tables

| Table | Purpose | Key Fields |
|-------|---------|------------|
| `raw_sources` | Metadata of sources (no full text) | `uri`, `title`, `author_name`, `word_count`, `source_name` |
| `thoughts` | Atomic user thoughts (user's own writing only) | `body`, `embedding`, `thought_type`, `confidence`, `author` |
| `entities` | Canonical entities (concepts, persons, projects) | `canonical_name`, `type`, `aliases[]` |
| `edges` | Typed relationships between nodes | `src_id`, `dst_id`, `type`, `confidence` |
| `compile_runs` | Compilation audit log | `domain`, `input_hash`, `pages_written[]` |

## Domain Extensions

If your domain needs additional tables beyond the base (e.g. a queue or session anchor), create `schema/NN_{domain}_extension.sql`. See `schema/_example_extension.sql` for an annotated example.

Most domains do NOT need extra tables — the base schema is sufficient.

## Thought Type Registry

Thought types are TEXT values in `thoughts.thought_type`. There is no DDL — simply use a new string and document it.

### Built-in
- `generic` — default, unclassified

### Naming Convention
- `{domain_prefix}_{noun}` — e.g. `cook_recipe`, `work_decision`, `ha_problem`
- Each type = ONE kind of thought (not a container)
- Include problem/solution pairs for troubleshooting domains

_Add your domain's types to this file in your instance._

## Entity Type Registry

Entity types are TEXT values in `entities.type`.

### Cross-domain (recommended for all instances)
- `concept` — abstract concept (e.g. "autonomy", "control")
- `person` — human
- `organization` — company, department, community

### Naming Convention
- `{domain_prefix}_{noun}` for domain-specific types
- Use generic names when the entity can appear cross-domain

_Add your domain's entity types to this file in your instance._

## Base Analytical Views

- `domain_distribution` — thought count per domain and type
- `cross_domain_entities` — entities present in ≥2 domains
- `recent_by_domain` — latest thoughts across all domains

_Add domain-specific views in your instance's `schema/views.sql`._
