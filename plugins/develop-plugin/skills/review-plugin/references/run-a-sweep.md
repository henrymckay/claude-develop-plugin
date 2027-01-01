# Run a sweep

One pass through several faults at once, in one plugin or all of the user's own, when they ask for it.
Where the repository's plan or a scheduled task's prompt says otherwise, it wins, but never over `write-plugin`, Stay inside what is allowed.

## Work through the reports

1. **Gather them**: `gh issue list -R <owner>/<repo> --label skill-feedback --limit 500`, in the repository the user's `CLAUDE.md` names and each plugin's `repository`.
   Where GraphQL is blocked, as in the cloud: `gh api 'repos/<owner>/<repo>/issues?labels=skill-feedback&state=open'`.
   Read the open records under `~/.claude/plugin-faults/` too, and an old `~/.claude/skill-feedback.md` while there is one; mark each settled once it is.
2. **Look through real use** (`SKILL.md`), and record what you find, unasked, one fault per cause, as `report-fault`, Find where it goes and Record it once, say.
3. **Settle first what cost the user most**: a wrong result, lost work or a rescue, then wasted money, then untidiness.
4. **Make every other check in `SKILL.md`**, whatever the brief names: a sweep told to "settle these issues" stopped there and left a README describing a removed folder.
   Have a `develop-plugin:fresh-reader` read each plugin whole, told which checks are already made.
   Where a project plugin is active, run the checks of its review that are left, with the skills as the code under review, never a second review.
5. **Test in rounds**: once a skill's edits are all in, its own cases; once a plugin's are, every visible case, then only the failures and their skills' cases.
   Fix in up to three rounds by default (2026-12), since each is a paid run, then run every case once more, then the hidden ones.
   Let the scores decide the work: a skill that does its job gets a map and its duplicates merged, no more, and a minor failure that outlasts a fix is reported, not chased.
6. **Where a plugin was reworked, get the outside review** by `outside-review.md`.
7. **Open one pull request from one branch**, so the user reads every change in one place before it is installed.

## Stop and report

Stop when a plugin still fails after its last round of fixing, saying what to cut, or when Claude Code refuses something the rest needs.

## Record the sweep

- **Commit each skill's fixes together and apart from other skills'**, not one per fix, so that they are read as one.
  Give its word count before and after, from `wc` and not from memory.
- **The pull request's body is the report** (`write-plugin`, Show and report), the user's part on one screen with the number of the plan's decisions still unsigned, then the view of any plugin the sweep reworked.
  It adds every claim marked re-run or only read, every check by name as done or skipped with why, and the cost against the estimate, the outside review's apart.
  For the next sweep it gives each size that `SKILL.md`, Read the skills, compares, with why any grew.
- **Keep three records**, in the project plugin's own form where one is active, each made where missing in the user's own repository only:
  - `DEPENDENCIES.md`: what the plugins need, each hook's interpreter with the oldest version it supports, the Claude Code version the hooks were last proved on, the tracker, and any scheduled task by name, never its id;
  - `costs.csv`: a row per model for each sweep, trial build and outside review, from its transcripts or, marked in a `source` column, from `claude plugin eval`; an unknown figure is left blank, never guessed;
  - `verification.csv`: a dated result for each thing the plan says is verified.

  No fact sits in two, and no summary across them is kept.
