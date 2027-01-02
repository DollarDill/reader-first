# research-document: reader-first writing standard

### 9.2 Research document

A research document tells the reader what the evidence says about one question, and how sure the writer is. Its rules follow the analytic standards in [ICD 203](https://www.dni.gov/files/documents/ICD/ICD-203.pdf), which asks for "a clear main analytic message up front". A US intelligence community assessment shows the shape: it puts [five key judgments on one page](https://www.dni.gov/files/ODNI/documents/assessments/ICA-declass-16MAR21.pdf), before nine pages of discussion.

- Use it when: a decision or a design waits on a question that needs evidence.
- Do not use it when: the evidence is settled and a person must decide. Write a decision doc.
- Length: at most 400 words and 7 findings, on one page. If the findings need more, the question holds more than one question. Write one research document for each, as the [research guide](../../../research-sources/references/research-guide.md#1-how-to-research) sets.

It is two files: the page, which a person reads, and the proof file beside it, which agents read.

#### The page

The page holds these parts in this order, and nothing else:

1. The header line, with the project first.
2. The answer to the question, in 1 or 2 sentences. Link each number in it to its source.
3. One figure of what the findings show together, under a "Figure 1:" heading.
4. One table, with a row for each finding. Its last column links the source.

```markdown
| What we found | Source |
|---|---|
| 12 of the 13 cold mornings were Tuesdays | [Pool log](records/pool-log.csv) |
| Open: does heating on Mondays cure it? | Try two Mondays |
```

- A row states one finding as a claim, with the number that matters. Add a middle column only for a value that the reader compares.
- When a finding corrects what the reader was told, its row says so, such as "9 bags a day is no rise: the bags are smaller".
- When a finding is one person's guess, its row names whose guess it is.
- An "Open:" row is no finding. It stays only when its answer can change the main answer. Its last cell says what settles it.
- Leave out each general caveat, such as "this was not tested". The proof file holds the rest of the gaps.
- A count links the log or file that holds it. Its `EV-` entry goes in the proof file.
- The page has no Contents list, callout, numbered section, Appendix or References section.
- If the page updates earlier research, the answer says what changed.

#### The proof file

- Save it beside the page as `<name>.proof.md`, from [its template](../../assets/research-document.proof.md).
- Write it before the page, as the page takes its rows from it.
- Keep it to 750 words before its Appendix.
- Leave out section numbers, a Contents list, callouts and figures.
- Name it in the hand-over, not on the page. The reader never has to open it.

Body sections, in order:

1. Findings: one subsection for each row of the page's table, in the same order, with the parts below. A finding holds no paragraph. Reasoning that joins its facts goes in its Appendix entry.
2. Alternatives: each other explanation that the evidence allows, and each place where the sources disagree, as one bullet.
3. Gaps: a table of what is still unknown, why it matters, and the evidence that settles it. Name each search that found nothing as UNRESOLVED, with the source and the query.
4. Implications: what the findings change for the reader's decision or design, each linked to the findings that it rests on. Make no recommendation. ICD 203 requires that analysis is not "shaped for, advocacy of a particular audience, agenda, or policy viewpoint". If the reader must choose between options, write a decision doc for the choice, and link it.

Each finding has these parts, in this order:

1. Heading: the finding as a claim, with its code, such as "F1. A queue delivers each job to only one worker".
2. Confidence: the [confidence](../../../writing-standard/references/evidence.md#64-confidence) and its reason, such as "HIGH: the vendor's documentation and a load test agree." If the finding has an Appendix entry, the reason links to it.
3. Why it matters: one line that starts "Why it matters:" and says what the finding changes for the reader. Busy readers ask ["What is this" and "Is it relevant to me?"](https://axioshq.com/hubfs/smart-brevity-101.pdf), and this line answers the second question.
4. Evidence: 2 to 5 bullets. Each bullet holds one fact and the link to its source. A quote in a bullet is at most one sentence.

The Appendix holds one entry for each finding whose evidence does not fit in its bullets, with its code and claim as the heading, such as "F1 evidence: A queue delivers each job to only one worker". An entry holds the long quotes, the version of each source, the reasoning that joins the facts, and how each fact was found. The Appendix also holds the entries that [The Evidence appendix](../../../writing-standard/references/evidence.md#66-the-evidence-appendix) sets.

Each value that you measured or extracted has an `EV-` entry, as [What needs a source](../../../writing-standard/references/evidence.md#61-what-needs-a-source) sets. In the proof file, link that entry from every sentence outside the Appendix that states the value. A heading cannot hold the link, so the finding's confidence line links the entry for it. An "F1 evidence" entry with no query and no result does not replace it.

End the proof file with References, after the Appendix, as [The References list](../../../writing-standard/references/evidence.md#67-the-references-list) sets: each source that an evidence bullet or an Appendix entry links, listed once. Keep the link in each evidence bullet as well.

Run the [scan checker](../../../writing-standard/scripts/scan_check.py) on both files. The proof file needs no review flags. It names a page with no proof file, a finding with no source, and a sentence in the proof that lacks its `EV-` link.
