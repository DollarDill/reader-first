<!-- Plan (delete this comment before review):

1. Reader: <who reads this, and what they know before they read it>
2. Need: As a <reader>, I need to <action>, so that <goal>.
3. Type: Business requirements document (BRD)
4. Scope: <what the document covers, and what a reader can expect but will not find>
5. Main point: <the business need, and the objective that it serves>
6. Level: <project, epic, story, work item or step>
-->

# <Subject>: BRD

Follow [section 9.6 of the standard](../../references/types/brd.md#96-brd) for this type.

Project: <name> | Owner: <name> | Date: <YYYY-MM-DD> | Review by: <YYYY-MM-DD> | Status: DRAFT | Reader: the business sponsor

<The business need, and the objective that it serves.>

Contents:

- [1 Purpose](#1-purpose)
- [2 Scope](#2-scope)
- [3 Context](#3-context)
- [4 Stakeholders](#4-stakeholders)
- [5 Processes](#5-processes)
- [6 Rules and constraints](#6-rules-and-constraints)
- [7 Operations](#7-operations)
- [Appendix](#appendix)
- [References](#references)

<!-- Waits on: nothing. Write it first, and agree it with the business sponsor. -->
## 1 Purpose
> [!IMPORTANT]
> <The section's takeaway, in one or two sentences.>

<Why the business makes the change, and the objectives that it serves.>

<!-- Waits on: the sponsor's agreement on 1 Purpose. -->
## 2 Scope
> [!IMPORTANT]
> <The section's takeaway, in one or two sentences.>

<The business activities in scope, and what is outside.>

<!-- Waits on: the scope in 2. -->
## 3 Context
> [!IMPORTANT]
> <The section's takeaway, in one or two sentences.>

Figure 1: <A context diagram showing the divisions and the external parties, and how they connect.>

- <A one-line note on the figure, as a bullet. Never a sentence inside the figure.>

<!-- Waits on: the scope in 2. -->
## 4 Stakeholders
> [!IMPORTANT]
> <The section's takeaway, in one or two sentences.>

| Stakeholder group | Influence on the change |
|---|---|
| <Group> | <Influence> |

<!-- Waits on: the stakeholders' agreement on each process, one at a time. -->
## 5 Processes
> [!IMPORTANT]
> <The section's takeaway, in one or two sentences.>

Figure 2: <The swimlane flowchart for the first business process, `BP-01`.>

- <A one-line note on the figure, as a bullet. Never a sentence inside the figure.>

<Add one more figure, numbered in order, for each further business process.>

| Code | Process |
|---|---|
| `BP-01` | <Name the process> |

<!-- Waits on: the processes in 5. -->
## 6 Rules and constraints
> [!IMPORTANT]
> <The section's takeaway, in one or two sentences.>

| Code | Rule | Used by |
|---|---|---|
| `BR-01` | <State the rule> | <Link to the process that uses it> |

<!-- Waits on: the processes in 5. -->
## 7 Operations
> [!IMPORTANT]
> <The section's takeaway, in one or two sentences.>

<How work continues when the system is down, and the level of quality that the business needs.>

## Appendix

<Optional. Evidence and lookup tables that the processes and rules do not need. Delete the Appendix if it holds nothing.>

## References

| # | Source | Publisher | Version |
|---|---|---|---|
| 1 | [BRD](../../references/types/brd.md#96-brd) | This repository | Branch `main` |
