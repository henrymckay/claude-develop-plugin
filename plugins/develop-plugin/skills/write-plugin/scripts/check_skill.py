"""Check a plugin's maps, pointers and sizes against the files that are there.

    python3 check_skill.py <plugin, skill or marketplace folder>... [--another-owners]

Prints each fault, then things to look at, then the words in each file, with the
tokens and the description's length of each SKILL.md. The last line counts them and
says what was not checked. Exits 1 where there is a fault. A missing MAP.md is one, of
a skill and of a plugin with more than one part, unless --another-owners says that the
plugin is not the user's. A case that does not say how the version then in use did on a
rough try of it is a thing to look at. It changes nothing, runs no hook, and prints
nothing that a case holds.
"""

import argparse
import json
import re
import sys
from pathlib import Path

# What a compaction gives back of each loaded skill (Claude Code docs, 2026-12).
TOKEN_LIMIT = 5000
# The mean `claude plugin details` 2.1.358 gives over 31 skills, each within 6%.
CHARACTERS_PER_TOKEN = 3
# The length a description aims for, the one it never passes, and the one at which Claude
# Code cuts it, its when_to_use included (Claude Code docs, 2027-01-01).
DESCRIPTION_AIM, DESCRIPTION_LIMIT, DESCRIPTION_CUT = 500, 1000, 1536
# The characters of a hook's text past which Claude gets a file path instead (the same docs).
INJECTED_LIMIT = 10_000
# The line in a case's description on how the version then in use did on a rough try of it.
TRIED = re.compile(r"Tried \d{4}-\d\d-\d\d on [^:]+: (fell short|passed, kept as a guard)")
# What the heading of each map column the checks read says, whatever the map's shape.
COLUMNS = {"section": r"\bsection", "elsewhere": r"\bnot (?:here|hold)\b", "tests": r"\btests?\b"}
PLUGIN_COLUMNS = {"section": r"\bparts?\b", "elsewhere": COLUMNS["elsewhere"], "words": r"\bwords\b"}
MANIFEST = ".claude-plugin/plugin.json"
# The folders of a plugin whose every file is a part of it; a skill is one with its folder.
PART_FOLDERS = {"agents", "bin", "commands", "hooks", "monitors", "output-styles", "scripts", "themes"}
SKIPPED = {"evals", "node_modules", "__pycache__"}
FILE_POINTER = re.compile(
    r"^(?:\$\{CLAUDE_(?:SKILL_DIR|PLUGIN_ROOT)\}/)?"
    r"((?:[\w.-]+/)*(?:references|scripts|assets|agents|hooks|skills)/[\w./-]+\.\w+)$"
)
NAMED_SECTION = re.compile(r"`([\w./-]+)`, ([A-Z][^`|\n]*)")
BRACKETED_SECTION = re.compile(r"\(([A-Z][A-Za-z' -]{3,60}?)(?:, (?:step|question) \d+)?\)")


def left_out(path, shown=(".claude",)):
    """Whether a path is a link, hidden or in SKIPPED unless shown, or in a .claude folder but not its skills."""
    hidden = path.name.startswith(".") or path.name in SKIPPED
    beside_skills = path.parent.name == ".claude" and path.name != "skills"
    return path.is_symlink() or beside_skills or (hidden and path.name not in shown)


def walk(folder, shown=(".claude",)):
    """Every file under a folder, if it is there, without what is left out."""
    for path in sorted(folder.iterdir()) if folder.is_dir() else []:
        if not left_out(path, shown):
            yield from walk(path, shown) if path.is_dir() else [path]


def unseen(folder):
    """The folders a walk leaves out that hold a skill, but for evals/."""
    for path in sorted(folder.iterdir()) if folder.is_dir() else []:
        if path.is_dir() and path.name != "evals":
            if not left_out(path):
                yield from unseen(path)
            elif any(path.rglob("SKILL.md")):
                yield path


def prose(text):
    """The text with its fenced blocks and frontmatter blanked, so line numbers hold."""
    fenced, front, lines = False, text.startswith("---\n"), []
    for number, line in enumerate(text.split("\n")):
        if front:
            front = number == 0 or line != "---"
            lines.append("")
        elif line.lstrip().startswith("```"):
            fenced = not fenced
            lines.append("")
        else:
            lines.append("" if fenced else line)
    return "\n".join(lines)


