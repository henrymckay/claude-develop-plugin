"""Tests for check_skill.py, each on a small plugin that is right but for one fault.

python3 test_check_skill.py
"""

import contextlib
import io
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

import check_skill

SKILL = """---
name: write-letters
description: How to write a letter.
---

# Write letters

Read `references/tone.md` first, and see `write-letters`, Pick the readers.

## Write the subject

Say what to do (Pick the readers, step 2), then ask `post:proof-reader`.

```markdown
## Not a heading
```

## Pick the readers
"""

MAP = """# Map of write-letters

| Section | What it gets Claude to do | Not here, but in | Tests |
|---|---|---|---|
| Write letters | Writes | — | untested |
| Write the subject | Says | Who gets it: Pick the readers. The tone: `references/tone.md` | `vague-subject` |
| Pick the readers | Picks | The post: `send-post`, Buy a stamp | untested |
| `references/tone.md` | Sets the tone | — | untested |
"""

# The same map with more columns, under other headings and in another order, and rows for the
# description and for one section of a reference.
WIDE_MAP = """# Map of write-letters

| Section | Adds | Tests | Holds | Does not hold, and where that goes | Limit |
|---|---|---|---|---|---|
| Description | Loads | untested | Triggers | The tone: `references/tone.md`, Set the tone and step 2 | 90 |
| Write letters | Writes | untested | Placement | Its tone: Set the tone | 90 |
| Write the subject | Says | `vague-subject` | Its form: short | Who gets it: Pick the readers | 90 |
| Pick the readers | Picks | untested | Who | The post: `send-post`, Buy a stamp | 90 |
| `references/tone.md`: Set the tone | Sets the tone | untested | Tone | — | 90 |
"""

PLUGIN_MAP = """# Map of post

| Part | What it gets Claude to do | Loads or fires | Not here, but in | Words, at most |
|---|---|---|---|---|
| `skills/write-letters` | Writes a letter | Before the first line | Its own map | 200 |
| `agents/proof-reader.md` | Reads a letter | After one | How one is written: `write-letters`, Write letters | 50 |
"""

FILES = {
    ".claude-plugin/plugin.json": '{"name": "post"}',
    "MAP.md": PLUGIN_MAP,
    "agents/proof-reader.md": "---\nname: proof-reader\n---\nRead it.\n",
    "evals/vague-subject/prompt.md": "---\ndescription: >-\n  Tried 2027-01-01 on 1.0.0: fell short.\ntags: [behaviour]\n---\nWrite.\n",
    "skills/write-letters/SKILL.md": SKILL,
    "skills/write-letters/MAP.md": MAP,
    "skills/write-letters/references/tone.md": "# Set the tone\n\n`SKILL.md`, Write the subject, says when.\n",
}
AGENT = "agents/proof-reader.md"
SKILL_FILE, MAP_FILE = "skills/write-letters/SKILL.md", "skills/write-letters/MAP.md"
TONE = "skills/write-letters/references/tone.md"
BARE = "---\nname: {0}\ndescription: Packs.\n---\n\n# Pack boxes\n"

# The same plugin with a hook that prints a file, one that runs a script and one that asks a small model.
PRINTS = 'cat \\"${CLAUDE_PLUGIN_ROOT}/hooks/context.md\\"'
HOOKS = """{"hooks": {
  "SessionStart": [{"hooks": [{"type": "command", "command": "%s"}]}],
  "SubagentStart": [{"hooks": [{"type": "command", "command": "sh ${CLAUDE_PLUGIN_ROOT}/hooks/start.sh"}]}],
  "Stop": [{"hooks": [{"type": "prompt", "prompt": "Was a letter sent?"}]}]
}}""".replace("%s", PRINTS)
HOOK_ROWS = """| `hooks/hooks.json`, `SessionStart` | Says when to write | At a start | — | — |
| `hooks/hooks.json`, `SubagentStart` | Says it to a helper | At its start | — | — |
| `hooks/hooks.json`, `Stop` | Asks for the letter | After each reply | — | 20 |
| `hooks/context.md` | Says when to write | At a start | — | 20 |
| `hooks/start.sh` | Prints the helper's text | At its start | — | — |
| `hooks/helper.md` | Says it to a helper | At its start | — | 20 |
"""
HOOKED = FILES | {
    "MAP.md": PLUGIN_MAP + HOOK_ROWS,
    "hooks/hooks.json": HOOKS,
    "hooks/context.md": "# Letters\n\nWrite before noon.\n",
    "hooks/start.sh": '#!/bin/sh\n# Not context.md, which the session has.\ncat "$(dirname "$0")/helper.md"\n',
    "hooks/helper.md": "Write before noon.\n",
}


