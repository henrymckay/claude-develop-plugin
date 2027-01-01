"""Print what a plugin holds, as the view its owner approves it from.

    python3 show_plugin.py <plugin folder> [--in-full "<skill>: <section>"]...

Prints Markdown in the order the owner reads it: what the plugin is for and how each
requirement was checked, from its PLAN.md or else its README; the folder tree, its map
and its skills'; each hook whole, held against the last version in git; what is tested;
then headings for the parts no file holds. Each line is taken from the files, so that it
claims nothing they do not, and "not said" marks what none of them says. It changes
nothing and runs no hook, and under evals/ it reads the cases' names and opens none.
"""

import argparse
import csv
import io
import json
import os
import re
import subprocess
import sys
import tempfile
from pathlib import Path

import check_skill

# What each standard folder of a plugin is for (Claude Code docs, 2026-12).
FOLDERS = {
    ".claude-plugin": "how Claude Code knows the plugin",
    "agents": "helpers Claude hands a job to, each starting afresh",
    "assets": "files a skill copies or fills in",
    "commands": "what the user runs by name",
    "hooks": "what Claude Code runs by itself at set moments",
    "references": "read only at the step that needs them",
    "scripts": "programs a skill runs",
    "skills": "methods Claude loads when the work calls for them",
}
FILES = {
    "MAP.md": "what each section is for",
    "SKILL.md": "the skill itself",
    "plugin.json": "what Claude Code installs it by: its name, version and settings",
}
# The JSON files whose keys say what they do: what to say, and where the keys are.
KEYED = {
    ".lsp.json": ("brings the language servers", "lspServers"),
    ".mcp.json": ("connects to", "mcpServers"),
    "hooks.json": ("runs at", "hooks"),
}
# What check_skill.py passes over and the tree shows.
SHOWN = {".claude-plugin", ".lsp.json", ".mcp.json", "evals"}
# When each hook runs, and what it does where it blocks, if it can (Claude Code docs, 2027-01-01).
MOMENTS = {
    "Notification": ("when Claude Code tells you something", ""),
    "PermissionRequest": ("when Claude asks you for leave to use a tool", ""),
    "PostToolBatch": ("after several tools ran together", "Claude stops there"),
    "PostToolUse": ("after Claude used a tool", ""),
    "PostToolUseFailure": ("after a tool failed", ""),
    "PreCompact": ("before a long session is compacted", "the session is not compacted"),
    "PostCompact": ("after a long session was compacted", ""),
    "PreToolUse": ("before Claude uses a tool", "the tool is not used"),
    "SessionEnd": ("when a session ends", ""),
    "SessionStart": ("when a session starts, is taken up again or has been compacted", ""),
    "Stop": ("after each reply of a session", "Claude is sent back to work, and told why"),
    "SubagentStart": ("when Claude hands a job to a helper", ""),
    "SubagentStop": ("when a helper is done", "the helper is sent back to work, and told why"),
    "TaskCompleted": ("when a task is marked as done", "the task stays open"),
    "TaskCreated": ("when a task is made", "the task is not made"),
    "UserPromptExpansion": ("when you type a command, before Claude reads it", "the command is not run"),
    "UserPromptSubmit": ("when you send a message, before Claude reads it", "Claude never gets the message"),
}
COLUMNS = check_skill.COLUMNS | {"does": r"gets claude to do|\badds\b|\bdoes\b(?! not)"}
NOT_SAID = "not said"
UNASKED = "what was asked of it or how that was checked"
WORTH_READING = "the few sections on money, safety, merging or what the owner corrected before"


def sentences(text):
    """The sentences of a passage, each on one line, without its bold."""
    # A sentence may open with a file's name, in lower case, and none ends at "e.g." or "i.e.".
    ends = r"(?<=[.!?])(?<!e\.g\.|i\.e\.)\s+(?=[\"'`(A-Z]|[\w-]+\.\w)"
    return re.split(ends, " ".join(text.replace("**", "").split()))


