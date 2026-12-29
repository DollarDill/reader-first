# Install reader-first

You need Python 3.8 or newer, git, and one of the three supported coding agents: Claude Code, Codex or GitHub Copilot CLI. If you run into a problem on any of them, [open an issue](https://github.com/DollarDill/reader-first/issues).

![Pick the agent that you use: Claude Code, Codex or Copilot CLI. Install the plugin, then start a new session and ask for a document](docs/assets/install.drawio.svg)

For figures, also install the [draw.io app](https://www.drawio.com/). Without it, the agent writes the text but cannot draw.

To track your work on a board, you also need [Backlog.md](https://github.com/MrLesk/Backlog.md). You can use every skill without one.

Each install, update and remove command for the plugin ran on macOS.

## Claude Code

These commands ran on version 2.1.358.

```bash
claude plugin marketplace add DollarDill/reader-first
claude plugin install reader-first@dollardill
```

## Codex

These commands ran on version 0.180.0.

```bash
codex plugin marketplace add DollarDill/reader-first
codex plugin add reader-first@dollardill
```

Codex can ask you to review a hook. It runs two scripts at the start of a session. [One](skills/writing-standard/scripts/ways_of_working.py) adds your own [working habits](docs/guides/customize.md#what-each-file-sets). [The other](hooks/session_context.py) adds the rules for [running work](docs/guides/run-your-work.md), once you have set that up. Trust them with `/hooks`. If you only write documents and have no habits file, you can skip them.

## GitHub Copilot CLI

These commands ran on version 1.0.129.

```bash
copilot plugin marketplace add DollarDill/reader-first
copilot plugin install reader-first@dollardill
```

## Make sure that it works

Start a new session in a folder with a text file of notes, and ask:

> Turn notes.md into a decision doc for the person who decides

The agent loads the `writing-standard` skill, then writes a new Markdown file beside your notes.

To plan, build and hand off work too, [set it up once](docs/guides/run-your-work.md).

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
| Anything else | [Report it](https://github.com/DollarDill/reader-first/issues), with your agent's version |
