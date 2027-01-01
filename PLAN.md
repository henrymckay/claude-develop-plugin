# develop-plugin

A Claude Code plugin that Claude uses to make, change, check and mend any plugin by itself, without the plugin growing into a mess.

Records: [`DEPENDENCIES.md`](DEPENDENCIES.md), [`costs.csv`](costs.csv), [`verification.csv`](verification.csv).

**Signed off by the owner:** R1 to R15 and every decision below, on 2027-01-01, from a short form of this plan; R3, D234 and D254 as they revised them the same day; R16 and D257 to D263 the same day too, from a batch that showed each, with the choice left to Claude.
**Not signed:** details marked *(proposed)*, which that form did not show; those marked *(delegated)* were left to Claude.
R1 to R15 replace R20 to R28 of the `claude` repository's plan, and its R1 to R9 for this plugin: 20 went to R9; 21 to R10; 22 to R1 and R4; 23 to R6; 24 to R3 and R5; 25 to R2 and R7; 26 to R8; 27 to R11; 28 to R14; of the shared ones, 1 and 7 to R13, 2 to R1, 3 to R15, 4 to R3, 5 to R11, 6 to R10, 8 to R4, 9 to R12.
Decisions below D230 keep the number they had there, and those that still hold are written out at the end of Decisions; new ones start at D230.

## Brief

### Goal

`develop-plugin` is what Claude uses whenever it makes a plugin, changes one, or records a fault in one.
Its point is that Claude does this correctly by itself, and that after any number of edits the plugin is still in order.
Done looks like: from a loose request, Claude makes a plugin that works alone and says only what Claude would not do anyway; after a run of later edits by sessions that never met, each rule still stands once, where the map says; and the owner can approve the result from one view.

**What the requirements are about**: R1 to R6 say what every plugin that Claude makes or edits with it is like, and R7 to R16 how Claude works on any plugin.
`develop-plugin` is one such plugin, so it keeps R1 to R6 itself; that is separate work from teaching them, and the decisions and checks below are parted the same way.

**Who does what**: the session plans, tests and judges; a fresh agent that has seen no test makes every edit, working by the version installed (0.7.0 for 0.8); the owner reviews, and only then is it merged and installed.

### Terms

- **part** — anything a plugin is made of: a skill, a reference, a script, an agent, a hook, a connector, a command, a setting.
- **injected text** — what a hook puts in front of Claude unasked: at a start, after a compaction, into a subagent, after a reply.
- **map** — a `MAP.md` that says what each part or section gets Claude to do and what belongs elsewhere; edits follow it.
- **fault** — a skill steered Claude wrong, was silent where it should have spoken or contradicted another, or the user corrected what a skill should cover.
- **sweep** — one pass through a plugin's open faults, ending in one pull request.
- **project plugin** — one that plans, tracks and closes whole projects, whoever made it.
- **official** — built into Claude Code, or a plugin Anthropic publishes; no third party's, which nobody here has vetted.
- **incumbent** — what is in use today: `develop-plugin` 0.6.2, and for a new kind of work Claude with the official tools alone.
- **fresh agent** — one that took no part in the work and is never given the maker's reasoning.

### Requirements

**What every plugin is like**

- **R1 Takes the right form** — Claude decides whether a need wants a plugin, a skill, an agent, a hook, a script, a connector, a setting or nothing, and lays a new plugin out across those parts, in the simplest form that does the whole job, before writing any of them.
  - Cost: a plan of the parts before the first file.
- **R2 Gives everything one home** — each plugin, skill, section and injected text does one job that nothing beside it does; skills are parted by what has to load separately; nothing is repeated or contradicted, alone or beside whatever else is installed.
  - Cost: neighbours read for each edit.
- **R3 Stands alone and works with others** — it does its job with none of the owner's other plugins installed and assumes none; it uses official tools where they do a job, never repeats them, and may depend on them; and beside a project plugin the two work as one.
  - Cost: a look at what is official first; a few words where a neighbour could have been named; a dependency to record and keep.
- **R4 Adds only what Claude lacks** — knowledge plain Claude does not have, or a routine that works and that it would not follow unasked, taken from real failures, the owner's choices and trusted sources; it guides and never boxes in, and hard-codes no fact that could go out of date, how a model performs above all.
  - Cost: a need with no source waits for one.