def split_sentence(text):
    """(the first sentence, the rest) of a passage on one line, without its bold."""
    first, *rest = sentences(text)
    return first, " ".join(rest)


def names_in(found, key):
    """What a JSON object lists under a key, or at its top where it lacks the key; a path stands for its file."""
    held = found.get(key, found)
    if isinstance(held, dict):
        return [name for name, value in held.items() if isinstance(value, (dict, list))]
    return [each for each in (held if isinstance(held, list) else [held]) if isinstance(each, str)]


def hook_text(path):
    """What the description in the `hooks.json` beside a file says of it: the sentences its name opens, or the rest."""
    told = sentences(str(check_skill.read_json(path.with_name("hooks.json")).get("description", "")))
    if path.name != "hooks.json":
        mark = f"`{path.name}` "
        return " ".join(each[len(mark) :] for each in told if each.startswith(mark))
    marks = tuple(f"`{each.name}` " for each in path.parent.iterdir())
    return " ".join(each for each in told if not each.startswith(marks))


def described(path):
    """The description in a Markdown file's frontmatter, without its quotes."""
    return check_skill.description(path).strip("\"'")


def opening(path):
    """The first thing a file says of itself: a description, a docstring, a comment, or the prose under a title."""
    try:
        text = path.read_text("utf-8")
    except ValueError:
        return ""
    if path.suffix == ".py":
        docstring = re.match(r'(?:#[^\n]*\n|\s)*"""(.+?)(?:\n\n|""")', text, re.DOTALL)
        return docstring[1] if docstring else ""
    if path.suffix != ".md":
        comment = re.match(r"(?:#!.*\n)?((?:[ \t]*(?:#|//).*\n)+)", text)
        return re.sub(r"(?m)^[ \t]*(?:#|//)+", "", comment[1]) if comment else ""
    blocks = [block.strip() for block in check_skill.prose(text).split("\n\n") if block.strip()]
    first = next((block for block in blocks if not block.startswith("#")), "")
    is_prose = not re.match(r"[-*+>|] |\||\d+\. ", first)
    return described(path) or (first if first and is_prose else "".join(blocks[:1]).lstrip("# "))


def cases(evals):
    """The names of the test cases in an evals folder, none of them opened."""
    files = [path for name in ("prompt.md", "case.yaml") for path in evals.rglob(name) if "results" not in path.parts]
    return sorted({path.parent.name for path in files})


def tested(skill, cell):
    """What a map's Tests cell says, for the owner: no, or by which cases, each marked where it is missing."""
    missing = check_skill.missing_tests(skill, cell)
    marked = re.sub(r"`([^`]+)`", lambda name: name[0] + " (missing)" * (name[1] in missing), cell)
    return "no" if cell == "untested" else NOT_SAID if cell in ("", "—") else marked


def map_rows(skill):
    """(rows for sections, {file: its row}) from a skill's map, both empty where it has none."""
    map_file = skill.parent / "MAP.md"
    sections, files = [], {}
    for row in check_skill.read_map(map_file, COLUMNS)[0] if map_file.is_file() else []:
        row = row | {"tests": tested(skill, row["tests"])}
        if name := re.fullmatch(r"`([^`]+)`", row["section"]):
            files[skill.parent / name[1]] = row
        else:
            sections.append(row)
    return sections, files


def skill_jobs(plugin):
    """{skill folder: a row with its job} from the plugin's map, since a description opens with when a skill loads."""
    columns = {"section": check_skill.PLUGIN_COLUMNS["section"], "does": COLUMNS["does"]}
    map_file = plugin / "MAP.md"
    rows = check_skill.read_map(map_file, columns)[0] if is_held(map_file) else []
    jobs = {plugin / row["section"].strip("`/"): {"does": row["does"]} for row in rows}
    return {folder: job for folder, job in jobs.items() if is_held(folder / "SKILL.md")}


