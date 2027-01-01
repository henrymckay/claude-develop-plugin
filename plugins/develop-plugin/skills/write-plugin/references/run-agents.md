# Run agents

How an agent is briefed, and what a paid or unwatched step may spend.

## Brief an agent

- **Give each one job, the files it needs and an expected cost**, and check what it spent before starting the next.
- **Tell `simplify`** that the files instruct a model, to keep to what you were asked to change, to find repeats and to lose no rule, exception, number or reason.
  Where it cannot run, reread the whole skill as a stranger would, and say so.
- **Give a fresh reader the need, both versions and any test results, never your reasoning.**
  A rewrite, or several skills changed together, gets two, one holding old against new and one new against the need, which once found six lost rules and twenty needs unmet.
  Together they are the one fresh review.
  Where a project plugin orders a final review, give the reader its questions too, then make only its checks still unmade (a security check, say), with the skills as the code under review, and record the result where that plugin looks.
- **Where `develop-plugin:fresh-reader` cannot start**, as where the plugin is not loaded, give a general agent the text of `agents/fresh-reader.md`, with the plugin's real path for the variable, and `write-plugin` to read first; where no agent can, say that one session edited and judged.
- **Take a second opinion, never in the fresh reader's place**, from `plugin-dev`'s `plugin-validator` and `skill-reviewer`, where installed.
  The second's advice on what a skill says yields to this plugin's, but for the exception in `build-the-parts.md`, Build with the official tools.
- **Let one editor hold a skill at a time.**
  Editors on different skills work side by side only in a worktree each, on branches from `main`.
- **Judge, edit and check on no less than the session's own model and effort.**
- **In a headless run, keep agents in the foreground**, with `CLAUDE_CODE_PRINT_BG_WAIT_CEILING_MS=0` as backstop, since the run otherwise ends ten minutes after its last turn (docs, headless page, 2027-01-01).

## Pay for a step

- **Say what a paid step should cost before it starts.**
  Set no limit of your own.
- **Under the user's limit, take on a report or a round of mending only while what is left still covers what finishes it**: every check, the simplify pass, the fresh reader, any other review due and the pull request.
  Then take on no more, finish those and say why.
- **Whoever sets a limit for one round counts the same in it**, and where it cannot cover them asks before the round, not after.
  With nobody present, mend only what it covers to the finish, and report the rest with what it would cost.
- **Stop an agent that passes twice its figure and look at it** (a default, 2026-12), which allows for a poor estimate but not a runaway; the outside review is excepted.
- **With nobody present, stop at a clean commit once the run has spent twice its own estimate**, and say so and how to take it up again.
- **Treat a usage limit as a pause**: list what is settled and resume at the first step that is not.
