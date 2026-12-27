# The main parts of reader-first

The method is plain text that your agent reads. The scripts test what a script can test, so that the agent's judgment goes to the rest.

![The agent runs the start-up hook, which reads your settings. It loads one of nine skills, which leads to the rules and templates. The agent runs the test scripts, which also look for your settings, and the drawing helper, which uses draw.io](../assets/architecture/containers.drawio.svg)

| Part | Job | Built with | Code |
|---|---|---|---|
| C1. Start-up hook | Adds your working habits to each session | JSON, Python | [`hooks/hooks.json`](../../hooks/hooks.json), [`ways_of_working.py`](../../skills/writing-standard/scripts/ways_of_working.py) |
| C2. Nine skills | Say what to do for each kind of request, and in which order | Markdown | [`skills/`](../../skills/) |
| C3. Rules and templates | Hold the writing standard, the research guide and a template for each type | Markdown | [`references/`](../../skills/writing-standard/references/), [`templates/`](../../skills/write-doc/assets/templates/) |
| C4. Test scripts | Find your settings, test a document, and number its sources | Python | [`scripts/`](../../skills/writing-standard/scripts/) |
| C5. Drawing helper | Draws a figure, and refuses one that is hard to read | Python | [`drawio.py`](../../skills/draw-figure/scripts/drawio.py) |

## What happens, in order

1. A session starts. The hook reads your habits file and adds it to the session (1, 2).
2. You ask for a document. The agent loads the skill that fits (3).
3. The skill sends the agent to the rules and the template that it needs (4).
4. The agent runs the lookup script, which says which of your own files replace a built-in one (5, 6).
5. The agent writes. When a figure helps, it runs the drawing helper, which calls draw.io (7, 8).
6. The agent tests the document with the scan checker, and fixes what it finds (5).

## Good to know

- `writing-standard` and `research-sources` only pick the next skill. The other seven do the work.
- Codex runs the hook only after you review and trust it, with `/hooks`. Until then, the agent finds your habits file through the lookup script.
- The hook reads only your own folder, never the project's. A repository that you clone cannot add text to every session.
- No setting replaces the [safety rules](../../skills/writing-standard/references/safety.md) on passwords and publishing.
- The scripts use only what comes with Python. They install nothing.

Up: [what is around it](context.md)
