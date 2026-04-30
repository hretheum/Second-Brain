# Personal Knowledge OS

**A domain-agnostic personal knowledge operating system built on a single database.**

The Open Brain + Wiki Compiler architecture implements an AI-assisted personal wiki: a single append-only PostgreSQL store accepts all information streams from any area of life, and a compiler transforms raw data into a compiled, searchable wiki in Obsidian.

## Core Architecture

Three universal tables — `thoughts`, `entities`, `edges` — accept information from any life domain. `thought_type` is the sole separation mechanism. No domain is privileged over another.

```
L0 · SOURCES       — write-only ingestion (RSS, inbox, manual)
L1 · OPEN BRAIN    — append-only PostgreSQL + pgvector store
L2a · WIKI COMPILER — scheduled compilation to Markdown
L2b · QUERY AGENTS  — Claude Project (4 modes) + MCP tools
L3 · WIKI          — compiled read-only Markdown vault
L4 · CLIENTS       — Obsidian, Claude, Dataview dashboards
```

The system's value grows exponentially once multiple domains are active — the compiler builds **cross-domain entity profiles** and semantic search does not filter by domain by default, so the same concept surfaces across all contexts simultaneously.

## Domain Modules

Each domain is a pluggable module that defines its own thought types, entity types, and compilation templates. The system imposes no limit on the number of domains.

- See [docs/domains/_example.md](docs/domains/_example.md) for a complete "Cooking" domain walkthrough
- See [docs/adding-a-domain.md](docs/adding-a-domain.md) for the step-by-step checklist

_Any life domain that produces thoughts worth preserving can be added using this pattern: professional work, hobbies, reading practices, home projects, learning — anything._

## Repository Structure

```
├── README.md                        ← This file
├── LICENSE                          ← CC BY-NC 4.0 (docs, templates, methodology)
├── LICENSE-CODE                     ← MIT (schema/, workers/)
├── ATTRIBUTION.md                   ← Third-party attributions
├── CONTRIBUTING.md                  ← How to contribute
├── CHANGELOG.md                     ← Version history
│
├── docs/                            ← Documentation [CC BY-NC 4.0]
│   ├── system-overview.md           ← Full system architecture + glossary
│   ├── schema.md                    ← Database schema reference
│   ├── wiki-compiler.md             ← Compiler architecture + page template
│   ├── claude-integration.md        ← Claude system prompts (4 modes)
│   ├── obsidian-setup.md            ← Obsidian folder structure + plugins
│   ├── adding-a-domain.md           ← How to add a new domain (11 steps)
│   ├── domains/
│   │   └── _example.md              ← Complete "Cooking" domain walkthrough
│   └── legal/
│       ├── ip-analysis.md           ← Dual-license analysis
│       └── content-sources.md       ← Content policy framework
│
├── schema/                          ← SQL schema [MIT]
│   ├── 01_base.sql                  ← Core Open Brain tables
│   ├── _example_extension.sql       ← Annotated example extension
│   └── views.sql                    ← Base analytical views
│
├── workers/                         ← Python workers [MIT]
│   ├── inbox_parser.py              ← Generic inbox parser + stubs
│   ├── rss_ingester.py              ← RSS ingester interface
│   ├── wiki_compiler.py             ← Compiler framework
│   └── mcp_server.py                ← MCP tool signatures
│
├── config/
│   ├── wiki_schema.yaml             ← Example configuration (1 domain)
│   └── .env.example                 ← Environment variables
│
└── templates/
    └── _example_draft.md            ← Annotated Templater example
```

## Quick Start

See [docs/system-overview.md](docs/system-overview.md) for implementation paths:
- **MVP** — Obsidian + Claude + manual file (2–3h setup, zero code)
- **Path A** — Supabase + Python cron (4–6h, basic Python)
- **Path B** — Full stack with MCP (days–weeks, advanced)

## Design Principles

- **Flow rule:** L0 → L1 → L2a → L3. Feedback returns to L1 as a new thought.
- **Editing rule:** DB = single source of truth. Wiki = compiled view. Never edit wiki directly.
- **Append-only rule:** No UPDATE or DELETE. Correction = new entry + `supersedes` edge.
- **Content ownership rule:** Store only your own thoughts. Third-party: URL + metadata only.
- **Idempotency rule:** Compiler reruns without side effects.
- **Provenance rule:** Every wiki claim traceable via `source_ids[]` in frontmatter.
- **Cross-domain rule:** Semantic search doesn't filter by domain by default.

## Creating Your Instance

1. Use this repo as a template (or fork it)
2. Define your domains following [adding-a-domain.md](docs/adding-a-domain.md)
3. Create domain extension SQL files in `schema/`
4. Configure `config/wiki_schema.yaml` with your domains and feeds
5. Add Obsidian templates in `templates/`
6. Implement worker functions for your database

## Licenses

- **Documentation, methodology, templates:** [CC BY-NC 4.0](LICENSE)
- **Code (schema/, workers/):** [MIT](LICENSE-CODE)

---

**Author:** Eryk Orłowski · **Version:** 3.0 · **Date:** 2026-04-30