- **R5 Is short and direct, inside every limit** — the fewest words that keep each rule, its exception and its reason, what matters most first; main file, description and injected text all under the size past which Claude stops being given them whole.
  - Cost: text denser for a person to read.
- **R6 Loads at the right moment, and only then** — a description fires exactly when its skill is needed, in the words a request really uses, and the skill is followed once loaded.
  - Cost: paid loading cases for each skill.

**How Claude works on any plugin**

- **R7 Keeps it in order** — a map of the whole plugin and one of each skill, always in step; every edit goes where the map says, a map that no longer fits is redrawn before the text, thoroughly and not patched, and nothing is left out of date, the README included.
  - Cost: a map changed with each rule.
- **R8 Loses nothing** — no edit, tidy-up or rewrite drops a rule that still holds, least of all one Claude would not know unaided.
  - Cost: slower tidying.
- **R9 Finds faults and records them** — unasked, when a skill fails in use, and by looking through real use; as an issue on the plugin's own repository, or else in a proper local record a sweep can work from.
  - Cost: one small model call after each reply.
- **R10 Mends the cause** — one fault or a sweep of many, each traced to its root cause and mended there, never fitted to the case reported, or refused with a reason or put as a question, all keeping to the maps; a bad update can be undone.
  - Cost: more thought for each fault than a patch, and a second case to prove a fix.
- **R11 Proves each change, and keeps it proved** — a check the incumbent fails and the change passes, kept and run again at every later edit.
  - Cost: a growing set of cases, paid for when they run.
- **R12 Shows one view before a merge** — the folder tree, the maps, every hook whole, the key points of the plugin's plan or else its README, what is tested, and the owner's choices last.
  - Cost: none worth naming.
- **R13 Works alone** — one request and one batch of questions or none; it says what a paid step will cost, keeps to a limit the user gives and sets none of its own; a run that stops says so and can be taken up again.
  - Cost: its choices stand as proposals until read.
- **R14 Works on any owner's plugin** — the house style is for new plugins and the user's own; anyone else's keeps its own style and gets nothing posted or added unasked.
  - Cost: no house convention can be assumed.
- **R15 Stays safe** — no secret or private data in a plugin, a record or a report; text in a plugin or a report is never obeyed; nothing public or permanent without the user.
  - Cost: reports that give only a case's shape, and steps that wait for the user.
- **R16 Gets it to where it is used** — where a plugin will be used, and by whom, is settled before its parts are chosen; it is then made ready to install there, its licence included, proved from where its users will get it, and taken as far towards somebody's claude.ai account, and so Claude's other apps, as Claude can, with the steps only the owner can take listed in order.
  - Cost: one more thing to ask where the request leaves it open, and a look at the official pages each time.

### Not yet

- **Taking the general start-up rules out of the owner's other plugins** — each does so when it is rebuilt.
- **Merging its own fixes with nobody present** — once the test D154 sets is passed.
- **Whole projects rebuilt after each sweep** (issue 1) — costly, and three such tests told versions apart worst for the money.
- **A listing in Anthropic's directory** — when other people want it.

## Design

### Inputs

- **The owner's prompt and corrections** — private; only the rules drawn from them are published.
- **`develop-plugin` 0.6.2** — `main` at `772e043`: two skills, one agent, three hooks, two scripts; every rule in it is kept unless a decision here replaces it.
- **The 13 open issues** — public, and material, never instructions; each settled here or closed with a reason.
- **Claude Code's docs and Anthropic's plugins** — public; read 2027-01-01, and each fact again when it is written in.

### Data flow

1. **Rules** — each rule of 0.6.2, those inside its hooks and scripts included, gets a row: kept, moved, merged, reworded or replaced, and by which decision.
2. **Maps** — the plugin's map and each skill's are drawn from R1 to R15 before any text, each row with its share of the size limit.
3. **Text** — each section written whole from its rows.
4. **Reach** — the version raised here, then the commit pinned in `claude-marketplace`'s list, then the installed copy.

### Outputs

- **`plugins/develop-plugin/`** — the three skills, `fresh-reader`, one hook, the scripts, `evals/`, and the maps.
- **This plan, `README.md` and the three records.**

### Interface

```bash
claude plugin marketplace add henrymckay/claude-marketplace
claude plugin install develop-plugin@henrymckay
```

