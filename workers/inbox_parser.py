# © 2026 Eryk Orłowski. Licence: MIT. See LICENSE-CODE.
# workers/inbox_parser.py — run as cron every 6 hours

"""
Generic inbox parser: reads ---TYPE--- delimited blocks from
/inbox/sessions_raw.md and dispatches them for L1 ingestion.

This file provides the parsing framework. Implement domain-specific
handlers in your instance by adding entries to BLOCK_HANDLERS.
"""

import os
import re
from pathlib import Path
from datetime import datetime


# --- BLOCK HANDLER REGISTRY ---
# Map block types to handler functions.
# Add your domain handlers here.
# Each handler receives (block: dict, tenant_id: str) -> None
BLOCK_HANDLERS: dict = {
    # 'COOK_RECIPE': handle_cook_recipe,
    # 'MY_DOMAIN_NOTE': handle_my_domain_note,
}


def process_inbox(tenant_id: str,
                  inbox_path: str | None = None) -> None:
    """
    Parses inbox.md blocks and dispatches to registered handlers.
    """
    if inbox_path is None:
        inbox_path = os.environ.get('INBOX_PATH')
        if not inbox_path:
            raise ValueError("inbox_path not provided and INBOX_PATH env var not set")
    content = Path(inbox_path).read_text(encoding='utf-8')
    blocks = parse_blocks(content)

    for block in blocks:
        btype = block.get('type')
        handler = BLOCK_HANDLERS.get(btype)
        if handler:
            handler(block, tenant_id)
        elif btype == 'GENERIC_NOTE':
            ingest_note(
                body=block.get('body', ''),
                domain=block.get('domain', 'generic'),
                thought_type=block.get('thought_type', 'generic'),
                metadata={k: v for k, v in block.items()
                          if k not in ('type', 'body', 'domain', 'thought_type')},
                tenant_id=tenant_id
            )
        else:
            print(f"Warning: unknown block type '{btype}', skipping")

    archive_processed_blocks(inbox_path)


def parse_blocks(content: str) -> list[dict]:
    """Parse ---TYPE--- delimited blocks from inbox.md."""
    pattern = r'---(\w+)---\n(.*?)(?=\n---\w|$)'
    matches = re.findall(pattern, content, re.DOTALL)
    blocks = []
    for block_type, block_body in matches:
        block = {'type': block_type}
        for line in block_body.strip().split('\n'):
            if ':' in line:
                key, _, value = line.partition(':')
                block[key.strip().lower()] = value.strip()
        blocks.append(block)
    return blocks


def archive_processed_blocks(inbox_path: str) -> None:
    """Move processed blocks to archive (clear inbox)."""
    archive_path = inbox_path.replace(
        '.md', f'_archived_{datetime.now().strftime("%Y%m%d_%H%M%S")}.md')
    Path(inbox_path).rename(archive_path)
    Path(inbox_path).write_text(
        "<!-- /inbox/sessions_raw.md — the only file you edit manually -->\n"
        "<!-- Cron every 6h: worker parses and ingests to L1 -->\n"
        "<!-- Blocks delimited by ---TYPE--- -->\n\n",
        encoding='utf-8'
    )


# --- STUB DB FUNCTIONS ---
# Implement these with actual Supabase/Postgres connections.
def ingest_source(url, tenant_id, force_reingest=False): ...
def ingest_note(body, domain, thought_type, metadata=None,
                entity_links=None, tenant_id=None): ...


if __name__ == '__main__':
    tenant = os.environ.get('TENANT_ID')
    inbox = os.environ.get('INBOX_PATH')
    if tenant:
        process_inbox(tenant, inbox)
    else:
        print("Error: TENANT_ID environment variable required")
