# Research guide: where knowledge lives, and how agents search it

Reader: people who research a question for a document or a decision, and the AI agents that research for them

Search every source that [Routing](sources.md#4-routing) lists for the question, cite only a source of truth, and record each empty search as UNRESOLVED.

Contents: [1 How to research](#1-how-to-research) | [2 Trust](#2-how-far-to-trust-a-source) | [3 Sources](sources.md#3-sources) | [4 Routing](sources.md#4-routing) | [5 Evidence rules](#5-evidence-rules) | [6 Agents](#6-research-with-agents) | [7 Safety](../../writing-standard/references/safety.md#7-credentials-and-safety) | [8 Report](#8-report-what-you-found)

---

## 1 How to research

> [!IMPORTANT]
> Read each hit in the source itself, cite only a SOURCE OF TRUTH, and record each empty search as UNRESOLVED.

1. Find the question's row in [Routing](sources.md#4-routing).
2. Search every FIRST and ALSO source. Use a NOT source only to find a lead.
3. Read each hit in the source itself before you cite it.
4. Cite only a SOURCE OF TRUTH, as [How far to trust a source](#2-how-far-to-trust-a-source) defines it. Use any other source only to find one.
5. Record each search that found nothing as UNRESOLVED, with the source and the query.
6. Answer a small question in the reply, in at most 300 words: the answer first, then one line for each finding with its linked source. Write a [research document](../../write-doc/references/types/research-document.md#92-research-document) when the owner asks for one, or when the answer needs 3 or more findings or more than 300 words. If the owner asks for a chat answer anyway, keep it to 300 words, and put the detail in a file that the reply links. Before you send, count the words that the reader reads. If the count is over 300, move the queries, the caveats and the limits to the linked file.
7. Write the research that a task needs, such as the facts behind a design or a page, to a research document in the `research/` folder of the repository, or of the working folder when there is no repository, even when the reply is short. A later session then finds it in the repository, not in a chat log. Write one research document for each distinct question. If the questions are too many for one session, stop and split them, and never cut the research short.

The owner is the person who asked the question, or the person that the agent works for.

Two more rules hold for every search:

- Search first the sources most likely to hold the answer, and drop a source once it proves a dead end.
- Research a topic before you call it out of scope or not feasible. A second-hand fact, such as a claim in a handoff or a memory, is only a lead.

---

## 2 How far to trust a source

> [!IMPORTANT]
> Rate every source with one of four words, and cite only a SOURCE OF TRUTH.

Each card in [Sources](sources.md#3-sources) gives one of these ratings.

| Rating | What it is | Use it to |
|---|---|---|
| SOURCE OF TRUTH | The system that holds the record | Cite it |
| PROJECTION | A copy of the record, which can lag it | Find the source of truth |
| SUMMARY | Text that a tool generated from records | Find the pages behind it |
| LEAD | A pointer, such as a memory or a handoff | Find the source, then read the source again |

---

## 5 Evidence rules

> [!IMPORTANT]
> An empty search is UNRESOLVED, not absent, and every claim names the version that it read.

- A search that finds nothing is UNRESOLVED. Read the file or page directly before you conclude that something is absent.
- Read the right version: the environment's own branch, the pull request ref, or a pinned commit.
- Find out who answered before you decide what is broken. A 403 can come from a proxy, a bot rule or the application.
- Give a query that the reader can run again: the query in a code block, and its UTC window inside the query or in the sentence that introduces it. A window given only elsewhere in the answer does not count.
- Count with a set comparison: list the items in each source, and compare the lists. Never compare two totals, and never count from a sample: two equal totals can hold different items.
- Page through every listing, and compare the count that you read with the count that you expected. GitHub's GraphQL API returns [at most 100 items](https://docs.github.com/en/graphql/overview/rate-limits-and-query-limits-for-the-graphql-api#node-limit) on one page.
- Save command output that has no web address under `research/evidence/<date>-<topic>/`, and link that file as its source. A value that you measured or extracted, such as a count, is the exception in a document: link its Evidence entry in the Appendix, and let the entry link the file, as [What needs a source](../../writing-standard/references/evidence.md#61-what-needs-a-source) sets.

---

## 6 Research with agents

> [!IMPORTANT]
> Research inline, in this session, unless the owner asks for agents.

- Search and read each source yourself, in this session. Inline research is faster, and costs fewer tokens than an agent that loads the context again.
- Read each claim that a handoff, a note or another agent gives in its source before you rely on it. A claim can report what its source did not say.

---

## 8 Report what you found

- Answer a small question in the reply, with a linked source for each fact.
- Write a research document when the user asks for one, or when the answer has 3 or more findings. Load the writing-standard skill for it, and follow section 9.2 of the [writing standard](../../write-doc/references/types/research-document.md). Save it in the `research/` folder of the repository, or of the working folder when there is no repository, as [How to research](#1-how-to-research) sets out.
- Name each search that found nothing as UNRESOLVED, with the source and the query. An empty search is not proof that something is absent.
- A research document is a page and a [proof file](../../write-doc/references/types/research-document.md#the-proof-file). Put the confidence, each UNRESOLVED search and the evidence in the proof file.
- End the proof file with the References table that [The References list](../../writing-standard/references/evidence.md#67-the-references-list) sets. Keep the source link in each evidence bullet as well: the reader needs the link beside each fact, and the list beside the whole document.
- When you save the answer to a file and also reply in chat, the reply still links each fact to its source. The user reads the reply first, and a link that sits only in the file is a missing link.
