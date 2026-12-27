<!-- Plan (delete this comment before review):

1. Reader: the reviewer who approves the merge
2. Need: As the reviewer, I need to see what changed, the proof and the risk, so that I can approve the merge.
3. Type: Merge doc
4. Scope: <the change and its branch>
5. Main point: <what changed for the user, and the one thing that makes the merge safe or risky>
6. Level: <project, epic, story, work item or step>
-->

# <Subject>: Merge doc

Follow [section 9.11 of the standard](../../references/types/merge-doc.md#911-merge-doc) for this type.

Owner: <name> | Written: <YYYY-MM-DD>, branch `<branch>` at `<commit>`, into `<main branch>` | Status: IN REVIEW | Reader: the reviewer who approves the merge

<What changed for the user, and the one thing that makes the merge safe or risky, in plain words.>

Contents:

- [1 What changed](#1-what-changed)
- [2 Evidence, before and after](#2-evidence-before-and-after)
- [3 Merge danger](#3-merge-danger)
- [4 Ready to merge](#4-ready-to-merge)
- [5 Decision](#5-decision)
- [Appendix](#appendix)
- [References](#references)

## 1 What changed
> [!IMPORTANT]
> <What the change does for the user, in one or two sentences.>

### Figure 1: <What the change does. For a small change, use a short diff in a code block instead.>

- <A one-line note on the figure, as a bullet.>

## 2 Evidence, before and after
> [!IMPORTANT]
> <What the evidence shows, in one sentence.>

| | Run | Result |
|---|---|---|
| Before | `<the command>`, at `<the commit before the change>` | <The failing test or the output, quoted short> |
| After | `<the command>`, at `<the branch's commit>` | <The passing test or the output, quoted short> |

## 3 Merge danger
> [!IMPORTANT]
> <The risk of this merge, in one sentence.>

- Door: <one-way or two-way>. <How the change is undone.>
- Reach: <what it can break, such as callers, data or nothing else>.

## 4 Ready to merge
> [!IMPORTANT]
> <What is proven, and what is still open.>

<!-- Use your team's definition of done when it has one. Otherwise keep these. -->
- [ ] Each acceptance criterion is met. Evidence: <the test or the run>
- [ ] The tests pass. Evidence: <the command and its result>
- [ ] The docs that the change touches are current. Evidence: <each doc, or why none needs a change>
- [ ] Someone other than the author reviewed it. Evidence: <the review, linked>

## 5 Decision
> [!IMPORTANT]
> <What needs approval, and from whom.>

- PROPOSED: merge `<branch>` into `<main branch>`. <The approver, by role> approves.
- Questions for the reviewer: <each choice that they must make, or none>.

## Appendix

<Each review finding and its answer, or longer test output. Delete the Appendix if it holds nothing.>

## References

| # | Source | Publisher | Version |
|---|---|---|---|
| 1 | [Merge doc](../../references/types/merge-doc.md#911-merge-doc) | This repository | Branch `main` |
