# Merge

When a change to a plugin is merged, sent back or parked, and what the merge leaves to do.
Whose word it waits for is in `SKILL.md`, Stay inside what is allowed.

## Before the merge

- **Merge once the cases pass, the reader agrees where one is due, and every dropped rule has a reason.**
- **A fix nothing could test merges only where no case can run at all**, two readers agree, one holding old against new, and the pull request calls it unproven.
- **Re-run first** `claude plugin validate --strict`, always, and every suite, unless its last pass was on this very commit, and open each result file, branch, run or transcript the report cites.
- **Take an agent's word only for what it read**, and say in the merge note what was re-run.
- **Give a renamed plugin an entry in `renames` in `marketplace.json`**, or installed copies are lost with their saved options (docs, marketplace reference, 2027-01-01).

## Send back or park

- **Send back what the reader refuses.**
  After a second refusal, settle what nobody disputes and park the rest, or the sound part is lost with the disputed; after a third, park it all.
- **Answer a security review one finding at a time**, each fixed after a case that failed, or answered with one that shows it already refused.
  A way past a boundary the skills rely on blocks the merge; a weakness in a second layer is fixed where that is cheap and filed where it is not.

## After the merge

- **Name each step it leaves the user**: a restart for a changed hook, agent or injected text; a new link for a renamed instruction file; the release tag; and an install for an added plugin or a moved skill, since a marketplace entry installs nothing and the skill otherwise vanishes.
- **Compare `marketplace.json` with `claude plugin list`**, and name any not installed.
