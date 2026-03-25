# Canonical URLs — Comindware Platform v5 KB

Use these in the source-priority workflow from `SKILL.md`.

## Official LLM ingestion (single markdown)

- **URL:** `https://kb.comindware.ru/platform/v5.0/kb.comindware.ru.platform_v5_for_llm_ingestion.md`
- **Role:** Tier 3. Large file possible—navigate by headings or fetch in chunks; retry once on transient HTTP errors.

## Public MCP server (tools may include KB articles)

- **Base URL (example with tool filter):** `https://ennoia.slickjump.org/gradio_api/mcp/?tools=get_knowledge_base_articles`
- **Role:** Tier 2. Requires an MCP client with HTTP/SSE support (not a plain browser GET). See [mcp_client_setup.md](mcp_client_setup.md).
- **Note:** The `?tools=` query may limit exposed tools; omit or adjust if you need the full tool list from that server.

## GitHub — human tree (do not scrape as primary machine path)

- **Tree UI:** `https://github.com/arterm-sedov/cbap-mkdocs-ru/tree/platform_v5/docs/ru`
- **Role:** For people browsing only. Agents should use **raw** URLs below.

## GitHub — raw content (tier 4)

- **Branch:** `platform_v5`
- **Raw base (prefix for paths under `docs/ru/`):**  
  `https://raw.githubusercontent.com/arterm-sedov/cbap-mkdocs-ru/platform_v5/docs/ru/`
- **Bootstrap index files (fetch these first):**
  - `https://raw.githubusercontent.com/arterm-sedov/cbap-mkdocs-ru/platform_v5/docs/ru/toc.md`
  - `https://raw.githubusercontent.com/arterm-sedov/cbap-mkdocs-ru/platform_v5/docs/ru/guides_toc.md`
- **Article example** (pattern): append relative path from repo, e.g.  
  `.../docs/ru/administration/some_article.md`

## Optional org mirrors

If your organization hosts a **verified** mirror of `arterm-sedov/cbap-mkdocs-ru` on the same branch layout, add its `raw.githubusercontent.com` (or equivalent) base under a team-internal fork doc—do not hardcode private URLs in the public skill without replacing them for your distribution.
