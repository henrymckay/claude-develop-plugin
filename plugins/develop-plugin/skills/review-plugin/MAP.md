# Map of review-plugin

Finds and puts right what is wrong with a whole plugin, whether or not anybody reported it.
It loads before a review or an audit of a skill, plugin or marketplace, before several faults are worked through, and before a bad update is undone.
`write-plugin` takes one fault or change, and makes every edit found here; `report-fault` takes a fault met in other work.

| Section | What it gets Claude to do | Not here, but in | Tests | Words, at most |
|---|---|---|---|---|
| Description | Loads the skill before a review, a sweep or the undoing of an update, ahead of a general review, and not for one change or for vetting a plugin to install | How a description is written: `write-plugin`'s `references/make-it-load.md` | `trigger-review-plugin`, `skip-review-plugin` | 90 |
| Review the plugin | Loads `write-plugin` before the first check, leaves another owner's plugin alone, and picks the reference for a sweep, an update to undo or a reworked plugin to judge | When an edit there is allowed: `write-plugin`, Know whose plugin it is | untested | 80 |
| Go over the whole of it | Reads every file, makes every check that fits, and lists the faults worst first | Mending what it finds: `write-plugin`, Settle what is asked | `sweep-looks-past-the-report` | 80 |
| Check the split | Finds two plugins, skills, sections or injected texts doing one job, a job with no home, a rule said both ways and a pointer that misleads or names another owner's plugin | What makes a split right: `write-plugin`, Give each job one home. The signs of a wrong one: `write-plugin`'s `references/draw-the-map.md` | `sweep-looks-past-the-report` | 190 |
| Read the skills | Finds a description that no longer matches, a stale fact, an overfitted rule, a file that has grown and what a new model no longer needs | Whether a rule may then go: `write-plugin`, Choose what it holds | `sweep-looks-past-the-report` | 180 |
| Run the wiring | Runs the check of each hook, manifest, map and agent, and of whether each pointer lands, rather than reading it | What injected text may say, and its limit: `write-plugin`'s `references/inject-text.md` | untested | 380 |
| Hold the other files against today's repository | Finds a README, plan, start-up text or memory that is no longer true, out of order or over its budget | Where a budget is set: `write-plugin`'s `references/draw-the-map.md` | `sweep-looks-past-the-report` | 230 |
| Look through real use | Reads what sessions really did and what Claude Code's own audits say, for the skill that was skipped and never reported, and the decision that recurs and should be a default | How a trial build is run: `references/trial-build.md` | untested | 200 |
| `references/run-a-sweep.md` | Works through many faults in order of harm, issues and local records alike, makes every check whatever the brief names, and ends in one pull request and three records, the project plugin's own where one is active | Settling each fault: `write-plugin`, Settle what is asked. Cost and limits: `write-plugin`'s `references/run-agents.md`. Merging: `write-plugin`'s `references/merge.md` | `sweep-looks-past-the-report` | 610 |
| `references/undo-an-update.md` | Confirms that the update is to blame, puts the old version back under a new number, and only then mends it | The mending: `write-plugin`, Settle what is asked | untested | 160 |
| `references/outside-review.md` | Has the strongest model judge a reworked plugin by the same questions each time | Judging one change: `write-plugin`, Prove it | untested | 300 |
| `references/trial-build.md` | Tries the plugins on a real project, safely, against plain Claude | A small real job for a first draft: `write-plugin`'s `references/run-tests.md` | untested | 220 |
