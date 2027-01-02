# classify: reader-first writing standard

Contents:

- [8 Choose the document type by what the reader must do](#8-choose-the-document-type-by-what-the-reader-must-do)
- [10 Write every document in six steps](#10-write-every-document-in-six-steps)

---

## 8 Choose the document type by what the reader must do

> [!IMPORTANT]
> Ask what the reader does after reading, then pick the row.

The [Diataxis compass](https://diataxis.fr/compass/) asks the same question for documentation: does the content inform action or understanding, and is the reader learning or working?

| After reading, the reader | Write |
|---|---|
| Makes a decision | A decision doc |
| Knows what the evidence says about a question | A research document |
| Approves how a system will be built | A design document |
| Knows the threats to a system and their mitigations | A threat model |
| Agrees what a product must do | A PRD |
| Agrees what the business needs | A BRD |
| Understands how something works | A knowledge-sharing explainer |
| Looks something up | A reference guide |
| Picks up the work where someone else stopped | A handoff |
| Approves the order of the work | A plan |
| Approves the merge of a finished change | A merge doc |
| Decides whether finished work paid off, and what comes next | An outcome review |
| Decides whether a codebase is for them, and starts to use it | A README |
| Knows what is around a system | A context page |
| Knows the main parts of a system, and where each one lives in the code | A containers page |
| Changes one part of a system safely | A component page |
| Installs, updates or removes software | An install page |
| Follows the steps of a task | A how-to guide, as [Diataxis](https://diataxis.fr/how-to-guides/) defines it |

- For a README or a page in a repository's docs, follow [the path](../../write-doc/references/types/codebase-docs.md#the-path), which says which page to write first.
- A page that asks for one yes or no, such as a vote, is a decision doc, even as an email.
- An approval of a design, a plan or a merge keeps its own type.
- If two rows fit, write two documents, and link them. One document serves one purpose.
- A [custom template](../../writing-standard/references/lookup.md#a-custom-template-sets-the-shape) with a new name is a row of its own. Look there first.
- If no row fits, ask the owner before you invent a type.

---

## 10 Write every document in six steps

> [!IMPORTANT]
> Plan before you draft, test before you send, and finish when a reader from the audience approves.

### 10.1 Plan

The Plan row of the six-step table:

| Step | Do | Done when |
|---|---|---|
| [Plan](#101-plan) | Write the reader, the need, the type, the scope and the main point | The main point fits in 3 sentences |

Write six lines at the top of the draft, before the first heading. The first five answer [Google's questions about the audience](https://developers.google.com/tech-writing/one/documents).

1. Reader: who reads the document, and what they know before they read it.
2. Need: one line in the form of a [GOV.UK user need](https://guidance.publishing.service.gov.uk/writing-to-gov-uk-standards/plan-manage-content/identify-user-needs/): `As a <reader>, I need to <action>, so that <goal>.`
3. Type: the row in [Choose the document type](#8-choose-the-document-type-by-what-the-reader-must-do) that matches the need.
4. Scope: what the document covers, and [what a reader can expect but will not find](https://developers.google.com/tech-writing/one/documents).
5. Main point: the answer, the decision or the ask, in 1 to 3 sentences.
6. Level: the document's level on the work ladder: project, epic, story, work item or step.

Three rules hold for the plan:

- Use an action verb in the need. If the verb is "understand", the "so that" part names the task that the understanding serves, as [GOV.UK requires](https://guidance.publishing.service.gov.uk/writing-to-gov-uk-standards/plan-manage-content/identify-user-needs/).
- Write the main point before the body, as Amazon [writes the press release before it builds the product](https://www.allthingsdistributed.com/2006/11/working_backwards.html). If you cannot write the main point, you are not ready to draft. Do the research, or ask the owner.
- Delete the plan before the review. By then the header line holds the reader, and the main point sits at the top.

### 11.2 Each step, for an agent

The Plan row of the agent table:

| Step | The agent | The owner |
|---|---|---|
| Plan | Writes the six plan lines. For a decision-led document, it writes and shows the problem first, and drafts nothing below it until the owner agrees. For any other document over 1,000 words, it shows the plan and the outline before it drafts the body | Agrees the problem, or corrects the plan |