def numbered_headings(path):
    """(line number from 0, level, title) of each heading, in order."""
    marks = [re.match(r"(#{1,6}) (.+?)\s*$", line) for line in prose(path.read_text("utf-8")).split("\n")]
    return [(number, len(mark[1]), mark[2]) for number, mark in enumerate(marks) if mark]


def headings(path):
    """(level, title) of each heading, in order."""
    return [(level, title) for _, level, title in numbered_headings(path)]


def titles(path):
    return [title for _, title in headings(path)] if path and path.is_file() else []


def section(path, title):
    """The text under a heading of a file, or None where it has no such heading."""
    found = numbered_headings(path)
    for place, (start, level, name) in enumerate(found):
        if name == title:
            # A title's own text ends at the first section, not with the file.
            end = next((number for number, below, _ in found[place + 1 :] if below <= max(level, 2)), None)
            return "\n".join(path.read_text("utf-8").split("\n")[start + 1 : end]).strip()
    return None


def read_map(map_file, columns=COLUMNS):
    """(rows, missing): each row as a dict of the columns, found by their headings, and the columns the map lacks."""
    lines = [line for line in prose(map_file.read_text("utf-8")).split("\n") if line.startswith("|")]
    header, *cells = [[cell.strip() for cell in line.strip().strip("|").split("|")] for line in lines] or [[]]
    places = {
        column: next((place for place, title in enumerate(header) if re.search(wanted, title, re.IGNORECASE)), None)
        for column, wanted in columns.items()
    }
    found = {column: place for column, place in places.items() if place is not None}
    blank = dict.fromkeys(columns, "")
    rows = [blank | {column: row[place] for column, place in found.items() if place < len(row)} for row in cells[1:]]
    return rows, [column for column in columns if column not in found]


def read_json(path):
    """The object a JSON file holds, empty where the file is missing or broken."""
    try:
        found = json.loads(path.read_text("utf-8"))
    except (OSError, ValueError):
        return {}
    return found if isinstance(found, dict) else {}


def plugin_of(path):
    """The plugin folder a file sits in, or None for a skill in no plugin."""
    return next((up for up in path.parents if (up / MANIFEST).is_file()), None)


def find_skill(name, source, skills):
    """The skill of a name, that of the file's own plugin first, since two plugins may each hold one."""
    named = [skill for skill in skills if skill.parent.name == name]
    return min(named, key=lambda skill: plugin_of(skill) != plugin_of(source), default=None)


def declared_hooks(plugin):
    """(file, event, matcher, hook) of each hook in hooks/hooks.json, the manifest or a file that one names."""
    told = read_json(plugin / MANIFEST).get("hooks", [])
    sources = {"hooks/hooks.json": read_json(plugin / "hooks/hooks.json")}
    for each in told if isinstance(told, list) else [told]:
        if isinstance(each, str) and plugin not in (plugin / each).resolve().parents:
            continue  # It leads out of the plugin.
        if isinstance(each, str):
            sources[Path(each).as_posix()] = read_json(plugin / each)
        else:
            sources[MANIFEST] = {"hooks": each}
    return [
        (file, event, group.get("matcher", ""), hook)
        for file, source in sources.items()
        for event, groups in source.get("hooks", {}).items()
        for group in groups
        for hook in group.get("hooks", [])
    ]


def hook_texts(plugin, event, hook):
    """([(name, text)], scripts): the fixed text of a hook, and the scripts that may pick from it or add to it."""
    if "prompt" in hook:
        return [(f"the prompt at {event}", hook["prompt"])], []
    command = " ".join([hook.get("command", ""), *map(str, hook.get("args", []))])
    files = [(path, path.relative_to(plugin)) for path in walk(plugin, ())]
    texts, scripts, code = [], [], [command]
    for each in code:  # It grows, since a script may name a further file.
        each = re.sub(r"(?m)^\s*#.*", "", each)
        for path, name in files:
            # A skill's file and one beside the README share their names with a project's, so only a full path counts.
            near = len(name.parts) > 1 and name.parts[0] != "skills"
            wanted = ("" if near else r"CLAUDE_PLUGIN_ROOT\}?\"?/") + re.escape(path.name if near else name.as_posix())
            known = name.as_posix() in [*scripts, *(text[0] for text in texts)]
            if known or not re.search(rf"(?<![\w.-]){wanted}(?![\w-]|\.\w)", each):
                continue
            text = path.read_text("utf-8", errors="replace")
            if path.suffix in {".md", ".txt"}:
                texts.append((name.as_posix(), text))
            else:
                scripts.append(name.as_posix())
                code.append(text)
    if not texts and not scripts:
        said = f"the hook at {event}"
        return ([(said, command)], []) if re.match(r"(echo|printf)\b", command) else ([], [said])
    return texts, scripts