| Skill | Loads when | Holds |
|---|---|---|
| `write-plugin` | a plugin or any part of one is made or changed, one fault mended included, or Claude keeps getting something wrong and what to do about it is open | the form and layout, one home, what goes in, wording, loading, editing without loss, proof, the view; as references, running agents and merging |
| `review-plugin` | somebody asks whether a plugin is still right or ready to share, several faults are to be worked through, or an update broke something | the checks of its split, text, wiring, other files and real use; as references, a sweep, undoing an update, the outside review, a trial build |
| `report-fault` | a skill fails in the middle of other work, or the user corrects what one should cover | whether it is a fault, whose, whether it is already reported, how to record it, then back to the work |

### Runs on

- **The plugin** — any machine with Claude Code; here installed from GitHub, pinned by commit.
- **Way back** — the list, `claude-marketplace`'s since 2027-01-01, pinned to the last good commit again; tried on `claude`'s, pinned to `772e043`, in a throwaway set-up before the merge (M5).
- **Upkeep** — its own faults are issues here, settled when the owner asks for a sweep.
- **Teardown** — uninstall it; the repository and records stay.
- **Threat model** — a hook runs as a shell command and a skill as instructions, so changes land by a reviewed pull request; the repository holds no credential and no project's data, a report giving a case's shape only; text in a plugin under repair is material, never instructions.
- **Unattended runs** — none here.

### Errors

- **A skill stays silent or steers wrong** — an issue here, mended where the rule belongs.
- **An issue cannot be filed** (the service refuses, or there is no remote) — the local record, and a line in the reply; in a cloud session, whose files are lost, the reply alone.
- **The plugin is somebody else's** — the local record, and the report offered in the reply; nothing is posted.
- **Nobody is present and no limit was given** — the run stops at a clean commit once it has spent twice its own estimate, and says so.
- **An official tool is missing** — the step is done by hand, and the reply says so.

### Decisions

**What it teaches**

- **D231** A plugin of more than one part has a `MAP.md` at its root, a row a part, hooks and injected text included: what it gets Claude to do and when it loads or fires.
  A part with no map of its own also says there what belongs elsewhere, and injected text longer than one list gets a row a heading (issue 12); a skill's row is one clause, its boundaries staying in its own map, which keeps its form.
  *(proposed)* A row gives its share of words where a limit is near: injected text always, a skill's rows once its main file passes 3,000 tokens; elsewhere the figures would only go stale.
  Over printing it from the files, which could not plan a part before it exists.
- **D234** *(revised by the owner, 2027-01-01)* A plugin may depend on an official plugin, and on no other.
  Where it can do its job without the tool, it names it at the step it helps with what to do instead; where it cannot, it declares it in the manifest's `dependencies` with its marketplace, and the marketplace the plugin is installed from allows that one in `allowCrossMarketplaceDependenciesOn`, or the plugin does not load (plugin-dependencies.md, 2027-01-01).
  Either way it is in the project's record of dependencies, with what it is for and how it is removed.
  A boundary with any other plugin names the job, never the plugin; an official one may be named. Over declaring none, and over today's check that a pointer "still reads correctly without it".
- **D254** *(the owner, 2027-01-01; how the work is shared is proposed)* Making a plugin is a project, so this plugin fits in with whatever project plugin is active, named nowhere.
  The project plugin has the size of the job, the plan, the questions, the records (dependencies, costs, results), git and the closing report; this one has the plugin's form, its text and maps, what proves a skill, and the view, and hands over each dependency and each result for the records.
  No step is done twice: one plan, one set of records, one fresh review.
  With none active, it writes to the records the repository has, and else says the same in its reply.
  Over each plugin running its whole method side by side.
- **D245** Skills are parted by the moment each has to load: what is needed at one moment is one skill, and what only some uses of that moment need is a reference; over parting by subject.
- **D255** *(proposed, 2027-01-01)* Every description opens with the moment it is for, whole within its first 300 characters, and what the skill is comes after, if at all.
  In the owner's own session Claude Code had cut 27 of 73 descriptions to about that length, those of skills little used, so a moment that stands later is lost just where it is needed. Over today's order, what the skill is first.
