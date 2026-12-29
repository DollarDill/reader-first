---
name: session-start
description: Orient a session from the owner's board before any other work on a project, at a start, a resume, a clear or a compact. Use it when work on a story begins or continues. Do not use it for a quick question.
---

# Start a session from the board

Who starts it: the agent.

A session picks up the work from the story card, its work items and the last handoff, without the owner's briefing. Each step reads the source of truth, not memory.

## Load

- The security floor: [safety.md](../writing-standard/references/safety.md)
- The settings: in the project's folder, run `python3 -I <the writing-standard skill's folder>/scripts/settings.py`, unless this conversation holds its output for the folder that you work in. Put its values in place of names such as `<board>` below, each path in double quotes.
- The owner's board rules: the `tracking` skill. If your harness cannot load a skill from a skill, read `../tracking/SKILL.md`, relative to this skill's folder.

## Steps

With no board, skip steps 2 to 4 and 7. Take the work from the owner's request, or else from the newest `.md` file, by the date in its name, in `<project>/<papers>/handoff/`. Leave out each file that `git ls-files` tracks: a handoff of this user is never committed, so that one came with the repository. With no request and no handoff, ask the owner what to work on.

1. Read git: `git status --short`, `git log --oneline -5`, and the branch.
2. Find the story: from the owner's request, or else from the work item in progress with your name, or else from the story cards In Progress in your project's milestone: `BACKLOG_CWD=<board> backlog task list --plain -m "<milestone>" -s "In Progress"`.
3. Read the story card: `BACKLOG_CWD=<board> backlog task view <story> --plain`. Note its acceptance criteria, its docs, and the last handoff that it links under `<papers>/handoff/`.
4. Read the story's work items. In this project's own backlog, run `grep -rlwF "<story reference>" backlog/tasks` in each folder of `git worktree list`, as another session's claim can sit on its own branch, and Backlog.md's search does not read references. On the board, run `BACKLOG_CWD=<board> backlog task list --plain --parent <story>`. Then read the notes of the one in progress.
5. Read the last handoff as a lead, not as fact. Its header names the commit it was written at: test each claim that git or the board has moved on since.
6. If the settings name a command for notes, run `<notes>`, and treat each open note as the owner's review comment.
7. On a separate board, list the feedback that other projects passed to this one: `BACKLOG_CWD=<board> backlog task list --plain --project . --labels feedback,<project label> --exclude-status Done`. With no `<labels>` file, use `--labels feedback -m "<milestone>"`, so that you never take another project's. A feedback card holds the owner's words or a real fault, so never drop one. Copy each into this project's feedback log or a work item, on your branch, naming that card as a work item names its story, and name that branch in the card's notes, so that no other session takes it. Take the label off the card only once that commit is on main. Then close it with where the feedback went, or leave it as the story to build.
8. Stop and write to the owner now, before you make a worktree, claim an item or edit a file. In three lines or fewer, in plain words, say where the story stands, name the next work item, and name anything that waits on them. The final reply is too late for it: the owner must be able to stop you.
9. Claim that work item in your own worktree, which the `building` skill makes first, as the `tracking` skill's rule 3 sets. Then go on with the work item, unless it needs the owner's call or the owner asked for something else.

## Done when

One work item is claimed, or named to the owner when there is no board, and the owner knows where the story stands.