def lands(pointer, source):
    """Whether a file pointer resolves from the file, its skill, its plugin or the folder above."""
    bases = [source.parent, *list(source.parents)[1:6]]
    return any((base / pointer).exists() for base in bases)


def check_order(skill, map_rows):
    """Faults between a skill's headings and files and the rows of its map."""
    found = headings(skill)
    sections = [row["section"] for row in map_rows]
    names = [re.sub(r" \(opening\)$", "", section) for section in sections if section and "`" not in section]
    # A row may stand for the frontmatter's description, which comes before every heading.
    known = ["Description", *(title for _, title in found)]
    needed = [title for level, title in found if level <= 2]
    yield from (f"no row for the section '{title}'" for title in needed if title not in names)
    yield from (f"the row '{name}' matches no heading" for name in names if name not in known)
    placed = [known.index(name) for name in names if name in known]
    if placed != sorted(placed):
        yield "the rows are not in the order of the headings"
    files = {section.split("`")[1] for section in sections if "`" in section}
    held = {str(path.relative_to(skill.parent)) for path in walk(skill.parent)} - {"SKILL.md", "MAP.md"}
    yield from (f"no row for the file {name}" for name in sorted(held - files))
    yield from (f"the row for {name} matches no file" for name in sorted(files - held))


def check_boundaries(map_file, map_rows, skills):
    """Faults in what a map sends elsewhere: each item ends ': <where>'."""
    folder = map_file.parent
    files = [folder / "SKILL.md", *(path for path in walk(folder / "references") if path.suffix == ".md")]
    own = sorted((title for path in files for title in titles(path)), key=len, reverse=True)
    for row in map_rows:
        for item in re.split(r"[.;]\s+", row["elsewhere"]):
            left = item.rpartition(": ")[2] if ": " in item else ""
            for name in re.findall(r"`([^`]+)`", left):
                path = find_skill(name, map_file, skills) or folder / name
                sections = sorted(titles(path), key=len, reverse=True)
                section = "|".join(map(re.escape, sections)) if sections else r"[A-Z][^,`]*"
                part = rf"(?:{section}|(?:step|question) \d+)"
                left = re.sub(rf"`{re.escape(name)}`(?:'s )?(?:(?:, | and ){part})*", "", left)
            for title in own:
                left = left.replace(title, "")
            left = re.sub(r"\band\b|[\s,.]+", " ", left).strip()
            if left:
                yield f"row '{row['section']}' points to nothing: '{left}'"


def missing_tests(skill, cell):
    """The cases and files a map's Tests cell names that are not there."""
    plugin = plugin_of(skill) or skill.parent
    cases = {path.stem for evals in plugin.glob("evals") for path in evals.rglob("*") if "results" not in path.parts}
    return [
        name for name in re.findall(r"`([^`]+)`", cell) if name not in cases and not (skill.parent / name).is_file()
    ]


def check_tests(skill, map_rows):
    """Faults in the map's Tests column: a named case or file that is not there."""
    for row in map_rows:
        for name in missing_tests(skill, row["tests"]):
            yield f"row '{row['section']}' names a test that is not there: {name}"


def check_cases(plugin):
    """Things to look at in a plugin's cases: one with no line on its rough try, or that passed it and is no guard."""
    evals = plugin / "evals"
    found = (path for name in ("prompt.md", "case.yaml") for path in evals.rglob(name))
    for case in sorted({path.parent for path in found if "results" not in path.relative_to(evals).parts}):
        prompt, beside = (
            path.read_text("utf-8") if path.is_file() else "" for path in (case / "prompt.md", case / "case.yaml")
        )
        front = re.match(r"---\n.*?\n---", prompt, re.DOTALL)
        fields = f"{front[0] if front else ''}\n{beside}"
        said = " ".join(fields.split())
        tags = set(re.findall(r"[\w-]+", " ".join(re.findall(r"\btags: (.*?)(?= \w+:| ---|$)", said))))
        tried = TRIED.search(said)
        if "trigger" in tags:
            continue
        if not tried:
            yield f"{case}: no line on its rough try"
        elif re.search(r"^description:[ \t]*[^\s>|'\"].*?Tried ", fields, re.DOTALL | re.MULTILINE):
            yield f"{case}: the line on its rough try breaks an unfolded description, so write that as `>-`"
        elif tried[1] != "fell short" and "guard" not in tags:
            yield f"{case}: passed its rough try and is not tagged `guard`"


