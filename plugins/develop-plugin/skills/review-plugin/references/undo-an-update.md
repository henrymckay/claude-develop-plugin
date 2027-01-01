# Undo a bad update

1. **Check that the update is the cause**: what broke works on the version before it and fails on this one.
   If not, settle it as a report.
2. **Put it back first, and mend it afterwards**: revert with a new commit, never a rewrite of history, and run the kept cases to show the old behaviour is back.
   Say what else the revert takes out, and bring back what still holds.
3. **Ship the revert under a new, higher version**, never the old string.
   Name the user's steps: `claude plugin update <plugin>@<marketplace>` and a restart, or an earlier release to pin meanwhile.
4. **Settle again the report the update answered**, reopened with its failure as new evidence.

On another owner's plugin, do step 1, then give the user the earlier version to pin, or `claude plugin disable`, and what to report.
