# rules: reader-first writing standard

Contents:

- [1 Build every document for a reader who scans](#1-build-every-document-for-a-reader-who-scans)
- [3 Principles that apply to every line](#3-principles-that-apply-to-every-line)
- [4 Write short, plain sentences](#4-write-short-plain-sentences)
- [5 Lay out the page for the scan](#5-lay-out-the-page-for-the-scan)
- [6 Back every fact with a source](#6-back-every-fact-with-a-source)
- [9 Write each document type in its own shape](#9-write-each-document-type-in-its-own-shape)

---

## 1 Build every document for a reader who scans

> [!IMPORTANT]
> [Most readers scan](https://www.nngroup.com/articles/how-users-read-on-the-web/), and they read only [under the heading that they want](https://www.nngroup.com/articles/text-scanning-patterns-eyetracking/). Build each part of the scan path so that it carries its point alone.

### 1.1 The scan path

A scanner reads these parts, in this order.

1. Title: the subject and the document type.
2. Header line: owner, date, status and reader.
3. Main point: the answer, the decision or the ask, [front-loaded](https://guidance.publishing.service.gov.uk/writing-to-gov-uk-standards/writing-guidelines/clear-structure/) on the first screen.
4. Headings: descriptive and front-loaded, so that each one [makes sense out of context](https://www.nngroup.com/articles/headings-pickup-lines/).
5. Takeaways: the IMPORTANT callout under each numbered section, which states the section's point.
6. First words of each paragraph, bullet and table row: the thing that the line is about. Readers see only [the first two words](https://www.nngroup.com/articles/first-2-words-a-signal-for-scanning/).
7. Figures, tables and callouts: each states its point in its caption or its first line.

### 1.2 The scan tests

An agent runs every test except the five-second test by itself. The five-second test needs a person, or an agent that sees only the figure or the first screen.

| Test | Do this | Pass when | Flag automatically |
|---|---|---|---|
| Headings only | Read only the title and the headings. | The reader can say what the document concludes, and where each answer is. | A question, a generic word, or a heading over 8 words |
| First lines | Read only the takeaway under each numbered section, and the first sentence under each subsection. | The argument holds, and a reader new to the subject understands each line without the text below it. | A numbered section with no takeaway, or a first sentence that opens with filler, such as "This section" |
| First screen | Look at the top without a scroll. | The main point is there. | A main point below line 20 |
| Five seconds | Run [Perfetti's five-second test](https://web.archive.org/web/20150111184311/http://www.uie.com/articles/five_second_test): show the first screen or a figure for five seconds, hide it, and ask what it said. | The reader names the main point. | None |
| Stuck test | Ask of each line: "If this were deleted, would the reader be stuck?" | Every answer is yes. | Repeated sentences and filler phrases |

---

## 3 Principles that apply to every line

> [!IMPORTANT]
> Every line serves one idea, under the point that it supports, with names, numbers and examples in place of claims.

| Principle | Not this | This |
|---|---|---|
| Group points under the point that they support, as in the [Minto pyramid](https://www.barbaraminto.com/). | A flat list of 12 risks | 3 risk groups (data, access, availability), each with its risks |
| Give each paragraph, bullet and figure [one idea](https://developers.google.com/tech-writing/one/paragraphs). | "The service signs tokens, and a job rotates its keys each night." | Two bullets: "The service signs tokens." and "A job rotates the keys each night." |
| Show, do not tell: give numbers, names and examples, never [promotional adjectives](https://www.nngroup.com/articles/how-users-read-on-the-web/). | "The new design is significantly faster." | "p99 latency drops from 800 ms to 120 ms." |
| Use [one term for one thing](https://www.writethedocs.org/guide/writing/docs-principles/#consistent), and define it once. | "The signer", "the signing service" and "the IdP" for one component | "The IdP" everywhere, defined at first use |
| Give every document an owner and a review date. [Wrong documentation is worse than none](https://www.writethedocs.org/guide/writing/docs-principles/#current). | No owner, and last edited a year ago | "Owner: J. Smith, review by 2027-02-14" |
| State the scope, and [cover all of it](https://www.writethedocs.org/guide/writing/docs-principles/#complete). | Three of the five APIs, with no word about the other two | "Covers the 5 public APIs. Internal APIs are out of scope." |
| Mark a decision PROPOSED until the person who decides agrees, then AGREED with the date. An [architecture decision record](https://cognitect.com/blog/2011/11/15/documenting-architecture-decisions) is "proposed" until its stakeholders agree. | "Decision: the rotator runs in its own container." | "PROPOSED: the rotator runs in its own container. The design approvers decide by 2026-12-04." |
| Say whether each decision is a one-way door, hard to undo, or a two-way door, easy to undo. Amazon makes a [two-way door](https://www.sec.gov/Archives/edgar/data/1018724/000119312516530910/d168744dex991.htm) decision fast, and a one-way door decision "methodically, carefully, slowly". | "PROPOSED: add a cache in front of the IdP." | "PROPOSED: add a cache in front of the IdP. A two-way door: one setting turns it off." |
| Keep a risk to delivering the work apart from a risk to the business, such as a security, compliance or financial harm. | "Risks: the vendor contract is late, and a leaked key signs tokens." | "Delivery risk: the vendor contract is late. Business risk: a leaked key signs tokens for an attacker." |
| Give an [example](https://www.writethedocs.org/guide/writing/docs-principles/#exemplary) for the common case. | "Set the timeout as needed." | "Set `timeout: 30s`", with the YAML block that sets it |
| Keep headings and codes stable, so that links to them [keep working](https://www.writethedocs.org/guide/writing/docs-principles/#addressable). | "3 Risks" renamed to "3 Threats" after reviewers linked to it | A new section added at the end, and the old heading kept |
| Name what you refer to. A code or a number alone sends the reader to look it up. | "Run T4 from section 1.2." | "Run the five-second test." |
| Never let [color carry meaning alone](https://www.w3.org/WAI/WCAG22/Understanding/use-of-color.html), and give each figure alt text. | "Deprecated components are red." | "Deprecated components are red and labeled DEPRECATED." |

---

## 4 Write short, plain sentences

> [!IMPORTANT]
> Every sentence is short, active and plain, and states a fact, not the writer's view of it.

### 4.1 Plain sentences

Eighteen rules keep each sentence short, active and plain. They come from the [Simple English rule catalog](simple-english/references/rule-catalog.md), unless a row links to another source.

| Rule | Not this | This |
|---|---|---|
| Keep a sentence to at most 20 words for an instruction, and 25 for a description. | One 40-word sentence with three clauses | Two sentences |
| Give each sentence one fact. Join two facts only when one is the condition or the result of the other. | "The job retries twice, and each retry waits ten minutes." | "The job retries twice." and "Each retry waits ten minutes." |
| Use the [active voice](https://developers.google.com/tech-writing/one/active-voice), and name the actor. | "The key is rotated each night." | "The rotator job rotates the key each night." |
| Write an instruction in the imperative, one action to a sentence. Put a condition before the command. Name the host, the flag or the prior step that the command needs. | "You will want to get the API key before you configure the client." | "If you have no API key, get one from the dashboard. Then configure the client." |
| Use simple tenses. | "The job has completed." | "The job completed." |
| Use can, will and must. Delete should, would, may, might and could. In a rule table, MUST, SHOULD and MAY in capitals keep their [BCP 14](https://www.rfc-editor.org/info/bcp14) meaning. | "You should restart the pod." | "Restart the pod." |
| Use a verb for an action, not a noun. | "Perform compression of the file." | "Compress the file." |
| Break a noun chain of more than three words with a preposition. | "the connection pool timeout configuration value" | "the timeout value for the connection pool" |
| Keep the grammar complete: articles, "that", and no contractions. | "Ensure file exists before running." | "Make sure that the file exists before you run the command." |
| [Define a term or acronym](https://developers.google.com/tech-writing/one/words) at its first use. Keep the definition under ten words, and do not define a product or standard name. Use an acronym only if it is much shorter and appears often. Link the term to the page that defines it, when one exists. | "Send it to the OGS." | "Send it to the OttoGroup Server (OGS)." |
| Give a warning as the command first, then the risk. | "Note that data loss can occur if the flag is set in production." | "Do not use `--force` in production. The flag deletes rows." |
| Use no em-dash, no en-dash in prose, no ellipsis character and no semicolon. Name the link between the clauses. | "The key rotates nightly; old versions stay enabled." | "The key rotates each night, and old versions stay enabled." |
| Delete words that only claim importance, such as "crucial", "robust" and "simply". The [word swaps](simple-english/references/word-swaps.md) give a plain word for each. | "This crucial step simply ensures robust signing." | "This step makes sure that the IdP signs each token." |
| Use one word for one action: "make sure that" for check, verify, confirm, validate and ensure, and "configuration" for config, settings and options. | "Verify the config, then check the settings." | "Make sure that the configuration is correct." |
| Do not add a result with a comma and an "-ing" verb. Give the result its own sentence. | "The job rotates the key, making old tokens invalid." | "The job rotates the key. Old tokens then fail." |
| Do not write "not just X, it is Y", or a list of three for rhythm. | "It is not just fast: it is reliable, scalable and secure." | "p99 latency is 120 ms." |
| Use gender-neutral words: the role, or the singular "they". Never use "he" or "she" for a person whose gender the text does not need, as the [Google developer style guide](https://developers.google.com/style/pronouns#gender-neutral-pronouns) sets out. | "Each engineer runs his own tests." | "Each engineer runs their own tests." |
| Spell in one variant of English, and keep to it in every document. This standard uses US English. | "color" in one section and "colour" in the next | "color" everywhere |

### 4.2 Facts, not the writer's voice

Seven rules take the writer out of the text, so that each sentence states a fact that the reader can test.

| Rule | Not this | This |
|---|---|---|
| Do not narrate the document, its writer or its reader. Delete "we ask", "we propose", "our proposal", "this document" and "this section", and state the fact or the decision. | "We ask the security team to approve three new KMS roles." | "Three new KMS roles need Security approval." |
| State a concern as a fact about its subject. Do not say who raised it or where, and do not frame it as an opinion. | "Your review comment says that the reason is not enough." | "Section 3.4.1 rejects the option because 'rotation stays tied to the lifecycle'." |
| State the fact, and let the reader judge it. Delete each word that gives your view, such as "already", "sound", "weak" or "better", unless a linked source makes that judgment. | "The design already describes it, and its reason does not hold." | "Design v2 section 3.4.1 lists this option." |
| Give a cause as a condition and its result, or as two facts. Never tie a claim to its reason with "because". | "A response can stop the rotator alone, because a missed run refuses no tokens." | "If operators stop the rotator, the IDP keeps signing with its current key version." |
| Write what happens: who can do what, and with what result. Do not pack it into an abstract phrase. | "Separation limits the attacker to signing." | "An attacker who controls the IDP's account can sign tokens, but cannot disable key versions." |
| Name a person by their role, not their name. A name stays only in the header line and in an Owner column. | "J. Smith will agree the definition with both sides." | "Both sides will agree the definition." |
| State a claim only as wide as its source. Write "the" or "only" when one thing exists, and "a", or name each one, when several do. | "the database, the project's data store" | "the database, one of two data stores behind this service" |

These rules also hold for a page that a person reads. Name each item in plain words, and never by a task ID alone. When the team uses a tracker, link the item from those words. Say who does each step, and never write "by hand" for work that people do together.

---

## 5 Lay out the page for the scan

> [!IMPORTANT]
> Every element has one job, and the first lines of the page carry the answer.

### 5.1 Page order

Every document has these parts, in this order.

1. Title: the subject and the document type.
2. Header line: `Owner | Date | Review by | Status | Reader`. Status is DRAFT, IN REVIEW, FINAL or RETIRED. A FINAL status names its approver and date, such as "FINAL, approved by J. Smith on 2026-11-20".
3. Main point: 1 to 3 sentences, or up to 5 bullets for several takeaways, [at the top](https://www.nngroup.com/articles/formatting-long-form-content/). A document type can add a table, such as the findings table of a [research document](../../write-doc/references/types/research-document.md#92-research-document). Do not [repeat it in the first paragraph](https://guidance.publishing.service.gov.uk/writing-to-gov-uk-standards/writing-guidelines/clear-structure/).
4. Lead figure: one figure under the main point that shows the whole, as [What each part carries](#57-what-each-part-carries) sets. A decision doc puts its agreed problem and open questions first, then its summary and lead figure. A reference guide, a handoff, a merge doc and a PRD can skip it, and a small plan can open with a numbered list instead.
5. Contents list: a `Contents:` line below the main point, then one linked heading to a line. Nest a section's subsections one level under it when the reader needs them to find a part. A [table of contents](https://www.nngroup.com/articles/table-of-contents/) gives the reader an overview and direct access. The list is navigation, so the lead-in sentence and the 7-item limit for lists do not apply to it.
6. Body: numbered sections, each opening with its takeaway callout.
7. Appendix: evidence and lookup tables that the argument does not need.
8. References: each source once, as [The References list](#67-the-references-list) sets out.

Keep each file at or under 60 KiB, and split a longer document into linked files. Some Markdown editors show a larger file as raw text, so the reader sees no figures.

### 5.2 Headings

- Use sentence case, and make every heading unique in its document, as the [Google style guide](https://developers.google.com/style/headings) sets out.
- Write a section that makes one claim as a statement, such as "Tools enforce every rule that they can", so that the [heading carries the point](https://www.nngroup.com/articles/headings-pickup-lines/). Start a task heading with a verb, such as "Create the key". Write a concept or reference heading as a noun phrase, such as "Key rotation". Never start with an "-ing" word.
- Make a heading true before the reader reads its section. If the claim needs the section's content to make sense, such as "Options: option 1 shares the account", use the section's name alone, such as "Options".
- Number every body section, so that a reader can name a part. The Appendix and the References take no number. Refer to a section by its number and its name.
- Put at most 5 paragraphs under one heading. GOV.UK reviewers ask for [a heading every 3 to 5 paragraphs](https://guidance.publishing.service.gov.uk/publish-update-retire-content/standard-content-types/review-standard/).
- Put at least one sentence under each heading, before its first subheading, as [Google advises](https://developers.google.com/tech-writing/two/large-docs).

### 5.3 Prose, bullets, numbers and tables

Pick the form by the shape of the content.

| The content is | Use | Rules |
|---|---|---|
| Reasoning, where each idea depends on the last | A paragraph | At most 6 sentences. The first sentence states the point. Bullets [hide how ideas relate](https://finance.yahoo.com/news/2004-email-jeff-bezos-explains-182123490.html). |
| Items of equal weight, in no order | A bulleted list | [2 to 7 items](https://learn.microsoft.com/en-us/style-guide/scannable-content/lists), [parallel in form](https://www.nngroup.com/articles/presenting-bulleted-lists/). Nest at most one level. |
| Steps, or items in rank order | A numbered list | Only when [order or count matters](https://www.nngroup.com/articles/presenting-bulleted-lists/). One action to a step. |
| Items with two or more attributes | A table | See [Tables](#54-tables). |

[Introduce every list](https://developers.google.com/style/lists#introductory-sentences-for-lists) with a complete sentence that says what its items share, unless the heading or takeaway directly above already says it. Never use a bare label, such as "Rules:". A label [does not say what the list is about](https://www.nngroup.com/articles/presenting-bulleted-lists/).

### 5.4 Tables

Every table follows these rules. They come from the [Microsoft style guide on tables](https://learn.microsoft.com/en-us/style-guide/scannable-content/tables), except the last, which is a house rule.

- Use a table only for items with two or more attributes. A list of similar items is a list.
- Put the column that names each row on the left.
- Write precise column headers, such as "Owner", not "Name".
- Keep entries in a column parallel, and keep each cell to one line where you can.
- Write "None" in an empty cell. Never leave it blank.
- Use at most 5 columns. Move a lookup table that the argument does not need to the Appendix.

### 5.5 Emphasis and code

- Bold only the few words that a scanner must not miss: [sparingly, and never just to strengthen your tone](https://www.nngroup.com/articles/formatting-long-form-content/). Use at most one bold phrase in a section. Never bold a whole sentence or a label at the start of a line.
- Write a term list as "Term: definition", without bold. The term already sits in the [first two words](https://www.nngroup.com/articles/first-2-words-a-signal-for-scanning/), where the scanner looks.
- Put commands, paths, identifiers and values [in code format](https://developers.google.com/style/code-in-text).
- Put a command that the reader runs in a fenced code block, never in a table. A table wraps the command, and gives no copy button. Name the tool, the file or the setting in the table instead.
- Use no emoji.

### 5.6 Callouts

Each numbered section opens with a takeaway callout, and a document holds at most two other callouts.

- Open each numbered section with an IMPORTANT callout that states its takeaway in 1 or 2 sentences. [Scanners notice callouts](https://www.nngroup.com/articles/formatting-long-form-content/). A subsection states its point in its first sentence, unless its heading already states it.
- Write each takeaway for a reader who has read only the main point and the takeaways above it. Use no term, count or code that only its own section explains, and say what the point means for the reader. Not "Three services share one name, the registered type, from the gateway to the signer", but "In production, the signer accepts a request only from a gateway that carries a registered type".
- Besides the takeaways, use at most two callouts in a document, and never two in a row. [GitHub limits alerts to one or two for each article](https://docs.github.com/en/get-started/writing-on-github/getting-started-with-writing-and-formatting-on-github/basic-writing-and-formatting-syntax#alerts), and [readers skip notices outside their focus](https://developers.google.com/style/notices).
- Never put what the reader needs to succeed in a NOTE. Put it in the text, or in the takeaway.
- Give each callout type one meaning, as [GitHub defines them](https://docs.github.com/en/get-started/writing-on-github/getting-started-with-writing-and-formatting-on-github/basic-writing-and-formatting-syntax#alerts):

| Callout | Use it for |
|---|---|
| NOTE | Useful information that the reader can skip and still succeed |
| TIP | A better or easier way to do something |
| IMPORTANT | Information that the reader needs to reach the goal, such as the takeaway of a numbered section |
| WARNING | Urgent information that prevents a problem now |
| CAUTION | The risk or bad outcome of an action |

### 5.7 What each part carries

Lead with a diagram, and let the text carry only what the diagram cannot.

| Part | Carries |
|---|---|
| Diagram | The parts, the links between them, the flows and the grouping |
| Text | The headings, each claim with its source, causes, conditions, negations, definitions and decisions |
| Table | Exact values that the reader looks up |
| Alt text | What the figure shows, in words, for a reader who cannot see it |

- Open each body section with its takeaway, then its figures. Give each figure a "Figure N:" heading, one level below the heading that holds it.
- On a page of a codebase's docs, a figure has no heading, as its [page form](../../write-doc/references/types/codebase-docs.md#the-page-form) sets.
- Put at most 5 one-line notes under a figure. Each note adds what the figure cannot show, and cites the figure's numbers, and its letters when it has them.
- Fold detail over about 100 words in a `<details>` block, whose summary names what it holds. Never fold a claim, a takeaway or a decision. publish-doc flattens each fold for a target that cannot show one.

---

## 6 Back every fact with a source

> [!IMPORTANT]
> A reader trusts a fact only when they can open its source. A rule, an instruction or the document's own decision needs no source.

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

## 9 Write each document type in its own shape

> [!IMPORTANT]
> Each type sets its reader, its main point, its length and its body sections.

The [page order](#51-page-order) holds around them, and the figures for each type are in [Which diagrams each document type needs](../../draw-figure/references/figures.md#74-which-diagrams-each-document-type-needs).

| Type | Reader | Main point | Length, at most |
|---|---|---|---|
| [Decision doc](../../write-doc/references/types/decision-doc.md#91-decision-doc) | The person who decides | The agreed problem, then the decision asked, the recommendation, and the date it is needed | 600 words before the Appendix, besides the question map |
| [Research document](../../write-doc/references/types/research-document.md#92-research-document) | The person who asked the question | The answer, then a table of the findings, each with its confidence and why it matters | 750 words before the Appendix |
| [Design document](../../write-doc/references/types/design-document.md#93-design-document) | The reviewers who approve the design | The design in 3 sentences, and the approval asked | 750 words for a small change, 5,000 for a large project |
| [Threat model](../../write-doc/references/types/threat-model.md#94-threat-model) | The system owner and the security reviewer | The number of threats for each response, and who accepted each risk | No limit |
| [PRD](../../write-doc/references/types/prd.md#95-prd) | The product team | The goal, its success measure and the target release | 750 words before the Appendix, with links to the detail |
| [BRD](../../write-doc/references/types/brd.md#96-brd) | The business sponsor | The business need, and the objective that it serves | 1,000 words before the Appendix |
| [Knowledge-sharing explainer](../../write-doc/references/types/explainer.md#97-knowledge-sharing-explainer) | A person who must understand a system before they work on it | The one idea that the reader leaves with | 1,000 words |
| [Reference guide](../../write-doc/references/types/reference-guide.md#98-reference-guide) | A person in the middle of a task | What the guide covers, and how it is ordered | No limit |
| [Handoff](../../write-doc/references/types/handoff.md#99-handoff) | Whoever takes the work next | Where the work stands, and the one next action | 1,000 words before the Appendix |
| [Plan](../../write-doc/references/types/plan.md#910-plan) | The person who approves the order of the work | The parts in order, where the build ends, and what needs approval | No limit |
| [Merge doc](../../write-doc/references/types/merge-doc.md#911-merge-doc) | The reviewer who approves the merge | What changed for the user, and the one thing that makes the merge safe or risky | 750 words before the Appendix |
| [Outcome review](../../write-doc/references/types/outcome-review.md#912-outcome-review) | The person who decides whether the work continues | Whether the outcome changed for the customer, by how much, and the recommended call | 750 words before the Appendix |
| [README](../../write-doc/references/types/codebase-docs.md#913-codebase-docs) | A stranger who decides on one screen whether the project is for them | What it does, and for whom | 500 words, besides its tables |
| [Context page](../../write-doc/references/types/codebase-docs.md#913-codebase-docs) | Anyone, technical or not | What the system does for the person who uses it | 300 words |
| [Containers page](../../write-doc/references/types/codebase-docs.md#913-codebase-docs) | A developer who will change the system | How the work is split between the parts | 500 words |
| [Component page](../../write-doc/references/types/codebase-docs.md#913-codebase-docs) | A developer about to change one part | The rule that explains how the part is designed | 500 words |
| [Install page](../../write-doc/references/types/codebase-docs.md#913-codebase-docs) | A person who wants it running now | What the reader needs first, with the minimum version | No limit |
| [How-to guide](../../write-doc/references/types/codebase-docs.md#913-codebase-docs) | A person in the middle of a task, who wants its steps | When to do the task, and what the reader has at the end | 400 words |

A decision doc, design document, PRD, BRD and threat model are built one decision at a time. Write each section once the decision that it waits on is settled, as the comment above each section of the template names. The research document, explainer, reference guide, handoff, plan, merge doc and outcome review are drafted whole, then reviewed once. So is each page of a codebase's docs.

A page of a codebase's docs, from the README to the how-to guide in the table, has [its own page form](../../write-doc/references/types/codebase-docs.md#the-page-form) in place of the page order.

Count the length in the words that a reader reads: the main point, the body and its tables. Do not count the title, the header line, the Contents list, link addresses or code blocks.

If your organization mandates a template for a type, use its sections in its order, and apply this standard to the words inside each section. Leave out content that fails the [stuck test](#12-the-scan-tests), but keep what the organization's review needs to accept the document. A template used word for word keeps its own headings, with no numbers, Contents list or takeaways.

A [custom template](lookup.md#a-custom-template-sets-the-shape) is a mandated template too, and it also replaces the length and the figures of its type.

A house template keeps its own emphasis and spelling, such as the one bold sentence of a decision doc's problem statement.
