# Map of report-fault

Records a fault in a skill, met in the middle of other work, where somebody will mend it, and gets Claude back to that work.
It loads when a skill proves wrong, silent or at odds with another, or the user corrects what one should cover, in a session or a subagent.
`write-plugin` takes the mending of a fault, and whatever Claude was asked to mend, write, test or review; `review-plugin` takes several at once.

| Section | What it gets Claude to do | Not here, but in | Tests |
|---|---|---|---|
| Description | Loads the skill before Claude works round a fault or mentions it, never for one in a skill it is making, mending or reviewing, but for any other fault met there | How a description is written: `write-plugin`'s `references/make-it-load.md` | untested |
| Report a fault | Takes recording as an aside from the job in hand, and mends nothing, not even a small slip in a shipped skill | Mending it: `write-plugin`, Settle what is asked | untested |
| Tell a fault from other trouble | Records a skill that was wrong, silent or contradicted, or a correction one should cover, but not its own slip or what it was asked to mend | Whether the report is right: `write-plugin`'s `references/settle-a-report.md` | untested |
| Find where it goes | Files an issue where the user can push, else keeps a local record or offers it in the reply, as the `feedback` setting allows | Whose a plugin is when it is edited: `write-plugin`, Know whose plugin it is | untested |
| Record it once | Adds to the same fault where one is recorded, else writes one record with the shape of the case and no project data | How a record is settled and closed: `write-plugin`'s `references/settle-a-report.md`. Working through them: `review-plugin`'s `references/run-a-sweep.md` | untested |
| Go back to the work | Says in a line what was recorded and how many faults are open, then finishes the job | The small model that catches one left out: `hooks/hooks.json` | untested |