def what_it_does(path, row):
    """A line on a file or folder, from its map row where it has one, else from the file."""
    if path.name == "evals":
        return "the test cases, listed under What is tested" if cases(path) else "no test case yet"
    if path.is_dir():
        skill = path / "SKILL.md"
        return row.get("does") or (split_sentence(described(skill))[0] if skill.is_file() else FOLDERS.get(path.name))
    if path.name in KEYED:
        does, key = KEYED[path.name]
        names = ", ".join(names_in(check_skill.read_json(path), key)) or "nothing that can be read"
        return ". ".join(filter(None, [f"{does} {names}", path.name == "hooks.json" and hook_text(path)]))
    if path.name == "plugin.json":
        found = check_skill.read_json(path)
        held = [f"{does} {', '.join(names_in(found, key))}" for does, key in KEYED.values() if key in found]
        return "; ".join([FILES[path.name], *held])
    return row.get("does") or hook_text(path) or FILES.get(path.name) or split_sentence(opening(path))[0]


def tree(folder, rows, depth=0):
    """A nested line for each file and folder under a folder, hidden and generated ones left out."""
    kept = [path for path in folder.iterdir() if path.is_symlink() or not check_skill.left_out(path, SHOWN)]
    for path in sorted(kept, key=lambda path: (path.name != "SKILL.md", path.name)):
        if path.is_symlink():
            yield f"{'  ' * depth}- `{path.name}`: a link to `{path.readlink()}`, not followed"
            continue
        row = rows.get(path, {})
        notes = [f"{len(path.read_text('utf-8').split()):,} words"] if path.suffix == ".md" and path.is_file() else []
        verdict = row.get("tests", NOT_SAID)
        notes += [f"tested: {verdict}"] if verdict != NOT_SAID else []
        noted = f" ({', '.join(notes)})" if notes else ""
        does = what_it_does(path, row) or NOT_SAID
        slash = "/" if path.is_dir() else ""
        yield f"{'  ' * depth}- `{path.name}{slash}`{noted}: {does}"
        if path.is_dir() and path.name != "evals":
            yield from tree(path, rows, depth + 1)


def startup_lines(plugin, name):
    """What the plugin's start-up text says of a skill: the list items that open with its name."""
    item = re.compile(rf"^[-*] \**`(?:[\w-]+:)?{re.escape(name)}`\**[,:]?\s*(.+)$", re.MULTILINE)
    return [line for path in sorted(plugin.glob("hooks/**/*.md")) for line in item.findall(path.read_text("utf-8"))]


def user_starts(skill):
    """Whether only the user can start a skill, as its frontmatter may say."""
    return bool(re.match(r"---\n(?:(?!---\n).*\n)*?disable-model-invocation:[ \t]*true\b", skill.read_text("utf-8")))


def find_section(skill, title):
    """(file, text without its heading) of a section of the skill or of a reference; None where none has that title."""
    for path in [skill, *sorted((skill.parent / "references").glob("**/*.md"))]:
        if (text := check_skill.section(path, title)) is not None:
            return path, text
    return None


def quote(text):
    return re.sub("(?m)^", "> ", text.strip())


def is_held(path):
    """Whether a file is there and is no link, which could lead to anything on this machine."""
    return path.is_file() and not path.is_symlink()


def nearest(plugin, name):
    """The file of a name in the plugin's folder or, in a repository, in the closest folder above it; else None."""
    above = [plugin, *plugin.parents]
    top = next((place for place, folder in enumerate(above) if (folder / ".git").exists()), 0)
    return next((folder / name for folder in above[: top + 1] if is_held(folder / name)), None)


def requirements_in(text):
    """The numbers of the requirements a passage names, those inside a range such as R1 to R6 included."""
    spans = re.findall(r"\bR(\d+)\b(?:(?: to |-|–)R(\d+))?", text)
    return {number for first, last in spans for number in range(int(first), int(last or first) + 1)}


