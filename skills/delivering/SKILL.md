---
name: delivering
description: Deliver a built story to the owner, proven done against the owner's definition of done, in a merge doc that fresh reviewers check in rounds. Use it when a story's work items are closed, to write its merge doc or pull request, or to merge after the owner's yes.
---

# Deliver a story

Who starts it: the agent. The merge waits for the owner's yes.

The owner accepts each story from its merge doc, and only then does the branch merge. Each delivery job takes the best fit, all credited: the owner's own rules for done. Matt Pocock's pull request body ([mattpocock/skills](https://github.com/mattpocock/skills/blob/6634aff3416b/skills/engineering/pr/SKILL.md) at commit `6634aff3416b`, MIT). Ponytail's review rounds until clean ([DietrichGebert/ponytail](https://github.com/DietrichGebert/ponytail/blob/c01848810e99/skills/ponytail-task-to-pr/SKILL.md) at commit `c01848810e99`, MIT). The docs audit and the branch finish of [beads-superpowers](https://github.com/DollarDill/beads-superpowers).

## Load

- The security floor: [safety.md](../writing-standard/references/safety.md)
- The settings: in the project's folder, run `python3 -I <the writing-standard skill's folder>/scripts/settings.py`, unless this conversation holds its output for the folder that you work in. Put its values in place of names such as `<board>` below, each path in double quotes.
- The owner's board rules: the `tracking` skill. If your harness cannot load a skill from a skill, read `../tracking/SKILL.md`, relative to this skill's folder.

## 1 Start from a built story

1. Find the story's work items, as step 4 of the `session-start` skill shows. With no board, the plan doc or the handoff lists them. Each must be closed with its evidence, as the `building` skill sets. An open one goes back to building.
2. Run every test suite of the repository in full, now. Read the whole output and the exit code. A red suite stops the delivery.

## 2 Update the knowledge base

1. Run `python3 <this skill>/scripts/docs_touched.py <repository> --base <main branch>`. It lists each doc that names a changed file, and each changed file that no doc names.
2. Read each doc marked "to check", and update each one that is out of date: a path, a count, a table row, a command or an example. A dated record, such as a past plan, a decision doc or a handoff, keeps its history and needs no update.
3. For each changed file that no doc names, decide whether a user needs a line about it: a new command, skill, setting or file format does.
4. Ask the owner before you remove a section, or rewrite a doc's argument. Commit the doc updates on the branch, and list each doc and its state for the merge doc.

## 3 Write the merge doc

1. Write it with the `writing-standard` skill, as a new document of the merge doc type, from its template `merge-doc.md`. Save it as `<papers>/merge/<YYYY-MM-DD>-<topic>.md` on the branch.
2. What changed: the smallest figure that makes the point. Keep only the parts that the owner needs.
3. Evidence: the failing run from the work item's notes as before, and the same command run now as after.
4. Merge danger: the door and the reach of the whole change. List each change with its door and reach: `git diff --stat <main branch>...HEAD` shows them.
5. Definition of done: the settings list the rules for done. In the template's Definition of done or Ready to merge section, write one checkbox for each rule, in its own words, in place of the template's own list. Tick it only with its evidence, a link or a command: `- [x] <the rule>. Evidence: <the proof>`. A rule marked "(can wait)" can wait on the owner instead: `- [ ] <the rule>. Waits on you: <what the owner does>`. A rule that this project cannot meet, such as a real environment for a library that nothing runs yet, stays unticked with its reason: `- [ ] <the rule>. Does not apply: <the reason>`, in three words or more. Never use it for work that is not done, and never tick such a rule on thin evidence.
6. Commit the merge doc on the branch. If `git check-ignore <merge doc>` prints it, git ignores the folder, and the merge would lose the doc with the worktree: ask the owner whether to keep merge docs in git, or save it in `<project>/<papers>/merge/` instead.

## 4 Review in rounds until clean

Keep a round counter, from 1, and a list of the findings that you rejected, each with its reason.

1. Start one fresh reviewer each round: a new subagent with its own context, not a fork. If your harness has no subagents, review the diff yourself, and write in the round that it was not independent.
2. Brief it with the branch's diff (`git diff <main branch>...HEAD`), the story's acceptance criteria, the merge doc, and the rejected list. It reviews on the `building` skill's two axes, Standards and Spec, and checks that each item's evidence in the merge doc is true. It appends its round to the merge doc's Appendix under `### Round <N>`, one line for each finding: `- R<N>.<k> <Must fix|Should fix|Nice to have>: <finding, with its case>.` A round with nothing to report says `No findings.`. It changes nothing else.
3. Judge each finding. A real one gets fixed, whatever its group: run the tests, commit, and answer `` Answer: Fixed in `<commit>`: <what changed>. `` A wrong one, or one that the story or the owner already decided, gets `Answer: Rejected: <the reason, with a case from the code>.` and joins the rejected list. A finding is not right just for being written down: judge each one on its case.
4. Stop when a round has no findings. After round 10 with findings left, write `Stopped at round 10: <what is left>` in the Appendix, and tell the owner.
5. Fill the merge doc's Review rounds table, when its template has one.

## 5 Pass the done gate, then hand the story to the owner

1. Run `python3 <this skill>/scripts/done_gate.py <merge doc>`. Fix each fault that it names, and run it again until it passes. The story moves only after the gate passes.
2. Move the story with `BACKLOG_CWD=<board> backlog task edit <story> --project . -s "<waiting>" --add-ref <merge doc>`, as the `tracking` skill sets for the owner's board. Give the merge doc's path from the board, which goes through the branch's worktree: `<path from the board>/<papers>/merge/<file>`. The main checkout holds the merge doc only after the merge. When the board is in this project, the merge carries the card and the merge doc together, so give `<papers>/merge/<file>`. Leave the story's acceptance criteria unticked for now. Never move a story to Done before the owner's yes.
3. Commit only the card file, as the `tracking` skill's rule 9 sets.
4. Open the merge doc for the owner at its first line, with the command `<open>`, or give its absolute path when the settings name none. Say in one or two lines what changed and what the merge risks. Name each rule that does not apply, with its reason, as the owner can refuse it. Then ask one question: can you merge it, and move the story to Done? With `merge: pull-request`, ask whether you can push the branch and open the pull request.

## 6 Merge only after the owner's yes

Merge only after the owner's yes: an answer in the owner's own words, to this merge doc. A merge doc that only sits in `<waiting>` is not a yes.

The settings say how the work merges. With `merge: local`, follow the steps below. With `merge: pull-request`, take step 1, then follow [A pull request](#a-pull-request) in place of the rest. An owner who asks for the other way for one story gets it.

When the board is in this project, the story's card goes to Done on the branch, as only a merge reaches the main branch. After step 1 and the owner's yes to both, run `git merge <main branch>` on the branch, and run every suite. If one goes red, stop and tell the owner. If all pass, close the card as step 6 says, on the branch and before the merge, so that the merge carries it. Then skip steps 4 and 6.

1. Record the owner's yes and its date in the merge doc's Decision section, and commit it on the branch. The merge then carries it, as only a merge reaches the main branch.
2. In the main checkout, make sure that `git branch --show-current` prints the main branch, and stop if it does not: another session moved it. Then run `git merge --no-ff <branch>`, and run every suite again on the result. If a suite goes red, stop and tell the owner. The merge is local, so nothing is lost.
3. Never push, and never use `--force`. Pushing waits on the owner.
4. After the merge, point the story card at the main checkout's copy: `--remove-ref` the worktree path, and `--add-ref` the path that the settings give when you run them in the main checkout. Commit only the card file.
5. Remove the branch's worktree with `git worktree remove <path>`, then `git branch -d <branch>`. If git refuses to remove the worktree, it holds changes: show them to the owner and ask. If git says that the branch is not fully merged, it can be comparing with a host that nothing was pushed to: when `git merge-base --is-ancestor <branch> <main branch>` passes, run `git branch --unset-upstream <branch>`, then `git branch -d <branch>` again. Otherwise the host squashed a pull request: make sure that the main branch holds each change, then ask the owner before `git branch -D <branch>`.
6. After the owner's yes and the merge, close the story yourself: `BACKLOG_CWD=<board> backlog task edit <story> --project . -s Done`, with `--check-ac <number>` for each criterion that the merge doc proves. If the owner's yes covers the merge alone, ask about the story, and leave it in `<waiting>` until the answer.

### A pull request

The owner merges a pull request, on the code host. The merge doc is its body, and its Appendix still holds each round, for the done gate. A push and a pull request publish the work, so the security floor's publish rule holds.

1. In section 5, ask for the push in place of the merge: name the remote and the repository. The push waits on the owner's yes to that target.
2. Prepare the body with the `publish-doc` skill, which replaces each local link.
3. Run `git push -u <remote> <branch>`, and never use `--force`.
4. Run `gh pr create --title "<what changed for the customer>" --body-file <the prepared body>`. Add its address to the story's card with `--add-ref`. Post each review round as one review on it, and each answer as a reply, as Ponytail's task-to-pull-request skill does.
5. Ask the owner to accept the story and merge the pull request. When the board is in this project, wait for that yes, close the card on the branch, push again, and only then ask the owner to merge.
6. When the owner says that it is merged, make sure with `gh pr view <number> --json state`. In the main checkout, on the main branch, run `git pull --ff-only`, and run every suite. If one goes red, tell the owner.
7. Remove the worktree with `git worktree remove <path>`, then its branch, as step 5 above says.
8. On a separate board, link the main checkout's copy of the merge doc, as step 4 above says. A merged pull request is not a yes to the story: when the owner has not accepted it, ask, and leave it in `<waiting>` until the answer. After the yes, close it: `BACKLOG_CWD=<board> backlog task edit <story> --project . -s Done`, with `--check-ac <number>` for each criterion that the merge doc proves.

## Done when

The done gate passes on the merge doc, the last review round found nothing, each stale doc is updated, and the story, if there is a board, is in `<waiting>` with the merge doc linked. After the owner's yes, the branch is merged locally and nothing is pushed, or the owner has merged its pull request and the story is closed.
