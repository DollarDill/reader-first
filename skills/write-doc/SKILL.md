---
name: write-doc
description: Draft or edit a reader-first document, starting a new one from its type's template, to the writing standard. Use it when the writing-standard skill sends you here, or when the user names this phase.
---

# Write

Who starts it: the agent, when `writing-standard` or another skill's step sends it here, or the user names this phase.

Two modes. A new document copies its type's template, then fills it. An edit starts from the file that exists, and copies nothing.

## Load

Read these files in one message, as parallel calls. Skip a file only when its full text is visible in this conversation, and read it again after a compaction.

- Rules for every document: [common.md](../writing-standard/references/common.md)
- The security floor: [safety.md](../writing-standard/references/safety.md)
- The custom-file lookup: [lookup.md](../writing-standard/references/lookup.md)
- The sentence, layout and source rules and the document types: [rules.md](../writing-standard/references/rules.md)
- The draft and edit steps: [write.md](references/write.md)
- The type's file: `references/types/<type>.md`, relative to this skill's folder, for the type in the plan or in the title. In edit mode with no type in the title, read it after the `choose-doc-type` run in step 1. A page of a codebase's docs, from the README to the how-to guide, takes [codebase-docs.md](references/types/codebase-docs.md). A reference guide or an explainer in those docs takes it as well as its own type's file
- A new document only: the active template for the type, which the lookup names: a custom template, or `assets/templates/<type>.md`, relative to this skill's folder. For a README it is `assets/templates/repository-readme.md`, as `README.md` in that folder is the guide to the templates

## Steps

Before step 1, run the lookup in [lookup.md](../writing-standard/references/lookup.md), unless this conversation already holds its result.

When the lookup names a custom template for this document, that [custom template sets the shape](../writing-standard/references/lookup.md#a-custom-template-sets-the-shape): it wins over the type's file wherever they differ.

In the commands below, `<skill>` is the folder of the writing-standard skill, `../writing-standard`, relative to this skill's folder.

1. New document: copy the active template for the type, which the lookup names: a custom template, or `assets/templates/<type>.md`, relative to this skill's folder. Copy it to the draft's path, only when no file exists there. The [templates guide](assets/templates/README.md) lists the files. Then fill each section. To rewrite a page of a codebase's docs, follow [Write or rewrite a page](references/types/codebase-docs.md#write-or-rewrite-a-page), which starts from the template too. Edit: skip this step, and when the draft's title names no type, run the `choose-doc-type` skill only to choose the type and the reader. Write no plan lines, then return here. If your harness cannot load a skill from a skill, read `../choose-doc-type/SKILL.md`, relative to this skill's folder, and follow it.
2. New document only: draft by [Draft](references/write.md#102-draft). Run the `draw-figure` skill for each figure that Draft asks for. If your harness cannot load a skill from a skill, read `../draw-figure/SKILL.md`, relative to this skill's folder, and follow it.
3. Both modes: edit by [Edit](references/write.md#103-edit).
4. Reference numberer, for a document with a References table: after you add or remove a link, rebuild the References table in the order of the first links.
   `python3 <skill>/scripts/number_references.py <file>`
5. Scan checker: run it on every document before you hand it over.
   `python3 <skill>/scripts/scan_check.py <file>`
   It reports broken links and anchors, banned words and characters, British spellings, and lists over 7 items. It reports a body section with no number or no takeaway callout, a missing Contents line, and gaps in the References list. It also reports the writer's voice, names and gendered pronouns, a section or code cited as plain text, and an acronym with no expansion. Fix each finding, or say why it stays. A deliberate example, such as a quoted "should" in a rule about modal verbs, can stay. With `--publish`, it lists each local link, which a reader of the published page cannot open. For a page of a codebase's docs, run it with the page's type, such as `--page "How-to guide"`: `python3 <skill>/scripts/scan_check.py --page "<type>" <file>`.
6. Delete the plan lines, as [Plan](../choose-doc-type/references/classify.md#101-plan) says, before you name the next phase.
7. Run the `review-doc` skill on the file. If your harness cannot load a skill from a skill, read `../review-doc/SKILL.md`, relative to this skill's folder, and follow it.
8. Fix the findings as [The reviewer agent](../review-doc/references/review.md#113-the-reviewer-agent) sets out, and hand each finding still open to the owner.

## When the user asks for Simple English or STE

The full Simple English rule set is in [references/simple-english/](../writing-standard/references/simple-english/README.md). [Section 4](../writing-standard/references/rules.md#4-write-short-plain-sentences) of the standard takes its sentence rules from it.

- To test text against all 53 rules, read [the rule catalog](../writing-standard/references/simple-english/references/rule-catalog.md). Quote each rule number from that file, never from memory.
- Use Strict mode only when the user names STE, ASD-STE100 or compliance. Read [the strict vocabulary](../writing-standard/references/simple-english/references/strict-vocabulary.md) first, and say once that no tool guarantees compliance.
- For an error message, a runbook, release notes or a commit message, read [the use cases](../writing-standard/references/simple-english/references/use-cases.md) for its pattern.

## Done when

Step 7 has run the `review-doc` skill on the file. The scan checker does not test every rule, such as the body sections of each type, so a clean scan in step 5 does not finish this phase. The Draft and Edit rows of [the six-step table](references/write.md#102-draft) are met, and so is the Test row of it ([Test](../review-doc/references/review.md#104-test)): each finding is fixed, or its reason is recorded, within the 2 review rounds.

## Next

If step 7 has not run, run the `review-doc` skill now. Then hand over, as [Hand over](../writing-standard/references/common.md#115-hand-over) sets out.
