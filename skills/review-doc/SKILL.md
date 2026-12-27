---
name: review-doc
description: Review a document against the reader-first writing standard and report findings without editing. Use it when the writing-standard skill sends you here, or when the user names this phase.
---

# Review

Who starts it: the agent, when `writing-standard` or another skill's step sends it here, or the user names this phase.

## Load

Read these files in one message, as parallel calls. Skip a file only when its full text is visible in this conversation, and read it again after a compaction.

- Rules for every document: [common.md](../writing-standard/references/common.md)
- The security floor: [safety.md](../writing-standard/references/safety.md)
- The custom-file lookup: [lookup.md](../writing-standard/references/lookup.md)
- The sentence, layout and source rules and the document types: [rules.md](../writing-standard/references/rules.md)
- The reader: [readers.md](../writing-standard/references/readers.md)
- The test and review steps, and the reviewer brief: [review.md](references/review.md)
- For the type in the title, or when the title names no type, for the type that `choose-doc-type` chooses in step 1: the type's file, `../write-doc/references/types/<type>.md`, and the active template for the type to compare the draft with, which the lookup names: a custom template, or `../write-doc/assets/templates/<type>.md`, relative to this skill's folder. For a page of a codebase's docs, the type's file is [codebase-docs.md](../write-doc/references/types/codebase-docs.md), which a reference guide or an explainer in those docs needs beside its own, and the [templates guide](../write-doc/assets/templates/README.md) names the template
- The local-link rules that the reviewer brief names: [publish.md](../publish-doc/references/publish.md)
- Only when the document has figures: [figures.md](../draw-figure/references/figures.md)

## Steps

Before step 1, run the lookup in [lookup.md](../writing-standard/references/lookup.md), unless this conversation already holds its result.

When the lookup names a custom template for this document, that [custom template sets the shape](../writing-standard/references/lookup.md#a-custom-template-sets-the-shape): review against it, and not against the built-in sections.

Do not edit the document. The user asked for a list of fixes, and an edit takes that choice away from them.

1. Take the type from the document's title, and the reader from its header line. When the title names no type, run the `choose-doc-type` skill only to choose the type and the reader: write no plan lines, then return to step 2, and read the type's file then. A page of a codebase's docs, such as a README, has no type in its title and no header line: take both from its row in [the types table](../writing-standard/references/rules.md#9-write-each-document-type-in-its-own-shape). If your harness cannot load a skill from a skill, read `../choose-doc-type/SKILL.md`, relative to this skill's folder, and follow it. When the request or the document says it follows an organization's template, such as a security sign-off, choose the type as above, and let the organization's template set the sections and their order, by the template paragraph of [section 9](../writing-standard/references/rules.md#9-write-each-document-type-in-its-own-shape). Do not search the skill folders for the template's name.
2. Do the test step, by [Test](references/review.md#104-test). Report its findings. Do not fix them.
3. Follow [the reviewer brief](references/review.md#reviewer-brief) yourself, and save or show the findings in its format. Start a reviewer agent only as [The reviewer agent](references/review.md#113-the-reviewer-agent) allows.
4. Judge the rules of [Rules that a reviewer judges](references/review.md#125-rules-that-a-reviewer-judges).

## Done when

The findings are reported in the format of [the reviewer brief](references/review.md#reviewer-brief).

## Next

Back to the `write-doc` skill when it called you. Otherwise the hand-over, as [Hand over](../writing-standard/references/common.md#115-hand-over) sets out.