def parts(plugin):
    """What a plugin is made of, as its map names it: (file or skill folder,), or (file, a hook or setting in it)."""
    hooks = [(file, event) for file, event, _, _ in declared_hooks(plugin)]
    found = {(MANIFEST, setting) for setting in read_json(plugin / MANIFEST).get("userConfig", {})} | set(hooks)
    for file, key in ((".mcp.json", "mcpServers"), (".lsp.json", "lspServers")):
        servers = read_json(plugin / file)
        found |= {(file, server) for server in servers.get(key, servers)}
        inline = read_json(plugin / MANIFEST).get(key, {})
        found |= {(MANIFEST, server) for server in inline if isinstance(inline, dict)}
    for name in (path.relative_to(plugin) for path in walk(plugin, ())):
        if name.name == "SKILL.md":
            found.add((name.parent.as_posix(),))
        elif name.parts[0] in PART_FOLDERS and name.as_posix() not in dict(hooks):
            found.add((name.as_posix(),))
    return found


def row_names(cell):
    """([each name in backticks], the heading after them) of the first cell of a plugin's map."""
    names = [name.rstrip("/") for name in re.findall(r"`([^`]+)`", cell)]
    return names, re.sub(r"`[^`]*`[,:]?", "", cell).strip()


def check_parts(plugin, map_rows, injected):
    """Faults between a plugin's parts and the rows of its map; injected names the texts its hooks print."""
    held, rows = parts(plugin), [(row["section"], *row_names(row["section"])) for row in map_rows]
    named = {(name,) for _, names, _ in rows for name in names}
    named |= {(names[0], inner) for _, names, _ in rows for inner in names[1:]}
    yield from (f"no row for {', '.join(f'`{name}`' for name in part)}" for part in sorted(held - named))
    for text in injected:
        found = [title for level, title in headings(plugin / text) if level == 2]
        told = {title for _, names, title in rows if names[:1] == [text]}
        # A text of one list needs one row, a longer one a row a heading.
        lacking = [title for title in found if title not in told] if len(found) > 1 else []
        yield from (f"no row for the section '{title}' of {text}" for title in lacking)
    for cell, names, title in rows:
        there = names and all((name,) in held or (names[0], name) in held or (plugin / name).exists() for name in names)
        if not there or (names[0] in injected and title and title not in titles(plugin / names[0])):
            yield f"the row {cell} matches no part"


def judge(texts, scripts, size, limit):
    """(how far to trust it, the size) of texts over a limit: a script may print only some of them."""
    sizes = [size(text) for _, text in texts]
    if sum(sizes) <= limit:
        return None
    return ("look", f"up to {sum(sizes):,}") if scripts and max(sizes) <= limit else ("fault", f"{sum(sizes):,}")


