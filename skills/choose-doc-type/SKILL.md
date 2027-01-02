---
name: choose-doc-type
description: Choose the reader, the document type and the main point for a new reader-first document, and write its plan lines. Use it when the writing-standard skill sends you here, or when the user names this phase.
---

# Classify

```text
who reads it ──► what must they do ──► the type ──► plan lines ──► write-doc
```

Who starts it: the agent, when `writing-standard` or another skill's step sends it here, or the user names this phase.

## Load

Read these in one message, as parallel calls. Skip one that you already hold, unless a compaction came since.

- Rules for every document: [common.md](../writing-standard/references/common.md)
- The security floor: [safety.md](../writing-standard/references/safety.md)
- The custom-file lookup: [lookup.md](../writing-standard/references/lookup.md)
- The reader: [readers.md](../writing-standard/references/readers.md)
- The type and the plan: [classify.md](references/classify.md)

## Steps

Before step 1, run the lookup in [lookup.md](../writing-standard/references/lookup.md), unless this conversation already holds its result.

A custom template whose name fits the request is the type to choose. It [sets the shape](../writing-standard/references/lookup.md#a-custom-template-sets-the-shape), and a new name adds a type.

1. Name the reader, by [Name the reader](../writing-standard/references/readers.md#21-name-the-reader). Pick one of [the six readers](../writing-standard/references/readers.md#22-the-six-readers).
2. Choose the type, by [what the reader must do](references/classify.md#8-choose-the-document-type-by-what-the-reader-must-do).
3. Write the plan lines, by [Plan](references/classify.md#101-plan).
4. Show the owner the plan and the outline when [Each step, for an agent](references/classify.md#112-each-step-for-an-agent) says to.
5. When the main point needs facts that you do not have, run the `research-sources` skill first, or read `../research-sources/SKILL.md`.

## Done when

- For a new document, the Plan row of [the six-step table](references/classify.md#101-plan) is met.
- When `review-doc` or `write-doc` sent you, the type and the reader are chosen, with no plan lines.

## Next

- When `review-doc` or `write-doc` sent you, return to its next step.
- Otherwise run the `write-doc` skill, or read `../write-doc/SKILL.md`.
