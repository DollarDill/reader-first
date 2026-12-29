---
name: tracking
description: Keep the owner's five records on the Backlog.md board, by the owner's rules. Use it whenever you create, claim, update or close a card or work item, record a shortcut or a decision, or need the owner's acceptance. Do not use it for a document's content, which the writing-standard skill owns.
---

# Tracking on the owner's board

Who starts it: the agent.

The owner reads the board as an executive: epics and stories. Agents keep the detail in work items below each story. This skill holds the owner's rules. Backlog.md's own guide holds the commands.

## Load

- The security floor: [safety.md](../writing-standard/references/safety.md)
- The settings: in the project's folder, run `python3 -I <the writing-standard skill's folder>/scripts/settings.py`, unless this conversation holds its output for the folder that you work in. Put its values in place of names such as `<board>` below, each path in double quotes.
- The commands: run `backlog agent-instructions`, then read only the guide for your step: task creation, task execution, task finalization, or records.

## Where each level lives

| Level | What it is | Lives as |
|---|---|---|
| Project | A body of work for one goal | A milestone on the board |
| Epic | One outcome | A card in its milestone, linking its one doc: problem, stories, decisions |
| Story | One capability that the owner accepts | A card under its epic, with acceptance criteria |
| Work item | One or two days of engineering | A task in the project's own backlog, or a subtask of its story when there is one board |
| Step | One action | A subtask of its work item |

- Reach the board with `BACKLOG_CWD=<board>`. Add `--project .` to each command that writes a card or a decision record: a board that joins several projects stops without it.
- When the settings say that work items are in this project's own backlog, read them with `BACKLOG_CWD=<project>`. Write with `BACKLOG_CWD=<your worktree>`, as only a merge reaches the main branch. Each work item names its story: `--ref <story reference>`.
- When they are on the board, in this project, each work item names its story as its parent: `-p <story ID>`. Write every card in your worktree, where `<board>` is your worktree. The board shows them from any branch. If Backlog.md says that a card is on another branch, edit it in that branch's worktree, which `git worktree list` shows, or which the `building` skill's `worktree.py <branch>` makes when it is run in `<project>`. Never merge that branch into yours for a card while it holds work that the owner has not accepted: your merge would carry it to the main branch. After its story has merged, write a card in a new worktree, commit it there, and let it merge with the next story, or ask the owner whether it can merge now.
- When they are on the board, which is separate, each work item names its story as its parent too, and every card is written at `<board>`.
- Create each card with its project's label, so that the owner can filter the board: `BACKLOG_CWD=<board> backlog task create "<title>" --project . --type story -p <epic ID> -m "<milestone>" --label <project label>`. For an epic, use `--type epic` and leave out `-p`. The label for each project is in the file `<labels>`. With no such file, leave the label out, and tell projects apart by their milestone. To add a label to a card that exists, use `--add-label`, as `--label` replaces the rest.
- When the board is separate and another project must know something, such as a bug or the owner's feedback, never write to the other project's repository. Add a card with that project's label: `BACKLOG_CWD=<board> backlog task create "<what must change>" --project . -m "<its milestone>" --label feedback,<project label> -d "<the exact words, or what broke, and where>"`. With no such file, use `--label feedback` alone. Its next session takes it from there.
- Take the milestone's name from `BACKLOG_CWD=<board> backlog milestone list`: `-m` starts a new milestone for any name that it does not know.
- Before you write, find what exists: `BACKLOG_CWD=<board> backlog task list --plain -m "<milestone>"` on the board, and `backlog search` in the project.

## The five records

Each record answers one question. Each links to the others, and copies none of them.

| Record | Answers | Lives as |
|---|---|---|
| Work item ledger | What is in flight, who owns it, is it done? | The work items, each with its claim, plan and notes |
| Backlog | What could come next, and in what order? | Story cards in To Do under their epic, ranked. A later idea becomes a card under its step, not a draft |
| Tech debt register | Which shortcuts were taken, and what do they cost? | One Tech debt epic for each project on the board, and one task labeled `debt` for each shortcut |
| Decision log | What was decided, why, and what was rejected? | The decision doc, and a decision record on the board linked from the card it decides |
| Knowledge base | How does it work, and how is it used? | Docs in the repository, linked by path from the card |

- A shortcut: record it when you take it. Write a `shortcut:` comment in the code that names its debt task, and a task labeled `debt` that names the comment's file and the project's Tech debt epic, as a work item names its story.
- A decision: create its record with `BACKLOG_CWD=<board> backlog decision create "<the decision in one line>" --project . -s proposed`. It stays proposed until the owner chooses. Then accept it, and link it from the card with `BACKLOG_CWD=<board> backlog task edit <card> --project . --add-decision <decision ID>`. Never edit or delete a decided record: supersede it.

## The owner's rules

1. A card holds a title, a status and pointers: its doc, its decision records and its work items. Plans, notes and agent detail stay on the work items and in the docs.
2. Name each card so that it makes sense alone, in plain words. For ordered work, lead with the order, such as "Slice 1 of 12".
3. Claim a work item before you work on it: set it In Progress with your name. A claim held by another session stops you. Review the holder before any take-over.
4. Keep the work item's plan and notes current as you go, so that a session that stops early still leaves its state.
5. Close a work item or a step only with its evidence: the test output in its notes, and each criterion ticked only with proof.
6. Move a story or an epic to `<waiting>`, the column named Waiting on me by default, when it needs the owner's decision or acceptance. Show what is done, and ask the owner in chat whether you can move it to Done. After the owner's yes, move it yourself, and tick each criterion that the evidence proves. Never move a story or an epic to Done without that yes, and never ask the owner to move or edit a card: you run the board.
7. Write cards, tasks and decision records with the `backlog` command only. Never edit the card, task or record files.
8. Put task IDs in commit messages. Never quote a task ID in anything that the owner reads: docs, figures, keys or chat. Name the item in plain words.
9. Commit your own board writes with your work, on your branch. When the board is in a separate repository, commit there too, at once: stage only the card and decision files that you changed, with a `board:` message. Never stage another session's files.

## With no board

When the settings give `board: none`, write no card, claim, label or record, and skip each step of another skill that names one. The rest of each skill still holds. The plan doc, when there is one, holds the stories and the work items. Keep the rest of what a work item would hold, which is the state, the evidence and the next step, in the handoff. Keep each decision and each shortcut in the doc or the code that it belongs to. Ask the owner in chat to accept a story.

## Done when

Each record that your step touched is on the board or in the project, linked from its card, and committed.