def items(plan, title):
    """(label, text) of each list item or paragraph that opens in bold under a heading of a plan."""
    found = (check_skill.section(plan, title) if plan else None) or ""
    return re.findall(r"^(?:- )?\*\*(.+?)\*\*(?: +[—–-]+)? *(.*)$", found, re.MULTILINE)


def results(plan, since):
    """{what was checked: (result, date, what was printed)} from the last row on it in the plan's verification.csv.

    since holds the commits made since the last version, where git knows them: an older row is about older work.
    """
    path = plan and plan.with_name("verification.csv")
    last = {}
    for row in csv.DictReader(io.StringIO(path.read_text("utf-8"))) if path and is_held(path) else []:
        if since is None or any(commit.startswith(row.get("commit") or "-") for commit in since):
            line = row.get("line") or ""
            for name in [f"R{number}" for number in sorted(requirements_in(line))] or [line]:
                last[name] = tuple(row.get(column) or NOT_SAID for column in ("result", "date", "printed"))
    return last


def show_purpose(plugin, since):
    """The opening of the view: the goal, each requirement with how it was checked, and what is failed or unchecked."""
    plan, readme = nearest(plugin, "PLAN.md"), nearest(plugin, "README.md")
    goal, source = plan and check_skill.section(plan, "Goal"), "PLAN.md"
    if not goal and readme:
        opening_text = check_skill.prose(readme.read_text("utf-8")).split("\n## ")[0]
        goal, source = re.sub(r"(?m)^# .*\n", "", opening_text).strip(), "README.md"
    if not plan and not goal:
        yield f"Neither a `PLAN.md` nor a `README.md` says what it is for, {UNASKED}.\n"
        return
    yield f"{goal}\n\n_From `{source}`._\n" if goal else f"What it is for: {NOT_SAID}.\n"
    asked = [(label, text) for label, text in items(plan, "Requirements") if re.match(r"R\d", label)]
    wanted = {label.split()[0]: (label, text) for label, text in asked}
    if not wanted:
        yield f"No `PLAN.md` says {UNASKED}.\n"
        return
    checks, found, open_ends = items(plan, "Verification"), results(plan, since), []
    # What stands before the first colon or full stop names a check; the rest is what it should show.
    named = [(requirements_in(label), re.split(r"[:;.](?:\s|$)", text)[0]) for label, text in checks]
    for_all = [name for numbers, name in named if requirements_in(" ".join(wanted)) <= numbers]
    yield "### What was asked, and how it was checked\n"
    heads = ["Requirement", "What it asks", "Checked by", *["Last result"][: len(found)]]
    yield f"| {' | '.join(heads)} |\n|{'---|' * len(heads)}"
    for number, (label, text) in wanted.items():
        by = "; ".join(name for numbers, name in named if requirements_in(number) <= numbers and name not in for_all)
        cells = [label, split_sentence(text)[0], by or ("only as all are" if for_all else NOT_SAID)]
        cells += [", ".join(found[number][:2]) if number in found else NOT_SAID] if found else []
        yield f"| {' | '.join(cell.replace('|', chr(92) + '|') for cell in cells)} |"
        open_ends += [] if by or for_all else [f"{number}: no check in the plan names it."]
    if for_all:
        yield f"\nAll of them are checked by: {'; '.join(for_all)}."
    open_ends += [f"{name}: {', '.join(told[:2])}: {told[2]}." for name, told in found.items() if told[0] != "pass"]
    if silent := [number for number in wanted if number not in found]:
        open_ends.append(f"No result is recorded for {', '.join(silent)}.")
    open_ends += [f"{label}: {text}" for label, text in checks if label == "Not checked"]
    if undone := re.findall(r"(?m)^- \[ \] \*\*(.+?)\*\*", check_skill.section(plan, "Milestones") or ""):
        open_ends.append(f"Not finished: {'; '.join(undone)}.")
    yield "\n### Failed or unchecked\n"
    yield "\n".join(f"- {each}" for each in open_ends) or "Nothing, as far as the plan says."
    yield "\n_To fill in: the few decisions that shape it, each with its number in the plan._\n"


