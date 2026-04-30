# Changelog

All notable changes to this project will be documented in this file.

## [3.0] — 2026-04-30

### Added
- Domain-agnostic multi-domain architecture (Open Brain + Wiki Compiler)
- Cross-domain entity profiles and pattern detection
- Wiki Compiler with idempotent compilation pipeline
- MCP tools specification (ingest, session, query, analysis)
- Claude integration with 4 generic system prompt modes
- Dual licensing: CC BY-NC 4.0 (docs) + MIT (code)
- Base SQL schema with pgvector support
- Obsidian layer with Templater templates and Dataview queries
- Review cycles: weekly, monthly, quarterly
- Implementation paths: MVP, Path A (Supabase), Path B (Full MCP)
- Onboarding phases (0–4) with success indicators
- Complete example domain walkthrough ("Cooking")
- Step-by-step guide for adding new domains

### Changed
- Separated template (public) from instance (private)
- Template is fully domain-agnostic — no pre-defined domains
