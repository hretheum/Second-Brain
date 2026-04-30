<%*
// Example Obsidian Templater template for a new domain.
// Copy and adapt for your domain.
// See docs/adding-a-domain.md for guidance.
//
// This template is triggered via QuickAdd or Templater hotkey.
// It creates a draft that you fill in, then paste into
// /inbox/sessions_raw.md for cron ingestion to L1.
-%>
---
type: cook_recipe_draft
date: <% tp.date.now("YYYY-MM-DD") %>
name:
cuisine:
source_url:
---

## Ingredients
<!-- List key ingredients — your own notes, not a copied recipe -->

## Method
<!-- Describe what you did in your own words -->

## Result
<!-- SUCCESS | PARTIAL | FAIL -->

## Observations
<!-- What worked, what didn't, what you'd change next time -->

## Equipment Used
<!-- Specific equipment if relevant -->

## Problem / Solution
<!-- Optional: note a problem and how you solved it -->
PROBLEM:
SOLUTION_CANDIDATE:

---
*After completing: format as ---COOK_RECIPE--- block*
*and paste into /inbox/sessions_raw.md*
