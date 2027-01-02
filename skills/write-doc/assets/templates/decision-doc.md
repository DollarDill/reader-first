<!-- Plan (delete this comment before review):

1. Reader: <who decides, and what they know before they read it>
2. Need: As a <reader>, I need to <decide what>, so that <goal>.
3. Type: Decision doc
4. Scope: <what the decision covers, and what a reader can expect but will not find>
5. Main point: <the agreed problem, then the decision asked, the recommendation, and the date it is needed>
6. Level: <project, epic, story, work item or step>
-->

<!-- One yes or no to give, such as a vote? Use the five parts at the end of section 9.1 in place of the sections below, and delete this comment. -->

# <Subject>: Decision doc

Follow [section 9.1 of the standard](../../references/types/decision-doc.md#91-decision-doc) for this type.

Project: <name> | Owner: <name> | Date: <YYYY-MM-DD> | Decide by: <YYYY-MM-DD> | Status: DRAFT | Reader: the person who decides

<The decision asked, the recommendation, and the date it is needed. Until the problem is agreed, the problem alone.>

Contents:

- [0 Problem](#0-problem)
- [0.5 Open questions](#05-open-questions)
- [1 Executive summary](#1-executive-summary)
- [2 The picture](#2-the-picture)
- [3 Decision points](#3-decision-points)
- [4 Trade-offs](#4-trade-offs)
- [5 Decision](#5-decision)
- [References](#references)

<!-- Waits on: nothing. Write it first, show it to the reader, and get their agreement. -->
## 0 Problem

> [!IMPORTANT]
> <The problem, in one or two sentences.>

### Figure 1: <The problem, as a finding: today's state, with the pain marked>

![<What the figure shows: the parts today, and where it goes wrong>](diagrams/<name>-problem.drawio.svg)

- <At most 5 one-line notes that cite the figure's numbers, and its letters when it has them.>

### Problem statement

> **<The problem in one bold sentence: what goes wrong, for whom, and why it matters.>**

| Field | Value |
|---|---|
| Customer | <who, in a situation> |
| Trigger | <the event that makes it urgent> |
| Problem | <what goes wrong today> |
| Cost today | <time, money or risk, with a number where there is one> |
| Outcome | <what changes when it is solved, and how the reader will know> |
| In scope | <the 3 to 5 things that this decision covers> |
| Out of scope | <what it will not cover> |

### User stories

| # | As a | When | I want | So that |
|---|---|---|---|---|
| S1 | <role> | <situation> | <capability, or: I do not have X, so I cannot Y> | <outcome> |

<!-- Waits on: the reader's agreement on 0 Problem. -->
## 0.5 Open questions

> [!IMPORTANT]
> <How many questions block the decision, and which ones the reader answers.>

### Figure 2: <The finding: which questions block the most>

![<The finding that the question map shows>](diagrams/<name>-question-map.drawio.svg)

| Q | Question | Why it matters | Answer |
|---|---|---|---|
| Q1 | <question> | <what it blocks> | <"Author's call:" and the answer, or the reader's answer and its date> |

<!-- Waits on: the question map. -->
## 1 Executive summary

> [!IMPORTANT]
> <The decision and the recommendation, in one or two sentences.>

- The decision: <what must be chosen, and why now>
- Recommendation: <the option, and the one reason that it wins>
- If nothing is done: <what happens>
- Decide by: <the date, and what waits on it>

<!-- Waits on: the question map. -->
## 2 The picture

> [!IMPORTANT]
> <The finding that the figures show.>

### Figure 3: <The finding, as a sentence>

![<The finding that the figure shows>](diagrams/<name>.drawio.svg)

- <A one-line note that cites the figure's numbers, and its letters when it has them, such as "B sends 2 to C".>

<!-- Waits on: each of the reader's calls, one at a time. -->
## 3 Decision points

> [!IMPORTANT]
> <How many choices the reader makes, and the recommended option for each.>

| # | Decide | Options | Recommended |
|---|---|---|---|
| D1 | <the question> | <option 1>, <option 2> | <option, and the reason> |

<!-- Waits on: each of the reader's calls, one at a time. -->
## 4 Trade-offs

> [!IMPORTANT]
> <The trade-off that decides the choice.>

| | <Option 1> | <Option 2> |
|---|---|---|
| Gain | <gain> | <gain> |
| Cost | <time, money> | <time, money> |
| Risk | <what can go wrong, and how likely> | <what can go wrong, and how likely> |
| Reversible | <yes or no, and how> | <yes or no, and how> |

<!-- Waits on: the reader's choice. Leave it blank until then. -->
## 5 Decision

> [!IMPORTANT]
> <The choice, or "Not yet decided".>

- Chosen: <option>, by <the person who decides>, on <date>
- Conditions: <anything that the choice depends on>
- Next steps: <each action, with its owner>

## References

| # | Source | Publisher | Version |
|---|---|---|---|
| 1 | [Decision doc](../../references/types/decision-doc.md#91-decision-doc) | This repository | Branch `main` |
