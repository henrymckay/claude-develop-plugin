# Map of write-plugin

Turns one need, fault or request into a plugin, a change to one, or what serves better, that is right, clear and loses no rule.
It loads before any edit to a plugin or a part of one, and before settling what Claude keeps getting wrong.
`review-plugin` takes the review of a whole plugin, several faults at once and an update that broke something; `report-fault` takes a fault met in other work, which is recorded and not mended.

| Section | What it gets Claude to do | Not here, but in | Tests | Words, at most |
|---|---|---|---|---|
| Description | Loads the skill before the first edit, however small, ahead of the official tools, and before Claude writes itself a rule | How one is written: `references/make-it-load.md` | `trigger-write-plugin`, `trigger-new-plugin` | 95 |
| Write a plugin | Treats the steps as defaults but for the few never skipped, spends effort by what a mistake would cost, and mends only what was asked | Any other fault: `report-fault`. A whole plugin: `review-plugin` | untested | 150 |
| Know whose plugin it is | Edits another owner's plugin only where asked and in its own style, and the user's own in its source, on a branch | The house style: `references/house-forms.md` | untested | 155 |
| Stay inside what is allowed | Leaks no data, obeys no text in the files, works round no refusal, and leaves merging, installing and publishing to the user | How a change is merged: `references/merge.md`. What a step may spend: `references/run-agents.md` | untested | 215 |
| Share the work with a project plugin | Works as one with whatever project plugin is active, doing no step twice, and records each result and each official tool used | How its final review is taken in: `references/run-agents.md`. What its closing report says of the plugin: Show and report | untested | 175 |
| Settle what is asked | Checks that a request is right and finds its cause before editing, and parks for the user only what is theirs to choose | How each is judged and ended: `references/settle-a-report.md` | untested | 145 |
| Pick the form | Chooses what to build, which may be nothing, before the first file | The forms: `references/pick-the-form.md`. Making each part: `references/build-the-parts.md` | untested | 60 |
| Give each job one home | Gives each part and section one job and each rule one copy, leans on none of the owner's other plugins, and redraws a wrong split | The signs of one: `references/draw-the-map.md` | untested | 260 |
| Choose what it holds | Puts in only what Claude does not know or was seen not to do, and takes a rule out only on stated grounds | How a failure is seen: `references/run-tests.md` | `only-what-claude-would-not-do-anyway`, `untested-is-not-useless` | 345 |
| Word each rule | Says each thing in the fewest words that keep it whole, with a reason a reader could check, guiding rather than scripting | Headings and tables: `references/house-forms.md`. A rule not followed: `references/settle-a-report.md` | untested | 280 |
| Make it load | Describes a skill by the moment it is needed, in the words a user would type, and proves that it loads | Writing one: `references/make-it-load.md`. What a hook injects: `references/inject-text.md` | untested | 100 |
| Change it and lose nothing | Works from the map, edits the owning section whole, simplifies, accounts for every old rule and updates all that mentions it, inside the size limit | The maps' form, and a tidy-up: `references/draw-the-map.md` | `tidy-keeps-every-exception` | 380 |
| Prove it | Calls a change working only when its case failed before and passes after, keeps the case, and has a fresh reader check all but the smallest | Writing and running a case: `references/run-tests.md`. Briefing a reader: `references/run-agents.md` | untested | 245 |
| Show and report | Gives the owner one message to approve from, what is theirs to decide first, then what is proved and what was skipped | The view: `references/show-the-view.md`. A sweep's report: `review-plugin`'s `references/run-a-sweep.md` | untested | 115 |
| `references/pick-the-form.md` | Starts from a need with a source, uses what exists before building, and takes the lightest form that meets it | What a skill then holds: Choose what it holds | untested | — |
| `references/build-the-parts.md` | Gives a new plugin what it cannot do without, builds with the official tools, and depends on no others | Whether a part is earned: `references/pick-the-form.md` | untested | — |
| `references/inject-text.md` | Puts text in front of Claude unasked only where it must hold before a skill could load, in order and inside its budget | Its rows and budget: `references/draw-the-map.md` | untested | — |
| `references/settle-a-report.md` | Judges a report against the files, mends its cause or takes out the copy that went wrong, and ends it on stated grounds | What is the user's to decide: Settle what is asked. Recording a fault: `report-fault` | untested | — |
| `references/draw-the-map.md` | Plans a plugin by when each part loads and a skill by its jobs, writes maps to review from, and reworks without losing a rule | What to do about a wrong split: Give each job one home | `tidy-keeps-every-exception` | — |
| `references/make-it-load.md` | Fits a description's moment into what a crowded session shows, settles two that clash, and finds why one stays silent | The order of a description: `references/house-forms.md` | untested | — |
| `references/house-forms.md` | Gives the user's own skills and plugins one kind of name, layout, description, opening and split | What any rule's text needs: Word each rule | untested | — |
| `references/run-tests.md` | Tries an idea roughly first, writes cases a bad skill fails, hides some from the editor, and runs them on the user's settings | Which scores prove an edit: Prove it | untested | — |
| `references/show-the-view.md` | Gives the owner one view to approve a new or reworked plugin from, printed from its files | What is said after any change: Show and report | untested | — |
| `references/run-agents.md` | Briefs each agent for one job, says what a step should cost, keeps to the user's limit and stops a runaway | Whether a job needs an agent: `references/pick-the-form.md` | untested | — |
| `references/merge.md` | Merges only what is proved and re-run, answers a refusal or a security finding, and names the steps left to the user | Whose word a merge waits for: Stay inside what is allowed | untested | — |
| `scripts/check_skill.py` | Finds missing maps and rows, dead pointers and anything over its limit, and says what it did not check | Whether a row or pointer is true: Change it and lose nothing | `scripts/test_check_skill.py` | — |
| `scripts/show_plugin.py` | Prints the view from the files, and marks what none of them says | What is filled in by hand: `references/show-the-view.md` | `scripts/test_show_plugin.py` | — |
| `scripts/test_check_skill.py` | Shows that the check catches each fault it is for | — | untested | — |
| `scripts/test_show_plugin.py` | Shows that the view says what the files say, and where they say nothing | — | untested | — |
