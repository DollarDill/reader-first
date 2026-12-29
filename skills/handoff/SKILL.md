---
name: handoff
description: Hand a session's work to the next session at a clean stopping point, with a handoff for the owner that the story card links. Use it when a session ends, when its context runs low, or when the owner asks for a handoff.
---

# Hand off a session

Who starts it: the agent.

The next session picks up the work from the story card, its work items and this handoff. The owner reads the handoff first, so it leads with a figure and plain words.

## Load

- The security floor: [safety.md](../writing-standard/references/safety.md)
- The settings: in the project's folder, run `python3 -I <the writing-standard skill's folder>/scripts/settings.py`, unless this conversation holds its output for the folder that you work in. Put its values in place of names such as `<board>` below, each path in double quotes.
- The owner's board rules: the `tracking` skill. If your harness cannot load a skill from a skill, read `../tracking/SKILL.md`, relative to this skill's folder.

## Steps

1. Stop at a clean stopping point: finish or park the current step, run the tests, and commit the work with its task IDs. The next session must start from a brief, a plan or a spec, not from half a change.
2. Update the work item's notes: what is done, the evidence, and the next step, as the `tracking` skill's rule 4 sets.
3. Load the `writing-standard` skill before you write a line of the handoff, and follow it: a new document of the handoff type, from its template `handoff.md`, with Figure 1 inside the first section, where the template puts it, drawn in its `draw-figure` phase as a `.drawio.svg` file. A text or Mermaid sketch is not a figure. If your harness cannot load a skill from a skill, read `../writing-standard/SKILL.md`, relative to this skill's folder. Save it as `<project>/<papers>/handoff/<YYYY-MM-DD-HHMMSS>-<topic>.md`: a worktree is removed after its merge, and the handoff with it. If git does not ignore that folder, add `<papers>/handoff/` to `<project>/.git/info/exclude`: a handoff stays local. With no board, put the plan, the evidence and the notes of the work in the handoff too: the next session has no other record. While the branch is not merged, link each file that it changed through the branch's worktree, as the main folder still holds the old one. A handoff never gives a merge as a bare command: the story merges through the `delivering` skill.
4. Run the guard on it: `python3 <this skill>/scripts/handoff_guard.py <handoff>`. It withholds each line that looks like a credential, and names the line numbers.
5. Link the handoff from the story card in place of the last one: `BACKLOG_CWD=<board> backlog task edit <story> --project . --remove-ref <last handoff> --add-ref <this handoff>`, with `BACKLOG_CWD=<board>`. Give each path from the board, such as `<project from the board>/<papers>/handoff/<file>`. When the story is Done, link the handoff from the next story that it leads to, or from no card when there is none. With no board, skip this step. Commit the card file, as the `tracking` skill's rule 9 sets.
6. Open the handoff for the owner at its first line, with the command `<open>`. When the settings name none, give its absolute path. Say in one line where the work stands and what the next session does.

## Done when

The work is committed, the work item's notes are current, and the story card, if there is a board, links this handoff and no older one.
