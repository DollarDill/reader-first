# research-document: reader-first writing standard

### 9.2 Research document

A research document tells the reader what the evidence says about one question, and how sure the writer is. Its rules follow the analytic standards in [ICD 203](https://www.dni.gov/files/documents/ICD/ICD-203.pdf), which asks for "a clear main analytic message up front". A US intelligence community assessment shows the shape: it puts [five key judgments on one page](https://www.dni.gov/files/ODNI/documents/assessments/ICA-declass-16MAR21.pdf), before nine pages of discussion.

- Use it when: a decision or a design waits on a question that needs evidence.
- Do not use it when: the evidence is settled and a person must decide. Write a decision doc.
- Length: at most 1,500 words before the Appendix, and at most 7 findings. If the findings need more, the question holds more than one question. Write one research document for each, as the [research guide](../../../research-sources/references/research-guide.md#1-how-to-research) sets.

The main point holds the answer to the question in 1 or 2 sentences, then a table with one row for each finding, in the order of the body. Each row links its finding:

```markdown
| Finding | Confidence | Why it matters |
|---|---|---|
| [F1. A queue delivers each job to only one worker](#f1-a-queue-delivers-each-job-to-only-one-worker) | HIGH | A retry can run with no lock on the job |
```

Body sections, in order:

1. Findings: one subsection for each finding, in the order of the table, with the parts below. A finding holds no paragraph. Reasoning that joins its facts goes in its Appendix entry.
2. Alternatives: each other explanation that the evidence allows, and each place where the sources disagree, as one bullet.
3. Gaps: a table of what is still unknown, why it matters, and the evidence that settles it. Name each search that found nothing as UNRESOLVED, with the source and the query.
4. Implications: what the findings change for the reader's decision or design, each linked to the findings that it rests on. Make no recommendation. ICD 203 requires that analysis is not "shaped for, advocacy of a particular audience, agenda, or policy viewpoint". If the reader must choose between options, write a decision doc for the choice, and link it.

Each finding has these parts, in this order:

1. Heading: the finding as a claim, with its code, such as "F1. A queue delivers each job to only one worker".
2. Confidence: the [confidence](../../../writing-standard/references/rules.md#64-confidence) and its reason, such as "HIGH: the vendor's documentation and a load test agree." If the finding has an Appendix entry, the reason links to it.
3. Why it matters: one line that starts "Why it matters:" and says what the finding changes for the reader. Busy readers ask ["What is this" and "Is it relevant to me?"](https://axioshq.com/hubfs/smart-brevity-101.pdf), and this line answers the second question.
4. Evidence: 2 to 5 bullets. Each bullet holds one fact and the link to its source. A quote in a bullet is at most one sentence.
5. Figure: a draw.io figure, if the finding shows a flow, a sequence or a structure, as [Which diagrams each document type needs](../../../draw-figure/references/figures.md#74-which-diagrams-each-document-type-needs) sets.

The Appendix holds one entry for each finding whose evidence does not fit in its bullets, with its code and claim as the heading, such as "F1 evidence: A queue delivers each job to only one worker". An entry holds the long quotes, the version of each source, the reasoning that joins the facts, and how each fact was found. The Appendix also holds the entries that [The Evidence appendix](../../../writing-standard/references/rules.md#66-the-evidence-appendix) sets.

Each value that you measured or extracted has an `EV-` entry, as [What needs a source](../../../writing-standard/references/rules.md#61-what-needs-a-source) sets. In a research document, link that entry from every sentence outside the Appendix that states the value: the main point, a takeaway, a "Why it matters" line and an evidence bullet. Two sentences in a row that each state a value carry a link each. A heading, a row of the findings table and a figure cannot hold the link, so the finding's confidence line links the entry for them. An "F1 evidence" entry with no query and no result does not replace it. The [scan checker](../../../writing-standard/scripts/scan_check.py) names each sentence that lacks the link. Run it again after your last edit.

If the document updates earlier research, state in the main point what changed.

End the research document with References, after the Appendix, as [The References list](../../../writing-standard/references/rules.md#67-the-references-list) sets: each source that an evidence bullet or an Appendix entry links, listed once. Keep the link in each evidence bullet as well. The list adds to those links, and never replaces them.
