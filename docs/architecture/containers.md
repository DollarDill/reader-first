# The main parts of reader-first

The method is plain text that your agent reads. The scripts test what a script can test, so that the agent's judgment goes to the rest.

![The agent runs the start-up hook, which reads your settings. It loads one of 21 skills, which leads to the rules and templates. The agent runs the test scripts, which also look for your settings, and the drawing helper, which uses draw.io](../assets/architecture/containers.drawio.svg)

| Part | Job | Built with | Code |
|---|---|---|---|
| C1. Start-up hook | Adds your working habits to each session, and the steps for work after you set it up | JSON, Python | [`hooks/`](../../hooks/), [`ways_of_working.py`](../../skills/writing-standard/scripts/ways_of_working.py) |
| C2. 21 skills | Say what to do for each kind of request, and in which order | Markdown | [`skills/`](../../skills/) |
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

- Nine skills write and research. Twelve run the work. The start-up hook says nothing about them until you [set them up](../guides/run-your-work.md#set-it-up-once).
- `writing-standard`, `research-sources` and `router` only pick the next skill.
- The work skills read your settings through one script, [`settings.py`](../../skills/writing-standard/scripts/settings.py). It refuses a command that a project's own file names.
- Codex runs the hook only after you review and trust it, with `/hooks`. Until then, the agent finds your habits file through the lookup script.
- The hook adds text only from your own folder and from the plugin. A project's settings can choose which of the plugin's rules it shows, so a repository that you clone cannot add text of its own.
- No setting replaces the [safety rules](../../skills/writing-standard/references/safety.md) on passwords and publishing.
- The scripts use only what comes with Python. They install nothing.

Up: [what is around it](context.md)
