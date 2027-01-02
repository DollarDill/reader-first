# evidence: reader-first writing standard

Contents:

- [6 Back every fact with a source](#6-back-every-fact-with-a-source)

---

## 6 Back every fact with a source

> [!IMPORTANT]
> A reader trusts a fact only when they can open its source. A rule, an instruction or the document's own decision needs no source.

A [research page](../../write-doc/references/types/research-document.md#the-page) links each finding to its source, and a count to its log.

Its proof file holds its `EV-` entries, confidence levels and References.

### 6.1 What needs a source

| Statement | Needs |
|---|---|
| A fact: a number, a behavior, a setting, a date, a quote | A link to its source of truth, as the [research guide](../../research-sources/references/research-guide.md) defines it |
| A value that you measured or extracted, such as a count, a rate or a latency | A link to its Evidence entry in every sentence that states the value, a sentence that repeats it included. The entry holds the query and the extracted data, as [The Evidence appendix](#66-the-evidence-appendix) sets out |
| A fact that no system records and that the owner states, such as a team agreement | The owner as its source, cited as "(owner, 2026-11-18)", as the [research guide](../../research-sources/references/sources.md#310-our-own-knowledge) sets out |
| Command output that has no web address | A link to the file that saves it, as the [Evidence rules](../../research-sources/references/research-guide.md#5-evidence-rules) set out |
| A judgment or an assumption | A label that says so. Keep it apart from the facts that it rests on, as [ICD 203](https://www.dni.gov/files/documents/ICD/ICD-203.pdf) requires. A number is never an assumption |
| A rule, an instruction or a decision that the document sets, such as a time box that the owner or the decider sets | No source. Label a figure as the plan, such as "2 to 6 months, as the pilot results decide" |

Delete a claim that you cannot link and that the owner did not state. Do not keep it as a remark, such as "no test covers it", and do not label it, such as "about 5 days, estimated".

### 6.2 How to link

- Link the words in the sentence that name the source or carry the claim, such as `the [token service](https://...) signs each request`.
- Write link text that [makes sense without the text around it](https://developers.google.com/style/cross-references), and front-load it. Never use "here", "this page" or "click here".
- Link to the [specific page or heading](https://guidance.publishing.service.gov.uk/writing-to-gov-uk-standards/writing-guidelines/add-links/), not a home page.
- Make every citation a link to the heading that holds the claim, such as `[Design v2 section 3.5](https://...#sec-3-5-risks)`. Never cite a section as plain text, such as "(Design v2 section 3.5)".
- Link a target once on a page, unless the two links are far apart or each one is a citation.

### 6.4 Confidence

- State a confidence level for each finding of a research document or an assessment. [ICD 203](https://www.dni.gov/files/documents/ICD/ICD-203.pdf) bases confidence on the quantity and quality of the sources, and asks for the causes of uncertainty.
- Give the reason in the same line, such as "HIGH: two sources of truth agree".
- Keep likelihood (how probable an event is) apart from confidence (how sure you are of the evidence). Never put both in one sentence, as [ICD 203](https://www.dni.gov/files/documents/ICD/ICD-203.pdf) directs.

| Confidence | Means |
|---|---|
| HIGH | Two or more independent sources of truth agree |
| MEDIUM | One source of truth, or several leads that agree |
| LOW | Leads only, or an inference |

### 6.5 Codes

- Give a code only to an item that the text refers to more than once.
- Introduce the code with its name, such as "the decision to rotate the key (D-01)". Use the name again where a reader can arrive without the context, or link the code to the item.
- Never reuse or renumber a code.

| Code | Names | Where it is defined |
|---|---|---|
| `D-01` | A decision | In the decision log |
| `EV-01` | An item of evidence | In the Evidence appendix |
| `TH-01` | A threat | In the threat table of a threat model |
| `BP-01` | A business process | In the process list of a business requirements document (BRD) |
| `BR-01` | A business rule | In the rule list of a BRD |
| `R-01` | A product requirement | In the Requirements table of a PRD |

A figure names its parts and flows with badges, not codes. Each flow carries a number in a round badge, in reading order. The parts carry capital letters in round badges only when the text uses a letter, and then every part has one. When the text names the parts by name, leave all the letters out. A letter keeps one meaning across a document's figures. A part inside a part takes a suffix, such as F1. Text cites "B (2)" within one figure, and "Figure 2, flow 3" across figures.

### 6.6 The Evidence appendix

Give each evidence code one entry in the Appendix, with these parts:

1. What was measured, in one sentence.
2. The source and its version, such as the monitoring environment and the UTC window.
3. The method: one sentence that names the tool and the file that holds the query or the command, such as `EV-05.json`. Keep the query out of the body and the Appendix.
4. The result.
5. The files: the query file, the CSV and its provenance file, kept beside the document. They hold no personal data.

### 6.7 The References list

End every document with a References section. A reader then sees every source in one place, and can judge how far to trust the document.

The list adds to the links in the text, and never replaces them. Build the References section by these rules.

- Put it last, after the Appendix, under the heading "References".
- List each source that the document links: a web page, a wiki page, a file or an issue.
- Count two links to one page with different anchors as one source. A link to a heading in the same document is not a source.
- Order the sources by their first link in the text, and number them from 1 in that order.
- If the document links no source, write "None" under the heading.

Give each source one row in a table, with four columns.

| Column | Holds | Example |
|---|---|---|
| # | The source's number, in the order of its first link | 3 |
| Source | The title, word for word, linked to the source | [How Users Read on the Web](https://www.nngroup.com/articles/how-users-read-on-the-web/) |
| Publisher | The organization, repository or space that owns the source | Nielsen Norman Group |
| Version | The commit, branch, page version or read date, in the form that the [research guide](../../research-sources/references/research-guide.md) sets under "Cite as" | Read 2026-11-14 |
