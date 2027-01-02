# Install reader-first

You need Python 3.8 or newer, git, and one of three coding agents: Claude Code, Codex or GitHub Copilot CLI.

![Pick the agent that you use: Claude Code, where full sessions run, or Codex or Copilot CLI, where the install is tested. Install the plugin, then start a new session and ask for a document](docs/assets/install.drawio.svg)

For figures, also install the [draw.io app](https://www.drawio.com/). Without it, the agent writes the text but cannot draw.

Each install, update and remove command on this page ran on macOS.

## Claude Code

Tested with full sessions. These commands ran on version 2.1.358.

```bash
claude plugin marketplace add DollarDill/reader-first
claude plugin install reader-first@dollardill
```

## Codex

These commands ran on version 0.180.0. Full sessions are not tested yet, so [tell us](https://github.com/DollarDill/reader-first/issues) if one fails.

```bash
codex plugin marketplace add DollarDill/reader-first
codex plugin add reader-first@dollardill
```

Codex can ask you to review a hook. It is [one script](skills/writing-standard/scripts/ways_of_working.py) that adds your own [working habits](docs/guides/customize.md#what-each-file-sets) to each session. Trust it with `/hooks`, or skip it if you have no such file.

## GitHub Copilot CLI

These commands ran on version 1.0.129. Full sessions are not tested yet, so [tell us](https://github.com/DollarDill/reader-first/issues) if one fails.

```bash
copilot plugin marketplace add DollarDill/reader-first
copilot plugin install reader-first@dollardill
```

## Make sure that it works

Start a new session in a folder with a text file of notes, and ask:

> Turn notes.md into a decision doc for the person who decides

The agent loads the `writing-standard` skill, then writes a new Markdown file beside your notes.

## Update

Update when a [new release](https://github.com/DollarDill/reader-first/releases) comes out, then start a new session. Your [own templates and settings](docs/guides/customize.md) stay, as they live outside the plugin.

Claude Code:

```bash
claude plugin marketplace update dollardill
claude plugin update reader-first@dollardill
```

Codex:

```bash
codex plugin marketplace upgrade dollardill
```

GitHub Copilot CLI:

```bash
copilot plugin update reader-first
```

## Remove

Your documents stay, and so do your own settings in `~/.config/reader-first/` and `.reader-first/`.

Claude Code:

```bash
claude plugin uninstall reader-first@dollardill
claude plugin marketplace remove dollardill
```

Codex:

```bash
codex plugin remove reader-first@dollardill
codex plugin marketplace remove dollardill
```

GitHub Copilot CLI:

```bash
copilot plugin uninstall reader-first
copilot plugin marketplace remove dollardill
```

## If it fails

| You see | Do this |
|---|---|
| The agent writes with no reader-first skill | Start a new session. If nothing changes, name it: "use the writing-standard skill" |
| Claude Code makes a doc on claude.ai, not a file | The claude.ai Docs connector took the request. Say "use the writing-standard skill" |
| `python3: command not found` | Install Python 3.8 or newer |
| A document with no figures | Install the draw.io app, then ask for the figure |
| Anything else | [Ask on Discord](https://discord.gg/WPq95Z5acd), or [tell us in two minutes](https://github.com/DollarDill/reader-first/issues/new/choose) |
