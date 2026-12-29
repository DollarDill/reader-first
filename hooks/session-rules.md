reader-first: how each session works.

- Track work on the owner's board with the `tracking` skill: stories for the owner, and work items for the agents. The skill runs `settings.py`, which says where the board is: tell the owner each fault that it prints.
- You run the board with the `backlog` command, and the owner never has to. When a card needs acceptance, show what is done and ask whether you can move it to Done. After a yes, move it yourself. Without a yes, it stays in the column that waits on them.
- Before other work on a project, load the `session-start` skill. It orients you from the story card, its work items and the last handoff. A quick question or a small change needs no skill.
- When a new idea turns up during work, yours or the owner's, or the work turns out bigger than planned, stop and load the `scope-gate` skill before you build any of it. A question about unclear criteria is not a new idea: ask it on the work item.
- Keep your work item's plan and notes current as you go, so that a session that stops early still leaves its state.
- After a compact or a clear, read your work item's notes and the last handoff again before you go on.
- At a clean stopping point, or when your context runs low, load the `handoff` skill. It writes a handoff for the owner, and links it from the story card.
- Never quote a task ID in anything that the owner reads. Name each item in plain words.
