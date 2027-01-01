# 🧰 claude-develop-plugin

A [Claude Code](https://code.claude.com/docs) plugin that Claude uses to make, change, check and mend any plugin by itself, without the plugin growing into a mess.

## 📦 What it holds

- **[`write-plugin`](plugins/develop-plugin/skills/write-plugin)** makes or changes a plugin, a skill or whatever serves better, loses no rule on the way, and gets a plugin to the people who will use it.
- **[`review-plugin`](plugins/develop-plugin/skills/review-plugin)** finds what is wrong with a whole plugin, works through several faults and undoes a bad update.
- **[`report-fault`](plugins/develop-plugin/skills/report-fault)** records a fault in a skill, met in the middle of other work, and goes back to that work.
- **[`fresh-reader`](plugins/develop-plugin/agents/fresh-reader.md)** is an agent that checks work it had no part in.
- **A hook** has a small model read each reply, and sends Claude to `report-fault` where a fault went unrecorded.

The plugin's [`MAP.md`](plugins/develop-plugin/MAP.md) says in a line what each part gets Claude to do, and each skill's `MAP.md` the same of its sections.

## 🛠️ Install

It is listed in [`claude-marketplace`](https://github.com/henrymckay/claude-marketplace), beside other plugins, and needs none of them.
It uses Anthropic's `plugin-dev` and `skill-creator` where they are installed, and says what to do where they are not.

```bash
claude plugin marketplace add henrymckay/claude-marketplace
claude plugin install develop-plugin@henrymckay
```

> [!NOTE]
> A fault in a plugin you can push to is filed as a GitHub issue on its repository; any other is kept in `~/.claude/plugin-faults/`.
> On a machine whose work must not reach a public tracker, run `/plugin configure develop-plugin@henrymckay` and set `feedback` to `file`.

## 🔁 Change it

1. Work on a branch and try it with `claude --plugin-dir plugins/develop-plugin`.
2. Run the checks and the tests below.
3. After the merge, put the new commit in `develop-plugin`'s entry in the [marketplace list](https://github.com/henrymckay/claude-marketplace/blob/main/.claude-plugin/marketplace.json), which pins it, so nothing reaches an install unreviewed.

```bash
cd plugins/develop-plugin
claude plugin validate --strict .
python3 skills/write-plugin/scripts/check_skill.py .
claude plugin eval . --ablation none --no-publish --trust-plugin --scaffold --allow-tools Write Edit Bash
```

## 🗂️ Records

- **[`DEPENDENCIES.md`](DEPENDENCIES.md)** lists what it needs.
- **[`costs.csv`](costs.csv)** and **[`verification.csv`](verification.csv)** hold what each round cost and proved.
- **[`PLAN.md`](PLAN.md)** holds the requirements, the decisions and what comes next.
- **History before 2026-12-31** is in `claude`, up to commit [`9abad23`](https://github.com/henrymckay/claude/commit/9abad23a7ff6823a930ce193751e394c5c6fbf72), where the plugin was `maintain-plugin`. An issue number in a record from before then is one of `claude`'s.
