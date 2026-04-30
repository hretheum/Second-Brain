# Content Sources Policy

_This section is required for copyright compliance._

---

## General Principle

The system stores in `raw_sources`: URL, title, author, word count, publication date, source name, tags — **without full text**. The user reads content in the original publishers' services, like any ordinary reader. Reflections are exclusively the user's own thoughts.

---

## Permitted and Prohibited Actions

### ✅ PERMITTED
- Storing URL + metadata (title, author, word count, date, tags)
- Clicking a link and reading in the browser
- Writing your own reflections based on reading
- Generating embeddings from your own reflections
- Sending your own notes to Claude API for processing

### ❌ PROHIBITED
- Storing the full text of third-party works
- Generating embeddings from third-party texts
- Sending full texts to external APIs
- Reproducing content in wiki pages
- Automated bulk downloading and storage of content
- Quoting substantial portions of copyrighted works in notes

---

## Domain-specific Sources

Document your domain's content sources in your instance. For each source, note:

| Field | Description |
|-------|-------------|
| **Source name** | Human-readable name |
| **URL** | Base URL |
| **Nature** | Type of content |
| **License** | Copyright status / license |
| **Notes** | Usage restrictions, author rights |

_Important: even if a source is Creative Commons, the system's copyright policy still applies — store URL + metadata, not full text._

---

## AI and Copyright

Use the **Anthropic API with Commercial Terms**, not Claude.ai Free/Pro, when processing any content through the system. Commercial Terms explicitly prohibit Anthropic from training on your input data. Free/Pro accounts, by default (as of September 2025), route data to model training with a 5-year retention period.
