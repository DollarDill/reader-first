<!-- Plan (delete this comment before review):

1. Reader: <who reads this, and what they know before they read it>
2. Need: As a <reader>, I need to <action>, so that <goal>.
3. Type: Research document
4. Scope: <what the document covers, and what a reader can expect but will not find>
5. Main point: <the answer to the question, in 1 to 2 sentences>
6. Level: <project, epic, story, work item or step>
-->

# <Subject>: Research document

Follow [section 9.2 of the standard](../../references/types/research-document.md#92-research-document) for this type.

Owner: <name> | Date: <YYYY-MM-DD> | Review by: <YYYY-MM-DD> | Status: DRAFT | Reader: the person who asked the question

<The answer to the question, in 1 or 2 sentences. Each one that states a count links its entry, such as "Four versions have no tag ([EV-01](#ev-01-what-was-counted))".>

| Finding | Confidence | Why it matters |
|---|---|---|
| [F1. <The first finding, as a claim>](#f1-the-first-finding-as-a-claim) | HIGH | <What it changes for the reader> |
| [F2. <The second finding, as a claim>](#f2-the-second-finding-as-a-claim) | MEDIUM | <What it changes for the reader> |

Contents:

- [1 Findings](#1-findings)
- [2 Alternatives](#2-alternatives)
- [3 Gaps](#3-gaps)
- [4 Implications](#4-implications)
- [Appendix](#appendix-evidence-for-each-finding)
- [References](#references)

## 1 Findings
> [!IMPORTANT]
> <What the findings show together, in one sentence.>

### F1. <The first finding, as a claim>

HIGH: <Why you are this sure, such as "two sources of truth agree"> ([F1 evidence](#f1-evidence-the-first-finding-as-a-claim), and [EV-01](#ev-01-what-was-counted) when the finding states a count).

Why it matters: <What this finding changes for the reader.>

- <One fact, from the words that name the source, linked to its URL>.
- <A count that you made, such as "162 tags"> ([EV-01](#ev-01-what-was-counted)).

<A draw.io figure, only if the finding shows a flow, a sequence or a structure: a "#### Figure N:" heading, then the .drawio.svg with its alt text.>

### F2. <The second finding, as a claim>

MEDIUM: <Why you are this sure, such as "one source of truth">.

Why it matters: <What this finding changes for the reader.>

- <One fact, from the words that name the source, linked to its URL>.
- <One more fact, from the words that name the source, linked to its URL>.

## 2 Alternatives
> [!IMPORTANT]
> <The other explanations that the evidence allows, in one sentence.>

- <Another explanation, or a place where two sources disagree, linked to its source>.

## 3 Gaps
> [!IMPORTANT]
> <What is still unknown, and how much it matters, in one sentence.>

| Unknown | Why it matters | Evidence that settles it |
|---|---|---|
| <What is still unknown> | <What it changes if the answer goes one way> | <The source or test that answers it> |
| UNRESOLVED: <What a search did not find> | <What it changes> | <The source and the query that found nothing> |

## 4 Implications
> [!IMPORTANT]
> <What the findings change for the reader, in one sentence. Give no advice: a choice between options goes to a decision doc.>

- <What the findings change for the reader's decision or design>, from [F1](#f1-the-first-finding-as-a-claim).
- <If the reader must choose between options, a link to the decision doc for that choice.>

## Appendix: evidence for each finding

<Optional. Delete the Appendix if every finding's evidence fits in its bullets, and the document states no value that you measured. For a finding whose evidence does not, give one entry with its code and claim as the heading, such as "F1 evidence: <the claim>". Hold the long quotes, the version of each source, the reasoning that joins the facts, and how each fact was found. Add any other lookup table that the findings do not need in the body.>

### F1 evidence: <The first finding, as a claim>

<The long quotes, the version of each source, the reasoning that joins the facts, and how each fact was found.>

### EV-01. <What was counted>

<Only if the document states a count or another value that you measured. Delete it otherwise.>

- Measured: <what was counted, in one sentence>.
- Source: <the source and its version, with the time that you read it>.
- Method: <the tool>, with the query in [<query file>](<path of the query file>).
- Result: <each value that the document states>.
- Files: <the query file, the saved output and its provenance file, each linked>.

## References

| # | Source | Publisher | Version |
|---|---|---|---|
| 1 | [Research document](../../references/types/research-document.md#92-research-document) | This repository | Branch `main` |
