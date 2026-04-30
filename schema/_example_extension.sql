-- Example domain extension: Cooking & Food
-- Copy this file and adapt for your domain.
-- See docs/adding-a-domain.md for the full checklist.
--
-- STEP 1: Add domain-specific edge types
-- (only if generic types like 'related_to' are not sufficient)

ALTER TYPE edge_type ADD VALUE 'uses_ingredient';
ALTER TYPE edge_type ADD VALUE 'uses_technique';
ALTER TYPE edge_type ADD VALUE 'cooked_with';
ALTER TYPE edge_type ADD VALUE 'variation_of';

-- STEP 2: Add domain-specific tables (if needed)
-- Most domains do NOT need extra tables — the base schema
-- (thoughts, entities, edges) is sufficient.
-- Only add a table if you need a queue or session-like anchor.
--
-- Example: a cooking session anchor (optional)
--
-- CREATE TABLE cook_sessions (
--   id             UUID PRIMARY KEY DEFAULT gen_random_uuid(),
--   tenant_id      UUID NOT NULL,
--   recipe_name    TEXT NOT NULL,
--   cuisine        TEXT,
--   root_thought_id UUID REFERENCES thoughts(id),
--   result         TEXT CHECK (result IN ('SUCCESS', 'PARTIAL', 'FAIL')),
--   created_at     TIMESTAMPTZ DEFAULT NOW()
-- );

-- STEP 3: Register your thought_types and entity_types
-- There is no DDL for this — types are stored as TEXT in the
-- thoughts.thought_type and entities.type columns.
-- Document them in docs/schema.md and config/wiki_schema.yaml.
--
-- Thought types for this example:
--   cook_recipe, cook_experiment, cook_substitution,
--   cook_problem, cook_solution, cook_source_note
--
-- Entity types for this example:
--   ingredient, technique, equipment, cuisine
