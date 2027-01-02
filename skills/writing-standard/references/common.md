# common: reader-first writing standard

Contents:

- [0 The rules for every document](#0-the-rules-for-every-document)

---

## 0 The rules for every document

> [!IMPORTANT]
> Ten rules govern every line of every document. The numbered sections hold the detail and the evidence for each.

Shape the document for the scan:

1. Name the reader in the header line. Write only what they need and do not already know.
2. Put the answer, the decision or the ask on the first screen, before any context.
3. Write headings that make sense alone. Front-load them. Never use a question or a generic word such as "Introduction".
4. Number each body section, and list the sections under the main point in a Contents list, one section to a line. Open each section with an IMPORTANT callout that states its takeaway.
5. Start each paragraph, bullet and table row with the thing that it is about.

Write each line to earn its place:

6. Keep each fact in one place. Repeat only the context that a reader needs, as one line and a link.
7. Link the words that name a source, and list each source once in a References section at the end. Never link "here". The other evidence rules are in [Back every fact with a source](evidence.md#6-back-every-fact-with-a-source).
8. State what is true now. The header line gives the status.
9. Write short sentences in the active voice: at most 20 words for an instruction, and 25 for a description. The other word rules are in [Write short, plain sentences](rules.md#4-write-short-plain-sentences).
10. Draw diagrams in draw.io.

A page of a codebase's docs, such as a README, is public. Its [page form](../../write-doc/references/types/codebase-docs.md#the-page-form) replaces the header line, the section numbers, the Contents list, the callouts, the figure headings and the References section.

A research document is [one page](../../write-doc/references/types/research-document.md#the-page) with no section numbers, Contents list, callouts or References section.

Its [proof file](../../write-doc/references/types/research-document.md#the-proof-file) holds the References.

A merge doc is one screen. Its [type file](../../write-doc/references/types/merge-doc.md#911-merge-doc) replaces the header line, the section numbers, the Contents list, the callouts and the References section.

Before a document is final, run the five [scan tests](rules.md#12-the-scan-tests): headings only, first lines, first screen, five seconds, and the stuck test. The stuck test deletes each line, word and claim whose loss would not leave the reader stuck.

### 11.4 Rules only an agent needs

Sources and tests:

- Cite only a source that you opened in this session. Never cite from memory or from a search excerpt.
- Copy each quote from the text that you fetched, word for word.
- Show the [evidence for each test](https://code.claude.com/docs/en/best-practices): the command and its output.

Asks to the owner:

- Settle the small choices yourself, such as the wording and the order, and list each one in the reply so that the owner can change it. Ask only when the answer changes the document's main point or its scope, and give your recommendation first.
- Name the file and the section in each question. When the settings file names an open command, open the document there.
- When the settings file says how the owner wants questions and decisions, follow it in place of these defaults.
- Decide a conflict between two rules yourself. Log it as "DECIDED, for review" in the decision log, and tell the owner.

Records for later sessions:

- Keep a topic that the owner cut as out of scope out of every later draft. Name it in the document's Out of scope section, or in the project's decision log, so that a later session sees the cut.
- Write each instruction for later sessions into the instruction file that the settings file names, or `AGENTS.md` when none is named.
- Keep a file that an agent reads at every start to what the current work needs. Move a survey to a dated research document, and link it.
- Record each decision in the document's Decision section, and also in the tracker that the settings file names, if it names one.

### 11.5 Hand over

A reply is short: a diagram first, as boxes and arrows in a code block, then a line or two, then one question. A table is text, and no diagram. Leave out each part below that the reader does not need now.

When an agent hands over a document, its reply has five parts, in this order:

1. Result: the headline in one or two lines, then the file, where it is open, its status and the commit.
2. What changed, in the reader's terms.
3. Decisions for the owner's review, each by its name and its code.
4. What the stuck test cut.
5. One next action for the owner.
