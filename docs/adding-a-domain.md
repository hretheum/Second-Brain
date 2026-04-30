# Adding a New Domain

This guide describes how to extend the Personal Knowledge OS with a new life domain using the **Domain Extension Pattern**.

---

## Prerequisites

- The base schema (`schema/01_base.sql`) is deployed
- You understand the L0 → L1 → L2a → L3 flow
- You have identified a new area of life or work to track

---

## Step-by-step Checklist

### 1. Define Thought Types

Identify the atomic types of notes you'll write in this domain.

**Naming convention:** `{domain_prefix}_{noun}` (e.g. `cook_recipe`, `cook_experiment`, `cook_substitution`)

**Requirements:**
- Each type should represent ONE kind of thought (not a container for many)
- Include at least one problem/solution pair if the domain involves troubleshooting
- Consider what the _weekly review_ output would look like — that informs types

**Example for a hypothetical "Cooking" domain:**
```
cook_recipe       — recipe with ingredients and method
cook_experiment   — variation attempted and result
cook_substitution — ingredient swap with outcome
cook_problem      — issue encountered (burnt, under-seasoned...)
cook_solution     — fix for a problem
cook_source_note  — note about a cookbook or blog
```

Register these in `docs/schema.md` → Thought Type Registry.

---

### 2. Define Entity Types

Entities are the nouns that recur across your notes and can be linked.

**Naming convention:** `{domain_prefix}_{noun}` or generic nouns for cross-domain potential

**Example:**
```
ingredient       — specific ingredient (brand, type)
technique        — cooking technique (sous vide, fermentation)
equipment        — kitchen equipment (specific model)
cuisine          — cuisine type (for categorisation)
```

Register in `docs/schema.md` → Entity Type Registry.

---

### 3. Define Edge Types

Add domain-specific edge types to the `edge_type` ENUM in `schema/01_base.sql`.

**Convention:** verb phrases describing the relationship direction (src → dst)

**Example:**
```sql
ALTER TYPE edge_type ADD VALUE 'uses_ingredient';
ALTER TYPE edge_type ADD VALUE 'uses_technique';
ALTER TYPE edge_type ADD VALUE 'cooked_with';     -- thought → equipment entity
ALTER TYPE edge_type ADD VALUE 'variation_of';    -- recipe → recipe
```

---

### 4. Create Schema Extension File

Create `schema/NN_{domain}_extension.sql` (next number in sequence).

If no additional tables are needed (the base schema suffices for most domains), the file serves as documentation:

```sql
-- © 2026 Eryk Orłowski. Licence: MIT. See LICENSE-CODE.
-- {Domain Name} domain extensions
--
-- Thought types: [list]
-- Entity types: [list]
-- Edge types: [list]
--
-- No additional tables required — the base schema is sufficient.
```

If the domain needs a queue or session-like anchor table, define it here. See `schema/_example_extension.sql` for a commented example.

---

### 5. Add Domain to `config/wiki_schema.yaml`

Add a new entry under `domains:`:

```yaml
  cooking:
    active: true
    display_name: "Cooking & Food"
    thought_types:
      [cook_recipe, cook_experiment, cook_substitution,
       cook_problem, cook_solution, cook_source_note]
    entity_types: [ingredient, technique, equipment, cuisine]
    wiki_root: /wiki/cooking/
    compiler_schedule: "on_ingest"    # or "daily_HH:MM"
    compilation:
      ingredient_profiles: true       # per-entity compiled pages
      technique_profiles: true
      problem_solution_index: true
      weekly: "sunday_10:00"          # optional weekly summary
```

---

### 6. Create Domain Documentation

Create `docs/domains/{domain-name}.md` following the existing pattern:

```markdown
# Domain: {Display Name}

**Display name:** {Display Name}
**Domain key:** `{key}`
**Wiki root:** `/wiki/{key}/`
**Compiler schedule:** {schedule}

---

## Thought Types
| Type | Description |
|------|-------------|
| ... | ... |

## Entity Types
| Type | Description |
|------|-------------|
| ... | ... |

## Compilation Outputs
- ...

## Ingest Format (inbox.md)
```

---

### 7. Create Inbox Format Block

Define the `---{DOMAIN_TYPE}---` block format for `inbox/sessions_raw.md`:

```
---COOK_RECIPE---
date: YYYY-MM-DD
name: [recipe name]
cuisine: [cuisine type]
source_url: [optional URL]
ingredients: [comma-separated key ingredients]
technique: [primary technique]
result: SUCCESS | PARTIAL | FAIL
observations: [free text]
---
```

Add parsing logic to `workers/inbox_parser.py` — add an `elif btype == '{TYPE}':` branch.

---

### 8. Create Obsidian Template

Create `templates/{domain}_draft.md`:

```markdown
---
type: {domain}_draft
date: <% tp.date.now("YYYY-MM-DD") %>
{domain-specific frontmatter fields}
---
{domain-specific body structure}
```

---

### 9. Add Compiler Module

In `workers/wiki_compiler.py`, add:

1. A `compile_{domain}_module(tenant_id, since)` function
2. A call to it in `compile_all()`:
   ```python
   if domain in ('{key}', 'all'):
       compile_{domain}_module(tenant_id, since)
   ```

The compiler should generate:
- Per-entity profile pages (e.g. `/wiki/cooking/ingredients/butter.md`)
- Index/overview pages
- Problem/solution index (if applicable)
- Weekly summaries (if configured)

---

### 10. Add MCP Tools (Path B only)

If using MCP, add domain-specific ingest and query tools to `workers/mcp_server.py`:

```python
def ingest_{domain}_entry(data: dict, tenant_id: str = None) -> dict:
    """Ingest a {domain} entry → thought + entities + edges."""
    ...

def query_{domain}_history(tenant_id: str, **filters) -> list[dict]:
    """Query {domain} entries with filters."""
    ...
```

---

### 11. Verify Cross-domain Integration

Once the domain has entries in L1:
- Verify `semantic_search(query, domains=None)` returns results from the new domain
- Check that entities shared with other domains appear in `/wiki/entities/`
- Confirm `find_cross_domain_patterns()` includes the new domain

---

## Checklist Summary

| # | Artifact | Location |
|---|----------|----------|
| 1 | Thought types defined | `docs/schema.md` |
| 2 | Entity types defined | `docs/schema.md` |
| 3 | Edge types added | `schema/01_base.sql` (ALTER TYPE) |
| 4 | Schema extension file | `schema/NN_{domain}_extension.sql` |
| 5 | wiki_schema.yaml entry | `config/wiki_schema.yaml` |
| 6 | Domain documentation | `docs/domains/{domain}.md` |
| 7 | Inbox format defined | `docs/domains/{domain}.md` + `inbox_parser.py` |
| 8 | Obsidian template | `templates/{domain}_draft.md` |
| 9 | Compiler module | `workers/wiki_compiler.py` |
| 10 | MCP tools (optional) | `workers/mcp_server.py` |
| 11 | Cross-domain verified | Manual test after first entries |

---

## Design Constraints

- **thought_type is the sole domain separator** — no separate tables per domain
- **Entities are global** — the same entity can appear in multiple domains (this is the point of cross-domain profiles)
- **Edge types are shared** — use generic types (`related_to`, `supports`) when domain-specific ones aren't needed
- **wiki_schema.yaml is the single config** — the compiler reads it to know what to compile
- **Append-only purity** — new domain follows the same rule: no UPDATE/DELETE, corrections via `supersedes` edge
