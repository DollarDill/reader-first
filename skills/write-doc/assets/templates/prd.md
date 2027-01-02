<!-- Plan (delete this comment before review):

1. Reader: <who reads this, and what they know before they read it>
2. Need: As a <reader>, I need to <action>, so that <goal>.
3. Type: Product requirements document (PRD)
4. Scope: <what the document covers, and what a reader can expect but will not find>
5. Main point: <the goal, its success measure and the target release>
6. Level: <project, epic, story, work item or step>
-->

# <Subject>: PRD

Follow [section 9.5 of the standard](../../references/types/prd.md#95-prd) for this type.

Project: <name> | Owner: <name> | Date: <YYYY-MM-DD> | Review by: <YYYY-MM-DD> | Status: DRAFT | Reader: the product team

<The goal, its success measure and the target release.>

Contents:

- [1 Problem](#1-problem)
- [2 Context and scope](#2-context-and-scope)
- [3 Goals and non-goals](#3-goals-and-non-goals)
- [4 User stories](#4-user-stories)
- [5 Requirements](#5-requirements)
- [6 Release plan](#6-release-plan)
- [7 Questions](#7-questions)
- [Appendix](#appendix)
- [References](#references)

<!-- Waits on: nothing. Write it first, and agree it with the product team. -->
## 1 Problem
> [!IMPORTANT]
> <The section's takeaway, in one or two sentences.>

<Who has the problem, the evidence that it is real, and why now. If a decision doc already makes the case, state the problem in 1 or 2 sentences and link the decision doc.>

<!-- Waits on: the team's agreement on 1 Problem. -->
## 2 Context and scope
> [!IMPORTANT]
> <The section's takeaway, in one or two sentences.>

<The products and tools that other teams already run for the same users, and what this product does with each. Then what is in scope, and what is out.>

<!-- Waits on: the scope in 2. -->
## 3 Goals and non-goals
> [!IMPORTANT]
> <The section's takeaway, in one or two sentences.>

<Each business objective, stated as the result that its users get rather than the feature, with its metric and its target. If a metric has no baseline yet, give the date when its target will be set. Then each reasonable goal that the product chooses not to meet, and why.>

<!-- Waits on: the goals in 3. -->
## 4 User stories
> [!IMPORTANT]
> <The section's takeaway, in one or two sentences.>

Figure 1: <The user flow for the main path.>

- <A one-line note on the figure, as a bullet. Never a sentence inside the figure.>

| # | When | I want | So that | Measure |
|---|---|---|---|---|
| S1 | <the situation> | <the capability, or: I do not have X, so I cannot Y> | <the outcome> | <the measure that shows this story succeeded, and a link to its tracker item> |

<!-- Waits on: each story in 4, one at a time. -->
## 5 Requirements
> [!IMPORTANT]
> <The section's takeaway, in one or two sentences.>

Figure 2: <The wireframe for the main screen, linked to its source file.>

<Links to any further wireframes. Then the table of what the product must do, not how, including the bars that release must meet, such as performance, reliability or data handling.>

| Requirement | What the product must do | Acceptance test |
|---|---|---|
| `R-01` | <What it must do> | <The test that anyone can run before release> |

<!-- Waits on: the requirements in 5. -->
## 6 Release plan
> [!IMPORTANT]
> <The section's takeaway, in one or two sentences.>

| Phase | Date | Exit test |
|---|---|---|
| <Phase name> | <YYYY-MM-DD> | <What it must pass before the next phase starts> |

<!-- Waits on: the problem. List the questions once the problem is agreed, then settle them one at a time. -->
## 7 Questions
> [!IMPORTANT]
> <The section's takeaway, in one or two sentences.>

| Question | Owner |
|---|---|
| <What the team must still decide, research or test. An assumption that the team has not tested is a question.> | <Owner> |

## Appendix

<Optional. Evidence and lookup tables that the goals and stories do not need. Delete the Appendix if it holds nothing. Keep the PRD itself to 750 words before the Appendix, and link the detail instead of inlining it.>

## References

| # | Source | Publisher | Version |
|---|---|---|---|
| 1 | [PRD](../../references/types/prd.md#95-prd) | This repository | Branch `main` |
