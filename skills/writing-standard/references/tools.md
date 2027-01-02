# tools: reader-first writing standard

Contents:

- [12 Tools enforce every rule that they can](#12-tools-enforce-every-rule-that-they-can)

---

## 12 Tools enforce every rule that they can

> [!IMPORTANT]
> A tool tests each rule that has a pass or fail answer in the text, so that the rule holds [every time](https://code.claude.com/docs/en/best-practices). A reviewer judges the rest.

### 12.1 The tools

| Tool | Does | Today |
|---|---|---|
| [Scan checker](../scripts/scan_check.py) | Tests links to files and headings, banned words and characters, lists over 7 items, numbered sections, the Contents list, the takeaway callouts, the References list, the writer's voice, names and gendered pronouns, plain-text citations and codes, acronyms with no expansion, British spelling and the shape of a research document. With `--publish`, it lists each local link. Prints the first line under each heading | Built. Run `python3 <skill>/scripts/scan_check.py <file>` |
| [Reference numberer](../scripts/number_references.py) | Rebuilds the References table: numbers each source in the order of its first link, and drops each row that the text no longer links | Built. Run `python3 <skill>/scripts/number_references.py <file>` |
| Templates, one for each type in [9 Types](rules.md#9-write-each-document-type-in-its-own-shape) | Starts each new document with its header line, main point, Contents list, body sections and References | Built, in [assets/templates](../../write-doc/assets/templates/) |

A user or a team turns off each style check by name, with `checks-off: spelling, word` in the [settings](../scripts/settings.py). These names work: `acronym`, `bold`, `command`, `contents`, `figure`, `length`, `list`, `name`, `number`, `page`, `project`, `pronoun`, `research`, `size`, `spelling`, `takeaway`, `voice` and `word`. The checks for links, citations, codes, References, counts, local links and task IDs always run, and so does the test for a research finding with no source, confidence or evidence.

In the tables below, "Today" says where each test runs now: in the scan checker, or nowhere yet ("Not built").

### 12.2 Tests for the page and the headings

| Rule | The tool fails the document when | Today |
|---|---|---|
| [Header line](rules.md#51-page-order) | The line is missing, does not start with the project, or has a wrong status. A FINAL status names no approver | Scan checker for the first two |
| [Review date](rules.md#3-principles-that-apply-to-every-line) | The review date is past, and the status is not RETIRED | Not built |
| [Main point](rules.md#12-the-scan-tests) | The main point ends after line 20, or a body heading comes before it | Not built |
| [Contents list](rules.md#51-page-order) | The document has no Contents list below the main point, or lists its sections on one line | Scan checker |
| [File size](rules.md#51-page-order) | A file is over 60 KiB | Scan checker |
| [Headings](rules.md#52-headings) | A heading is a question, a generic word such as "Introduction", over 8 words, in title case, a repeat, or starts with an "-ing" word | Not built |
| [Text under headings](rules.md#52-headings) | A subheading follows its heading with no sentence between them, or a heading holds over 5 paragraphs | Not built |
| [Takeaways](rules.md#56-callouts) | A numbered section does not open with an IMPORTANT callout, or the callout runs over 2 sentences | Scan checker for a missing callout. The rest is not built |
| [Numbered sections](rules.md#52-headings) | A body section, other than the Appendix and the References, has no number | Scan checker |

### 12.3 Tests for sentences and layout

| Rule | The tool fails the document when | Today |
|---|---|---|
| [Sentence length](rules.md#4-write-short-plain-sentences) | A sentence runs over 25 words | Not built |
| [Punctuation](rules.md#4-write-short-plain-sentences) | The text holds an em-dash, an en-dash, an ellipsis character or a semicolon, outside code and quotes | Scan checker |
| [Plain words](rules.md#4-write-short-plain-sentences) | The text holds "should", "would", "may", "might", "could", a contraction or "has been", outside code and quotes | Scan checker, apart from "would" |
| [Narration](rules.md#42-facts-not-the-writers-voice) | The text holds "we ask", "we propose", "our proposal", "this document" or "this section", outside code and quotes | Scan checker |
| [Writer's voice](rules.md#42-facts-not-the-writers-voice) | The text holds "because", "your comment", "raised by", "clearly" or "obviously", outside code and quotes | Scan checker |
| [Names and pronouns](rules.md#42-facts-not-the-writers-voice) | The body names a person, as an initial and a surname, or uses "he", "she" or their other forms | Scan checker, which skips the header line and an Owner column |
| [Task IDs](rules.md#42-facts-not-the-writers-voice) | A line outside fenced code holds a task ID that matches a pattern in the settings file: the project's when it names some, or else the user's | Scan checker, only when a settings file names ID patterns |
| [Acronyms](rules.md#41-plain-sentences) | An acronym has no expansion anywhere in the document, and is not a product or standard name | Scan checker, as a heuristic: fix each finding, or say why it stays |
| [Spelling](rules.md#41-plain-sentences) | The text holds a British spelling, such as "colour", outside code and quotes | Scan checker, for common British spellings |
| [Lists](rules.md#53-prose-bullets-numbers-and-tables) | A list has 1 item or over 7, or follows neither a sentence, a heading nor a takeaway | Scan checker for over 7. The rest is not built |
| [Tables](rules.md#54-tables) | A table has over 5 columns, or an empty cell | Not built |
| [Bold](rules.md#55-emphasis-and-code) | A section holds more than one bold phrase, a line starts with bold, or a whole sentence is bold | Scan checker |
| [Callouts](rules.md#56-callouts) | A document holds over 2 callouts besides the takeaways, two in a row, or a type outside the five | Not built |

### 12.4 Tests for sources, figures and document types

| Rule | The tool fails the document when | Today |
|---|---|---|
| [Links](evidence.md#62-how-to-link) | A link to a file or a heading does not resolve | Scan checker |
| [Web links](evidence.md#62-how-to-link) | A web link returns HTTP 404 or 410 | Not built |
| [Link text](evidence.md#62-how-to-link) | The link text is "here", "this page" or "click here", or a URL stands bare in a sentence | Not built |
| [References](evidence.md#67-the-references-list) | The last section is not "References", a source that the text links is missing from it, or a source is listed twice | Scan checker. For a document in several files, pass the files in reading order with `--document` |
| [Codes](evidence.md#65-codes) | A code is used but defined nowhere, or an `EV-` code has no entry in the Evidence appendix. A code or a section number in the text is not a link | Scan checker for a code or section number outside a link. The rest is not built |
| [Local links](../../publish-doc/references/publish.md#63-versions-quotes-and-local-links) | A page to publish links a local file | Scan checker, with `--publish` |
| [Counts](evidence.md#61-what-needs-a-source) | In a research document with an `EV-` entry, a sentence states a count and does not link the entry, or a finding's heading does and the finding never links it | Scan checker, as a heuristic: link the entry, or say why the number is no count of yours |
| [Confidence](evidence.md#64-confidence) | A finding in a research document has no HIGH, MEDIUM or LOW in its first line | Scan checker |
| [Research page](../../write-doc/references/types/research-document.md#the-page) | The page has no table with a Source column, a finding with no link, a section, or no proof file. It is over 7 findings or 400 words | Scan checker |
| [Research findings](../../write-doc/references/types/research-document.md#the-proof-file) | A finding in the proof file has no "Why it matters:" line, holds a paragraph, or has fewer than 2 or over 5 evidence bullets. The Implications section holds a recommendation | Scan checker |
| [Figures](../../draw-figure/references/figures.md#75-what-a-figure-holds) | A figure is not one `.drawio.svg`, misses a mark of the bar, has letters that the text does not use, lacks a letter that the text uses, has text that touches a line or shape, or is over 1,250 px wide. Its "Figure N:" heading is at the wrong level, it has no alt text or over 5 notes, or a typed document has no lead figure | Scan checker, through the drawing helper's `check()` |
| [Commands](rules.md#55-emphasis-and-code) | A table cell holds a command that a reader can run | Scan checker, as a heuristic: move the command, or say why it is only a name |
| [Body sections](rules.md#9-write-each-document-type-in-its-own-shape) | A body section that the type requires is missing, or out of order | Not built |
