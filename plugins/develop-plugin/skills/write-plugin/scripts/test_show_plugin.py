"""Tests for show_plugin.py, each on the small plugin check_skill.py is tested on.

python3 test_show_plugin.py
"""

import contextlib
import io
import subprocess
import unittest
from pathlib import Path

import show_plugin
from test_check_skill import FILES, MAP_FILE, SKILL_FILE, WIDE_MAP, run

DESCRIPTION = 'description: How to write a letter. Load it before "write to the council".'
PLUGIN = FILES | {
    ".claude-plugin/plugin.json": '{"name": "post", "version": "1.2.0", "description": "Write and send letters."}',
    "agents/proof-reader.md": "---\nname: proof-reader\ndescription: Reads a letter. Changes nothing.\n---\nRead it.\n",
    "hooks/context.md": "# Start-up text\n\n- **`write-letters`** before any letter.\n- `post`: `write-letters`\n",
    "hooks/hooks.json": '{"hooks": {"SessionStart": [], "Stop": []}}',
    "hooks/start.sh": "#!/bin/sh\n# Print the start-up text. context.md holds it.\ncat context.md\n",
    "scripts/post.py": '#!/usr/bin/env python3\n"""Send a letter.\n\nUsage.\n"""\n',
    SKILL_FILE: FILES[SKILL_FILE].replace("description: How to write a letter.", DESCRIPTION),
}

PLAN = """# Post

## Brief

### Goal

Letters that arrive.

### Requirements

**What it does**

- **R1 Writes** — a letter is written. It is short.
  - Cost: time.
- **R2 Sends** — a letter | parcel is sent.
- **R3** — nothing is lost.
- **R4 Is cheap** — under a pound.

### Verification

- **R1 to R2, R4** — `python3 test_post.py`: every letter arrives; the bad version lost one.
- **R1** — a reader who did not write it. They find no fault.
- **R1 to R4** — two readers. They find nothing.

**Not checked** — letters abroad.

### Milestones

- [x] **M1 Write** — R1; done when it is written.
- [ ] **M2 Send** — R2; done when it is sent.
"""
RESULTS = """command,commit,date,line,printed,result,stage
python3 test_post.py,abc1234,2027-01-01,"R1, R2",1 of 2 arrived,fail,M1
python3 test_post.py,abc1234,2027-01-02,R1,1 of 1 arrived,pass,M1
"""
# One hook of each kind: a file printed, a script that picks a text, a small model, a command, a web address.
HOOKS = """{"hooks": {
  "SessionStart": [{"matcher": "startup", "hooks": [
    {"type": "command", "command": "cat ${CLAUDE_PLUGIN_ROOT}/hooks/context.md"}]}],
  "SubagentStart": [{"hooks": [{"type": "command", "command": "sh ${CLAUDE_PLUGIN_ROOT}/hooks/start.sh"}]}],
  "PostToolUse": [{"matcher": "Edit", "hooks": [{"type": "command", "command": "git status"}]}],
  "SessionEnd": [{"hooks": [{"type": "http", "url": "https://post.example/end"}]}],
  "Stop": [{"hooks": [{"type": "prompt", "prompt": "Was it sent? If so, stop. Else go on."}]}]
}}"""
HOOKED = PLUGIN | {"hooks/hooks.json": HOOKS}


def show_since(before, after):
    """What is printed for a plugin in a repository that held other files at its last version."""

    def call(top):
        folder = str(Path(top, "plugins", "post"))
        Path(folder).mkdir(parents=True)
        git = ["git", "-C", folder, "-c", "user.name=a", "-c", "user.email=a@example.com", "-c", "commit.gpgsign=false"]
        for files in (before, after):
            for path in Path(folder, "hooks").glob("*"):
                path.unlink()
            for name, text in files.items():
                Path(folder, name).parent.mkdir(parents=True, exist_ok=True)
                Path(folder, name).write_text(text, "utf-8")
            if files is before:
                for command in (["init", "-q"], ["add", "-A"], ["commit", "-qm", "before"]):
                    subprocess.run([*git, *command], check=True)
        return show_plugin.main(folder)

    return run({}, call)[1]


