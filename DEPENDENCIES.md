# Dependencies

## Accounts and services

- **This GitHub repository** — public, free; the source, the `skill-feedback` issues and the check on each push; removed by archiving it.
- **[`henrymckay/claude`](https://github.com/henrymckay/claude)** — the marketplace list this plugin is installed from, which pins it by commit; the master of `hooks/shared.md` and `hooks/session-start.sh`; the signed requirements and decisions, in its `PLAN.md`, until this repository has a plan.

No credential is held here.

## Tools

- **Claude Code 2.1.358** — the version the plugin was last proved on (2026-12-31); `claude plugin validate --strict` and `claude plugin eval` come with it.
- **`python3`** — runs `check_skill.py` and `show_plugin.py`, standard library only, both tested on 3.9 and 3.15 (2026-12-31).
- **`sh`** — runs `session-start.sh`.
- **GitHub Actions** — `actions/checkout`, pinned by commit in `check.yml`.

## Plugins

- **`skill-creator`, `plugin-dev`** — Anthropic's official marketplace; optional, and `write-plugin` says what to do without them.

## Records

Rows in `costs.csv` and `verification.csv` up to 2026-12-31 are copies of rows in `claude`, where some cover other plugins too: never add the two files together.
