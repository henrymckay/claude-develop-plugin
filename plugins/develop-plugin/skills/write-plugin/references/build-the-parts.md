# Build the parts

How a plugin is started and each of its parts made, once `pick-the-form.md` has earned it.

## Start a plugin

- **Put it at `plugins/<plugin>/` in the repository that covers its area**, even as the first there, so that another can join it.
  Start a repository only where none covers it, or where different people should see it: a local `git init` is yours to do, a hosted repository the user's.
- **Give it what it cannot do without**, named in the user's own library by `house-forms.md`:
  - `.claude-plugin/plugin.json`, alone in that folder, with `name`, `description`, `version` and `author`; `claude plugin validate --strict` fails one without them, or with a `name` that starts with `claude-` or `anthropic-` (2.1.358, 2026-12);
  - a `repository` in that file and the label `skill-feedback` on it, so that its faults have somewhere to go;
  - the part it is for, mostly one skill with its map, and that skill's first cases in `evals/`; with more than one part, a `MAP.md` at its root;
  - an entry of the same name in the repository's `.claude-plugin/marketplace.json`, or nobody can install it;
  - a `README.md` for the repository, saying what each plugin is for and how to install it, and a licence before others use it.
    A licence the repository already has stands; else propose one to the owner in a line, MIT by default, with what it allows and what having none means.
    Write none, in a file or the manifest, before the owner has chosen it: once public, it is a grant nobody can take back.
    Name the one that stands or was chosen in the manifest's `license`, since a `.zip` of the plugin's folder leaves out a file at the repository's root.
- **Add any other folder when what goes in it is earned**: `agents/`, `hooks/`, an `.mcp.json`, a skill's `references/`, `scripts/` and `assets/`.
  Never `commands/`, the older form of a skill (Claude Code docs, 2027-01-01).
- **`claude plugin init <plugin> --with skills` scaffolds one, but in `~/.claude/skills/`**, where each new session loads it half made (docs, 2027-01-01): move it to its repository.
  Then replace `skills/example/`, whose placeholder description strict validation passes, delete the extra `SKILL.md` at its root with the manifest's `skills` line, and take out the user's email, which it copies from `git`.
- **Try it with `claude --plugin-dir <plugin folder>`**, which installs nothing.
- **Read a command's `--help`** rather than recall its flags.

## Depend on an official tool

A plugin may depend on an official plugin and on no other, since nobody here has vetted a third party's.
Official means that its marketplace entry names Anthropic as `author`, since Anthropic's own marketplace lists other people's too (2027-01-01).

- **Where it can do its job without the tool**, name the tool at the step it helps with, and what to do instead.
- **Where it cannot**, declare the tool in the manifest's `dependencies` with its marketplace, and a version range where the tool tags releases.
  The marketplace your plugin is installed from must list the tool's in `allowCrossMarketplaceDependenciesOn`, or your plugin does not load (code.claude.com/docs/en/plugins/dependencies, 2027-01-01).
  A tool already on passes without that, so try the install in an empty set-up (a new `CLAUDE_CONFIG_DIR`).
- **Either way it is recorded**: `SKILL.md`, Share the work with a project plugin.

## Build with the official tools

- **A hook, an agent, a connector or a setting**: load the skill of `plugin-dev` for that part, and check a new or changed hook or agent by `review-plugin`, Run the wiring.
  Leave its `create-plugin`, which waits for the user at five points, and its `skill-development`, whose advice on what a skill says differs from this one's (0.1.2, 2027-01-01).
- **A skill**: `skill-creator` drafts it.
- **A mod**: load the built-in skill `plugin-authoring`.
- **Where one is missing**, propose that the user install it, do its part by hand meanwhile and say so in the reply.
- **Where another tool's advice on what a skill should say differs, follow this skill**, unless the user asks for that tool's conventions, or each pass rewrites the other's half.

## Write a reference or a script

- **A reference holds mechanics too long for the skill, a rare case or a worked trap**, and the skill says at the step that needs it when to read it.
- **It lists no API**, since a list of one buries the real traps in filler.
- **A script goes in the skill's `scripts/`**, its test beside it, and the step that needs it gives the command.

## Write an agent

- **Lean on a skill for the method**, preloaded by `skills`, and say only what the agent is given, what it must not see and what it returns.
- **Tell it from every other agent** by its name and description: two that differ only by the occasion are one.
- **Withhold tools by `disallowedTools`**: editing tools from a judge, and `mcp__*` with whatever else acts outside from a role that should not act there.
  Never use a `tools` list, which shuts out each tool that ships later.
- **Name no model or effort**, here or in a skill's frontmatter: it holds the work to that level after a better one ships.
  In a skill, `effort` lasts for the rest of the turn, and `model` only for a turn the user starts with `/<skill>`.
  With `context: fork` both go to the forked agent, which sees none of the conversation (docs, skills page, 2027-01-01).
