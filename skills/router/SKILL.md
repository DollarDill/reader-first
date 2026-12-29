---
name: router
description: Map the whole loop from an idea to its lesson, with one skill for each step and the owner's calls marked. Use it when work runs over several steps, or when it is not clear which step or skill comes next.
---

# Route the work through the loop

The route table sends one step to one skill, and the start hook loads it in every session once `setup` has run. This skill is the map around it: the path, where the owner decides, and what to do when a phase ends. Each part takes the best fit, all credited. The sizing of a request comes from [beads-superpowers](https://github.com/DollarDill/beads-superpowers). The path and the five questions at a boundary come from Matt Pocock's ask-matt ([mattpocock/skills](https://github.com/mattpocock/skills/tree/6634aff3416b/skills/engineering/ask-matt) at commit `6634aff3416b`, MIT).

Who starts it: the agent.

## 1 Size the request

Read [route-table.md](references/route-table.md), unless the start hook already loaded it. Size the request as it says. Only larger work goes on to the path. When the work grows past its size, take it through `scope-gate` first, then size it again.

## 2 Follow the path

Enter at the step that the work is at, not always at the first. Skip a step only when its output exists already, and say which one you skipped.

| Step | Skill | What it leaves | The owner's call |
|---|---|---|---|
| Orient | `session-start` | Where the work stands, and the next work item | None |
| Research what is not known | `research-sources` | Findings with their sources | None |
| Define the problem and the stories | `writing-standard` | The epic's doc | Agree the problem, before any option |
| Design and decide | `writing-standard` | A decision doc or a design document | Choose, one decision at a time |
| Test it hard | `stress-test` | Each branch answered in the doc | Start it, and answer each branch |
| Plan the build | `planning` | A plan led by figures, then work items | Approve the order, then each story figure |
| Build | `building` | Tested, reviewed work items | None: the owner watches the story move |
| Deliver | `delivering` | A merge doc, proven done | Accept the story, and say yes to its merge |
| Learn | `learning` | An outcome review, and the retro's learnings | Go or no-go, then apply or skip each learning |

These run in every step:

- `tracking`: the board shows the state of the work, and a story or an epic goes to Done once the owner says yes.
- `scope-gate`: a new idea stops at the gate. The owner's call is the trade.
- `memory`: a lesson is kept when it is learned.
- `handoff`: a session that stops leaves its state.

`setup` runs once, before all of these, and again when the owner wants another board, way to merge or folder.

The two document skills route their own phases. Load `choose-doc-type`, `draw-figure`, `write-doc`, `review-doc`, `publish-doc`, `find-facts` and `check-facts` only when their router or another skill's step sends you, or when the user names the phase.

Bring the owner only the calls in this table and those that a loaded skill names, such as a security fault at the scope gate. Bring them one at a time, each with its context and a recommendation. An approval of one step is not an approval of the next.

## 3 Join the path from the side

| What turned up | Join at |
|---|---|
| Something is broken | Build: `building` finds the cause first. If the fix changes an agreed design, go back to Design and decide |
| A new idea during the work | `scope-gate`, then the step that its exit names |
| A queue of bugs or requests that came in raw | Check that each one is real. A bug joins at Build, and each request goes through `scope-gate` |
| An effort too large or too unclear to plan | Research and Define: cut it into epics, each with one outcome, and plan only the first |
| A session that went wrong | Learn |
| A doc or a research question on its own | Its one skill, then stop. It needs no plan and no story |

## 4 When a phase ends

Decide only at the end of a phase, never in the middle of one. Ask in this order, and take the first yes.

1. **Continue**: does the next phase need this session's own reasoning, or is there enough context left for it? Stay.
2. **Clear**: does nothing here matter to what comes next, and is the state on the board? The owner clears the session.
3. **Hand off**: has a story ended, or does the work move to a new session, folder or tool? Load `handoff`.
4. **Subagent**: is the next task small, clear and able to run with nobody watching, such as a fresh review? Send it to a subagent. Research, and work that the owner watches, stay in the session.
5. **Compact**: otherwise, compact the session with one line on what comes next, so that the summary keeps it.

Only the owner can clear or compact a session. Recommend it in one line, and say what is saved first.

## Done when

The work is at a named step, its one skill is loaded, and the owner has been asked only for the calls that the table or a loaded skill names.
