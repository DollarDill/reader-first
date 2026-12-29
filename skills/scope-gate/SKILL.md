---
name: scope-gate
description: Run the owner's scope gate on a new idea, log its exit, and bring the owner only a trade. Use it when an idea or an extra request turns up during work, or the work turns out bigger than planned.
---

# Hold scope with the owner's gate

Who starts it: the agent.

Scope creep is change that nobody recorded. Every new idea goes through the gate and leaves as one row in the scope log. The check of past calls, by meaning, comes from Matt Pocock's triage ([mattpocock/skills](https://github.com/mattpocock/skills/blob/6634aff3416b/skills/engineering/triage/OUT-OF-SCOPE.md) at commit `6634aff3416b`, MIT).

## Load

- The security floor: [safety.md](../writing-standard/references/safety.md)
- The settings: in the project's folder, run `python3 -I <the writing-standard skill's folder>/scripts/settings.py`, unless this conversation holds its output for the folder that you work in. Put its values in place of names such as `<board>` below, each path in double quotes.
- The owner's board rules: the `tracking` skill. If your harness cannot load a skill from a skill, read `../tracking/SKILL.md`, relative to this skill's folder.

## What goes through the gate

| Goes through | Does not |
|---|---|
| An idea of your own: an extra, or polish past the acceptance criteria | The callers, tests and docs that the agreed change needs |
| The owner's own idea for this project, for the work in hand or beyond it | The owner's request for work in another project |
| Work that turned out bigger than planned | A question about unclear criteria, which is not a new idea: ask it on the work item |

Stop when an idea turns up, and build none of it until it has its exit. Then go on with the agreed work.

## Run the gate

Read the epic's doc: its out-of-scope list, its outcome and its scope log. Ask the three questions in order, and stop at the first exit.

1. Is it already out of scope? Compare it with the out-of-scope list and each past No in the log, by meaning and not by its words.
   - Your own idea, or work that grew: it exits **No**.
   - The owner's idea: log it as `Waits on you: does the past call still hold?`. Show the past call and its reason, and ask whether the call still holds. If it holds, it exits No. If it does not, change the list with the owner's yes, and go on to question 2.
2. Does it serve this step's outcome? If it does not, it exits **Later**. Write a card for it under the step that it belongs to, as the `tracking` skill sets: `BACKLOG_CWD=<board> backlog task create "<title>" --project . --type story -p <the step's epic> -m "<milestone>" --label <project label>`. It is never a draft, which would sit in the owner's inbox. With no board, the row in the scope log is enough.
3. What size is it, and what is the trade? Size it in days. Name the agreed work of equal size that comes out for it, or how far the date or the cost moves. Then bring the trade to the owner.

- A security fault, or a risk of lost data, always comes to the owner. Log it as `Waits on you: <the risk>`, and say what it risks. It never leaves as No or Later unseen.
- When you cannot tell which exit fits, take the one that adds no work, and say in Why what you were unsure of. The owner sees it in the log.

## Bring the trade to the owner

1. Log the idea first, with the exit `Waits on you: <the trade>`, so that a session that stops early does not lose it.
2. Ask one question, with the context before it: the idea, the outcome that it serves, its size, and what comes out or what moves. Recommend one answer.
3. Only the owner adds work, and only by a trade:

   | The owner says | Exit | Then |
   |---|---|---|
   | No | Later | Write its card, as in question 2 |
   | Swap | Swap | Move the work that comes out to a later step, and add the idea to its story |
   | Move the date or the cost | Re-plan | Update the plan, and add the idea to its story |

4. When the owner answers, replace the `Waits on you` row's exit with the answer. One idea keeps one row.
5. Silence is not a yes. Go on with the agreed work while the question waits.

## Write the scope log

The log is a table in the epic's doc. If the doc has none, add it under `### Scope log` in its Appendix. If the work has no epic doc, write the row in the work item's notes, or in the handoff when there is no board, and tell the owner that the epic has no doc.

`| Date | Idea | Exit | Why |`

| Exit | Write it as |
|---|---|
| Not answered yet | `Waits on you: <the trade or the question>` |
| No | `No` |
| Later | `Later: <the step that it waits for>` |
| Swap | `Swap: <what> comes out. Your yes: <YYYY-MM-DD>` |
| Re-plan | `Re-plan: <the date or the cost> moves <from what, to what>. Your yes: <YYYY-MM-DD>` |

- Give each row its reason in Why, so that the next session does not ask again. "Too busy" is a Later, not a No.
- Write the owner's yes only when the owner gave it, to that trade. Never fill in a yes for an older row: ask.
- Name each idea and step in plain words, never by a task ID.
- Run `python3 <this skill>/scripts/scope_log.py <the epic's doc>`, and fix each fault in the rows that you wrote. Commit the doc with your work.

At the end, tell the owner in one line which ideas went to No and Later, so that a wrong exit is easy to see.

## Done when

Each idea has its row, each later idea has its card, the check names no fault in your rows, and no work was added without the owner's yes.
