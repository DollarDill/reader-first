---
name: publish-doc
description: Prepare a reader-first document to publish, replacing each local link and sourcing or deleting each claim it cannot link. Use it when the writing-standard skill sends you here, or when the user names this phase. Do not use it for a plain upload, or to set how a wiki or site lays out a page.
---

# Publish

Who starts it: the agent, when `writing-standard` or another skill's step sends it here, or the user names this phase.

Without the owner's ask, stop after step 5 and hand the prepared file to the owner.

## Load

Read these files in one message, as parallel calls. Skip a file only when its full text is visible in this conversation, and read it again after a compaction.

- Rules for every document: [common.md](../writing-standard/references/common.md)
- The security floor: [safety.md](../writing-standard/references/safety.md)
- The custom-file lookup: [lookup.md](../writing-standard/references/lookup.md)
- The publish approach: the active `publish.md` that the lookup names: a custom `publish.md`, or [publish.md](references/publish.md)
- At step 5 only, when a finding names the rule of a document type: the type's file, `../write-doc/references/types/<type>.md`, relative to this skill's folder, for the type that the document's title names

## Steps

Before step 1, run the lookup in [lookup.md](../writing-standard/references/lookup.md), unless this conversation already holds its result.

In the commands below, `<skill>` is the folder of the writing-standard skill, `../writing-standard`, relative to this skill's folder.

For a page of a codebase's docs, such as a README, only steps 1, 2, 3, 5 and 7 apply, and the page has no review date or status to set. For steps 1 and 5, run `python3 <skill>/scripts/scan_check.py --publish --page "<type>" <file>`, which lists each link that leaves the repository, and read [codebase-docs.md](../write-doc/references/types/codebase-docs.md) for its rules.

1. Run the scan checker with `--publish`. It lists each local link, which a reader of the published page cannot open.
   `python3 <skill>/scripts/scan_check.py --publish <file>`
2. For each local link it lists, replace it with the link to its published page, by [Versions, quotes and local links](references/publish.md#63-versions-quotes-and-local-links).
3. When a local link has no published page, look for another readable source for its claim. If none exists, remove the link, and source or delete the claim by [What needs a source](../writing-standard/references/rules.md#61-what-needs-a-source).
4. When the document has a References table, renumber it. A document from a [custom template](../writing-standard/references/lookup.md#a-custom-template-sets-the-shape) can have none: skip this step. The reference numberer keeps the existing rows and renumbers them in the order of the first links in the text.
   `python3 <skill>/scripts/number_references.py <file>`
   It stops with "no row for: ..." when a linked source has no row, as a new published link from step 2 has none. Then put the link target, with the title, publisher and version, in an `extra-rows.json` file, and pass the file as the second argument.
   `{"<link target>": ["<title>", "<publisher>", "<version>"]}`
   `python3 <skill>/scripts/number_references.py <file> extra-rows.json`
5. Run step 1 again. Repeat steps 2 to 4 until it lists no local link. It also prints the normal findings. Fix each one, or say why it stays: a deliberate example, such as a quoted "should" in a rule about modal verbs, can stay. Most findings name a rule, which [rules.md](../writing-standard/references/rules.md) sets out. A finding that names no rule, such as a missing takeaway or a long list, says what to change.
6. Never set the FINAL status. The approver sets it, as [Review](../review-doc/references/review.md#105-review) sets out.
7. Publish only as [Rules only an agent needs](../writing-standard/references/safety.md#114-rules-only-an-agent-needs) in `safety.md` sets out, and only after step 5 lists no local link. Name the target, and the custom `publish.md` that set it, or say that the owner's request set it. After the owner approves that target, publish as the active `publish.md` sets out.

## Done when

The `--publish` run lists no local link, and the [Maintain](references/publish.md#106-maintain) row is met. For a page of a codebase's docs, the run alone decides.

## Next

Hand over, as [Hand over](../writing-standard/references/common.md#115-hand-over) sets out.
