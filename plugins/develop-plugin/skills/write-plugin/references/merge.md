# Merge and share

When a change to a plugin is merged, sent back or parked, what the merge leaves to do, and how a plugin gets to its users.
Whose word each step waits for is in `SKILL.md`, Stay inside what is allowed.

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
- **Where a project plugin is active, go back to its own finish**, its clear-up included, or the branch and the open milestone are left behind.

## Get it to its users

For a new plugin or a finished one, in this order:

1. **Settle, where still open, which apps it is for** (`pick-the-form.md`, Settle where it will be used) **and its licence** (`build-the-parts.md`, Start a plugin).
   Mend first any part those apps would refuse or skip.
2. **Choose the route for each person who will use it**, and tell them how a later version reaches them (claude.com/docs/plugins/overview and code.claude.com/docs/en/plugins/publish, 2027-01-01):
   - **a marketplace**, where they can reach its repository, naming the switch that keeps it in step, which is off until they turn it on;
   - **a `.zip` of the plugin's folder**, where they cannot, saying that they upload each later version again;
   - **Anthropic's directory**, only where the owner asks.

   Never make a repository public to get a route.
3. **Prove it by an install from that marketplace or `.zip`**, in an empty set-up (a new `CLAUDE_CONFIG_DIR`), and show the output: your working copy loads even where what they get lacks a part.
4. **List in order the steps left to the owner**, those of After the merge included, **then each user's**, in an account nobody else can reach: add the plugin there, try one request and say what happened.
   Until a user has, call the plugin unproven in that account.