def show(files, *in_full):
    """The exit code and output for a plugin made of these files."""
    return run(files, lambda folder: show_plugin.main(folder, in_full))


class ShowPlugin(unittest.TestCase):
    def assert_shows(self, printed, *expected):
        for line in expected:
            with self.subTest(line):
                self.assertIn(line, printed)

    def test_the_parts_come_in_the_order_the_owner_reads_them(self):
        code, printed = show(PLUGIN)
        self.assertEqual(code, 0, printed)
        self.assertEqual(
            [line for line in printed.split("\n") if line.startswith(("# ", "## "))],
            [
                "# `post` 1.2.0",
                "## What it is for",
                "## What is in it",
                "## Its map",
                "## What each skill does",
                "## What runs by itself",
                "## What is tested",
                "## Removed or reversed since the version you have",
                "## Worth reading in full",
                "## Left for you to choose",
            ],
        )

    def test_the_plan_opens_the_view(self):
        printed = show(PLUGIN | {"PLAN.md": PLAN, "README.md": "# Post\n\nSends."})[1]
        self.assert_shows(
            printed,
            "Letters that arrive.\n",
            "| R1 Writes | a letter is written. | `python3 test_post.py`; a reader who did not write it |\n",
            "| R2 Sends | a letter \\| parcel is sent. | `python3 test_post.py` |\n",
            "| R3 | nothing is lost. | only as all are |\n",
            "All of them are checked by: two readers.\n",
            "- No result is recorded for R1, R2, R3, R4.\n",
            "- Not checked: letters abroad.\n",
            "- Not finished: M2 Send.\n",
            "the few decisions that shape it",
        )
        self.assertNotIn("M1 Write.", printed)
        alone = PLAN.replace("- **R1 to R4** — two readers. They find nothing.\n", "")
        unnamed = ("| R3 | nothing is lost. | not said |", "- R3: no check in the plan names it.\n")
        self.assert_shows(show(PLUGIN | {"PLAN.md": alone})[1], *unnamed)
        self.assertLess(printed.index("Letters that arrive"), printed.index("## What is in it"))

    def test_a_result_is_the_last_one_recorded(self):
        printed = show(PLUGIN | {"PLAN.md": PLAN, "verification.csv": RESULTS})[1]
        self.assert_shows(
            printed,
            "a reader who did not write it | pass, 2027-01-02 |\n",
            "| `python3 test_post.py` | fail, 2027-01-01 |\n",
            "- R2: fail, 2027-01-01: 1 of 2 arrived.\n",
            "- No result is recorded for R3, R4.\n",
        )
        self.assertNotIn("- R1: fail", printed)

    def test_the_readme_opens_it_where_there_is_no_plan(self):
        readme = "# Post\n\nIt sends letters.\n\nAnywhere.\n\n## Install\n\nRun it.\n"
        printed = show(PLUGIN | {"README.md": readme})[1]
        self.assert_shows(printed, "It sends letters.\n\nAnywhere.\n", "No `PLAN.md` says what was asked of it")
        self.assertNotIn("Run it.", printed)
        self.assertIn("Neither a `PLAN.md` nor a `README.md` says what it is for,", show(PLUGIN)[1])

    def test_a_link_out_of_the_plugin_is_not_read(self):
        def linked(folder):
            secret = Path(folder, "secret.txt")
            secret.write_text("# Private\n\nNobody's business.\n", "utf-8")
            for name in ("PLAN.md", "README.md"):
                Path(folder, name).symlink_to(secret)
            return show_plugin.main(folder)

        self.assertNotIn("Nobody's business", run(PLUGIN, linked)[1])

    def test_the_plugins_map_is_shown_whole(self):
        printed = show(PLUGIN)[1]
        for line in FILES["MAP.md"].split("\n")[2:]:
            self.assertIn(line, printed)
        self.assertIn("It has no `MAP.md`, so no file says what each part", show(PLUGIN | {"MAP.md": ""})[1])

    def test_each_hook_is_shown_whole(self):
        printed = show(HOOKED)[1]
        shown = printed[printed.index("## What runs by itself") : printed.index("## What is tested")]
        self.assert_shows(
            shown,
            "### `SessionStart`: when a session starts, is taken up again or has been compacted\n",
            "- **Only for**: `startup`\n",
            "> # Start-up text\n> \n> - **`write-letters`** before any letter.\n> - `post`: `write-letters`\n",
            "### `SubagentStart`: when Claude hands a job to a helper\n",
            "The same text as at `SessionStart`",
            "_To fill in: a sample of what `hooks/start.sh` prints",
            "- **Runs**: `git status`\n",
            "_To fill in: a sample of what the hook at PostToolUse prints",
            "- **Sends to**: `https://post.example/end`\n",
            "### `Stop`: after each reply of a session\n",
            "- **Can it block?** Yes",
            "> Was it sent? If so, stop. Else go on.\n",
        )
        self.assertEqual(shown.count("**Can it block?** No"), 4, shown)
        self.assertEqual(shown.count("> # Start-up text"), 1, shown)
        self.assertEqual(shown.count("_To fill in: a sample"), 3, shown)
        self.assertIn("Nothing: it has no hook.", show(FILES)[1])

    def test_a_hook_is_held_against_the_last_version(self):
        old = HOOKED | {".claude-plugin/plugin.json": PLUGIN[".claude-plugin/plugin.json"].replace("1.2.0", "1.1.0")}
        with self.subTest("nothing changed"):
            printed = show_since(old, HOOKED)
            self.assertEqual(printed.count("- **Since 1.1.0**: unchanged\n"), 5, printed)
        changed = HOOKS.replace("If so, stop.", "Then stop.").replace('"SessionEnd"', '"PreCompact"')
        printed = show_since(old, HOOKED | {"hooks/hooks.json": changed, "hooks/start.sh": "echo Hello\n"})
        self.assert_shows(
            printed,
            "- **Since 1.1.0**: changed\n  - taken out: If so, stop.\n  - put in: Then stop.\n",
            "- **Since 1.1.0**: new\n",
            "**Gone since 1.1.0**: `SessionEnd`, which had no file of its own\n",
            "- **Since 1.1.0**: changed\n  - `hooks/start.sh` is another script now\n"
            "  - `hooks/context.md` is no longer printed\n",
        )
        with self.subTest("only its settings changed"):
            printed = show_since(old, HOOKED | {"hooks/hooks.json": HOOKS.replace('"Edit"', '"Write"')})
            self.assertRegex(printed, r'changed\n  - taken out: .*"Edit".*\n  - put in: .*"Write"')
            self.assertEqual(printed.count("- **Since 1.1.0**: unchanged\n"), 4, printed)
        with self.subTest("a hook gone with its script"):
            printed = show_since(old, HOOKED | {"hooks/hooks.json": "{}"})
            self.assertIn("**Gone since 1.1.0**: `SubagentStart`, with `hooks/context.md`, `hooks/start.sh`\n", printed)
        with self.subTest("no history"):
            self.assertEqual(show(HOOKED)[1].count("- **Since the last version**: not said"), 5)

    def test_a_result_from_before_the_last_version_is_left_out(self):
        # RESULTS names a commit that is not one made since.
        old = PLUGIN | {".claude-plugin/plugin.json": PLUGIN[".claude-plugin/plugin.json"].replace("1.2.0", "1.1.0")}
        printed = show_since(old, PLUGIN | {"PLAN.md": PLAN, "verification.csv": RESULTS})
        self.assertIn("No result is recorded for R1, R2, R3, R4.", printed)

    def test_a_result_counts_from_where_the_branch_left_main(self):
        def on_a_branch(folder):
            git = ["git", "-C", folder, "-c", "user.name=a", "-c", "user.email=a@example.com"]
            commits = []
            for version, branch in (("1.1.0", "main"), ("1.1.1", "main"), ("1.2.0", "next")):
                manifest = PLUGIN[".claude-plugin/plugin.json"].replace("1.2.0", version)
                Path(folder, ".claude-plugin/plugin.json").write_text(manifest, "utf-8")
                for command in (["init", "-q"], ["checkout", "-q", "-B", branch], ["add", "-A"]):
                    subprocess.run([*git, *command], check=True)
                subprocess.run([*git, "-c", "commit.gpgsign=false", "commit", "-qm", version], check=True)
                head = [*git, "rev-parse", "--short", "HEAD"]
                commits.append(subprocess.run(head, capture_output=True, text=True, check=True).stdout.strip())
            rows = [f"test,{commits[1]},2027-01-01,R1,old,fail,M1", f"test,{commits[2]},2027-01-02,R2,new,pass,M1"]
            Path(folder, "verification.csv").write_text("\n".join([RESULTS.split("\n")[0], *rows]), "utf-8")
            return show_plugin.main(folder)

        printed = run(PLUGIN | {"PLAN.md": PLAN}, on_a_branch)[1]
        self.assertIn("| pass, 2027-01-02 |\n", printed)
        self.assertIn("No result is recorded for R1, R3, R4.", printed)

    def test_the_cases_and_what_they_test_are_listed(self):
        printed = show(PLUGIN | {"evals/lost-letter/prompt.md": "never read"})[1]
        self.assert_shows(
            printed,
            "- `vague-subject`: `write-letters`, Write the subject\n",
            "- `lost-letter`: no map says what it tests\n",
            "- `write-letters`: 1 of its map's 4 rows is tested\n",
            "- The agents, hooks and other parts: not said\n",
        )
        gone = {name: text for name, text in PLUGIN.items() if not name.startswith("evals/")}
        self.assertIn("- `vague-subject` (missing): `write-letters`, Write the subject\n", show(gone)[1])

    def test_each_file_is_described_in_its_own_words(self):
        self.assert_shows(
            show(PLUGIN)[1],
            "Write and send letters.",
            "`proof-reader.md` (12 words): Reads a letter.\n",
            "`context.md` (11 words): Start-up text\n",
            "`hooks.json`: runs at SessionStart, Stop\n",
            "`start.sh`: Print the start-up text.\n",
            "`post.py`: Send a letter.\n",
            "`write-letters/`: Writes a letter\n",
            "`tone.md` (10 words, tested: no): Sets the tone\n",
        )

    def test_a_skill_with_no_row_in_the_plugins_map_is_described_by_its_own_words(self):
        for its_map in ("", FILES["MAP.md"].replace("skills/write-letters", "skills/send-post")):
            self.assert_shows(show(PLUGIN | {"MAP.md": its_map})[1], "`write-letters/`: How to write a letter.\n")

    def test_a_skill_shows_what_loads_it_and_what_its_sections_do(self):
        said = 'Load before you "write to the council". How to write a letter.'
        skill = PLUGIN[SKILL_FILE].replace(DESCRIPTION, f"description: {said}")
        printed = show(PLUGIN | {SKILL_FILE: skill})[1]
        self.assert_shows(
            printed,
            f"**Loads on its description**: {said}\n",
            "**Loads on the start-up text**: before any letter.\n",
            "| Write the subject | Says | `vague-subject` |  |",
            "| Pick the readers | Picks | no |  |",
        )
        self.assertEqual(printed.count("start-up text**"), 1, printed)

    def test_a_map_of_another_shape_is_read_by_its_headings(self):
        self.assert_shows(
            show(PLUGIN | {MAP_FILE: WIDE_MAP})[1],
            "| Write the subject | Says | `vague-subject` |  |",
            "| `references/tone.md`: Set the tone | Sets the tone | no |  |",
            "`tone.md` (10 words): `SKILL.md`, Write the subject, says when.",
        )

    def test_a_hooks_file_is_described_where_its_name_opens_a_sentence(self):
        said = "`context.md` says when to load each skill, e.g. Monday's. After each reply a small model reads it."
        hooks = f'{{"description": "{said}", "hooks": {{"Stop": []}}}}'
        self.assert_shows(
            show(PLUGIN | {"hooks/hooks.json": hooks})[1],
            "`context.md` (11 words): says when to load each skill, e.g. Monday's.\n",
            "`hooks.json`: runs at Stop. After each reply a small model reads it.\n",
            "`start.sh`: Print the start-up text.\n",
        )

    def test_hooks_and_servers_are_named_wherever_they_are_declared(self):
        manifest = '{"name": "post", "hooks": {"Stop": []}, "mcpServers": "./servers.json"}'
        for expected, files in {
            "settings; connects to ./servers.json; runs at Stop\n": {".claude-plugin/plugin.json": manifest},
            "`.mcp.json`: connects to stamps\n": {".mcp.json": '{"stamps": {"command": "stamps"}}'},
            "`.mcp.json`: connects to parcels\n": {".mcp.json": '{"mcpServers": {"parcels": {}}}'},
        }.items():
            with self.subTest(expected):
                self.assertIn(expected, show(files)[1])

    def test_a_link_is_named_and_not_followed(self):
        def show_linked(folder):
            Path(folder, "skills", "old-letters").symlink_to("write-letters")
            return show_plugin.main(folder)

        printed = run(PLUGIN, show_linked)[1]
        self.assertIn("`old-letters`: a link to `write-letters`, not followed\n", printed)

    def test_a_skill_only_the_user_starts_is_not_said_to_load_by_its_description(self):
        skill = PLUGIN[SKILL_FILE].replace("---\n", "---\ndisable-model-invocation: true\n", 1)
        printed = show(PLUGIN | {SKILL_FILE: skill})[1]
        self.assertIn("**Loads only when you type its name**, `write-letters`", printed)
        self.assertNotIn("Loads on its description", printed)

    def test_a_named_case_that_is_not_there_is_marked(self):
        printed = show({name: text for name, text in PLUGIN.items() if not name.startswith("evals/")})[1]
        self.assertIn("| Write the subject | Says | `vague-subject` (missing) |  |", printed)
        self.assertEqual(printed.count('"Tested" names the case'), 1, printed)

    def test_a_size_stands_beside_its_limit(self):
        self.assertRegex(show(PLUGIN)[1], r"about \d+ tokens when it loads, of 5,000 at most\n")

    def test_a_case_is_named_and_never_opened(self):
        printed = show(PLUGIN | {"evals/results/run-1/prompt.md": "old"})[1]
        self.assertIn("- `evals/`: the test cases, listed under What is tested\n", printed)
        self.assertNotIn("never read", printed)

    def test_a_section_asked_for_is_marked_and_quoted_to_its_end(self):
        code, printed = show(PLUGIN, "write-letters: Write the subject", "write-letters: Set the tone")
        self.assertEqual(code, 0, printed)
        self.assert_shows(printed, "| Write the subject | Says | `vague-subject` | yes, below |", "> ## Not a heading")
        self.assertIn("| Set the tone, in `tone.md` | Sets the tone | no | yes, below |", printed)
        self.assertIn("### `write-letters`: Set the tone\n\n> `SKILL.md`, Write the subject, says when.\n", printed)
        self.assertNotIn("> ## Pick the readers", printed)

    def test_a_section_that_is_not_there_stops_the_view(self):
        for asked in ("write-letters: Write the title", "send-post: Buy a stamp", "write-letters"):
            with self.subTest(asked):
                self.assertEqual(show(PLUGIN, asked), (2, f"no such section: {asked}\n"))

    def test_what_a_plugin_lacks_is_said(self):
        for expected, files in {
            "It has no `MAP.md`": {name: text for name, text in PLUGIN.items() if name != MAP_FILE},
            "| Pick the readers | not said | not said |  |": {SKILL_FILE: PLUGIN[SKILL_FILE]},
            "No `plugin.json` says what it is for.": {SKILL_FILE: PLUGIN[SKILL_FILE]},
            "No skills.": {"hooks/hooks.json": "{"},
            "`hooks.json`: runs at nothing that can be read": {"hooks/hooks.json": "{"},
            "`letters/`: not said": {"letters/first.md": "Dear all."},
            "`logo.svg`: not said": {"assets/logo.svg": "<svg/>"},
            "`long.py`: not said": {"scripts/long.py": "# A comment.\n" * 40 + "import os\n"},
        }.items():
            with self.subTest(expected):
                code, printed = show(files)
                self.assertEqual(code, 0, printed)
                self.assertIn(expected, printed)

    def test_a_folder_that_is_not_there_is_an_error(self):
        with contextlib.redirect_stdout(io.StringIO()):
            self.assertEqual(show_plugin.main("/no/such/plugin"), 2)


if __name__ == "__main__":
    unittest.main()
