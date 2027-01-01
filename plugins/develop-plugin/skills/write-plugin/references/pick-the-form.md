# Pick the form

What to build for a need, which may be nothing.

## Name the need

**Write the need down as what went wrong or what is wanted, from a source you can point at**: the user's request or correction, a failure in a real session, or a trusted document such as the tool's own docs or a standard.
A need with no source waits for one: a rule invented to be thorough takes the attention the real ones need.

**For a whole subject, as in "make me a plugin for X", ask the user once, with recommended answers, for what only they know**: their picks, numbers and exceptions.
Without these the skill ends up empty, since Claude does the general part well.

## Settle where it will be used

- **Before choosing any part, settle which of Claude's apps the result will be used in, and by whom**: from the request, else with the questions above, else as Claude Code alone, saying so.
- **For any other app, read afresh what it loads, skips or refuses** (claude.com/docs/plugins/platform-support), since that changes.
- **Where an app skips a hook or an agent, have the skill do that job there**, and tell the owner what is lost.

## Look for what exists

- **Use or extend what already covers it, and never repeat it**: an official tool above all (one built into Claude Code, or a plugin Anthropic publishes), an installed plugin or a section of a skill.
- **Before adding security machinery, ask whether the vendor's own control covers it**, and set that up instead.
  A home-made guard stopped 531 of 2,841 ordinary calls to catch 26 worth asking about, and each of three sweeps found a fault in it, until it was removed.

## Take the lightest form

Each skill adds a trigger to miss and a description to a budget every plugin shares, so pick the lightest thing that meets the need (code.claude.com/docs/en/features-overview compares them):

- **nothing**, where Claude does it unasked or the need will not return;
- **a line in `CLAUDE.md`** for what every session wants;
- **a hook, permission rule or setting** for what must happen or be refused every time, since a skill can only ask;
- **a script** for a mechanical step that runs keep rewriting, each time a fresh chance to get it wrong;
- **a skill**, or a section of one, for knowledge, a method or an instruction wanted at certain moments: in the plugin whose job it is, else the project's `.claude/skills/` where only it needs it, or `~/.claude/skills/`;
- **a plugin of its own** where the job is no plugin's yet, and several projects or people would install, update or switch it off without the rest; one skill can be enough, and many are no reason;
- **a reference** for what a skill cannot hold;
- **a subagent** where a job needs a reader who has not seen the work, tools withheld or the same brief every time; the session does all else, since a hand-over loses detail both ways;
- **a connector** to reach an outside service;
- **a mod**, code that runs inside Claude Code, for what no form above can do: an interface of its own, or a command that runs with no turn of Claude's (docs, mods overview, 2027-01-01).

**Say which you chose and what you turned down**, above all where the user named another form.
Asked for a plugin in so many words, build one and name any lighter choice, never swap it in.
Lay its parts out by `draw-the-map.md`, Map a plugin.
