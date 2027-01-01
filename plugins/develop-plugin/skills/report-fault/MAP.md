# Map of report-fault

Records a fault in a skill, met in the middle of other work, where somebody will mend it, and gets Claude back to that work.
It loads when a skill proves wrong, silent or at odds with another, or the user corrects what one should cover, in a session or a subagent.
`write-plugin` takes the mending of a fault, and every fault in a skill that is itself the work in hand; `review-plugin` takes several at once.

| Section | What it gets Claude to do | Not here, but in | Tests | Words, at most |
|---|---|---|---|---|
| Description | Loads the skill before Claude works round a fault or mentions it, and never where the skill is what it is working on | How a description is written: `write-plugin`'s `references/make-it-load.md` | untested | 75 |
| Report a fault | Takes recording as an aside from the job in hand, and mends nothing, not even a small slip in a shipped skill | Mending it: `write-plugin`, Settle what is asked | untested | 60 |
| Tell a fault from other trouble | Records a skill that was wrong, silent or contradicted, or a correction one should cover, and not its own slip, a change of mind or a plugin that is not installed | Whether the report is right: `write-plugin`'s `references/settle-a-report.md` | untested | 110 |
| Find where it goes | Picks an issue where the user can push, a local file for their own plugin where an issue cannot be filed, and the reply alone for somebody else's, or where a cloud session can file no issue, as the `feedback` setting allows | Whose a plugin is when it is edited: `write-plugin`, Know whose plugin it is | untested | 130 |
| Record it once | Looks for the same fault first and adds to it, else writes one record that gives the shape of the case and none of the project's data | How a record is settled and closed: `write-plugin`'s `references/settle-a-report.md`. Working through them: `review-plugin`'s `references/run-a-sweep.md` | untested | 160 |
| Go back to the work | Says in a line what was recorded and how many faults are open, in a subagent to the session that started it, then finishes the job | The small model that catches one left out: `hooks/hooks.json` | untested | 60 |
