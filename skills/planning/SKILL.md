---
name: planning
description: Plan an agreed epic's build as a plan led by figures that the owner approves, then break each story into work items. Use it when the next slice of work must be chosen, or a story must be broken down before building.
---

# Plan the build

Who starts it: the agent.

The owner approves the order of the build from its figures. The detail of each work item stays with the agent, on the board. Each planning job takes the best fit from three sources: weekly planning from a delivery method that starts at the customer's problem, Matt Pocock's to-tickets and beads-superpowers' writing-plans.

## Load

- The security floor: [safety.md](../writing-standard/references/safety.md)
- The settings: in the project's folder, run `python3 -I <the writing-standard skill's folder>/scripts/settings.py`, unless this conversation holds its output for the folder that you work in. Put its values in place of names such as `<board>` below, each path in double quotes.
- The owner's board rules: the `tracking` skill. If your harness cannot load a skill from a skill, read `../tracking/SKILL.md`, relative to this skill's folder.

## Steps

1. Choose the next slice: read the backlog of stories, the project's Tech debt epic and the capacity that the owner has given. `BACKLOG_CWD=<board> backlog task flow --json -m "<milestone>"` lists what can start now.
2. Cut the work into thin slices, each through every layer, so that each slice works on its own when it is done. Do a wide refactor in expand, migrate and contract steps.
3. Name each slice's blockers. A slice that waits on another names it.
4. Work in a worktree, as the first step of the `building` skill sets: `python3 <the building skill's folder>/scripts/worktree.py <branch>`. The plan and each card in this project go on that branch. Write the plan with the `writing-standard` skill, as a new document of the plan type, from its template `plan.md`. It opens with a roadmap timeline and a dependency graph. Draw a scenario figure only for a complex story, whose parts work together in a complex way, and mark what is new and each seam under test. A simple story carries numbered steps on its card.
5. Map each acceptance criterion of each story to a slice or a work item. Add one for any criterion that has none.
6. Offer the `stress-test` skill on the plan before the owner approves it.
7. Open the plan for the owner at Figure 1. Your reply asks one question, the order, and recommends an answer with its reason, such as "I recommend this order, as each slice works on its own". Keep every other question in the plan until the order is answered. Then ask for each story figure, one at a time, with the figure and its context in the doc before each question. Record each answer in the plan's Decision section, and as a decision record, as the `tracking` skill sets.
8. Only after the owner approves, put the stories on the board under their epic, with their acceptance criteria and blockers (`--dep`).
9. When a story starts, break it into work items, where the `tracking` skill says that they live: each one or two days of work, sized to its own test and worth its own review. Give each its reason, its check and its blockers, and name its story. Keep file paths out of a work item until the worker claims it, then record them in its plan, as Backlog.md's guide asks. With no board, the plan doc holds the stories and the work items, in place of steps 8 and 9's cards.

## Done when

The owner has approved the order and each story figure, the stories are on the board with their blockers, and each acceptance criterion maps to a slice or a work item.
