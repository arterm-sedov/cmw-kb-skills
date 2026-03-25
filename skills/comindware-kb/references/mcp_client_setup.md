# MCP client setup — Comindware KB (HTTP/SSE)

The Comindware KB MCP endpoint uses **streamable HTTP** semantics. Clients must negotiate **SSE** (e.g. `Accept: text/event-stream`). **Do not** expect a normal browser GET to return a readable JSON page for automation—that path returns protocol-level errors without the right headers.

## Endpoint

Example (tool filter in query string):

```
https://ennoia.slickjump.org/gradio_api/mcp/?tools=get_knowledge_base_articles
```

- Omit `?tools=...` or add more comma-separated tool names if your server exposes additional KB tools and you want them visible to the client.
- After adding the server, **list tools** in the client and read each tool’s schema before calling (required in many agent environments).

## Cursor (conceptual)

Cursor MCP configuration is user-specific. Add an MCP server entry that points at the **URL above** using your Cursor version’s supported transport for **remote HTTP MCP** (often labeled streamable HTTP or SSE—follow current Cursor documentation).

Typical shape (illustrative—field names vary by Cursor version):

```json
{
  "mcpServers": {
    "comindware-kb": {
      "url": "https://ennoia.slickjump.org/gradio_api/mcp/?tools=get_knowledge_base_articles"
    }
  }
}
```

Restart or reload MCP after editing. Confirm the tool `get_knowledge_base_articles` (and others) appears in the MCP tool list.

## Troubleshooting

- **“Not Acceptable” / client must accept text/event-stream:** The endpoint expects an MCP client, not curl without SSE headers.
- **No tools listed:** Check URL, firewall, and whether `?tools=` filtered out everything.
- **Stale or empty KB:** Fall back to ingestion URL and GitHub raw per `SKILL.md`.

## Security note

This server is **public** as of skill publication. Do not send secrets or credentials into tool arguments; use KB queries only.