def check_pointers(source, skills):
    """(faults, things to look at) for the pointers in one Markdown file."""
    plugin = plugin_of(source)
    skill = next((up / "SKILL.md" for up in source.parents if (up / "SKILL.md").is_file()), None)
    near = {"SKILL.md": skill, "MAP.md": skill and skill.parent / "MAP.md"}
    inside = [skill] if skill else [path for path in skills if plugin in path.parents]
    own = [title for path in [*inside, source] for title in titles(path)]
    agents = {path.stem for path in (plugin / "agents").glob("*.md")} if plugin else set()
    prefix = read_json(plugin / MANIFEST).get("name", plugin.name) if plugin else None
    local = {path.parent.name for path in skills if plugin in path.parents}
    faults, looks = [], []
    for number, line in enumerate(prose(source.read_text("utf-8")).split("\n"), 1):
        spans = re.findall(r"`([^`]+)`", line)
        beside = [path for span in spans if (path := find_skill(span, source, skills))]
        others = re.findall(r"`([\w-]+)`'s `([^`]+)`", line)
        elsewhere = {file for name, file in others if not find_skill(name, source, skills)}
        for span in spans:
            pointer = FILE_POINTER.match(span)
            found = pointer and (
                lands(pointer[1], source) or any((path.parent / pointer[1]).exists() for path in beside)
            )
            if pointer and not found and span not in elsewhere:
                faults.append(f"{number}: no such file: {span}")
            owner, _, name = span.partition(":")
            if owner == prefix and re.fullmatch(r"[\w-]+", name) and name not in agents | local:
                faults.append(f"{number}: no such skill or agent: {span}")
        for link in re.findall(r"\]\(([^)#\s]+)[^)]*\)", line):
            if re.match(r"[\w./-]+$", link) and not (source.parent / link).exists():
                faults.append(f"{number}: no such file: {link}")
        for name, section in NAMED_SECTION.findall(line) if source.name != "MAP.md" else []:
            path = (
                find_skill(name, source, skills)
                or near.get(name)
                or next(
                    (
                        base / name
                        for base in list(source.parents)[:6]
                        if name.endswith(".md") and (base / name).is_file()
                    ),
                    None,
                )
            )
            start = re.split(r"[,.;:)]", section)[0]
            if (
                path
                and not section.startswith(tuple(titles(path)))
                and not any(title.startswith(start) for title in titles(path))
            ):
                faults.append(f"{number}: {name} has no section '{start}'")
        for section in BRACKETED_SECTION.findall(line):
            if section not in own and not any(section in titles(path) for path in beside):
                looks.append(f"{number}: '({section})' is no section of this skill")
    return faults, looks


def description(skill, field="description"):
    """The text of the description, or of another field, folded as Claude Code reads it."""
    front = re.match(r"---\n(.*?)\n---", skill.read_text("utf-8"), re.DOTALL)
    wanted = rf"^{field}:[ \t]*[>|]?-?[ \t]*(.*?)(?=\n\S|\Z)"
    found = front and re.search(wanted, front[1], re.DOTALL | re.MULTILINE)
    return " ".join(found[1].split()) if found else ""


def tokens(skill):
    """Roughly the tokens Claude reads when the skill loads, its frontmatter left out."""
    body = re.sub(r"\A---\n.*?\n---\n", "", skill.read_text("utf-8"), flags=re.DOTALL)
    return round(len(body) / CHARACTERS_PER_TOKEN)


def check_sizes(skill):
    """(faults, things to look at) in the length of a skill and of its description."""
    length = len(description(skill))
    listed = length + len(description(skill, "when_to_use"))
    if not length:
        yield "fault", "no description"
    elif listed > DESCRIPTION_CUT:
        cut = f"over the {DESCRIPTION_CUT:,} at which Claude Code cuts it"
        yield "fault", f"a description of {listed:,} characters, {cut}"
    elif length > DESCRIPTION_LIMIT:
        yield "fault", f"a description of {length} characters, over {DESCRIPTION_LIMIT}"
    elif length >= DESCRIPTION_AIM:
        yield "look", f"a description of {length} characters, not under {DESCRIPTION_AIM}"
    if (over := tokens(skill) - TOKEN_LIMIT) > 0:
        yield "fault", f"about {over} tokens over {TOKEN_LIMIT}; shorten it, but cut no rule to fit"


