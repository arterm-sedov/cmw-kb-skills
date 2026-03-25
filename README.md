# CMW Platform KB agent skills

**This file is for people.** Coding agents do not load repository READMEs by default. Every **agent-facing** instruction lives in the skill and its references:

- **[skills/cmw-kb/SKILL.md](skills/cmw-kb/SKILL.md)** — source priority, when to use the skill, citations, language rules
- **[skills/cmw-kb/references/](skills/cmw-kb/references/)** — canonical URLs, Git remote allowlist for local tier, MCP client setup

## What this repo is

A small **agent skill** so assistants can answer **CMW Platform v5.0** questions from official paths (local canonical docs when applicable, optional MCP, public ingestion markdown, GitHub raw)—instead of guessing.

| For humans | Path |
|------------|------|
| Skill package (copy this folder into your agent’s skills dir) | `skills/cmw-kb/` |

## Source repository

- **GitHub:** [arterm-sedov/cmw-kb-skills](https://github.com/arterm-sedov/cmw-kb-skills)

Clone into any directory name you like; only the **remote** URL matters for `git pull` / `git push`.

## Installing the skill (for you or your team)

Copy the skill folder into wherever your product expects skills (example paths vary by tool):

```bash
cp -r skills/cmw-kb ~/.agents/skills/
```

Then ensure your agent discovers that folder per its documentation.

## Optional: MCP for Cursor-style clients

If you want the KB over MCP, configure the server using the human-oriented notes in:

- [skills/cmw-kb/references/mcp_client_setup.md](skills/cmw-kb/references/mcp_client_setup.md)

Public URLs (ingestion, GitHub raw) are listed in:

- [skills/cmw-kb/references/urls.md](skills/cmw-kb/references/urls.md)

## Maintenance (optional)

To bulk-replace legacy `comindware-kb*` / `Comindware` prose in **tracked text files** while keeping **`kb.comindware.ru` URLs intact**, run from the repo root:

```bash
python scripts/apply_cmw_rename.py --dry-run
python scripts/apply_cmw_rename.py
```

The script skips its own source file so regex literals stay valid.

## License

MIT — see [LICENSE](LICENSE).
