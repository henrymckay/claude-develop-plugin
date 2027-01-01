# Draw the map

How a split is judged, planned and reworked, and the form of the maps that record it.

## See a wrong split

What to do about one is in `SKILL.md`, Give each job one home.

- A **plugin** that cannot be described without naming another's job.
- A **skill** that claims another's request and brings nothing different to it, whose sections serve two purposes, or whose reference answers a request of its own.
- A **section** that does two jobs, or holds a rule said twice or with no clear home.

## Map a plugin

Plugins are told apart in their manifests' descriptions, a plugin's parts in its `MAP.md`, a skill's sections in the skill's.

- **Lay a new plugin out across its parts before writing any**, in the simplest form that does the whole job.
- **Part skills by the moment each has to load, never by subject.**
  What is needed at one moment is one skill; what only some uses of that moment need is a reference.
- **Give a plugin of more than one part a `MAP.md` at its root**, with a row for each part, hooks and injected text included.
  Write it by hand: one printed from the files could not plan a part before it exists.
- **Keep a skill's row to one clause**, since its boundaries stand in its own map.
  A part with no map of its own says here what belongs elsewhere.
- **Where the plugin injects text, add a last column, `Words, at most`**, with that text's budget, and give it a row a heading once it is longer than one list.

```markdown
# Map of <plugin>

<What it is for, and how its skills are parted.>

| Part | What it gets Claude to do | Loads or fires | Not here, but in |
|---|---|---|---|
| `skills/write-minutes` | Turns notes of a meeting into minutes people act on | Before the first line of minutes | Its own map |
| `agents/minute-checker.md` | Holds finished minutes against the notes, and changes nothing | Before minutes are sent | How minutes are laid out: `write-minutes` |
```

## Map a skill

```markdown
# Map of <skill>

<What it is for, the moment it loads, and what a neighbour takes instead.>

| Section | What it gets Claude to do | Not here, but in | Tests |
|---|---|---|---|
| Write the subject | Says what the reader must do and by when, never only the topic | Who receives it: Pick the readers | `vague-subject` |
```

- **Draw the split before any text, from the need**: list the jobs, give each one home and leave none without; the jobs set their number, never a target.
- **Order the sections** with what matters most first, no term used before it is explained, and one that draws the others together last.
- **Give each section a row, by its exact heading and in order**, the title standing for the opening, then each reference, script or asset.
- **Say in one plain line, about 25 words, what Claude does differently because of it**, never what it is about, so the user can review the skill from the map alone.
  A section with nothing to say there is one to cut, once each rule in it may go.
- **Name under Not here what a reader might look for in this section**, and the one that has it.
- **Name the kept cases that check it**, or write "untested".
- **Add the column `Words, at most` only once the main file passes 3,000 tokens**, with some 20 words to spare a section, so that a full section is redrawn at its budget, not squeezed; before that the figures only go stale.

## Rework, tidy or shorten

None of these has a failing case: the comparison of old with new proves it, with the skill's kept cases where it has any.

- **Start from the rules, not the headings**: list them all (`SKILL.md`, Change it and lose nothing, step 2), draw the map afresh, place each rule under one row, then write each section whole.
- **Asked for something smaller, rework only the sections it touches** and say what reworking the rest would mend.
- **To shorten, take out** general advice first (`SKILL.md`, Choose what it holds, says when), then repeats, then stale facts, then loose wording.
- **Move what one moment needs to a reference only where that is not enough**: the skill is still over its limit, or the skills that load together pass the 25,000 tokens a compaction gives back for all of them (docs, skills page, 2027-01-01).
  Each exception stays beside its rule, or it is read after the mistake it prevents.
- **Where only a rule is left to cut, stop short**, and say by how much and what would have to go.
- **Take no rule out because "no test covers it", "Claude would do it anyway" or it tied in one short test**: that test lacks the long task, the pressure or the rare case the rule is for.