def check_plugin(plugin, skills):
    """("fault", "look", "no map" or "unchecked", what) for a plugin's own map and the text its hooks print."""
    map_file = plugin / "MAP.md"
    said = {}  # {an event, a script or a text, as a row may name it: (the texts it prints, the scripts that choose)}
    for file, event, _, hook in declared_hooks(plugin):
        texts, scripts = hook_texts(plugin, event, hook)
        yield from (("unchecked", f"what {script} prints of its own") for script in scripts)
        if "prompt" not in hook and (found := judge(texts, scripts, len, INJECTED_LIMIT)):
            size = f"{found[1]} characters of text, over the {INJECTED_LIMIT:,} Claude is given whole"
            yield found[0], f"{plugin}/{file}: `{event}`: {size}"
        for name in (event, *scripts):
            held = said.setdefault(name, ([], []))
            held[0].extend(texts)
            held[1].extend(scripts)
        said |= {text[0]: ([text], []) for text in texts}
    if not map_file.is_file():
        if (count := len(parts(plugin))) > 1:
            yield "no map", f"{plugin}: no MAP.md, and it has {count} parts"
        return
    table, missing = read_map(map_file, PLUGIN_COLUMNS)
    yield from (("look", f"{map_file}: no column for {column}, so it went unchecked") for column in missing)
    texts = dict.fromkeys(name for held, _ in said.values() for name, _ in held)
    injected = [name for name in texts if (plugin / name).is_file()]
    for fault in (*check_parts(plugin, table, injected), *check_boundaries(map_file, table, skills)):
        yield "fault", f"{map_file}: {fault}"
    budgeted = set()
    for row in table:
        names, title = row_names(row["section"])
        budget = re.search(r"\d[\d,]*", row["words"])
        if budget and names and names[-1] in said:
            held, scripts = said[names[-1]]
            budgeted |= {name for name, _ in held}
            if title and names[0] in injected:
                held = [(title, section(plugin / names[0], title) or "")]
            if found := judge(held, scripts, lambda text: len(text.split()), int(budget[0].replace(",", ""))):
                where = ", ".join(filter(None, [*names, title]))
                yield found[0], f"{plugin}/{where}: {found[1]} words, over the {budget[0]} its map allows"
    yield from (("fault", f"{map_file}: no word budget for {name}") for name in texts if name not in budgeted)


def main(folders, another_owners=False):
    folders = [Path(folder).resolve() for folder in folders]
    files = list(dict.fromkeys(path for folder in folders for path in walk(folder) if path.suffix == ".md"))
    skills = [path for path in files if path.name == "SKILL.md"]
    if not skills:
        print("no SKILL.md found")
        return 2
    found = {"fault": [], "look": [], "unchecked": ["whether a row or a pointer tells the truth"]}
    found["no map"] = found["unchecked" if another_owners else "fault"]
    for plugin in dict.fromkeys(filter(None, map(plugin_of, files))):
        if any(folder in [plugin, *plugin.parents] for folder in folders):
            for kind, what in check_plugin(plugin, skills):
                found[kind].append(what)
            if another_owners:
                found["unchecked"].append("the rough try of each case")
            else:
                found["look"] += check_cases(plugin)
        else:
            found["unchecked"].append(f"the map, hooks and cases of {plugin}, whose folder was not given")
    for skill in skills:
        for kind, what in check_sizes(skill):
            found[kind].append(f"{skill}: {what}")
        map_file = skill.parent / "MAP.md"
        if not map_file.is_file():
            found["no map"].append(f"{skill.parent}: no MAP.md, which the user reviews the skill from")
            continue
        table, missing = read_map(map_file)
        found["look"] += [f"{map_file}: no column for {column}, so it went unchecked" for column in missing]
        checks = [check_order(skill, table), check_boundaries(map_file, table, skills), check_tests(skill, table)]
        found["fault"] += [f"{map_file}: {fault}" for check in checks for fault in check]
    for source in files:
        bad, doubtful = check_pointers(source, skills)
        found["fault"] += [f"{source}:{fault}" for fault in bad]
        found["look"] += [f"{source}:{look}" for look in doubtful]
    found["unchecked"] += [f"{path}, which holds skills" for folder in folders for path in unseen(folder)]
    lines = [f"FAULT {fault}" for fault in found["fault"]] + [f"look  {look}" for look in found["look"]]
    for source in files:
        length = (
            f", about {tokens(source)} tokens, description {len(description(source))} characters"
            if source.name == "SKILL.md"
            else ""
        )
        lines.append(f"{len(source.read_text('utf-8').split()):6} {source}{length}")
    counts = f"{len(found['fault'])} faults, {len(found['look'])} to look at, {len(skills)} skills"
    lines.append(f"{counts}; not checked: {'; '.join(dict.fromkeys(found['unchecked']))}")
    print("\n".join(lines).replace(f"{Path.cwd().resolve()}/", ""))
    return 1 if found["fault"] else 0


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("folders", nargs="+", metavar="folder")
    parser.add_argument("--another-owners", action="store_true", help="ask no map of a plugin that is not the user's")
    parser.add_argument("--needs-map", nargs="*", action="extend", help="does nothing; old commands still give it")
    given = parser.parse_args()
    sys.exit(main(given.folders, given.another_owners))
