# © 2026 Eryk Orłowski. Licence: MIT. See LICENSE-CODE.
# workers/mcp_server.py — MCP server exposing all tools

"""
MCP (Model Context Protocol) server for Personal Knowledge OS.

Exposes tools split into:
- ingest_* (write L1)
- query_* (read L1)
- analysis_* (read L1 + LLM synthesis)

One contract for Claude, ChatGPT, Cursor, and the compiler.
Add domain-specific tools in your instance.
"""

from typing import Optional


# --- INGEST TOOLS (generic) ---

def ingest_source(url: str, tenant_id: str,
                  force_reingest: bool = False) -> dict:
    """
    Ingest a source by URL.

    COPYRIGHT POLICY:
    Stores URL + metadata only. Does NOT store full text.
    AI scoring based on metadata + max 150-word excerpt.
    Excerpt discarded after scoring — never persisted.

    Returns: {source_id, metadata}
    """
    raise NotImplementedError


def ingest_note(body: str, domain: str, thought_type: str,
                metadata: Optional[dict] = None,
                entity_links: Optional[list[dict]] = None,
                tenant_id: Optional[str] = None) -> dict:
    """Ingest any user note as a thought."""
    raise NotImplementedError


# --- QUERY TOOLS (generic) ---

def semantic_search(query: str, tenant_id: str,
                    domains: Optional[list[str]] = None,
                    thought_types: Optional[list[str]] = None,
                    limit: int = 10,
                    similarity_threshold: float = 0.75) -> list[dict]:
    """pgvector similarity search — cross-domain by default."""
    raise NotImplementedError


def get_entity_profile(entity_name: str, tenant_id: str) -> dict:
    """Retrieves all thoughts linked to an entity from ALL domains."""
    raise NotImplementedError


def query_thoughts(tenant_id: str,
                   domain: Optional[str] = None,
                   thought_type: Optional[str] = None,
                   since_days: int = 30,
                   limit: int = 20) -> list[dict]:
    """Query thoughts with optional domain and type filters."""
    raise NotImplementedError


# --- ANALYSIS TOOLS (generic) ---

def detect_blind_spots(tenant_id: str, domain: str = 'all',
                       since_days: int = 90) -> dict:
    """Compares domain distribution in sources vs thoughts."""
    raise NotImplementedError


def detect_contradictions(tenant_id: str,
                          domains: Optional[list[str]] = None,
                          thought_types: Optional[list[str]] = None,
                          similarity_threshold: float = 0.85) -> list[dict]:
    """Semantic similarity → LLM entailment check."""
    raise NotImplementedError


def find_cross_domain_patterns(tenant_id: str,
                               since_days: int = 90) -> list[dict]:
    """Semantic clustering of thoughts from all domains."""
    raise NotImplementedError


def generate_pattern_report(tenant_id: str,
                            period_start: str,
                            period_end: str,
                            report_type: str,
                            domain: str = 'all') -> dict:
    """Compiles L1 data and calls LLM for synthesis."""
    raise NotImplementedError


if __name__ == '__main__':
    print("MCP Server — Personal Knowledge OS")
    print("Run with FastAPI/uvicorn for production use.")
    print("See docs/system-overview.md for setup.")
