reader-first: which skill each step of the work goes to.

Size the request first:

- A quick question: answer it. Load no skill.
- A small change, in one file, with one obvious fix and one obvious check: do it, run the check and show the result. Load no skill for it. When in doubt, treat it as larger work.
- Larger work: find its step below, and load that one skill. For work that runs over several steps, read the `router` skill first, the map of the whole loop.

| When the work is | Load | Who starts it |
|---|---|---|
| Starting or resuming work on a project | `session-start` | Agent |
| Finding facts from sources, or checking that a doc is still right | `research-sources` | Agent |
| Writing, editing or reviewing a doc or a figure: a problem, a decision, a design | `writing-standard` | Agent |
| Testing a design, plan or decision hard, before the owner decides | `stress-test` | Owner |
| Ordering an epic's build, or breaking a story into work items | `planning` | Agent |
| Writing or fixing code, or finding why something is broken | `building` | Agent |
| Handing a built story to the owner, or merging it after the owner's yes | `delivering` | Agent |
| Reviewing an epic's outcome, a retro, or a session that went wrong | `learning` | Agent |
| Writing a card, work item, shortcut or decision on the board | `tracking` | Agent |
| A new idea during the work, or work that grew | `scope-gate` | Agent |
| Keeping or sweeping the agents' notes and lessons | `memory` | Agent |
| Stopping at a clean point, or low on context | `handoff` | Agent |
| Changing the board, merging or folders | `setup` | Owner |

- Load a skill when its row fits the work. That a skill might fit is not a reason to load it.
- A skill that the owner starts waits for the owner: offer it in one line, and load it only after the owner asks or says yes.
- `writing-standard` and `research-sources` send you on to their own phases: `choose-doc-type`, `draw-figure`, `write-doc`, `review-doc`, `publish-doc`, `find-facts` and `check-facts`. Load a phase directly only when the user names it, or another skill's step does.