def git(plugin, *given):
    """What a git command prints, as bytes; nothing where it fails or git is not there."""
    # The settings of somebody else's repository may name programs, which these would start.
    safe = ["-c", "safe.bareRepository=explicit", "-c", "log.showSignature=false", "-c", "core.fsmonitor=false"]
    offline = os.environ | {"GIT_NO_LAZY_FETCH": "1", "GIT_ALLOW_PROTOCOL": ""}
    command = ["git", *safe, "-C", str(plugin), *given]
    try:
        return subprocess.run(command, capture_output=True, check=False, env=offline).stdout
    except OSError:
        return b""


def last_version(plugin):
    """(version, its last commit, the commits of the work since) for the version before this; None if git knows none."""
    now, last = check_skill.read_json(plugin / check_skill.MANIFEST).get("version"), "HEAD"
    for commit in git(plugin, "log", "--format=%H", "--", check_skill.MANIFEST).decode().split():
        manifest = git(plugin, "cat-file", "blob", f"{commit}:./{check_skill.MANIFEST}")
        found = re.search(rb'"version":\s*"([^"]+)"', manifest)
        if found and found[1].decode() != now:
            # On a branch the work began where it left main, which may be long after that version was set.
            left = git(plugin, "merge-base", "HEAD", "main").decode().strip()
            on_branch = left and left != git(plugin, "rev-parse", "HEAD").decode().strip()
            since = git(plugin, "rev-list", f"{left if on_branch else commit}..HEAD").decode().split()
            return found[1].decode(), last, since
        last = f"{commit}^"
    return None


def hook_parts(plugin):
    """{event: {name: what it holds}}: the texts and scripts of a plugin's hooks, and the settings that run them."""
    held = {}
    for _, event, matcher, hook in check_skill.declared_hooks(plugin):
        texts, scripts = check_skill.hook_texts(plugin, event, hook)
        held.setdefault(event, {}).update(dict(texts))
        held[event].update({name: (plugin / name).read_bytes() for name in scripts if (plugin / name).is_file()})
        settings = json.dumps({"matcher": matcher} | {key: hook[key] for key in sorted(hook) if key != "prompt"})
        held[event]["its settings"] = "\n".join(filter(None, [held[event].get("its settings"), settings]))
    return held


def old_hooks(plugin, commit):
    """The same for the plugin as a commit holds it, its evals never opened."""
    with tempfile.TemporaryDirectory() as folder:
        for name in git(plugin, "ls-tree", "-r", "--name-only", "-z", commit).decode().split("\0"):
            if name and not Path(name).is_absolute() and not {"evals", ".."} & set(Path(name).parts):
                Path(folder, name).parent.mkdir(parents=True, exist_ok=True)
                Path(folder, name).write_bytes(git(plugin, "cat-file", "blob", f"{commit}:./{name}"))
        return hook_parts(Path(folder).resolve())


def what_changed(new, old):
    """How a hook differs from the last version: "new", "unchanged", or "changed" and a line for each difference."""
    if not old:
        return "new"
    lines = []
    for name, held in new.items():
        if isinstance(held, bytes):
            lines += [f"`{name}` is {'another script now' if name in old else 'new'}"] * (old.get(name) != held)
        elif name not in old:
            lines.append(f"{name} is new")
        else:
            was, now = ([each for line in text.split("\n") for each in sentences(line)] for text in (old[name], held))
            lines += [f"taken out: {each}" for each in was if each not in now]
            lines += [f"put in: {each}" for each in now if each not in was]
    gone = {name: "printed" if isinstance(held, str) else "run" for name, held in old.items() if name not in new}
    lines += [f"`{name}` is no longer {done}" for name, done in gone.items()]
    return "\n  - ".join(["changed", *lines]) if lines else "unchanged"


