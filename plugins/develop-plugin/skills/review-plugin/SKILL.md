---
name: review-plugin
description: >-
  Load before you review, audit or sweep a Claude skill, plugin or
  marketplace, or call one still right or ready to share, ahead of any general
  review; before you work through its open issues, skill feedback or several
  faults; and before you undo or mend a bad plugin update. Not to vet one for
  installing, nor to make one change or mend one other fault (write-plugin).
  For "is this plugin still any good?", "check the skills for drift", "it
  broke when the plugin updated".
---

# Review the plugin

A plugin goes wrong where nobody reports it: a hook dies unseen, a fact goes stale, a session that missed a skill says nothing.

- **Load `write-plugin` before the first check**: it settles each fault and makes each edit.
- **On another owner's plugin, stop at the findings**, and change and post nothing unasked (`write-plugin`, Know whose plugin it is).
- **For several faults at once**, read `references/run-a-sweep.md`; for an update that broke something, `references/undo-an-update.md`; for a plugin that was reworked, `references/outside-review.md` too.

## Go over the whole of it

Asked to review a skill or plugin, or whether one is still right or ready for others, read every file.
Then make every check in the next five sections that fits, running it where you can.
Where the question is whether it is ready for others, hold it to `write-plugin`'s `references/merge.md`, Get it to its users, too.

Give the findings worst first, each verified or inferred, then each check left out and why.
Name in it every rule no case tries, never a sample of them, and say that being untested is no reason to cut one.
On the user's own plugin, then settle each as a report (`write-plugin`, Settle what is asked).

## Check the split

Hold every level there is to `write-plugin`, Give each job one home, and to the signs in its `references/draw-the-map.md`:

- **The plugins of a marketplace**: read their manifests' descriptions side by side for a job two of them name or none does.
- **The skills of a plugin**: read the opening lines of their maps side by side, then write a handful of the user's typical prompts and say which descriptions claim each.
- **The sections of a skill**: each does its row's job, all of it and no other section's.
- **What is said twice, or both ways**: grep each load-bearing rule's key words, and read side by side each skill with its references and the skills that meet.
- **Everything the installed plugins inject**: read it together, as Claude gets it, hooks' messages and text for subagents included, and hold it to `write-plugin`'s `references/inject-text.md`; text that several carry is a finding, since each has one home.
- **Pointers**: each target still says what its pointer claims, and a toolchain's commands stay in the skill that owns the toolchain.
  None names a plugin but its own or an official one.

## Read the skills

- **Each description against its body, both ways.**
- **What has gone out of date**, in skills nobody edited too: re-run every command and code block, and check each version, price, limit and tool name at its source today, since a release or a vendor breaks one silently.
- **Rules overfitted to one project**, and general advice, which is listed and stays (`write-plugin`, Choose what it holds).
- **What grew while the rest held steady**: compare each file's word count, each description's length and each plugin's always-on cost (`claude --plugin-dir <plugin folder> plugin details <plugin>`) with the last review's, since each fix adds a sentence and nobody rewrites the whole.
- **Stale or conflicting instructions** that `/doctor prompt-audit <folder>` finds, each a lead to verify.
- **What a new everyday model no longer needs**: when it changes, run each kept case without the plugin and propose for removal each rule that `write-plugin`, Choose what it holds, then lets go.

## Run the wiring

A hook, an agent or a link can read well and not work.

- **Every manifest validates**: `claude plugin validate --strict` on the marketplace and on each plugin, every plugin folder listed in `marketplace.json`, every skill in exactly one plugin.
- **Maps and pointers land, and nothing is over its limit**: `python3 "${CLAUDE_PLUGIN_ROOT}/skills/write-plugin/scripts/check_skill.py" <plugin folder>`, with `--another-owners` where it is one, or it faults a missing map.
  It also prints the word counts and description lengths, and what it did not check.
- **Each hook runs**: pipe a start-up script a `SessionStart` and a `SubagentStart` input (`{"session_id":"x","hook_event_name":"SubagentStart","agent_id":"a"}`) and read what it prints, the second as valid JSON.
  Check a prompt hook by the message that should trip it.
- **Text injected into a subagent reaches it**, since a subagent loads `CLAUDE.md` but no session-start output (docs, sub-agents page, 2027-01-01).
  In an empty folder, run `claude -p` with `--setting-sources project,local` and a `--plugin-dir` for each plugin, so that nothing installed masks the result, and have a general-purpose subagent list the headings it sees.
  Each plugin's text appears once wherever it injects, with one plugin and with all.
- **Each agent gets what its file names**: Claude Code silently ignores a field it does not know (docs, sub-agents page, 2027-01-01), so after a change read the tools, skills, model and effort in one agent's transcript.
- **No agent or skill of the user's own sets a model or an effort**: `grep -rnE '^(model|effort):' --include='*.md' <plugin folder>/agents <plugin folder>/skills` finds none in a frontmatter.
- **Each plugin changed since its last release has a higher `version`**, the same in `plugin.json` and any marketplace entry that states it (`claude plugin tag --dry-run` shows whether).
- **Every symlink resolves or dangles on purpose**, no sync-conflict copy (`name 2.ext`) sits in the tree, and `.gitignore` covers editor folders, caches and OS files.
- **Reports can be filed**, where the plugin collects them: the `skill-feedback` label exists on its repository and `gh issue list` works there.

## Hold the other files against today's repository

- **Judge whole the README, the plan, each injected text and each instruction file** (`CLAUDE.md` or one that stands in for it), for length and order as well as truth, never only the lines a fix touched: one patched time after time reads as drip-fed though every line is true.
  A section describing something the plan removes is a fault even while the thing still exists.
- **A start-up list matches the skills and their descriptions both ways**, and an instruction file repeats nothing a plugin prints, unless it is the copy for a machine without the plugins, which then says the same.
- **Each always-on file keeps to its word budget**, and holds nothing Claude does unasked, which every session would pay for.
  Injected text has its budget in the plugin's map, any other file in the plan, or one set now and recorded there.
- **The plan's decisions agree with the skills both ways**, and what it calls proven rests on a recorded, dated result: a skill's text, a unit test or a probe shows a design, not a result.
- **A scheduled task's prompt kept in the repository is still true**; one kept only in the task went stale unseen.
- **Memory restates no skill**: delete one that does, since memory stays on one machine, and move a correction the user keeps repeating into the skill it belongs to.

## Look through real use

A session that skipped a skill never reports the gap, so read what happened as well.
A cloud session can reach none of this, so its report says so and asks for a short local one.

- **Recent transcripts or run logs**: a table of the skills loaded against those the work called for, any stage that ran below the model or effort the user set, what the user had to correct, and what a review found that a skill should have prevented.
- **Claude Code's own audits**, as leads to verify: `/doctor`, `claude -p "/skill-doctor"` for skills never used, whose description does not fire or which nobody needs, and `/insights`, which the user runs, for where recent sessions went wrong.
- **A trial build**, where the user starts one to try the plugins on a real project: read `references/trial-build.md` first.
- **A decision made alike in two projects** becomes the owning skill's default, with its reason, marked provisional until the user signs it.
  Say when it rests on one kind of project, so the next tests it rather than inherits it.
