# review: reader-first writing standard

### 10.4 Test

The Test row of the six-step table:

| Step | Do | Done when |
|---|---|---|
| [Test](#104-test) | Run the scan tests, the scan checker, and every command and link | Every finding is fixed, or its reason is recorded |

The Test row of the agent table:

| Step | The agent | The owner |
|---|---|---|
| Test | Runs each scan test except the five-second test, the scan checker, and each command and link | Runs the five-second test, or asks a reviewer agent that sees only the first screen |

- Run the five [scan tests](../../writing-standard/references/rules.md#12-the-scan-tests). The five-second test needs a person, or an agent that has not seen the draft.
- Run the [scan checker](../../writing-standard/scripts/scan_check.py): `python3 <skill>/scripts/scan_check.py <file>`, where `<skill>` is the folder of the writing-standard skill. Fix each finding, or record why it stays.
- A check that the settings turn off stays off, so do not raise it in the review.
- For a page of a codebase's docs, such as a README, put its type first: `python3 <skill>/scripts/scan_check.py --page "<type>" <file>`. The plain command tests the form of an internal document, which a page does not have.
- Run every command and open every link in the document. Copy each output that the text quotes from that run, not from memory.

### 10.5 Review

The Review row of the six-step table:

| Step | Do | Done when |
|---|---|---|
| [Review](#105-review) | Run the review pass, then send the document to a stakeholder or a reader from its audience | The approver approves, and the status reads FINAL |

The Review row of the agent table:

| Step | The agent | The owner |
|---|---|---|
| Review | Runs the review pass, fixes its findings, and sends the document to the approver. Starts a reviewer agent only when the owner asks | Names the approver, or approves |

A document becomes FINAL when a stakeholder, or a reader from its intended audience, reads it and approves it. The author never approves their own document.

1. Before you send the document, run the review pass: test the document against this standard, rule by rule, by the [reviewer brief](#reviewer-brief). Fix each finding that breaks a rule. Start a [reviewer agent](#113-the-reviewer-agent) only when the owner asks for one.
2. Send the document to the approver, and set the status to IN REVIEW.
3. Take the approver's comments through the review tool that the settings file names, or in chat when it names none. Answer each comment with a fix, or with a reply that gives the reason. Log a disagreement in the document's decision log.
4. When the approver approves, set the status to `FINAL, approved by <name> on <date>`.

### 11.3 The reviewer agent

Start a reviewer agent only when the owner asks for one. In every other case, the author runs the [review pass](#105-review) in the same session: a subagent is too slow for the loop of an edit and a note from the owner.

A reviewer agent reads the draft without the conversation that wrote it. A fresh reviewer [is not swayed by the reasoning that produced the work](https://code.claude.com/docs/en/best-practices).

- Brief it with four paths: this standard, the document, its plan, and the active custom template or "none". Give it no other context.
- Give it read tools only, so that it reports and cannot edit.
- Ask for findings against named rules only, each with its line and the rule that it breaks. [A reviewer that is asked to find problems always finds something](https://code.claude.com/docs/en/best-practices).
- Fix each finding that breaks a rule. Reply to the rest with the reason, as [Review](#105-review) sets out.
- [Stop](https://www.anthropic.com/research/building-effective-agents) after two rounds, and hand each open finding to the owner.

### 12.5 Rules that a reviewer judges

The author's review pass judges each rule below, or a [reviewer agent](#113-the-reviewer-agent) when the owner asks for one.

| Rule | Judged by |
|---|---|
| The content serves the reader in the header line ([2 Reader](../../writing-standard/references/readers.md#2-write-for-a-named-reader)) | The review pass |
| Each document, system, scale and rating is said to be what it is at its first mention ([Name the reader](../../writing-standard/references/readers.md#21-name-the-reader)) | The review pass |
| Each concern is stated as a fact, with no person, comment or opinion behind it ([Write short, plain sentences](../../writing-standard/references/rules.md#4-write-short-plain-sentences)) | The scan checker for common phrases, then the review pass |
| No word gives the writer's view in place of a fact ([Write short, plain sentences](../../writing-standard/references/rules.md#4-write-short-plain-sentences)) | The review pass |
| Each claim links its source, or is deleted ([What needs a source](../../writing-standard/references/evidence.md#61-what-needs-a-source)) | The review pass |
| Each citation of a section links to that heading, not to plain text ([How to link](../../writing-standard/references/evidence.md#62-how-to-link)) | The scan checker for "section N", then the review pass |
| A decision doc names the person who decides as its reader, and agrees its problem before its options ([Decision doc](../../write-doc/references/types/decision-doc.md#91-decision-doc)) | The review pass |
| No claim rests on a "because" clause, and each sentence says who can do what ([Write short, plain sentences](../../writing-standard/references/rules.md#4-write-short-plain-sentences)) | The scan checker for "because", then the review pass |
| One fact in each sentence ([Plain sentences](../../writing-standard/references/rules.md#41-plain-sentences)), and one idea in each paragraph, bullet and figure ([3 Principles](../../writing-standard/references/rules.md#3-principles-that-apply-to-every-line)) | The review pass |
| Each takeaway makes sense to a reader who has read only the main point and the takeaways above it ([Callouts](../../writing-standard/references/rules.md#56-callouts)) | The review pass |
| Each limit says what it means for the reader, and what they can do ([Name the reader](../../writing-standard/references/readers.md#21-name-the-reader)) | The review pass |
| An explainer gives at least one worked example of the common case ([Knowledge-sharing explainer](../../write-doc/references/types/explainer.md#97-knowledge-sharing-explainer)) | The review pass |
| Show, do not tell ([3 Principles](../../writing-standard/references/rules.md#3-principles-that-apply-to-every-line)) | The review pass |
| The form follows the shape of the content ([Prose, bullets, numbers and tables](../../writing-standard/references/rules.md#53-prose-bullets-numbers-and-tables)) | The review pass |
| A list with no lead-in sentence sits under a heading or takeaway that says what its items share ([Prose, bullets, numbers and tables](../../writing-standard/references/rules.md#53-prose-bullets-numbers-and-tables)) | The review pass |
| The figure family answers the reader's question ([The diagram families](../../draw-figure/references/figures.md#72-the-diagram-families)) | The review pass |
| The [stuck test](../../writing-standard/references/rules.md#12-the-scan-tests) | The author, in the review pass |
| The [five-second test](../../writing-standard/references/rules.md#12-the-scan-tests) | A person, or an agent that sees only the first screen or the figure |
| Each fact is true, and its source says so ([6 Sources](../../writing-standard/references/evidence.md#6-back-every-fact-with-a-source)) | The author, then the approver |
| Every sentence that states a measured value links to its Evidence entry ([What needs a source](../../writing-standard/references/evidence.md#61-what-needs-a-source)) | The review pass |
| Each threat's residual risk follows the rating rules in [Threat model](../../write-doc/references/types/threat-model.md#94-threat-model) | The author, in the review pass |

### Reviewer brief

Follow the brief below in the review pass, as if someone else wrote the document. When the owner asks for a reviewer agent, copy the brief into the agent's prompt, fill in the four paths, and give it read tools only and no other context. A reviewer that did not watch the document being written is not swayed by the reasoning behind it.

```text
You review one document against the writing standard. You did not write it.

Write in plain English, as section 4 of <skill>/references/rules.md sets out.

Read these files, in this order:
1. The writing standard, in these files:
   Read "The rules for every document" in <skill>/references/common.md, then section 1 of <skill>/references/rules.md, then section 2.1 of <skill>/references/readers.md, then sections 3, 4 and 5 of <skill>/references/rules.md, and <skill>/references/evidence.md, then section 6.3 of <skill>/../publish-doc/references/publish.md.
   Then read <skill>/../write-doc/references/types/<type>.md for this document's type, and <skill>/../draw-figure/references/figures.md if the document has figures.
   The person's own template for this type: <custom template path, or "none">. When there is one, it wins over the type's file, the page order, the length and the figures. Report no part that it leaves out.
2. The plan for the document: <plan path, or "none">.
3. The document: <document path>. A research page has its proof in <name>.proof.md beside it.

Run the scan checker on the document, and include each of its findings:
python3 <skill>/scripts/scan_check.py <document path>
A line that starts with "off:" names the style checks that the owner turned off. Report nothing more about those styles, in any pass, even where the standard asks for them. A finding that the checker still prints stays in your report.
For a page of a codebase's docs, such as a README, the type file is codebase-docs.md. A reference guide or an explainer in those docs also needs its own type file. The page form replaces the page order of section 5.1 and the figure headings of section 5.7, a page keeps its relative links, and the command takes the type first: --page "<type>" <document path>

Then make five passes over every line and every table cell, and report each one that fails:
1. Stuck test: "If this were deleted, would the reader be stuck?" A label, a parenthesis, a line about the writer and a fact that the page gives twice fail it. So does a box, label, badge or key entry in a figure that the reader does not need.
2. Sources: each claim links its source, each citation links the heading that holds it, and each code links its definition. A number with no source fails, even when it is labeled as an estimate. A figure that the owner or the decider sets as the plan, such as a time box, passes. The owner's word is no source for a comparison, an effect or a cause that nobody measured. A line that says why a thing breaks needs somebody who looked into it. What any reader knows passes.
3. Background: each document, system, rating, term and coined label is said to be what it is at its first mention. A term that a page defines, such as a section of a standard, also links to that page, even when the text defines it.
4. First screen: the main point states the decision, the ask or the result for the reader, in words that the reader can act on. A goal that names a document or a step, not the result, fails.
5. Who does what: each sentence that tells what happens says who can do what, and with what result. A sentence that packs an action or its effect into an abstract phrase fails. A definition, a value or a date passes.

Make each pass over the whole document. A line that has a finding from one pass still gets the next pass. A fault that you found on one line gets its own finding on each other line that repeats it.

Do not edit any file.

Report each finding on one line, in the order of the document:
L<line>: <the rule, by its name and its section in the standard>: <the text that breaks it, quoted>. Fix: <the fix>.

Report only a break of a named rule in the standard. Do not report taste. A reviewer who hunts for problems always finds some, and a fix for something that breaks no rule makes the document worse. When the only fault of a heading is that its section does not state or source the claim, ask for the claim and its source in the text, and keep the heading. A heading that makes sense only after its section still breaks section 5.2.

End with two lines:
- The number of findings.
- The main point that you took from the first 20 lines alone, which is the five-second test.
```

`<skill>` is the folder of the writing-standard skill.
