---
name: review-doc
description: Review a document against the reader-first writing standard and report findings without editing. Use it when the writing-standard skill sends you here, or when the user names this phase.
---

# Review

```text
type and reader ──► test ──► the reviewer brief ──► findings ──► the user chooses
                                                        (no edits)
```

Who starts it: the agent, when `writing-standard` or another skill's step sends it here, or the user names this phase.

## Load

Read these in one message, as parallel calls. Skip one that you already hold, unless a compaction came since.

- Rules for every document: [common.md](../writing-standard/references/common.md)
- The security floor: [safety.md](../writing-standard/references/safety.md)
- The custom-file lookup: [lookup.md](../writing-standard/references/lookup.md)
- The sentence, layout and type rules: [rules.md](../writing-standard/references/rules.md)
- The source rules: [evidence.md](../writing-standard/references/evidence.md)
- The reader: [readers.md](../writing-standard/references/readers.md)
- The test and review steps, and the brief: [review.md](references/review.md)
- The local-link rules: [publish.md](../publish-doc/references/publish.md)
- With figures only: [figures.md](../draw-figure/references/figures.md)
- The type's file: `../write-doc/references/types/<type>.md`
- The active template to compare with, which the lookup names. That is a custom one, or `../write-doc/assets/templates/<type>.md`.

For a page of a codebase's docs:

- The type's file is [codebase-docs.md](../write-doc/references/types/codebase-docs.md). A reference guide or an explainer needs its own too.
- The [templates guide](../write-doc/assets/templates/README.md) names the template.

## Steps

Before step 1, run the lookup in [lookup.md](../writing-standard/references/lookup.md), unless this conversation already holds its result.

- Do not edit the document. The user asked for a list of fixes, and an edit takes that choice from them.
- A custom template [sets the shape](../writing-standard/references/lookup.md#a-custom-template-sets-the-shape). Review against it, and not the built-in sections.
- When your harness cannot load a skill from a skill, read its file: `../<skill name>/SKILL.md`.

1. Take the type from the title, and the reader from the header line.
2. Do the test step, by [Test](references/review.md#104-test). Report its findings, and do not fix them.
3. Follow [the reviewer brief](references/review.md#reviewer-brief) yourself. Save or show the findings in its format.
4. Judge the rules of [Rules that a reviewer judges](references/review.md#125-rules-that-a-reviewer-judges).

Start a reviewer agent only as [The reviewer agent](references/review.md#113-the-reviewer-agent) allows.

For step 1:

| Case | Do |
|---|---|
| The title names no type | Run `choose-doc-type` for the type and the reader only. Then read the type's file |
| A page of a codebase's docs | Take both from its row in [the types table](../writing-standard/references/rules.md#9-write-each-document-type-in-its-own-shape) |
| It follows an organization's template | Choose the type as above. The template sets the sections and their order |

Do not search the skill folders for an organization's template.

## Done when

The findings are reported in the format of [the reviewer brief](references/review.md#reviewer-brief).

## Next

Hand over, by [Hand over](../writing-standard/references/common.md#115-hand-over).