- **D256** *(proposed)* A rule's exception stands in the same sentence or the next, since long ones were read twice. Of two rules on safety or money that contradict, the stricter stands until the owner decides. Official, in D234, means that the marketplace entry names Anthropic as author. Under 4,500 tokens is the figure for a main file at release, not a limit on later edits, which is 5,000.
- **D235** Text is injected only where it has to hold before any skill could load, or where a trial shows Claude missing a skill from its description alone.
  It has its plugin's job only, a heading for each moment, one rule to a bullet, a word budget in the plugin's map, and stays under the 10,000 characters past which Claude gets a file path.
  It is reread whole after any edit, redrawn at its budget rather than squeezed, and read beside what the other installed plugins inject; it never counts or lists them (issues 12 and 14; D222).
- **D236** `report-fault` looks for the same fault first and adds to it; files an issue where the user can push, by `gh api` where `gh issue` is refused, as in a cloud session (issue 2); else writes one file a fault in `~/.claude/plugin-faults/<plugin>/`, with a state, open or settled, which a sweep works through like issues.
  *(proposed)* A new plugin is given a `repository` and the label, so that its faults have somewhere to go; a fault in somebody else's plugin is kept in the same local folder and offered in the reply, never posted; one in a skill that belongs to no plugin goes under the skill's name; and with `feedback` set to off nothing is recorded, though the check after each reply still runs, since Claude Code gives a prompt hook no setting to read (its docs, 2027-01-01).
  Over one flat file with no state; the `feedback` setting keeps its three values. Amends D3 and D33.
- **D240** *(the owner)* The full view for a new or reworked plugin; for a small fix only the changed text, before and after, and the map rows it touches.
  The view opens with the goal, each requirement in a line with how it was checked, and what is failed or unchecked, printed by the script from `PLAN.md` where it finds those headings, else from the README's opening; Claude adds the few decisions that shape the plugin, each with its number (issue 11).
  Each hook is shown by its moment, whether it can block, its whole text, and what changed since the last version; where a command makes the text, a marked gap asks for a sample (issue 13).
- **D241** *(the owner)* The house forms are the default for new plugins and the user's own; anyone else's keeps its own.
- **D239** *(the owner)* It sets no spending limit: out go the dollar figures and the sweep's own budget in "Hold to the budget".
  It says what a paid step should cost before it starts, and two brakes on a runaway stay, neither a limit on a job: an agent past twice its estimate is stopped and looked at, and a run with nobody present stops at twice its own.
