---
name: memory
description: Keep the agents' notes and lessons in Claude Code's memory folder, out of the owner's view, and curate them. Use it when a session learns a lesson worth keeping, ends after writing several notes, or is asked to sweep its memory.
---

# Keep the agents' memory

Who starts it: the agent.

Memory holds the agents' notes and low-level lessons, which the owner does not need to see. The store is Claude Code's memory folder for the repository: `~/.claude/projects/<the repository's path, each / as ->/memory/`. Each note is one file, and the folder's index, `MEMORY.md`, loads at each session start. The repository's worktrees share its main checkout's folder. A harness with no memory folder, such as Codex, keeps the lesson in the handoff.

## Load

- The security floor: [safety.md](../writing-standard/references/safety.md)

## What to keep, and where

Each kind of note has one route. The route decides whether it loads at every start.

| The note is | Keep it as | Loads at start |
|---|---|---|
| A lesson, a root cause or a pattern: a standalone rule that stops a repeat mistake | A note of type feedback, or type project for a fact about the work | Yes |
| A correction of a wrong note | An update to that note, in place | Yes |
| Research, a design or a decision: a pointer to a doc | No note. The research document, the design, or the decision record on the board, by the `tracking` skill | No |
| A continuation pointer to the latest handoff | One note, the latest only, replaced each time | Yes |
| A record of what happened, such as a cleanup or a review | No note once its lasting fact is folded into a lesson | No |
| Procedural: how to do a task | No note. A step in a skill, flagged for the retro | No |
| A rule that every session must follow | No note. A change to the owner's `AGENTS.md` or `CLAUDE.md`, which the owner sees first | Not as memory |

## Write a note

1. Keep a note only with evidence that a reader can test: a file and line, a passing test, command output, or a closed work item. Drop a note with no evidence.
2. Never write a credential, a token, a key or personal data into a note.
3. Write one note to a file. Its header holds `name`, `description` and `type`. Its body states the rule, then a "Why:" line and a "How to apply:" line.
4. Add one line for it to `MEMORY.md`, as the other index lines do: a link to the note's file, titled in a few words, then what it says in one line.
5. Run `python3 <this skill>/scripts/memory_folder.py check <folder>`, and fix each fault that it names.

## Sweep the folder

Sweep at the end of a session that wrote three notes or more, or when asked. The sweep proposes the full list before it applies any change.

1. Copy the folder for rollback: `python3 <this skill>/scripts/memory_folder.py snapshot <folder>`.
2. Write the list in the work item's notes: each add, update, fold, supersede or removal, with one line of reason.
3. Order the list least destructive first: adds, updates in place that keep the most information, and exact duplicates. Then fold each cluster of records into one lesson.
4. Remove a note only when it is an exact duplicate or noise, and give the reason. Supersede a wrong note, rather than delete it. Never retire the latest continuation note.
5. Send a lesson that would change `AGENTS.md` or `CLAUDE.md` to the owner first, as one question with the change shown.
6. Apply the list, then run `python3 <this skill>/scripts/memory_folder.py check <folder>`. To roll back, copy the snapshot over the folder.

## Done when

Each note has its evidence, `MEMORY.md` lists each note once, and the check names no fault.