def run(files, call):
    """The exit code and output of a call on the folder of a plugin made of these files."""
    with tempfile.TemporaryDirectory() as folder:
        for name, text in files.items():
            path = Path(folder, name)
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(text, "utf-8")
        printed = io.StringIO()
        with contextlib.redirect_stdout(printed):
            code = call(folder)
        return code, printed.getvalue()


def check(changes=(), *, files=FILES, **options):
    """The exit code and output for a plugin, the right one by default, with (file, old, new) changes made."""
    files = dict(files)
    for name, old, new in changes:
        assert old in files.get(name, ""), old
        files[name] = files[name].replace(old, new)
    return run(files, lambda folder: check_skill.main([folder], **options))


def last_line(printed):
    return printed.strip().split("\n")[-1]


class CheckSkill(unittest.TestCase):
    def test_a_right_plugin_passes(self):
        code, printed = check()
        self.assertEqual((code, printed.count("FAULT"), printed.count("look  ")), (0, 0, 0), printed)

    def test_each_fault_is_found(self):
        cases = {
            "no row for the section": [(SKILL_FILE, "## Pick the readers", "## Pick the readers\n\n## Post it")],
            "matches no heading": [(MAP_FILE, "| Pick the readers |", "| Pick a reader |")],
            "not in the order": [
                (MAP_FILE, "| Write letters | Writes | — | untested |\n", ""),
                (MAP_FILE, "| `references", "| Write letters | Writes | — | untested |\n| `references"),
            ],
            "no row for the file": [(MAP_FILE, "| `references/tone.md` | Sets the tone | — | untested |\n", "")],
            "matches no file": [(MAP_FILE, "| `references/tone.md` |", "| `references/style.md` |")],
            "points to nothing: 'Pick someone'": [(MAP_FILE, ": Pick the readers.", ": Pick someone.")],
            "names a test that is not there": [(MAP_FILE, "vague-subject", "clear-subject")],
            "no such file": [(SKILL_FILE, "Read `references/tone.md`", "Read `references/tones.md`")],
            "SKILL.md has no section": [(TONE, "Write the subject", "Write the title")],
            "write-letters has no section": [(SKILL_FILE, "`write-letters`, Pick", "`write-letters`, Choose")],
            "no such skill or agent": [(SKILL_FILE, "post:proof-reader", "post:checker")],
            "no description": [(SKILL_FILE, "description: How to write a letter.\n", "")],
        }
        for fault, changes in cases.items():
            with self.subTest(fault):
                code, printed = check(changes)
                self.assertEqual(code, 1, printed)
                self.assertIn(fault, printed)

    def test_a_missing_map_is_a_fault_unless_the_plugin_is_another_owners(self):
        for name, where in ((MAP_FILE, "write-letters: no MAP.md"), ("MAP.md", ": no MAP.md, and it has 2 parts")):
            files = {each: text for each, text in FILES.items() if each != name}
            with self.subTest(name):
                code, printed = check(files=files)
                self.assertEqual((code, printed.count("FAULT")), (1, 1), printed)
                self.assertIn(where, printed)
                code, printed = check(files=files, another_owners=True)
                self.assertEqual((code, printed.count("FAULT")), (0, 0), printed)
                self.assertIn("no MAP.md", last_line(printed))

    def test_a_plugin_of_one_part_needs_no_map_of_its_own(self):
        printed = check(files={name: FILES[name] for name in FILES if name not in ("MAP.md", AGENT)})[1]
        self.assertNotIn("no MAP.md", printed)

    def test_an_old_command_still_runs(self):
        with tempfile.TemporaryDirectory() as folder:
            Path(folder, "SKILL.md").write_text(BARE.format("pack-boxes"), "utf-8")
            command = [sys.executable, check_skill.__file__, folder, "--needs-map", "skills/gone", "skills/pack-boxes"]
            ran = subprocess.run(command, capture_output=True, text=True, check=False)
        self.assertEqual((ran.returncode, ran.stderr), (1, ""), ran.stdout)
        self.assertIn("no MAP.md", ran.stdout)

    def test_a_projects_own_skills_are_seen(self):
        files = {".claude/skills/pack-boxes/SKILL.md": BARE.format("pack-boxes")}
        files[".claude/worktrees/old/skills/pack-boxes/SKILL.md"] = BARE.format("pack-boxes")
        code, printed = check(files=files)
        self.assertEqual(code, 1, printed)
        self.assertIn("skills/pack-boxes: no MAP.md", printed)
        self.assertIn("1 skills", last_line(printed))
        self.assertIn("worktrees, which holds skills", last_line(printed))

    def test_two_skills_of_one_name_are_both_checked(self):
        files = {f"{plugin}/{name}": text for plugin in ("first", "second") for name, text in FILES.items()}
        self.assertEqual(check(files=files)[0], 0)
        for plugin in ("first", "second"):
            with self.subTest(plugin):
                code, printed = check([(f"{plugin}/{SKILL_FILE}", "## Pick the readers", "## Pick them")], files=files)
                self.assertEqual(code, 1, printed)
                self.assertIn(f"{plugin}/{MAP_FILE}: no row for the section 'Pick them'", printed)

    def test_the_last_line_says_what_was_not_checked(self):
        said = last_line(check()[1])
        self.assertRegex(said, r"^0 faults, 0 to look at, 1 skills; not checked: .*tells the truth")
        with self.subTest("a plugin whose skill alone was given"):

            def alone(folder):
                return check_skill.main([Path(folder, "skills/write-letters")])

            self.assertIn("whose folder was not given", last_line(run(FILES, alone)[1]))
        with self.subTest("a linked skill"):

            def linked(folder):
                Path(folder, "skills", "old-letters").symlink_to("write-letters")
                return check_skill.main([folder])

            self.assertIn("old-letters, which holds skills", last_line(run(FILES, linked)[1]))

    def test_a_right_plugin_with_hooks_passes(self):
        code, printed = check(files=HOOKED)
        self.assertEqual((code, printed.count("FAULT"), printed.count("look  ")), (0, 0, 0), printed)
        self.assertIn("what hooks/start.sh prints of its own", last_line(printed))

    def test_the_plugins_map_is_held_to_its_parts_both_ways(self):
        stop = "| `hooks/hooks.json`, `Stop` | Asks for the letter | After each reply | — | 20 |\n"
        settings = '{"name": "post", "userConfig": {"stamp": {}}}'
        two = "# Letters\n\n## Before\n\nWrite.\n\n## After\n\nSend.\n"
        row, letters = "| `hooks/context.md` |", "| `skills/write-letters` |"
        for fault, changes in {
            "no row for `skills/write-letters`": [("MAP.md", letters, "| `agents/proof-reader.md` |")],
            "no row for `agents/proof-reader.md`": [("MAP.md", "| `agents/proof-reader.md` |", "| `hooks/start.sh` |")],
            "no row for `hooks/hooks.json`, `Stop`": [("MAP.md", stop, "")],
            "no row for `hooks/start.sh`": [("MAP.md", "| `hooks/start.sh` |", "| `hooks/helper.md` |")],
            "no row for `.claude-plugin/plugin.json`, `stamp`": [
                (".claude-plugin/plugin.json", '{"name": "post"}', settings)
            ],
            "no row for the section 'After' of hooks/context.md": [
                ("hooks/context.md", HOOKED["hooks/context.md"], two),
                ("MAP.md", row, "| `hooks/context.md`, Before |"),
            ],
            "the row `skills/send-post` matches no part": [("MAP.md", letters, "| `skills/send-post` |")],
            "the row `hooks/hooks.json`, `PreCompact` matches no part": [("MAP.md", "`Stop`", "`PreCompact`")],
            "the row `hooks/context.md`, Later matches no part": [("MAP.md", row, "| `hooks/context.md`, Later |")],
            "points to nothing: 'Write cards'": [("MAP.md", ", Write letters |", ", Write cards |")],
        }.items():
            with self.subTest(fault):
                code, printed = check(changes, files=HOOKED)
                self.assertEqual(code, 1, printed)
                self.assertIn(fault, printed)

    def test_injected_text_is_held_to_claude_codes_limit_whatever_prints_it(self):
        words = [("MAP.md", "| 20 |", "| 9,000 |")]
        command = f'"{PRINTS}"'
        both = command.replace("context.md", "context.md ${CLAUDE_PLUGIN_ROOT}/hooks/helper.md")
        long, half = "word " * 2100, "word " * 1100
        for expected, code, changes in (
            ("`SessionStart`: 10,530 characters", 1, [("hooks/context.md", "Write", long + "Write")]),
            ("`SubagentStart`: 10,519 characters", 1, [("hooks/helper.md", "Write", long + "Write")]),
            ("`SessionStart`: 10,5", 1, [("hooks/hooks.json", command, f'"echo {long}"')]),
            (
                "`SessionStart`: 11,049 characters",
                1,
                [
                    ("hooks/hooks.json", command, both),
                    ("hooks/context.md", "Write", half + "Write"),
                    ("hooks/helper.md", "Write", half + "Write"),
                ],
            ),
            (
                "look  hooks/hooks.json: `SubagentStart`: up to 11,049 characters",
                0,
                [
                    ("hooks/start.sh", "/helper.md", '/helper.md" || cat "hooks/context.md'),
                    ("hooks/context.md", "Write", half + "Write"),
                    ("hooks/helper.md", "Write", half + "Write"),
                ],
            ),
        ):
            with self.subTest(expected):
                found, printed = check([*words, *changes], files=HOOKED)
                self.assertIn(expected.removeprefix("look  hooks/hooks.json: "), printed)
                self.assertEqual(printed.count("over the 10,000"), 1, printed)
                if "echo" not in str(changes):
                    self.assertEqual(found, code, printed)

    def test_a_script_in_a_skill_is_followed_where_a_hook_names_its_path(self):
        script = "skills/write-letters/scripts/say.sh"
        for root in ("${CLAUDE_PLUGIN_ROOT}", "$CLAUDE_PLUGIN_ROOT"):
            with self.subTest(root):
                moved = [("hooks/hooks.json", "${CLAUDE_PLUGIN_ROOT}/hooks/start.sh", f"{root}/{script}")]
                printed = check(moved, files=HOOKED | {script: "echo Hello\n"})[1]
                self.assertIn(f"what {script} prints of its own", last_line(printed))

    def test_a_hooks_file_outside_the_plugin_is_not_read(self):
        files = {f"post/{name}": text for name, text in FILES.items()} | {"settings.json": HOOKS}
        files["post/.claude-plugin/plugin.json"] = '{"name": "post", "hooks": "../settings.json"}'
        self.assertEqual(check(files=files)[0], 0)

    def test_injected_text_is_held_to_the_maps_budget(self):
        two = "# Letters\n\n## Before\n\n" + "word " * 21 + "\n\n## After\n\nSend.\n"
        row = "| `hooks/context.md` | Says when to write | At a start | — | 20 |\n"
        rows = row.replace("`,", "`").replace("context.md`", "context.md`, Before") + row.replace("md`", "md`, After")
        for expected, changes in {
            "hooks/context.md: 25 words, over the 20": [("hooks/context.md", "Write", "word " * 20 + "Write")],
            "hooks/helper.md: 23 words, over the 20": [("hooks/helper.md", "Write", "word " * 20 + "Write")],
            "hooks/hooks.json, Stop: 24 words, over the 20": [("hooks/hooks.json", "Was", "word " * 20 + "Was")],
            "hooks/context.md, Before: 21 words, over the 20": [
                ("hooks/context.md", HOOKED["hooks/context.md"], two),
                ("MAP.md", row, rows),
            ],
            "no word budget for hooks/context.md": [("MAP.md", row, row.replace("| 20 |", "| — |"))],
            "no word budget for the prompt at Stop": [("MAP.md", "reply | — | 20 |", "reply | — | — |")],
        }.items():
            with self.subTest(expected):
                code, printed = check(changes, files=HOOKED)
                self.assertEqual((code, printed.count("FAULT")), (1, 1), printed)
                self.assertIn(expected, printed)

    def test_a_skill_longer_than_a_compaction_gives_back_is_a_fault(self):
        for words, code in ((2900, 0), (3100, 1)):
            with self.subTest(words):
                found, printed = check([(SKILL_FILE, "Say what to do", "word " * words + "Say what to do")])
                self.assertEqual(found, code, printed)
                self.assertEqual(printed.count("tokens over 5000"), code, printed)

    def test_a_map_of_another_shape_is_read_by_its_headings(self):
        cases = {
            "0 faults, 0 to look at": WIDE_MAP,
            "points to nothing: 'Pick someone'": WIDE_MAP.replace(": Pick the readers", ": Pick someone"),
            "names a test that is not there": WIDE_MAP.replace("vague-subject", "clear-subject"),
            "matches no heading": WIDE_MAP.replace("| Pick the readers |", "| Pick a reader |"),
            "no column for tests": WIDE_MAP.replace("| Tests |", "| Cases |"),
        }
        for expected, wide_map in cases.items():
            with self.subTest(expected):
                self.assertIn(expected, check([(MAP_FILE, MAP, wide_map)])[1])

    def test_a_description_is_held_to_its_limit(self):
        for length, code, expected in (
            (499, 0, "0 faults, 0 to look at"),
            (500, 0, "not under 500"),
            (1000, 0, "not under 500"),
            (1001, 1, "over 1000"),
            (1537, 1, "over the 1,536 at which Claude Code cuts it"),
        ):
            with self.subTest(length):
                found, printed = check([(SKILL_FILE, "How to write a letter.", "x" * length)])
                self.assertEqual(found, code, printed)
                self.assertIn(expected, printed)

    def test_when_to_use_counts_towards_the_cut(self):
        changed = [(SKILL_FILE, "letter.\n---", "letter.\nwhen_to_use: " + "x" * 1530 + "\n---")]
        self.assertIn("over the 1,536", check(changed)[1])

    def test_a_case_says_how_todays_version_did_on_the_rough_try(self):
        said = "Tried 2027-01-01 on plain Claude: "
        case = "description: >-\n  A letter.\n  {0}.\ntags: [{1}]\n".format
        passed, untagged = f"{said}passed, kept as a guard", "a-letter: passed its rough try and is not tagged `guard`"
        unsaid, unfolded = "a-letter: no line on its rough try", "a-letter: the line on its rough try breaks"
        for front, looks in (
            ("tags: [trigger]\n", ""),
            (case(f"{said}fell short", "behaviour"), ""),
            (case(passed, "behaviour, guard"), ""),
            (case(passed, "behaviour"), untagged),
            (case(passed, "safeguarding"), untagged),
            (case("It is posted", "behaviour"), unsaid),
            (case("It is posted", "no-trigger"), unsaid),
            (f"description: A letter. {said}fell short.\ntags: [behaviour]\n", unfolded),
            (f"description: {said}fell short.\ntags: [behaviour]\n", unfolded),
            (f"description:\n  {said}fell short.\ntags: [behaviour]\n", unfolded),
            (f"description: 'A letter. {said}fell short.'\ntags: [behaviour]\n", ""),
        ):
            files = {name: text for name, text in FILES.items()}
            for name, text in (
                ("evals/a-letter/prompt.md", f"---\n{front}---\n{said}fell short.\n"),
                ("evals/post/a-letter/prompt.md", f"---\n{front}---\nWrite it.\n"),
                ("evals/a-letter/case.yaml", f"name: a-letter\n{front}"),
            ):
                with self.subTest(name, front=front):
                    code, printed = check(files=files | {name: text})
                    self.assertEqual((code, printed.count("rough try")), (0, int(bool(looks))), printed)
                    self.assertIn(looks, printed)
        old = FILES | {"evals/results/run-1/a-letter/prompt.md": "Write it.\n"}
        self.assertNotIn("rough try", check(files=old)[1])

    def test_the_cases_it_does_not_check_are_named(self):
        self.assertIn("rough try of each case", last_line(check(another_owners=True)[1]))
        printed = run(FILES, lambda folder: check_skill.main([Path(folder, "skills/write-letters")]))[1]
        self.assertIn("the map, hooks and cases of", last_line(printed))

    def test_an_unknown_bracketed_section_is_only_to_look_at(self):
        code, printed = check([(SKILL_FILE, "(Pick the readers, step 2)", "(Choose a reader)")])
        self.assertEqual(code, 0, printed)
        self.assertIn("'(Choose a reader)' is no section", printed)


if __name__ == "__main__":
    unittest.main()
