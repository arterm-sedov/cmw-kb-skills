# Comindware Platform KB agent skills

Agent skills for answering **Comindware Platform v5.0** questions from **authoritative** sources (local canonical docs clone, public MCP, public ingestion markdown, or GitHub raw)—so agents do not guess product behavior.

## Skills

| Skill | Description |
|-------|-------------|
| `comindware-kb` | Source-priority workflow: git-gated local `docs/ru`, MCP KB tools, ingestion `.md`, GitHub raw fallback |

## Why this exists

Generic web search and model priors are unreliable for **exact** platform behavior, UI paths, and supported configuration. This skill steers agents through a **fixed order** of official or mirror sources and requires **citations** when claiming facts from documentation.

## Prerequisites

- **None required** for tiers 2–4 (public HTTPS and optional MCP).
- **Tier 1 (local)** applies only when the workspace is a Git clone whose remotes match the canonical documentation repository (see [skills/comindware-kb/references/git_remote_allowlist.md](skills/comindware-kb/references/git_remote_allowlist.md)).

## MCP setup (optional, recommended)

Configure your agent client to use the Comindware KB MCP server. Step-by-step notes for Cursor-style clients:

- [skills/comindware-kb/references/mcp_client_setup.md](skills/comindware-kb/references/mcp_client_setup.md)

Canonical URLs (ingestion, GitHub raw) are listed in:

- [skills/comindware-kb/references/urls.md](skills/comindware-kb/references/urls.md)

## Installation

Copy the skill into your agent’s skills directory (same idea as other skill collections):

```bash
# Example: Cursor / Claude Code style user skills folder
cp -r skills/comindware-kb ~/.agents/skills/
```

Or point your tool at the folder containing `SKILL.md` per your product’s skill discovery rules.

## Quick start (agent)

1. If this workspace is the **canonical** docs repo (remote allowlist + `docs/ru`), search and read Markdown there first.
2. Else if **MCP** KB tools are available, read tool schemas and query the KB.
3. Else **fetch** the public LLM ingestion markdown.
4. Else **bootstrap** from GitHub **raw** `toc.md` / `guides_toc.md`, then open specific `.md` paths.

Details are in [skills/comindware-kb/SKILL.md](skills/comindware-kb/SKILL.md).

## License

MIT — see [LICENSE](LICENSE).
