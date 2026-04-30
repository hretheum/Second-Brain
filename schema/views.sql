-- © 2026 Eryk Orłowski. Licence: MIT. See LICENSE-CODE.
-- Base analytical views (domain-agnostic)
-- Add domain-specific views in your instance.

-- Thought distribution per domain
CREATE VIEW domain_distribution AS
SELECT
  metadata->>'domain' AS domain,
  thought_type,
  COUNT(*) AS count,
  MAX(created_at) AS last_entry
FROM thoughts
WHERE tenant_id = current_setting('app.tenant_id')::uuid
GROUP BY metadata->>'domain', thought_type;

-- Entity presence across domains
CREATE VIEW cross_domain_entities AS
SELECT
  e.canonical_name,
  e.type,
  ARRAY_AGG(DISTINCT t.metadata->>'domain') AS domains_present,
  COUNT(DISTINCT t.id) AS thought_count
FROM entities e
JOIN edges ed ON ed.dst_id = e.id
JOIN thoughts t ON t.id = ed.src_id
GROUP BY e.id
HAVING COUNT(DISTINCT t.metadata->>'domain') >= 2;

-- Recent thoughts by domain
CREATE VIEW recent_by_domain AS
SELECT
  metadata->>'domain' AS domain,
  thought_type,
  LEFT(body, 120) AS preview,
  confidence,
  created_at
FROM thoughts
WHERE tenant_id = current_setting('app.tenant_id')::uuid
ORDER BY created_at DESC
LIMIT 50;
