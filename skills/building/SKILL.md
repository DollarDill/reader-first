---
name: building
description: Build a claimed work item test first in its own worktree, with the smallest complete change, two fresh reviews and fresh evidence before done. Use it to write or fix code, to debug a failure, or to get a change reviewed.
---

# Build a work item

Who starts it: the agent.

Each build job takes the best fit from three sources, all credited: Matt Pocock's tdd, diagnosing-bugs and code-review skills ([mattpocock/skills](https://github.com/mattpocock/skills/tree/6634aff3416b/skills/engineering) at commit `6634aff3416b`, MIT), Ponytail's worktree step, smallest complete change and shortcut comment ([DietrichGebert/ponytail](https://github.com/DietrichGebert/ponytail/tree/c01848810e99/skills) at commit `c01848810e99`, MIT), and the proof before done of [beads-superpowers](https://github.com/DollarDill/beads-superpowers).

## Load

- The security floor: [safety.md](../writing-standard/references/safety.md)
- The settings: in the project's folder, run `python3 -I <the writing-standard skill's folder>/scripts/settings.py`, unless this conversation holds its output for the folder that you work in. Put its values in place of names such as `<board>` below, each path in double quotes.
- The owner's board rules: the `tracking` skill. If your harness cannot load a skill from a skill, read `../tracking/SKILL.md`, relative to this skill's folder.

## 1 Claim and set up

1. Work in its own worktree: `python3 <this skill>/scripts/worktree.py <branch>`. It reuses the worktree that you are in, or makes `.worktrees/<branch>` with plain git. Work at the path that it prints last. Only a merge reaches the main branch, so each claim, note and doc goes on this branch too.
2. Claim the work item where the `tracking` skill says that work items live: with `BACKLOG_CWD=<that path>`, or with `BACKLOG_CWD=<board>` when they are on a separate board. Record its plan on it: the files, the interfaces and the test, as the `tracking` skill sets.

## 2 Make the smallest complete change

Before you write, list every place that the change must reach: callers, tests, fixtures, configuration and exports. Then take the first option that fully works:

1. Skip what nobody asked for, and name it in one line. When it is worth keeping, take it through the `scope-gate` skill.
2. Use what the codebase already has, the way the code around it does.
3. Use the standard library or the platform, unless the project has its own.
4. Use an installed dependency. Never add one for a few lines.
5. Otherwise, write the minimum code that works.

Finish every part that the change needs, the callers, tests and fixtures that it breaks included. Never cut validation at a trust boundary, error handling that prevents data loss, security, or anything that the owner asked for.

## 3 Test first, at the agreed seams

- Test only at the seams that the story's figure names, which the owner approved. A seam is the public boundary where a test watches behavior without reaching inside.
- Red before green: run the failing test before the first edit to the code under test, then write only enough code to pass it. One seam, one test, one minimal change for each cycle.
- Avoid the four ways a test lies. Implementation-coupled: it breaks on a refactor that keeps the behavior. Tautological: it computes the expected value the way the code does. Mock drift: a mock does what the real dependency never would. Horizontal slicing: all tests come before any code.

## 4 Debug a failure

1. Build a feedback loop first: one command, already run, that goes red on this bug and drives the real code path. Make it fast and deterministic. Do not form a theory before the loop exists.
2. Reproduce the user's own symptom, then minimize: cut inputs and steps one at a time, until each part left is needed for the failure.
3. Write 3 to 5 ranked hypotheses, each with the prediction that would prove it wrong. Test them one change at a time, with debug logs tagged by one prefix.
4. Write the regression test at a seam that holds the real bug pattern, watch it fail, then fix the root cause once in the shared code.
5. Remove the tagged logs, and name the cause in the commit message.

Redact each secret in what you show. Write `<REDACTED>` in its place.

## 5 Record each shortcut

A shortcut with a known limit gets a comment in this form: `shortcut: <the limit>, <when to upgrade> (<debt task ID>)`. Create its debt task as the `tracking` skill sets, naming the comment's file. Then run `python3 <this skill>/scripts/shortcuts.py <repository> --project <the folder where work items live>`, which is your worktree, or `<board>` when they are on a separate board. Fix each fault that it names. With no board, leave the task ID out of the comment, and run it with `--no-board` in place of `--project`.

## 6 Get two fresh reviews

Start two fresh reviewer subagents at once, each with a new context: one on the Standards axis, one on the Spec axis.

- Standards: does the diff follow the repository's written standards? Add this list, in order: a bug or an edge case missed, a risk to security or data, a fault at scale, risky logic with no test, a large slowdown, and code that need not exist. A smell is a judgment call. A written standard wins over the list.
- Spec: what did the work item or the story ask for that is missing, what does the diff add that nobody asked for, and what looks wrong?

Show the two reports side by side. Do not merge or rerank them: a change can pass one axis and fail the other. Fix or answer each finding, and record the answer.

## 7 Prove it done

```
NO COMPLETION CLAIMS WITHOUT FRESH VERIFICATION EVIDENCE
```

1. Name the command that proves the claim. Run it in full, now. Read its whole output and its exit code.
2. Claim only what the output shows, and put the evidence in the work item's notes.
3. Say what was traded away to get there, such as an edge case left unhandled, in the same breath as the evidence.
4. Close the work item, as the `tracking` skill sets. Never close a story here: the `delivering` skill asks the owner first.
5. If the proof cannot run, record that in the work item's notes with the command that would prove it, and leave the item open.

## Done when

The work item's test passes in a full run, both reviews are answered, each shortcut names its debt task, and the work item is closed with its evidence. With no board, each shortcut names its limit, and the evidence is in the handoff.
