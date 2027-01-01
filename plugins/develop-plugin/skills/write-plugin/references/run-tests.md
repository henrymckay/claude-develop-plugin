# Run the tests

How a case for `claude plugin eval` is chosen, graded and run; `SKILL.md`, Prove it, says which scores prove an edit.
Use the tool rather than a runner of your own, except for a skill in no plugin, tried in fresh sessions in a scratch folder.
`claude plugin eval init` drafts a suite, `skill-creator` compares two versions blind, and code.claude.com/docs/en/plugin-evals lists every field (facts here checked there on 2027-01-01).

## Try it rough first

- **Try today's version before you write a scaffold, grader or runner**: a throwaway prompt in a scratch folder, its result read by eye.
  Three large projects took over a third of a budget before plain Claude scored 90 to 100% on all three.
- **Run it once with the plugin and once without, then twice more where either fell short.**
  Before you say Claude does well without a rule, give the case, or a new skill's typical tasks, to three fresh subagents on the user's everyday model: one run usually misses a one-in-three failure.
- **Drop an idea that passes, whatever it cost**, unless it is a cheap guard, tagged `guard`, which shows that an edit does no harm, such as a cut that must lose no exception.
  A kept case is exempt: today's version passes it by design.
  Name each idea dropped in the report.
- **Do one real job with a changed plugin's first draft**, before its text is polished; the cost problem one such job showed came hours late.
- **Prefer what has told versions apart cheaply**: small cases from real failures, and a blind reader hunting for faults in finished work.
  Whole rebuilds did so worst for the money.

## Write a case

- **Write it before the edit, from a real failure and never from the fix**, named for what it guards, in the user's everyday words and on a made-up subject any reader knows.
  Keep the failure's shape and never the user's data, since a plugin may be public.
- **Hold it to its rough try by a line of fixed form in its `description`**: `Tried <date> on <version>: fell short` or `Tried <date> on <version>: passed, kept as a guard`, the date as `2027-01-01` and the version `plain Claude` where the plugin has none yet.
  Fold that field (`description: >-`), or the line's own colon makes it invalid YAML, which `claude plugin eval` refuses.
  `check_skill.py` names a behaviour case (any not tagged `trigger`) without the line, and one that passed and is not tagged `guard`.
- **Have a fix's second case written from the cause's sentence**, by an agent that has not seen the fix: same cause, nothing else in common.
- **Let no part of a case give away what the skill is there to say**, but for its graders and its `description`, which is for people and never reaches the run: where any other states a rule, following it shows the rule neither to work nor to be needless.
- **Give it the conditions of the failure**: every plugin installed, or a scaffold with the work half done, since a one-line prompt passes where a long build missed the skill.
- **Ask whether a bad skill could pass it, whether a good one could fail it, and whether the user would care about what it measures**; rewrite one that fails any of the three.
- **Give every skill a case that should load it and one that checks what it then does.**
  Only beside the neighbour it is likeliest to be confused with, add one that should not load it (a `tool_used` grader on `Skill` with `min: 0` and `max: 0`): every case is a paid session.
  For the same reason no two cases catch the same failure, a fix's second case apart.

## Grade the result

- **A win is a better result than plain Claude's, never a step taken**: `regex` on a file's contents (`target: { source: file, path: <path> }`), or `llm` on the short closing message, with PASS and FAIL each stated as something to look for.
- **Graders on the method only show that a step ran** (`tool_used`, `tool_order`), so start their names with `method-` or `skill-fired`, report them apart, and count no win on them alone.
- **Accept every right wording**: try each pattern on a right answer worded two ways and on a wrong one.
- **Know what the targets miss**: `files` holds the paths Claude created, not their contents, and `file_exists` passes over a file the scaffold wrote.
- **Look wherever the plugin's rules let a thing be put**, and fail only where it is in none: a case that read `SKILL.md` alone failed a tidy-up that had moved rules to a reference.

## Lock it before the edit

A case is locked once somebody other than its writer has checked it: by seeing it fail today for the reason the report gives or, for a new suite, by a `develop-plugin:fresh-reader`.
After that it changes only where it was wrong, never by the skill's editor, and the report lists each change.

**Keep some of a suite hidden** from whoever edits, about a quarter by default (2026-12), so that an edit fitted to the visible cases shows.
Keep them outside the repository and never write their path in it: it comes from the prompt or your own memory.
Whoever runs them copies them into a scratch copy of the plugin, deletes it afterwards, checks that `git status --short` shows nothing new and returns only names and scores.
Replace one an editor has read, and one that fails, which joins the visible set.

## Match the user's settings

Both sides run on what the user has every day, or the scores flatter the skill:

- **Model and effort**: `--model` names their everyday model, effort not raised, for a trigger case too: a skill that fires for a stronger model can stay silent for theirs.
- **Their `CLAUDE.md`**: a run leaves it out, which weakens plain Claude, so add its text with `append_system_prompt`, in a scratch copy and never in the repository.
- **Every plugin they use**: run a case that needs several from a scratch folder holding copies of them all, since the tool refuses a plugin outside its target folder.
- **The judge**: try it on a right answer laid out another way, and name a stronger one with `--judge-model` where it fails that, as the default once did.
  A trigger case keeps the default.

## Run it

```bash
claude plugin eval . --case <name> --runs 3 --model <model> --judge-model <judge> --ablation none --scaffold --allow-tools Write Edit --max-cost-usd <usd> --no-publish --trust-plugin
```

- **Pass `--trust-plugin` and `--scaffold` only for a plugin whose source you have read**: the first stands in for the trust prompt, and the second runs the case's own script as the user, outside the sandbox.
- **Keep `--no-publish`**, or the report goes to claude.ai.
- **`--max-cost-usd` takes the user's limit or, with nobody present, twice your estimate** (`run-agents.md`, Pay for a step); else leave it out.
  It is checked before each run starts; past it the tool stops with partial results and exit code 2.
- **Measure plain Claude once**, by `--ablation with-without`, and again only when the case or the model changes; the runs between, and every trigger case, keep `none`.
- **Raise a long case's limits in its `prompt.md`**: the defaults are 10 turns and 300 seconds.
- **List `Agent` under a trigger case's `disallowed_tools`** where its skill hands work to a subagent: leaving it out of `allowed_tools` does not withhold it, and the subagent runs the whole job at many times the cost.
- **Where the tool cannot run**, give fresh subagents the case with and without the skill's text.

## Read the scores

- **Take them from `aggregate-result.json`**, on the result graders alone, with the cost of a run beside each; flag a case with the same result at more than twice plain Claude's cost.
- **Give each version, old and new, three more runs where the result is closer than `SKILL.md`, Prove it, asks for.**
- **Read why plain Claude failed before counting a win**, since a command the sandbox blocks fails on both sides and flatters whichever got round it.
- **Rerun a case that scores 0 at no cost with an API or timeout note**: it never reached the model.
- **Return every score**, "not run" included, each failing grader's words as printed, the commands and the result files, and never explain a failure away.