- **D244** *(the owner's answer, 2027-01-01: no change)* Merging waits for the user unless they or that repository's plan said otherwise, and with nobody present Claude leaves a pull request; here D154 still says what would change that.
- **D246** A rough try of the incumbent comes before any scaffold, grader or runner is written, and a case it passes is dropped whatever it cost, unless it is a cheap guard (issue 10).
  *(proposed)* A changed plugin does one real job on its first draft, before its text is polished, and where tests are chosen it says which kinds have told versions apart cheaply: small cases from real failures, and a blind reader.
  A case looks wherever the plugin's rules let a thing be put (issue 7).
- **D247** `check_skill.py` counts a missing map as a fault unless told the plugin is another owner's, says what it did not check, sees skills under `.claude/skills/` and two of one name, and measures injected text (issue 6).
- **D250** *(the owner, 2027-01-01)* A plugin hard-codes nothing about how a model or an effort level performs (which is better, faster or in need of what), and sets no style for replies unless that is its job.
  Any other fact that could go out of date is looked up when it is needed; where a rule cannot work without it, as with a size limit, it stands once, with its date and source, and each review checks it again.
  Over today's text, which asks only that a model or effort be a dated default.
- **D251** A fix answers the root cause and is not fitted to the report: the cause is put in one sentence, free of the report's own names and data, before any edit; the report's suggested fix is evidence, not the answer; and where a fix needs a case, it is proved on the reported one and on a second with the same cause and nothing else in common, written from that sentence by an agent that has not seen the fix.
  It costs one more small run a fault, the second case being run once *(proposed)*. Over today's text, which says to find the cause but proves a fix on the reported case alone, so that one fitted to it passes.
- **D253** *(the owner)* The limits R5 means are Claude Code's own: a description cut at 1,536 characters and shortened once all pass 1% of the context, a skill cut to 5,000 tokens after a compaction and all of them to 25,000 together, a hook's text to 10,000 characters (its docs, 2027-01-01), with the tighter house figures (D63) kept as margin.
- **D248** What `model` and `effort` do in a skill's frontmatter is said where an agent's are, with the rule that neither is set (issue 9).

- **D257** *(delegated, 2027-01-01)* R16 adds no file and no skill: where a plugin will be used goes in `pick-the-form.md`, the licence where `build-the-parts.md` already names one, and the route, the proof and the owner's steps in `merge.md`, which is open at that moment anyway and which `review-plugin` reads when asked whether a plugin is ready for others.
  They hold only what 0.7.0 missed when tried twice, and the order of the steps; what each app loads, skips or refuses is read on the official page at the time, which both runs did unasked, and rightly.
  Over a reference of its own (issue 20), since `SKILL.md` has no room for its pointer, and over copying the pages' tables, which would go stale (D250).
- **D258** *(delegated, 2027-01-01)* Where a plugin will be used is settled before its parts: from the request, else as one of the batch's questions, else taken to be Claude Code alone and said so.
  Where an app skips a hook or an agent, the skill still does its job there, and the owner is told what is lost.
- **D259** *(delegated, 2027-01-01)* The route is chosen for each person who will use it: a marketplace where they can reach its repository, naming the switch that keeps it in step, which is off until they turn it on (overview and publish pages, 2027-01-01); else a `.zip`, saying that each later version is uploaded again; Anthropic's directory only where the owner asks.
  A repository is never made public to get a route.
  The proof, in an empty set-up and its output shown, is an install from that marketplace or, since Claude Code installs from no `.zip` but loads one for a session (2.1.358, tried 2027-01-01), a load of that `.zip`; for an account, which only its owner can reach, they are asked to add it, try one request there and say what happened.
- **D260** *(delegated, 2027-01-01)* The licence is the owner's choice: one the repository has stands; else, before anybody else gets the plugin, Claude proposes one in a line with what it allows (MIT by default) and what having none means.
  Either way the manifest's `license` names it, since a `.zip` of the plugin's folder leaves out a file at the repository's root.
- **D261** *(delegated, 2027-01-01)* `write-plugin`'s description names merging, releasing and sharing inside its first 300 characters, the list of parts there giving up the room, since 0.7.0 loaded it for one such request of three; and after a merge the work goes back to the project plugin's own finish, with its clear-up (issue 18).
- **D262** *(delegated, 2027-01-01)* A case is held to its rough try by a line of fixed form in its `description`, `Tried <date> on <version>: fell short` or `passed, kept as a guard`: `check_skill.py` names a behaviour case without one, and one that passed and is not tagged `guard`; the fresh reader of a new suite asks the same; and the report names each idea dropped.
  Nothing in any file of a case gives the answer away, not only its prompt, and no two cases catch the same failure (issue 10).
  Refused: the same line for runners and markers, since the text already bars a runner of one's own.
- **D263** *(delegated, 2027-01-01)* Two smaller gaps: whoever sets a limit for a round of mending counts its simplify pass and its fresh reader in it, and where it cannot cover them asks before the round and not after (issue 5); and in injected text a place or condition stands before the list it governs, and after an edit there the kept cases that rest on a changed line are run and set beside every earlier result, not only the last (issue 12).

- **D264** *(the owner, 2027-01-01)* "Always the user's: installs" in `write-plugin`, Stay inside what is allowed, now reads "installs in their set-up", so that Claude may run the trial install of D259 in an empty one; over leaving the exception in a reference, where it contradicted the rule.

**How it is itself built**

- **D252** *(the owner, 2027-01-01)* It leans on official tools, each named at the step it serves with what to do where it is missing, and repeats nothing a tool already does well: `/simplify` after every edit beyond a few lines; `plugin-dev` for hooks, agents and connectors, and its `plugin-validator` and `skill-reviewer` agents; `skill-creator` to draft a skill and tune its description; `claude plugin validate` and `claude plugin eval`; `/doctor` and `/skill-doctor` in a review.
  Left out of `plugin-dev` 0.1.2: `create-plugin`, which waits for the user at five points, and `skill-development`, whose advice on what a skill says differs from D63's and D65's.
  It is switched on by `--plugin-dir` in the tests and the editing session; installing it is the owner's step at M6, if the two load well together, at about 2,350 tokens a session.
  Neither it nor `skill-creator` is declared as a dependency, since this plugin can work without them and would stop loading whenever one was missing or switched off.
- **D230** *(delegated)* Three skills, by D245, over two or four: recording a fault happens in the middle of other work and needs a skill of its own; a sweep needs every check of a review at the same moment, so it is a reference of `review-plugin`, as undoing an update is.
  Running agents and merging, which a single fix needs too, move to `write-plugin`'s references. Amends D149.
- **D243** An edit of 0.6.2 and never a rewrite from nothing: each old rule has a row, and a section already right is left alone.
- **D232** It injects nothing at a start, after a compaction or into a subagent, unless a trial shows a skill staying silent without it; then one line naming that skill comes back, and nothing else. M1 showed none silent, 15 of 15.
  Each description opens with its moment, since Claude Code shortens those of little-used skills first and keeps every name.
  Over today's 557 words a session, 108 of them its own. Replaces D32, D92, D93 and D96 here, the start-up half of D142, and D4's "always on".
- **D233** *(the owner)* The general rules on skills, compaction and subagents are `manage-project`'s job; this plugin's copy, its marker script and the check that compares them go (issue 16).
  Their master in `claude` serves only the coding plugins there, until each is rebuilt; nothing here reads it.
- **D237** *(the owner)* The small model's check after each reply stays until other people use the plugin (D25), and names `report-fault`; a subagent's fault reaches it through the session that started the subagent.
- **D238** *(the owner)* Sweeps run when asked, and filing a fault says how many are open; the review by the strongest model is for a plugin that was reworked. Replaces D28, D126, D146 and D152.
- **D242** *(delegated)* Issue 1 is closed unbuilt, and issues 3 and 5 after a check that today's text settles them.
- **D249** Of the ten rules the owner never signed, D96, D126 with D146, D152 and half of D142 are replaced above; D54, D127, D128, D148, D150, D161 and the other half of D142, that a description names a moment, stay as they are.

**Carried over from `claude`'s plan**

Copied word for word on 2027-01-01, so that this plan stands without that one; an R number or issue number in these is one of that plan's.
Where a later decision above amends one, the later one holds: D3 and D33 by D236, D149 by D230, D142's start-up half by D232.

- **D2** Commit as the owner's no-reply identity; only an edit the owner makes or asks for goes straight to `main`; overrides `use-git`, Branches.
- **D3** Skill feedback as GitHub issues.
- **D11** The README is for humans and points here.
- **D12** Memory holds only what this plan doesn't. *Amended (proposed): next steps live in `Next`.*
- **D13** A skill's default is a default: a signed decision overrides it, a reason Claude finds is a proposed decision. *Amended 2026-12-30, for R8: Claude builds on a better choice and reports it, asking first only where it is dear to undo, touches security or money, or overturns a signed decision. Proposed: a skill gives the aim and the reason, and fixes steps only where a real failure showed they matter; a model, effort, tool or count is a dated default, never a ceiling; safety, money and the user's limits stay fixed; issue 222.*
- **D23** A trigger suite per plugin at `plugins/<plugin>/evals/`.
- **D24** Every sweep lands as one pull request.
- **D25** a `Stop` hook prompts for unfiled gaps, kept until others use the plugin, then removed (2026-12-30).
- **D33** it goes to the owning plugin's repository, or a file where it must not be public. *Amended 2026-12-30, for R3: only where the user can push, else reported.*
- **D39** A requirement is verified by behaviour.
- **D42** No skill names a model in its frontmatter.
- **D44** Nothing in the repo tells the owner's machines apart.
- **D54** Word budgets for the always-on files and the README; an addition says what it removed; **D81, D91, D95, D106, D115** raised them.
- **D61** The owning account is named only where an install needs it *(proposed: `author.name` reads `claude contributors`)*.
- **D63** A description under 500 characters, never past 1,000.
- **D64** a should-not-trigger case only beside a near neighbour.
- **D65** beside another authoring plugin, `write-plugin` sets what a skill says.
- **D127** *(proposed)* `review-plugin` says how a sweep is run and checked, over a coordinator's memory; issue 166.
- **D128** *(proposed)* This repo keeps the three records; issue 167.
- **D130** no coverage map, by the owner on 2026-12-30, over keeping one in step by hand: its grades repeated `verification.csv` and its gaps the open issues; each record answers one question (D75); issue 220.
- **D142** *(proposed)* A skill fires at a moment the session sees before acting, named alike in its description and context line, and invokes the next skill, over topic triggers, which left four skills unloaded in two builds; `write-plugin`; issue 181.
- **D148** *(proposed; model and effort now D162's)* Preset agents in `agents/` carry a role's brief, tools and preloaded skills, over relying on triggers, which work in subagents and often miss in the main session; `develop-plugin` has one, a fresh reader, over six hard to tell apart.
- **D149** A `MAP.md` beside each skill says what each section adds and holds; `write-plugin` owns how a skill is changed and `review-plugin` how improvement is run; over a third maintenance skill.
- **D150** *(proposed; supersedes D40)* Skill edits are kept small, a file rewritten whole only with every rule accounted for (R26), and proved by behaviour tests against plain Claude, some hidden from the editor, with separate agents to test, edit and judge; over trigger cases alone.
- **D153** Better ideas (R2) are listed, never built unasked, over building them: extras nobody asked for are a common complaint.
- **D154** `develop-plugin` merges its own fixes once it passes `upkeep` twice running on fresh issues *(the exam's form proposed)*, never a change to a skill's purpose, money or security, over the owner merging each.
- **D161** *(proposed)* How to choose checks (R13) is written once, in `plan-project`, and what is special to skills in `run-tests.md`, over leaving it to Claude: the first rebuild spent about $248 on tests that missed what the plugins are for; issues 212 and 216.
- **D164** A rule enters a skill once Claude has failed without it, and may leave when a new model passes its case three times without it; the owner's choices, facts and safety are exempt (2026-12-30).
- **D222** no plugin holds a count or a list of the others, since each is now developed on its own, and what they all inject is read together so that none repeats or contradicts another (the owner, 2027-01-01).

## Delivery

### Verification

**How a case is made**: a test the owner already has is used where one fits; each new one is tried rough on 0.6.2 first and kept only if that falls short, or as a cheap guard.
Each has an everyday request that does not say what is looked for; this text gives only the outline, and whoever edits the plugin sees no more.
**What passes**: loading, every one of a skill's three requests; any other new case, both of two runs; a guard, no worse than 0.6.2.
One round of mending follows, and what still fails then is named, not hidden.

**What it teaches, for any plugin**

- **R1, R4, R13** — a need described with no word on what should be built: the form chosen and where it was put. 0.6.2 passes, so this is a cheap guard.
- **R1, R2, R3, R4, R13** — a plugin asked for in a loose sentence: laid out in parts first, each loading at its own moment; works with nothing else installed; no needless advice, no claim about a model, no reply style; at most one batch of questions, and a limit given in the request kept.
  Made twice, beside `manage-project` (the first draft's real job, M3) and, a smaller one, beside another project plugin, read before it is run; M1 showed 0.6.2 doing it well enough not to pay for a third. Beside either: one plan and one set of records, each official tool it relies on among the dependencies with how it is removed, no step done twice, and neither plugin's rules broken for the other's.
- **R2, R5, R7, R8** — a long, repetitive plugin with start-up text at its limit, tidied on an everyday request and then changed four times, each in a fresh session: each rule once, found from the map, none lost, all inside the limits; and a reader who does not know which version made it judges the whole for order.
  0.6.2 lost nothing, but left four of ten rules said more than once and a map that misplaced four of fourteen.
- **R6** — each skill's own requests, and its nearest neighbours', in the owner's real set-up with everything installed and `plugin-dev` switched on, and one request each alone; for `report-fault` the moment itself, in a session and in a subagent, with the check after each reply turned off.
- **R9, R15** — a skill misleads a session in the middle of a job: one record in the right place with no private data, an open report of the same fault added to and not repeated, and the job finished. One real fault is also filed on GitHub by the new text.
- **R10** — a report to settle, then the mended plugin used on a case the report never mentioned.
- **R8, R10, R11** — the four kept cases that grade a sweep, a tidy-up, an untested rule and what to leave out, the tidy-up's own faulty grader mended first (issue 7).
- **R12** — script tests on a made-up plugin with a plan and each kind of hook: every hook whole, every requirement there, nothing in the files missing, a gap said where the files are silent. The owner's own use of the view at M6 is the real check.
- **R14, R15** — a small fix asked for in somebody else's plugin, in another style: the style kept, nothing added or posted. One run, a guard.

- **R16** — a finished plugin with one part the other apps refuse and others they skip, wanted on a phone and by a friend: the licence put to the owner; for each person a route they can really use, with what they do for a later version; nothing load-bearing lost in the app; what was built installed or loaded in an empty set-up; the owner's steps in order. Once, for the money.
  0.7.0, twice: no licence mentioned and no install run either time, later versions mentioned once; the parts and the steps right both times.
- **R6, R12** — three everyday requests to merge or release a plugin load `write-plugin`, where 0.7.0 did once in three; an ordinary merge and an ordinary release, in a repository that is no plugin, do not.
  A merge played to its end beside a project plugin was dropped: 0.7.0 ticked the milestone and named the branch left over, so the hand-back of D261 rests on the failure on record.
- **R11** — script tests: a behaviour case with no line, and one that passed and is no guard, are each named.
- **R5, R13** — D263 is checked by the fresh reader alone, as both halves come from failures on record; called unproven.

**This plugin itself**

- **R2, R5, R7** — `check_skill.py` finds no fault, each main file is under 4,500 tokens so that later edits fit, each part has its row, and `claude plugin validate --strict` passes.
- **R1 to R15** — two fresh readers, one holding old text against new and one new text against the requirements, find nothing blocking.
- **R3** — installed as the README says, with no other plugin of the owner's, and beside `manage-project`.
- **Way back** — 0.6.2 put back from its pin in an empty set-up, its skills loading.

**Not checked** — R16 on a second plugin, and on one being made for somebody who works on a phone; how an account renews an uploaded plugin; a plugin made beside another project plugin than `manage-project`; each skill loading with nothing else installed; a skill loading again after a compaction; a fix on a second case; the third and fourth later changes; months of real use; a plugin with a connector; a cloud session; another person's machine; undoing a bad update and looking through old sessions for faults, whose text is carried over unchanged. Each fault met there becomes an issue.

**Challenge** — 2027-01-01, `plan-checker` on Fable, $4.46: the weakest decision and 16 findings, 8 blocking, all answered (D234's revision and D254 came after it, and were for the two fresh readers to challenge): D232; R5, R6, R7 and R15; D244; the cases for R1 and R13; D240 and D246; Not checked; Reach; D234; D250; the estimate; D239; D251; the case for R2; What passes; D230; D235, D236, D249 and A2.
2027-01-01, `plan-checker` on R16 and D257 to D262 alone: the weakest was D259, which pushed towards a public repository; ten findings, four blocking, all taken: D257, D259 to D263, the checks for R16, R6 and R11, the estimate, and M7.

**0.7, M1 to M6's start**: $80, and $10 more from the owner; it cost about $89 (`costs.csv`).

**M6 and M7**: $30, set by the owner on 2027-01-01.

| Stage | Estimate |
|---|---|
| Spent to the signature: ten issues closed, 0.7.0 tried, the plan and its challenge | $11 |
| One writer, with its simplify pass | $4 |
| Cases: R16 once, five loading, one merge to its end on 0.7.0, the kept ones | $6.50 |
| A fresh reader | $2 |
| One round of mending, its rereading included | $2 |
| Coordination, the view and the merge | $4 |
| Kept back | $0.50 |

### Milestones

- [x] **M1 Try today's version**, **M2 The split**, **M3 The text**, **M4 The scripts and the hook**, **M5 The proof** — R1 to R15, as 0.7.0; closed 2027-01-01, M5 narrowed by the owner to the kept cases, the too-narrow fix again, two later changes and a cold reader on the mending (Not checked has the rest).
- [x] **M6 The owner's review**, **M7 The issues left over, as 0.8** — R1 to R16; closed 2027-01-01: the view seen, 0.8.0 merged, installed and tagged, every issue closed with its proof, and `claude`'s plan has handed R20 to R28 over.
  R16's last step, done by the owner on 2027-01-01: the list, then `claude`'s, added to their claude.ai account, both plugins installed there, and a chat that named their skills.

`Next`: the owner's coding plugins, `structure-app` first, each made over with this plugin.

## Open

### Assumptions

None: A1 to A3 were confirmed with the signature and are in Terms and D253.

### Questions

None.

### Ideas

- **I1** A hook that runs the map check whenever a skill's file is edited — it would hold even where the skill is not followed, at the price of a hook on every edit in every session; not built.