def show_hooks(plugin, before):
    """Each hook by its moment: whether it can block, all it says, and what changed since the last version."""
    hooks, held, printed = check_skill.declared_hooks(plugin), hook_parts(plugin), {}
    old = old_hooks(plugin, before[1]) if before else {}
    for _, event, matcher, hook in hooks:
        when, blocks = MOMENTS.get(event, (NOT_SAID, None))
        texts, scripts = check_skill.hook_texts(plugin, event, hook)
        yield f"### `{event}`: {when}\n"
        yield f"- **Can it block?** {NOT_SAID if blocks is None else f'Yes: {blocks}.' if blocks else 'No.'}"
        if matcher:
            yield f"- **Only for**: `{matcher}`"
        for does, key in (("Runs", "command"), ("Sends to", "url"), ("Calls", "tool")):
            if key in hook:
                yield f"- **{does}**: `{' '.join([hook[key], *map(str, hook.get('args', []))])}`"
        for name in scripts:
            if (plugin / name).is_file():
                yield f"- **Script**: `{name}`: {split_sentence(opening(plugin / name))[0] or NOT_SAID}"
        changed = what_changed(held[event], old.get(event)) if before else NOT_SAID
        yield f"- **Since {before[0] if before else 'the last version'}**: {changed}\n"
        if scripts and texts:
            yield "A script prints all or some of what follows.\n"
        for name, text in texts:
            fixed = "What a small model is asked" if "prompt" in hook else "What it prints"
            label = f"`{name}`" if (plugin / name).is_file() else fixed
            if printed.setdefault(name, event) != event:
                yield f"{label}: The same text as at `{printed[name]}`, above.\n"
            else:
                yield f"{label}:\n\n{quote(text)}\n"
        for name in scripts[:1]:
            what = f"`{name}`" if (plugin / name).is_file() else name
            yield f"_To fill in: a sample of what {what} prints, which no file holds: read it, then run it._\n"
    for event in old:
        if event not in held:
            had = ", ".join(f"`{name}`" for name in old[event] if " " not in name)
            yield f"**Gone since {before[0]}**: `{event}`, {f'with {had}' if had else 'which had no file of its own'}\n"
    if not hooks:
        yield "Nothing: it has no hook.\n"


def show_tests(plugin, skills):
    """Each case with the sections that name it, then how much of each skill's map is tested."""
    naming, counts = {f"`{name}`": [] for name in cases(plugin / "evals")}, []
    for skill in skills:
        sections, files = map_rows(skill)
        rows = [*sections, *files.values()]
        for row in rows:
            for name in re.findall(r"`[^`]+`(?: \(missing\))?", row["tests"]):
                naming.setdefault(name, []).append(f"`{skill.parent.name}`, {row['section']}")
        tested_rows = sum("`" in row["tests"] and "(missing)" not in row["tests"] for row in rows)
        told = f"{tested_rows} of its map's {len(rows)} rows {'is' if tested_rows == 1 else 'are'} tested"
        counts.append(f"- `{skill.parent.name}`: {told if rows else NOT_SAID}")
    if any(not (plugin / part[0] / "SKILL.md").is_file() for part in check_skill.parts(plugin)):
        counts.append(f"- The agents, hooks and other parts: {NOT_SAID}")
    yield from (f"- {name}: {'; '.join(by) or 'no map says what it tests'}" for name, by in naming.items())
    yield from ["", *counts, ""]


