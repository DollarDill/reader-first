---
name: publish-doc
description: Prepare a reader-first document to publish, replacing each local link and sourcing or deleting each claim it cannot link. Use it when the writing-standard skill sends you here, or when the user names this phase. Do not use it for a plain upload, or to set how a wiki or site lays out a page.
---

# Publish

```text
        ┌──────────── a local link is left ◄───────────┐
        ▼                                              │
list local links ──► replace, or source the claim ──► scan again ──► owner's yes to the target ──► publish
```

Who starts it: the agent, when `writing-standard` or another skill's step sends it here, or the user names this phase.

Without the owner's ask, stop after step 5 and hand them the prepared file.

## Load

Read these in one message, as parallel calls. Skip one that you already hold, unless a compaction came since.

- Rules for every document: [common.md](../writing-standard/references/common.md)
- The security floor: [safety.md](../writing-standard/references/safety.md)
- The custom-file lookup: [lookup.md](../writing-standard/references/lookup.md)
- The active `publish.md`, which the lookup names. That is a custom one, or [publish.md](references/publish.md).
- At step 5 only, when a finding names a rule of the type: `../write-doc/references/types/<type>.md`

## Steps

Before step 1, run the lookup in [lookup.md](../writing-standard/references/lookup.md), unless this conversation already holds its result.

- `<skill>` is the folder of the writing-standard skill, `../writing-standard`.
- A page of a codebase's docs takes only steps 1, 2, 3, 5 and 7, and has no review date or status.
- Scan such a page with `python3 <skill>/scripts/scan_check.py --publish --page "<type>" <file>`. Its rules are in [codebase-docs.md](../write-doc/references/types/codebase-docs.md).

1. List the local links, which a reader of the published page cannot open:
   `python3 <skill>/scripts/scan_check.py --publish <file>`
2. Replace each one with the link to its published page, by [Versions, quotes and local links](references/publish.md#63-versions-quotes-and-local-links).
3. With no published page, look for another source that the reader can open.
   - With none, remove the link. Then source or delete the claim, by [What needs a source](../writing-standard/references/evidence.md#61-what-needs-a-source).
4. With a References table, renumber it: `python3 <skill>/scripts/number_references.py <file>`
   - It stops with "no row for: ..." when a source has no row. Write one in `extra-rows.json`:
     `{"<link target>": ["<title>", "<publisher>", "<version>"]}`
   - Then run `python3 <skill>/scripts/number_references.py <file> extra-rows.json`
   - A document from a [custom template](../writing-standard/references/lookup.md#a-custom-template-sets-the-shape) can have no table.
5. Run step 1 again. Repeat steps 2 to 4 until it lists no local link.
   - Fix each other finding, or say why it stays. [rules.md](../writing-standard/references/rules.md) holds the rules that they name.
6. Never set the FINAL status. The approver sets it, by [Review](../review-doc/references/review.md#105-review).
7. Name the target, and say who set it: the custom `publish.md`, or the owner's request. Publish only after the owner approves that target.
   - [safety.md](../writing-standard/references/safety.md#114-rules-only-an-agent-needs) sets the rules, and the active `publish.md` the steps.

## Done when

- The `--publish` run lists no local link.
- The [Maintain](references/publish.md#106-maintain) row is met. A page of a codebase's docs needs the run alone.

## Next

Hand over, by [Hand over](../writing-standard/references/common.md#115-hand-over).
