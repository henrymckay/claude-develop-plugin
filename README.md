# 🧰 claude-develop-plugin

A [Claude Code](https://code.claude.com/docs) plugin that writes other plugins from a need and keeps improving them, without their growing into a mess.

## 📦 What it holds

- **[`write-plugin`](plugins/develop-plugin/skills/write-plugin)** makes or changes a plugin, a skill or whatever serves better, and loses no rule on the way.
- **[`review-plugin`](plugins/develop-plugin/skills/review-plugin)** finds what is wrong with a plugin in use, works through its reports and undoes a bad update.
- **[`fresh-reader`](plugins/develop-plugin/agents/fresh-reader.md)** is an agent that checks work it had no part in.
- **A hook** has Claude record each gap it meets in a skill.

Each skill's `MAP.md` says in a line what every section gets Claude to do.

## 🛠️ Install

It is listed in the [`claude`](https://github.com/henrymckay/claude) marketplace, beside the plugins it was made for, and works without them.

```bash
claude plugin marketplace add henrymckay/claude
claude plugin install develop-plugin@henrymckay
```

> [!NOTE]
> Skill gaps are filed as GitHub issues by default.
> On a machine whose work must not reach a public tracker, run `/plugin configure develop-plugin@henrymckay` and set `feedback` to `file`.

## 🔁 Change it

1. Work on a branch and try it with `claude --plugin-dir plugins/develop-plugin`.
2. Run the checks and the tests below.
3. After the merge, put the new commit in `develop-plugin`'s entry in the [marketplace list](https://github.com/henrymckay/claude/blob/main/.claude-plugin/marketplace.json), which pins it, so nothing reaches an install unreviewed.

```bash
cd plugins/develop-plugin
claude plugin validate --strict .
python3 skills/write-plugin/scripts/check_skill.py . --needs-map skills/write-plugin skills/review-plugin
claude plugin eval . --ablation none --no-publish --trust-plugin --scaffold --allow-tools Write Edit Bash
```

`hooks/shared.md` and `hooks/session-start.sh` are copies.
Their master is in `claude`, under `plugins/write-code/hooks`, and a [check](.github/workflows/check.yml) fails when they differ.

## 🗂️ Records

- **[`DEPENDENCIES.md`](DEPENDENCIES.md)** lists what it needs.
- **[`costs.csv`](costs.csv)** and **[`verification.csv`](verification.csv)** hold what each round cost and proved.
- **[`PLAN.md`](PLAN.md)** holds the requirements, the decisions and what comes next.
- **History before 2026-12-31** is in `claude`, up to commit [`9abad23`](https://github.com/henrymckay/claude/commit/9abad23a7ff6823a930ce193751e394c5c6fbf72), where the plugin was `maintain-plugin`. An issue number in a record from before then is one of `claude`'s.
