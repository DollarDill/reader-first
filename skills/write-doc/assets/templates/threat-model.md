<!-- Plan (delete this comment before review):

1. Reader: <who reads this, and what they know before they read it>
2. Need: As a <reader>, I need to <action>, so that <goal>.
3. Type: Threat model
4. Scope: <what the document covers, and what a reader can expect but will not find>
5. Main point: <the number of threats for each response, and who accepted each risk>
6. Level: <project, epic, story, work item or step>
-->

# <Subject>: Threat model

Follow [section 9.4 of the standard](../../references/types/threat-model.md#94-threat-model) for this type.

Project: <name> | Owner: <name> | Date: <YYYY-MM-DD> | Review by: <YYYY-MM-DD> | Status: DRAFT | Reader: the system owner and the security reviewer

<The number of threats for each response, and who accepted each risk.>

Contents:

- [1 Scope, or what we are working on](#1-scope-or-what-we-are-working-on)
- [2 Threats, or what can go wrong](#2-threats-or-what-can-go-wrong)
- [3 Responses, or what we do about it](#3-responses-or-what-we-do-about-it)
- [4 Review, or whether we did a good enough job](#4-review-or-whether-we-did-a-good-enough-job)
- [Appendix](#appendix)
- [References](#references)

<!-- Waits on: nothing. Write it first, and agree it with the system owner. -->
## 1 Scope, or what we are working on
> [!IMPORTANT]
> <The section's takeaway, in one or two sentences.>

Figure 1: <The threat-model data-flow diagram, with its trust boundaries, data flows, data stores, processes and external entities.>

- <A one-line note on the figure, as a bullet. Never a sentence inside the figure.>

<Name each component, flow and trust boundary that the figure uses. Add a deployment or network diagram only where the scope needs one, and draw each product on it with its vendor's official icon. Run the stuck test on this figure once, then keep every threat, component and flow: the stuck test never cuts one from a threat model.>

<!-- Waits on: the system owner's agreement on 1 Scope. -->
## 2 Threats, or what can go wrong
> [!IMPORTANT]
> <The section's takeaway, in one or two sentences.>

| Threat | STRIDE category | Component or flow affected |
|---|---|---|
| `TH-01` <Name the threat> | <Spoofing, tampering, repudiation, information disclosure, denial of service or elevation of privilege> | <The code of the component or flow from Figure 1> |

<!-- Waits on: the owner's response to each threat, one at a time. -->
## 3 Responses, or what we do about it
> [!IMPORTANT]
> <The section's takeaway, in one or two sentences.>

| Threat | Response | Owner | Security requirement | Residual risk | Accepted by |
|---|---|---|---|---|---|
| `TH-01` | <Mitigate, eliminate, transfer or accept> | <Owner> | <The requirement that this response creates> | <The risk that remains once the controls work, such as "Medium: Very Low likelihood, High impact", rated on the risk matrix that your organization uses for its other risks> | <Name and reason, for an accepted risk. None otherwise> |

<Quote the bands of your organization's risk matrix, with their source, so that a reader can test each rating against the page.>

<!-- Waits on: the responses in 3. -->
## 4 Review, or whether we did a good enough job
> [!IMPORTANT]
> <The section's takeaway, in one or two sentences.>

<The answers to your threat-modeling method's review questions, who reviewed the model, and the date.>

## Appendix

<Optional. Evidence and lookup tables that the threat table does not need. Delete the Appendix if it holds nothing.>

## References

| # | Source | Publisher | Version |
|---|---|---|---|
| 1 | [Threat model](../../references/types/threat-model.md#94-threat-model) | This repository | Branch `main` |
