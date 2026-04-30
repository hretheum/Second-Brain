# Domain: Cooking & Food (Example)

_This is a complete example domain walkthrough. Use it as a reference
when adding your own domains. See [adding-a-domain.md](../adding-a-domain.md)
for the step-by-step checklist._

**Display name:** Cooking & Food
**Domain key:** `cook`
**Wiki root:** `/wiki/cooking/`
**Compiler schedule:** on_ingest

---

## Thought Types

| Type | Description |
|------|-------------|
| `cook_recipe` | Recipe with key ingredients and method |
| `cook_experiment` | Variation attempted and result |
| `cook_substitution` | Ingredient swap with outcome |
| `cook_problem` | Issue encountered (burnt, under-seasoned, texture wrong) |
| `cook_solution` | Fix for a known problem |
| `cook_source_note` | Note about a cookbook, blog, or video |

## Entity Types

| Type | Description |
|------|-------------|
| `ingredient` | Specific ingredient (brand, type, variant) |
| `technique` | Cooking technique (sous vide, fermentation, dry-brining) |
| `equipment` | Kitchen equipment (specific model) |
| `cuisine` | Cuisine type (for categorisation) |

## Edge Types

```sql
ALTER TYPE edge_type ADD VALUE 'uses_ingredient';
ALTER TYPE edge_type ADD VALUE 'uses_technique';
ALTER TYPE edge_type ADD VALUE 'cooked_with';     -- thought → equipment
ALTER TYPE edge_type ADD VALUE 'variation_of';    -- recipe → recipe
```

## L0 Sources

| Source | Type | Notes |
|--------|------|-------|
| Personal cooking | Manual | Via inbox or MCP |
| Recipe blogs | Manual | URL + metadata only — never full recipes |

## Compilation Outputs

- Ingredient profiles (`cooking/ingredients/[name].md`)
- Technique profiles (`cooking/techniques/[name].md`)
- Equipment profiles (`cooking/equipment/[name].md`)
- Problem/solution index (`cooking/problems/index.md`)
- Weekly summary (optional)

## Ingest Format (inbox.md)

```
---COOK_RECIPE---
date: YYYY-MM-DD
name: [recipe name]
cuisine: [cuisine type]
source_url: [optional, link to inspiration — not a copy]
ingredients: [comma-separated key ingredients]
technique: [primary technique]
equipment: [primary equipment]
result: SUCCESS | PARTIAL | FAIL
observations: [free text — your own notes only]
---
```

## Cross-domain Potential

Entities like `technique` can connect to other domains:
- "fermentation" might appear in cooking AND in a work project about biotech
- "precision" links to 3D printing (dimensional accuracy) and cooking (sous vide temperature control)

This is the power of the cross-domain architecture — these connections emerge automatically when the same entity name is used across domains.
