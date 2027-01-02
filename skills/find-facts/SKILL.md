---
name: find-facts
description: Answer a research question by searching the sources that the research guide routes it to, and link each fact to its source of truth. Use it when the research-sources skill sends you here, or when the user names this phase.
---

# Research

```text
question ──► its row in Routing ──► first sources, then also ──► rate the evidence ──► report, each fact linked
```

Who starts it: the agent, when `research-sources` or another skill's step sends it here, or the user names this phase.

## Load

Read these in one message, as parallel calls. Skip one that you already hold, unless a compaction came since.

- How to research, trust a source, weigh evidence and report: [research-guide.md](../research-sources/references/research-guide.md)
- The source cards: the active `sources.md`, which is a custom one that the lookup names, or [sources.md](../research-sources/references/sources.md)
- Credentials and safety: [safety.md](../writing-standard/references/safety.md)
- The custom-file lookup: [lookup.md](../writing-standard/references/lookup.md)

## Steps

Before step 1, run the lookup in [lookup.md](../writing-standard/references/lookup.md), unless this conversation already holds its result.

A custom `sources.md` takes the place of the built-in one in every step.

1. Find the row for your question in [Routing](../research-sources/references/sources.md#4-routing).
2. Search its FIRST sources, then its ALSO sources, each through its card in [Sources](../research-sources/references/sources.md#3-sources).
3. Rate each source by [How far to trust a source](../research-sources/references/research-guide.md#2-how-far-to-trust-a-source).
4. Apply the [Evidence rules](../research-sources/references/research-guide.md#5-evidence-rules) before you conclude anything.
5. Read [Credentials and safety](../writing-standard/references/safety.md#7-credentials-and-safety) before you touch a credential.
6. Research inline, in this session, by [Research with agents](../research-sources/references/research-guide.md#6-research-with-agents). Start a research subagent only when the owner asks for one.
7. Report by [Report what you found](../research-sources/references/research-guide.md#8-report-what-you-found).

## Done when

- Each fact links to the source of truth that you read.
- Each empty search is named UNRESOLVED.
- The answer has the form that [Report what you found](../research-sources/references/research-guide.md#8-report-what-you-found) sets.
- For a research document, the `writing-standard` skill runs next.

## Next

1. When `writing-standard` or one of its phases, such as `choose-doc-type`, sent you here, return to its next step.
2. For a research document, run the `writing-standard` skill, or read `../writing-standard/SKILL.md`.
3. Otherwise, the hand-over, by [Report what you found](../research-sources/references/research-guide.md#8-report-what-you-found).
