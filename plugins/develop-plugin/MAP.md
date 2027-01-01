# Map of develop-plugin

What Claude uses whenever it makes a plugin, changes one, checks one or meets a fault in one.
Its skills are parted by the moment each has to load: work on a plugin, a look over a whole one, a fault met in the middle of something else.
Nothing is injected at a start, after a compaction or into a subagent; a line that a trial shows is needed gets a row here first.

| Part | What it gets Claude to do | Loads or fires | Not here, but in | Words, at most |
|---|---|---|---|---|
| `skills/write-plugin` | Makes, changes or mends a plugin or any part of one, in the right form and without losing a rule | Before the first edit, or before settling what Claude keeps getting wrong | Its own map | 2,390 |
| `skills/review-plugin` | Finds what is wrong with a whole plugin, works through many faults and undoes a bad update | Before the first check, when asked whether one is right, or to settle several faults or an update that broke something | Its own map | 1,340 |
| `skills/report-fault` | Records a fault in a skill once, where it will be mended, and goes back to the work | During other work, when a skill fails or the user corrects what one should cover | Its own map | 520 |
| `agents/fresh-reader.md` | Reads finished work on a plugin cold, for lost rules and faults, and changes nothing | Started before work on a plugin is called done | When a reader is due: `write-plugin`, Prove it. How many, and what each is given: `write-plugin`'s `references/run-agents.md`. The method it judges by, which it preloads: `write-plugin` | 590 |
| `hooks/hooks.json`, `Stop` | Has a small model read each reply and, where it shows a fault not yet recorded, sends Claude to `report-fault` with one sentence naming it | After each reply of a session, never a subagent's; it can block, once | What counts as a fault, of which its prompt carries a short copy, changed with it, since the small model loads no skill: `report-fault` | 250 |
| `.claude-plugin/plugin.json`, `feedback` | Has faults recorded as issues, in files on this machine only, or not at all, as the user set it | Read by `report-fault` | What each value leads to: `report-fault`, Find where it goes | 50 |
