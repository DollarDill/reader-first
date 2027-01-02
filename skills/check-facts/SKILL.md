---
name: check-facts
description: Check each claim in an input against its source of truth, and give each claim a verdict with a link, or UNRESOLVED. Use it when the research-sources skill sends you here, or when the user names this phase.
---

# Audit

```text
each claim ──► its source of truth ──► read it again ──┬─► verdict, with a link
 (a lead)                                              └─► UNRESOLVED, with the query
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

1. List each claim. Each one is a LEAD, by [How far to trust a source](../research-sources/references/research-guide.md#2-how-far-to-trust-a-source).
2. Route each claim through [Routing](../research-sources/references/sources.md#4-routing) to its source. Read that source's card in [Sources](../research-sources/references/sources.md#3-sources).
3. Read the source again, at the version that the [Evidence rules](../research-sources/references/research-guide.md#5-evidence-rules) name.
4. Give each claim a verdict, by [How to research](../research-sources/references/research-guide.md#1-how-to-research).
   - It links to the source that you read, or it is UNRESOLVED, with the source and the query.
5. Report by [Report what you found](../research-sources/references/research-guide.md#8-report-what-you-found).

## Done when

- Each claim has a verdict with a link, or is UNRESOLVED.
- The answer has the form that [Report what you found](../research-sources/references/research-guide.md#8-report-what-you-found) sets, ready for the hand-over.

## Next

The hand-over, by [Report what you found](../research-sources/references/research-guide.md#8-report-what-you-found).
