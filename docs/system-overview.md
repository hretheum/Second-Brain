# System Overview

**Personal Knowledge OS — System Documentation v3.0**

---

## Executive Summary

This system is a personal knowledge operating system built on a single database and multiple domains. The Open Brain + Wiki Compiler architecture implements the concept of an AI-assisted personal wiki, in which a single append-only PostgreSQL store accepts all information streams from any area of life, and a compiler transforms raw data into a compiled, searchable wiki. Domains are pluggable modules — each defines its own thought types, entity types, and compilation templates. The core property: L1 is domain-agnostic — `thoughts`, `entities`, and `edges` tables accept everything, and `thought_type` is the sole separation mechanism.

The system's value grows exponentially once multiple domains are active, because the compiler builds cross-domain entity profiles: wiki pages describing how the same concept appears simultaneously across different contexts. Semantic search through pgvector does not filter by domain by default, which means that a note from a reading session, a professional decision, and a problem from a hobby project can return in the same query as three instances of the same mental pattern. This is impossible when the system is a collection of separate tools — here, everything lives in one graph and compiles into one wiki.

---

## System Architecture

### Layer Diagram

```
┌──────────────────────────────────────────────────────────────────────┐
│  L0 · SOURCES — write-only ingestion                                  │
│                                                                        │
│  [DOMAIN A]  RSS feeds, manual notes, inbox blocks                   │
│  [DOMAIN B]  Config files, log entries, structured data              │
│  [DOMAIN C]  Meeting notes, PDFs, decisions                          │
│  [+N]        Any additional domain — same pattern                    │
└──────────────────────────────┬───────────────────────────────────────┘
                               │ MCP ingest tools
                               │ POLICY: store URL + metadata, never full text
                               ▼
┌──────────────────────────────────────────────────────────────────────┐
│  L1 · OPEN BRAIN — APPEND-ONLY STORE  (Postgres + pgvector)          │
│                                                                        │
│  ┌─────────────┐ ┌─────────────┐ ┌─────────────┐ ┌───────────────┐  │
│  │ raw_sources │ │   thoughts  │ │   entities  │ │     edges     │  │
│  │(URL+meta   │ │ (user's own │ │             │ │               │  │
│  │ no text)   │ │ reflections)│ │             │ │               │  │
│  └─────────────┘ └─────────────┘ └─────────────┘ └───────────────┘  │
│  ┌─────────────────────────────┐ ┌─────────────┐                    │
│  │ domain extension tables     │ │compile_runs │                    │
│  │ (optional, per domain)      │ └─────────────┘                    │
│  └─────────────────────────────┘                    │
│  Append-only · RLS per-tenant · pgvector HNSW · GIN full-text        │
└──────┬────────────────────────────────────────────┬──────────────────┘
       │ MCP read tools                             │ MCP read tools
       ▼                                            ▼
┌──────────────────────┐        ┌────────────────────────────────────┐
│  L2a · WIKI COMPILER │        │  L2b · QUERY AGENTS                │
│  (scheduled / hook)  │        │                                    │
│                      │        │  Claude Project (4 modes)          │
│  /{domain-a}/        │        │  Cross-domain semantic search      │
│  /{domain-b}/        │        │  Action workflows                  │
│  /{domain-c}/        │        └────────────────────────────────────┘
│  /entities/ (cross)  │
│  /patterns/ (cross)  │
│                      │
│  Signs each page     │
│  (compile_run_id)    │
└──────────┬───────────┘
           │ Markdown + frontmatter (idempotent, atomic write)
           ▼
┌──────────────────────────────────────────────────────────────────────┐
│  L3 · WIKI — COMPILED VIEW (Obsidian Markdown vault)                 │
│  Read-only from human and agent perspective                           │
│  Every file: frontmatter (compile_run_id, source_ids, confidence)    │
└──────────────────────────────────┬───────────────────────────────────┘
                                   ▼
┌──────────────────────────────────────────────────────────────────────┐
│  L4 · CLIENTS                                                         │
│  Obsidian (browsability · graph view · wikilinks · Dataview)          │
│  Claude Project (pre-built context from L3 · MCP tools)              │
│  Bidirectional inbox: comment → Redis Streams → L1 thought            │
│    (NEVER directly to L3 — append-only purity preserved)             │
└──────────────────────────────────────────────────────────────────────┘
```

### Design Principles

**Flow rule:** Arrows move in one direction only: L0 → L1 → L2a → L3. User feedback returns to L1 as a new `thought`.

**Editing rule:** `DB = single source of truth. Wiki = compiled view. Never edit wiki directly.`

**Append-only rule:** No `UPDATE` or `DELETE` on `thoughts` or `raw_sources`. Correction = new entry + `supersedes` edge. Full history = audit trail.

**Content ownership rule:** The system stores only the user's own thoughts. Third-party works: URL and metadata only. Embeddings generated exclusively from user-authored thoughts.

