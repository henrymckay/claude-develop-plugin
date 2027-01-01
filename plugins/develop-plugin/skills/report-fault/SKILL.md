---
name: report-fault
description: >-
  Load when a Claude skill or plugin fails you during other work (wrong,
  silent where it should speak, at odds with another), before you work round
  it or mention it; and when the user corrects you on what a skill told you,
  or should have, before you carry on. In a subagent too, however small the
  fault. Records it once for whoever mends it. Not for a skill you are
  making, mending or reviewing.
---

# Report a fault

Recording a fault is an aside from the job in hand: note it where somebody will mend it, and go back.
Mend nothing now, not even a small slip.
A shipped skill is edited only with `write-plugin`, and loading that here would end the job you are in.

## Tell a fault from other trouble

**It is a fault when a skill, from any plugin or none:**

- steered you wrong;
- said nothing where it should have spoken;
- contradicted another;
- or should cover what the user just corrected, which always counts.

**It is none when** you catch a slip of your own, the user changes their mind, or a plugin is not installed.
Nor is what you were asked to mend, write, test or review: settle that with `write-plugin`.
Any other fault you meet there is one, in the same plugin too.

## Find where it goes

The user's `feedback` setting is `${user_config.feedback}`.

- **`issues`**: file an issue where the user can push (`gh api repos/<owner>/<repo> --jq .permissions.push` prints `true`), or it is a public post in their name.
  The repository is the one their `CLAUDE.md` names for skill feedback, else the `repository` in the owning plugin's `.claude-plugin/plugin.json`, two folders above the skill's own.
  Where no issue can be filed, keep a local record.
- **`file`, or any other word**: keep a local record, and file nothing in public.
- **`off`**: record nothing, and say so in a line where the user should know.

**Where the plugin is somebody else's and the record is local, offer in the reply to file it**; never post it unasked.
In a cloud session, whose files are lost, the reply alone carries what no issue can.

## Record it once

Where `gh issue` is refused, as in a cloud session, use `gh api repos/<owner>/<repo>/issues` (docs, cloud environments page, 2027-01-01): to list, with `--paginate` and `?labels=skill-feedback&state=open`, the path in quotes; to comment, with `/<n>/comments -f body=…`; to create, with `-f title=… -f body=… -f 'labels[]=skill-feedback'`.

1. **Look for the same fault first**, among the open issues (`gh issue list -R <owner>/<repo> --label skill-feedback --limit 500`) and the local records, and add to it what is new rather than open a second.
2. **Else write one**:
   - an issue, by `gh issue create -R <owner>/<repo> --label skill-feedback`;
   - or a local record, one file a fault in `~/.claude/plugin-faults/<plugin>/`, or under the skill's name where it is in no plugin, dated, its first line `state: open`.
3. **Name the skill and section, what happened, what should have happened and the kind of project.**
   Give the shape of the case, never the project's data, since either record may end up in public.

So record it for a project kept local or private too, unless the user says not to.
Never park it in the project's plan or notes, or in memory, where no sweep reads it.

## Go back to the work

- **Say in one line what you recorded, where, and how many faults of that plugin are open**, since they are worked through only when the user asks.
- **In a subagent, record it if you can**, and name it in what you hand back, since the check after each reply reads only the session's.
- **Then finish the job the fault met you in**, working round it.
