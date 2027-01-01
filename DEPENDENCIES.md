# Dependencies

## Accounts and services

- **This GitHub repository** — public, free; the source, the `skill-feedback` issues and the check on each push; removed by archiving it.
- **[`henrymckay/claude-marketplace`](https://github.com/henrymckay/claude-marketplace)** — the marketplace list this plugin is installed from, which pins it by commit; until 2027-01-01 the list was in `henrymckay/claude`.
- **[`henrymckay/claude`](https://github.com/henrymckay/claude)** — history only: the commits, issues and superseded decisions from before 2026-12-31; nothing here needs it to work.

No credential is held here.

## Tools

- **Claude Code 2.1.358** — the version the plugin was last proved on (2027-01-01); `claude plugin validate --strict` and `claude plugin eval` come with it, and the small model behind its prompt hooks runs the check after each reply.
- **Claude Code's own `/simplify`, `/doctor` and `/skill-doctor`** — called after an edit and in a review; the skills say what to do where one cannot run.
- **`gh`** — files and reads `skill-feedback` issues as the signed-in user; without it a fault goes in a local file.
- **`python3`** — runs `check_skill.py` and `show_plugin.py`, standard library only, both tested on 3.9 and 3.15 (2026-12-31).
- **GitHub Actions** — `actions/checkout`, pinned by commit in `check.yml`, and `@anthropic-ai/claude-code` from npm, pinned by version, to validate the plugin with no login.

## Plugins

- **`skill-creator`, `plugin-dev`** — Anthropic's official marketplace; optional, and `write-plugin` says what to do without them; removed with `claude plugin uninstall <name>@claude-plugins-official`.

## On the user's machine

- **`~/.claude/plugin-faults/`** — one file a fault, where no issue can be filed; delete the folder once its faults are settled.

## Records

Rows in `costs.csv` and `verification.csv` up to 2026-12-31 are copies of rows in `claude`, where some cover other plugins too: never add the two files together.
