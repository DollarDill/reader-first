<!-- Plan (delete this comment before review):

1. Reader: <who reads this, and what they know before they read it>
2. Need: As a <reader>, I need to <action>, so that <goal>.
3. Type: Design document
4. Scope: <what the document covers, and what a reader can expect but will not find>
5. Main point: <the design in 3 sentences, and the approval asked>
6. Level: <project, epic, story, work item or step>
-->

# <Subject>: Design document

Follow [section 9.3 of the standard](../../references/types/design-document.md#93-design-document) for this type.

Project: <name> | Owner: <name> | Date: <YYYY-MM-DD> | Review by: <YYYY-MM-DD> | Status: DRAFT | Reader: the reviewers who approve the design

<The design in 3 sentences, and the approval asked.>

Contents:

- [1 Context and scope](#1-context-and-scope)
- [2 Goals and non-goals](#2-goals-and-non-goals)
- [3 Design](#3-design)
- [4 Alternatives considered](#4-alternatives-considered)
- [5 Cross-cutting concerns](#5-cross-cutting-concerns)
- [6 Rollout](#6-rollout)
- [7 Open questions](#7-open-questions)
- [Appendix](#appendix)
- [References](#references)

<!-- Waits on: nothing. Write it first, and agree it with the approvers. -->
## 1 Context and scope
> [!IMPORTANT]
> <The section's takeaway, in one or two sentences.>

<The facts about the landscape, and what the team will build. Link the detail.>

<!-- Waits on: the approvers' agreement on 1 Context and scope. -->
## 2 Goals and non-goals
> [!IMPORTANT]
> <The section's takeaway, in one or two sentences.>

<The goals, and each non-goal: a reasonable goal that this design chooses not to meet.>

### User stories

| # | As a | When | I want | So that |
|---|---|---|---|---|
| S1 | <role> | <situation> | <capability, or: I do not have X, so I cannot Y> | <outcome> |

<!-- Waits on: the goals, and each open question in 7 that blocks the design. -->
## 3 Design
> [!IMPORTANT]
> <The section's takeaway, in one or two sentences.>

Figure 1: <A system context diagram, showing what is in scope and what sits outside it.>

Figure 2: <A container diagram, showing the parts and how they connect. Draw each product with its vendor's official icon.>

- <A one-line note on a figure above, as a bullet. Never a sentence inside the figure.>

<An overview first, then the detail. Show only the parts of the APIs and the data that matter to the trade-offs. Add a deployment diagram, numbered flows or a state diagram only for a part that needs one, and draw each product on a deployment diagram with its vendor's official icon. Mark each decision PROPOSED until the reviewers agree, and say whether it is a one-way door, hard to undo, or a two-way door, easy to undo.>

<!-- Waits on: the design overview in 3. -->
## 4 Alternatives considered
> [!IMPORTANT]
> <The section's takeaway, in one or two sentences.>

<Each alternative, its trade-offs, and why this design does not use it. Where you list risks, keep a delivery risk, such as a risk to this work shipping, apart from a business risk, such as a security, compliance or financial harm.>

<!-- Waits on: the design in 3. -->
## 5 Cross-cutting concerns
> [!IMPORTANT]
> <The section's takeaway, in one or two sentences.>

### Security

<One short subsection. Link the threat model.>

### Privacy

<One short subsection.>

### Observability

<One short subsection.>

<!-- Waits on: the design in 3. -->
## 6 Rollout
> [!IMPORTANT]
> <The section's takeaway, in one or two sentences.>

<For a change to a running system, the stages by which it reaches production, and how to undo each stage.>

<!-- Waits on: the goals. List the questions once the goals are agreed, then settle them one at a time. -->
## 7 Open questions
> [!IMPORTANT]
> <The section's takeaway, in one or two sentences.>

<Only what a reviewer or a stakeholder must settle. Give each question one line on why it is open, and who decides it. Research and close every other question before the review.>

## Appendix

<Optional. Evidence and lookup tables that the design argument does not need. Delete the Appendix if it holds nothing.>

## References

| # | Source | Publisher | Version |
|---|---|---|---|
| 1 | [Design document](../../references/types/design-document.md#93-design-document) | This repository | Branch `main` |