def show_skill(plugin, skill, asked):
    """The part of the view for one skill: its size, what loads it and a table of its sections.

    asked gives the file of each section printed in full, by (skill, title).
    """
    name = skill.parent.name
    sections, files = map_rows(skill)
    words = len(skill.read_text("utf-8").split())
    size = f"about {check_skill.tokens(skill):,} tokens when it loads, of {check_skill.TOKEN_LIMIT:,} at most"
    yield f"### `{name}`: {words:,} words, {size}\n"
    said = described(skill)
    if user_starts(skill):
        yield f"**Loads only when you type its name**, `{name}`: Claude never loads it by itself.\n"
    else:
        yield f"**Loads on its description**: {said or NOT_SAID}\n"
    yield from (f"**Loads on the start-up text**: {line}\n" for line in startup_lines(plugin, name))
    if not sections:
        yield "It has no `MAP.md`, so no file says what a section gets Claude to do or whether it is tested.\n"
        titles = [title for level, title in check_skill.headings(skill) if level <= 2]
        sections = [{"section": title, "does": "", "tests": NOT_SAID} for title in titles]
    full = {title: path for (owner, title), path in asked.items() if owner == name}
    listed = {row["section"] for row in sections}
    blank = {"does": "", "tests": NOT_SAID}
    inner = [
        files.get(path, blank) | {"section": f"{title}, in `{path.name}`"}
        for title, path in full.items()
        if title not in listed
    ]
    yield "| Section | What it gets Claude to do | Tested | Read in full |\n|---|---|---|---|"
    for row in [*sections, *inner]:
        below = "yes, below" if row in inner or row["section"] in full else ""
        yield f"| {row['section']} | {row['does'] or NOT_SAID} | {row['tests']} | {below} |"
    yield ""


def main(folder, in_full=()):
    plugin = Path(folder).resolve()
    if not plugin.is_dir():
        print(f"no such folder: {folder}")
        return 2
    skills = {path.parent.name: path for path in check_skill.walk(plugin, ()) if path.name == "SKILL.md"}
    asked = [tuple(each.split(": ", 1)) for each in in_full]
    found = {key: find_section(skills[key[0]], key[-1]) if key[0] in skills else None for key in asked}
    if missing := [": ".join(key) for key, section in found.items() if section is None]:
        print(*(f"no such section: {each}" for each in missing), sep="\n")
        return 2
    manifest = check_skill.read_json(plugin / check_skill.MANIFEST)
    rows = {path: row for skill in skills.values() for path, row in map_rows(skill)[1].items()} | skill_jobs(plugin)
    before = last_version(plugin)
    print(f"# `{manifest.get('name', plugin.name)}` {manifest.get('version', '(no version)')}\n")
    print(f"{manifest.get('description', 'No `plugin.json` says what it is for.')}\n")
    print("## What it is for\n")
    print(*show_purpose(plugin, before and before[2]), sep="\n")
    print("## What is in it\n")
    print('"Tested" names the case that checks a thing, never whether the case passed when it last ran.\n')
    print(*tree(plugin, rows), sep="\n", end="\n\n")
    print("## Its map\n")
    its_map = plugin / "MAP.md"
    told = re.sub(r"\A# .*\n+", "", its_map.read_text("utf-8")).strip() if is_held(its_map) else ""
    print(told or "It has no `MAP.md`, so no file says what each part gets Claude to do and when.", end="\n\n")
    print("## What each skill does\n")
    files = {key: path for key, (path, _) in found.items()}
    shown = [line for skill in skills.values() for line in show_skill(plugin, skill, files)]
    print(*shown or ["No skills.\n"], sep="\n")
    print("## What runs by itself\n")
    print(*show_hooks(plugin, before), sep="\n")
    print("## What is tested\n")
    print(*show_tests(plugin, skills.values()), sep="\n")
    print("## Removed or reversed since the version you have\n\n_To fill in, each with its reason._\n")
    print("## Worth reading in full\n")
    full = [f"### `{name}`: {title}\n\n{quote(text)}\n" for (name, title), (_, text) in found.items()]
    print(*full or [f'_To fill in: {WORTH_READING}, each by `--in-full "<skill>: <section>"`._\n'], sep="\n")
    print(
        "## Left for you to choose\n\n_To fill in last, since these rest on all above, each with a recommended answer._"
    )
    return 0


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("folder")
    parser.add_argument("--in-full", action="append", default=[], metavar='"<skill>: <section>"')
    given = parser.parse_args()
    sys.exit(main(given.folder, given.in_full))
