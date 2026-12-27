---
name: check-facts
description: Check each claim in an input against its source of truth, and give each claim a verdict with a link, or UNRESOLVED. Use it when the research-sources skill sends you here, or when the user names this phase.
---

# Audit

Who starts it: the agent, when `research-sources` or another skill's step sends it here, or the user names this phase.

## Load

Read these files in one message, as parallel calls. Skip a file only when its full text is visible in this conversation, and read it again after a compaction.

- How to research, how far to trust a source, the evidence rules, research with agents, and how to report: [research-guide.md](../research-sources/references/research-guide.md)
- The source cards and the routing table: the active `sources.md` that the lookup names: a custom `sources.md`, or [sources.md](../research-sources/references/sources.md)
- Credentials and safety: [safety.md](../writing-standard/references/safety.md)
- The custom-file lookup: [lookup.md](../writing-standard/references/lookup.md)

## Steps

Before step 1, run the lookup in [lookup.md](../writing-standard/references/lookup.md), unless this conversation already holds its result. When it names a custom `sources.md`, read that file in place of `sources.md` in step 2.

1. List each claim in the input. Each one is a LEAD, as [How far to trust a source](../research-sources/references/research-guide.md#2-how-far-to-trust-a-source) sets out.
2. Route each claim through [Routing](../research-sources/references/sources.md#4-routing) to its source, and read that source's card in [Sources](../research-sources/references/sources.md#3-sources).
3. Read that source again, at the version that the [Evidence rules](../research-sources/references/research-guide.md#5-evidence-rules) name.
4. Give each claim a verdict with a link to the source that you read, or name it UNRESOLVED with the source and the query, as [How to research](../research-sources/references/research-guide.md#1-how-to-research) sets out.
5. Report by [Report what you found](../research-sources/references/research-guide.md#8-report-what-you-found).

## Done when

Each claim has a verdict with a link to the source that you read, or is UNRESOLVED, and the answer has the form that [Report what you found](../research-sources/references/research-guide.md#8-report-what-you-found) sets, ready for the hand-over.

## Next

The hand-over, as [Report what you found](../research-sources/references/research-guide.md#8-report-what-you-found) sets out.
