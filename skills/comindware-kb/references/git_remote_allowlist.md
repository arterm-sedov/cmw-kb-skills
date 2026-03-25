# Git remote allowlist — canonical local docs (tier 1)

Tier 1 in `SKILL.md` applies only when the **workspace root** (or documented docs root) is a Git repository and **at least one** remote URL matches the canonical Comindware Platform v5 Russian MkDocs source.

## Canonical repository

- **GitHub:** `arterm-sedov/cbap-mkdocs-ru`
- **Default branch for published docs mirror in URLs:** `platform_v5` (used for GitHub raw tier; local clone may be on any branch—still tier 1 if remotes match)

## Match rules (substring match, case-insensitive)

Treat a remote as **allowed** if the fetch URL contains **any** of:

- `github.com/arterm-sedov/cbap-mkdocs-ru` (HTTPS)
- `github.com:arterm-sedov/cbap-mkdocs-ru` (SSH)

Examples that **match**:

- `https://github.com/arterm-sedov/cbap-mkdocs-ru.git`
- `git@github.com:arterm-sedov/cbap-mkdocs-ru.git`

## Forks

Contributors often have:

- `origin` → their fork (`myuser/cbap-mkdocs-ru`)
- `upstream` → `arterm-sedov/cbap-mkdocs-ru`

**Instruction:** Check **all** remotes (`git remote -v`). If **any** remote matches the allowlist, tier 1 is allowed. Optionally prefer confirming that `docs/ru` exists at the workspace root of that clone.

## Do not use tier 1 when

- No `.git` directory or remotes cannot be read.
- **None** of the remotes match the allowlist (e.g. unrelated product repo that happens to contain `docs/ru`).
- User is in a **different** repository; use tiers 2–4 instead.

## Extending the allowlist

If your company uses a **public** org fork with the same `docs/ru` layout (e.g. `myorg/cbap-mkdocs-ru`), add its `github.com/myorg/cbap-mkdocs-ru` pattern here and mirror the same substring rule in agent instructions if you maintain a private fork of this skill.
