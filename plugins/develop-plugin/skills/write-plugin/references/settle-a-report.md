# Settle a report

How a report, a requested change or a rule not followed is judged, traced and ended; the steps, and what is the user's to decide, are in `SKILL.md`, Settle what is asked.

## Judge it

This comes first, since a test written to a wrong request fails, then passes, and proves nothing.

- **Check its evidence against today's files**, and a fact it calls stale at its source.
- **Read the rule it wants changed**, its reason, its history (`git log -S`) and any neighbour that says the opposite.
  A fix that undoes an earlier one must leave that one's case passing, or it goes to the user.
- **Look for the rule's owner in every skill the job covers**; where they own only part, settle that and name the rest and its owner.

## Put the cause in a sentence

- **Before any edit, write the cause in one sentence, free of the report's own names and data.**
  Not "it exported the Lisbon sales with commas", but "nothing says which separator a file takes where the reader's locale uses a decimal comma".
- **Where the wrong line is a copy of what another file holds, the copy is the cause**: take the copies out and point to the source, or each can go wrong again.
  `SKILL.md`, Give each job one home, says what may stand twice.
- **Take the report's suggested fix as evidence, not as the answer.**
- **Write the fix to the sentence, not to the report**: it changes what the cause touches, and no line of it names the reported case.

## Mend what stopped the rule

A rule read and not followed is a fault of its text.
Where one exists and did not apply, find which it was:

- **Never loaded**: mend the description or the injected text (`SKILL.md`, Make it load).
- **Read past**: sharpen its wording or move it to where the work meets it.
- **Misread, or broken most**: give it a wrong and right pair, in prose where the skill serves several languages.
- **Outvoted by another line**: settle the two (`SKILL.md`, Give each job one home).
- **Dropped under pressure**, such as a long task or a rival reminder: name that pressure in the rule and say the rule wins.

## End it

Each report, or part of one, ends one way:

- **Fixed.**
- **Already covered**: the rule went unapplied, so mend what stopped it, proved like any fix.
- **Not broken**: today's version passes three times of three in the conditions of the failure, so quote the runs and change nothing.
- **Open**: it passed only in easier conditions, so say what would settle it and test again only on new evidence.
  Where a transcript shows the failure, fix it as unproven.
- **Won't fix**: it is wrong, undoes a rule whose reason still holds, or belongs in no skill; say which and why.
- **Needs the user**: parked, as `SKILL.md` says.

On another owner's plugin, end it in an offer: an issue, a pull request from a fork, or a `CLAUDE.md` line that corrects it.

An issue closes on a proven fix that settles all of it (`Fixes #<n>` in the commit), or as not broken or won't fix, with a comment saying why; `Refs #<n>` leaves any other open.
A local record's state turns from open to settled on the same grounds, with the reason written in it.