**Idempotency rule:** The compiler can run multiple times without side effects. `input_hash` in `compile_runs` skips unchanged pages.

**Provenance rule:** Every claim in the wiki is traceable to its source through `source_ids[]` in frontmatter.

**Cross-domain rule:** Semantic search does not filter by domain by default. Cross-domain entity profiles are first-class compiler outputs.

---

## Glossary

### Core Concepts (Open Brain + Wiki Compiler)

**Append-only Store** — L1 storage rule: no UPDATE or DELETE. Correction = new entry + `supersedes`.

**Compilation Run** — single compiler execution. Every wiki page carries `compile_run_id`.

**Controlled Vocabulary** — `entities.aliases[]` resolves synonyms via NER → embedding lookup → match or review queue.

**Provenance** — every claim traceable via `source_ids[]` in frontmatter.

**RLS (Row Level Security)** — PostgreSQL multi-tenancy: one Supabase project, data isolated by `tenant_id`.

**Bidirectional Inbox** — user comment → Redis Streams → 4-eyes review → `INSERT INTO thoughts`.

**MCP (Model Context Protocol)** — access contract for AI agents. Tools split into `ingest_*` (write) and `query_*` (read).

**pgvector HNSW** — vector index for semantic similarity search on embeddings.

### Domain and Cross-domain Concepts

**Domain** — logical life area (e.g. professional work, a hobby, a reading practice). The system supports any number of domains. See `docs/domains/_example.md` for a complete walkthrough and `docs/adding-a-domain.md` for the step-by-step guide.

**Domain Extension Pattern** — adding a new domain: new thought_types + entity_types + L0 sources + compiler templates + wiki_schema.yaml section.

**Cross-domain Entity Profile** — wiki page in `/wiki/entities/` for entities present in ≥2 domains.

**Cross-domain Pattern** — mental pattern detected across multiple domains via semantic search.

**Domain Gap** — difference between L0 distribution (available) and L1 distribution (written). Basis for blind spot detection.

_Domain-specific glossary entries belong in each domain's documentation (see `docs/domains/`)._

---

## Implementation Paths

### Decision Tree

```
Do I want to start using this today?
├── YES → MVP: Obsidian + Claude + manual file
│          Setup: 2–3h | Zero code | Zero database
│          Scope: one domain to begin
│
└── NO, I want automation
    ├── For personal use, one or two domains?
    │   └── Path A: Supabase + Python cron
    │          Setup: 4–6h | Basic Python
    │          Scope: two domains
    │
    └── I want full MCP integration and multi-domain from day one?
        └── Path B: MCP Server + Redis + full stack
               Setup: days–weeks | Advanced Python
               Scope: all domains + cross-domain patterns
```

### MVP — Obsidian + Claude + Manual File

1. Obsidian vault with folder structure from obsidian-setup.md
2. Install: Templater, Dataview, QuickAdd
3. Create Claude Project with Mode 2 system prompt (Reflection Partner)
4. Create `/inbox/sessions_raw.md` with format header
5. Choose a source relevant to your first domain
6. Create draft via QuickAdd → your domain template
7. Fill in the draft with your observations
8. Paste the draft into Claude Project → run session
9. Claude generates structured entry → paste to inbox
10. Manually move entry to `/wiki/{domain}/` as a new file

### Path A — Supabase + Python Cron

Additional setup (4–6h):
1. Supabase: new project → run SQL schema from `schema/`
2. Python workers: `inbox_parser.py`, `rss_ingester.py`, `wiki_compiler.py`
3. pgNotify triggers for compiler
4. Configure RSS feeds in `wiki_schema.yaml`

### Path B — Full Stack with MCP

Additional setup:
1. MCP Server: FastAPI/uvicorn
2. Claude Project → add MCP Server URL
3. Playwright for JS-heavy sites
4. Redis Streams: bidirectional inbox
5. File watchers for config-heavy domains

---

## Onboarding Phases

| Phase | Timeline | Goal | Success Indicator |
|-------|----------|------|-------------------|
| 0 | Weeks 1–4 | Build the habit (1 domain) | 5+ entries in 2 weeks |
| 1 | Month 2 | Second domain active | 10+ entries in L1 |
| 2 | Month 3 | Third domain active | First entity profile compiled |
| 3 | Month 4 | Fourth domain (optional) | Domain map in wiki |
| 4 | Month 5+ | Cross-domain active | 5+ cross-domain entity pages |

---

## Maturity Indicators

**After 3 months:**
- Reading articles → automatically asking "what does this mean for [specific context]?"
- Before decisions → "let me check what I have in L1 on this"
- 30+ entries with visible patterns

**After 6 months:**
- Cross-domain patterns visible without deliberate effort
- System surfaces connections you wouldn't have noticed
- "I forgot" → "I'll check the wiki"

**After 12 months:**
- Wiki is a genuine second brain, not an archive
- Patterns from months ago surface as relevant to current decisions
- Entity profiles across domains reveal non-obvious connections
