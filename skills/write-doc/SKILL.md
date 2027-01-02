---
name: write-doc
description: Draft or edit a reader-first document, starting a new one from its type's template, to the writing standard. Use it when the writing-standard skill sends you here, or when the user names this phase.
---

# Write

```text
new:    template ──► draft + figures ──┐
edit:   the file that exists ──────────┴──► edit ──► scan + review ──► fix ──► hand over
```

Who starts it: the agent, when `writing-standard` or another skill's step sends it here, or the user names this phase.

## Load

Read these in one message, as parallel calls. Skip one that you already hold, unless a compaction came since.

- Rules for every document: [common.md](../writing-standard/references/common.md)
- The security floor: [safety.md](../writing-standard/references/safety.md)
- The custom-file lookup: [lookup.md](../writing-standard/references/lookup.md)
- The sentence, layout and type rules: [rules.md](../writing-standard/references/rules.md)
- The source rules: [evidence.md](../writing-standard/references/evidence.md)
- The draft and edit steps: [write.md](references/write.md)
- The type's file: `references/types/<type>.md`, for the type in the plan or the title.
- A new document only: the active template, which the lookup names. That is a custom one, or `assets/templates/<type>.md`.

| Case | Load |
|---|---|
| An edit with no type in its title | The type's file after step 1 |
| A page of a codebase's docs | [codebase-docs.md](references/types/codebase-docs.md) |
| A reference guide or an explainer in those docs | That file, and its own type's file |
| A README | `assets/templates/repository-readme.md`, as `README.md` there is the guide to the templates |

## Steps

Before step 1, run the lookup in [lookup.md](../writing-standard/references/lookup.md), unless this conversation already holds its result.

- `<skill>` is the folder of the writing-standard skill, `../writing-standard`.
- When your harness cannot load a skill from a skill, read its file: `../<skill name>/SKILL.md`.
- A custom template [sets the shape](../writing-standard/references/lookup.md#a-custom-template-sets-the-shape). It wins over the type's file.
- When a `ways-of-working.md` holds a `checks-off` line, read [Styles that the owner turned off](#styles-that-the-owner-turned-off) first.

1. New document: copy the active template to the draft's path, when no file exists there. Fill each section.
   - The [templates guide](assets/templates/README.md) lists the files.
   - For a research document, write its [proof file](references/types/research-document.md#the-proof-file) first.
   - To rewrite a page of a codebase's docs, follow [Write or rewrite a page](references/types/codebase-docs.md#write-or-rewrite-a-page).
   - An edit skips this step. With no type in its title, run `choose-doc-type` for the type and the reader only.
2. New document only: draft by [Draft](references/write.md#102-draft). Run the `draw-figure` skill for each figure.
   - Draw each figure that [the table of types](../draw-figure/references/figures.md#74-which-diagrams-each-document-type-needs) requires for this type, before the scan.
   - For one yes or no, that is the reader's steps, and no other figure replaces it.
   - Text, a list or a table does not replace it, except where the table of types says so.
   - An email, a printout or a short page is no reason to leave it out.
   - Never offer to leave it out. Only an owner who already said so, or a custom template, can drop it.
   - For an email, save a PNG copy beside it. Tell the owner to put that in the email.
   - When draw.io cannot run, leave the figure out, and tell the owner.
3. Edit by [Edit](references/write.md#103-edit).
4. With a References table, rebuild it after you add or remove a link:
   `python3 <skill>/scripts/number_references.py <file>`
5. Delete the plan lines, and keep the reader that they name in mind, as [Plan](../choose-doc-type/references/classify.md#101-plan) says.
6. Scan the finished file, and print it for the review, in one command. Fix each finding, or say why it stays:
   `python3 <skill>/scripts/scan_check.py --review --type "<type>" <file>`
   - Never cut its output with `head`, `tail` or `grep`: the page is in it.
   - Scan a proof file too, with no flags: `scan_check.py <name>.proof.md`. Step 4 and its References are for that file.
   - For a page of a codebase's docs, put `--page "<type>"` in place of `--type`.
   - Name a type of the owner's own as it is. The scan then asks for no figure.
   - `--publish` lists each local link, which a reader of the published page cannot open.
   - A deliberate example can stay, such as a quoted "should" in a rule about modal verbs.
   - When the owner's `ways-of-working.md` asks for a style that a check flags, such as British spelling, follow it. Offer to turn that check off.
   - A line that starts with "settings" says why a settings line is not used. Tell the owner.
7. Review the page that the command printed, every time. To read this step before the draft exists is not the review.
   - Read it from the first line to the last, as the reader that you chose, or the one in its header line.
   - For a page of a codebase's docs, take the reader from [the types table](../writing-standard/references/rules.md#9-write-each-document-type-in-its-own-shape).
   - Make each pass below over the whole page. List only what fails.
   - For Background, add `--terms "<one>; <two>"` before the file in step 6's command. It shows each first use.
   - List each nickname, place, person, machine and time that only the people there know. The input explains none of them for you.
   - For Sources, write the full list in your working notes, and never in the file.
   - Run each command, and open each link. Then judge [the rules that no script tests](../review-doc/references/review.md#125-rules-that-a-reviewer-judges).

   | Pass | Look at | It fails when |
   |---|---|---|
   | Background | Each name, place, label, system, unit and term that this reader has not met | Its first mention does not say what it is |
   | Sources | Each number, comparison, cause and quote | It has no source. The owner's word covers a plan, price, time or rule, and never a comparison, an effect or a cause |
   | Why | Each line that says why a thing breaks, works or happens, such as "the cold drains it" | Only the notes say so, and nobody looked into it. Keep the fix. Cut the why, or name whose guess it is |
   | First screen | The main point | The reader cannot act on it |
   | Who does what | Each step and each event | It does not say who does it, and with what result |
   | Stuck test | Each line | The reader would not be stuck without it |
   | Figure | Each figure that [the table of types](../draw-figure/references/figures.md#74-which-diagrams-each-document-type-needs) or the type's file requires | It is missing. In a new document, draw it now. In an edit, tell the owner |

8. Fix each finding, then run steps 6 and 7 again. [The reviewer brief](../review-doc/references/review.md#reviewer-brief) holds five of the passes in full.
   - Where this step and step 7 ask for more than `common.md` or `rules.md`, on asking and on sources, these steps win.
   - When the input never says what a term means, ask the owner, as the reader is stuck without it. Never guess.
   - Ask about each such term before you hand over, even after a question that you called the last.
   - A note in the hand-over is not an answer.
   - Delete a claim that fails, or say whose view it is. Notes that state it are not its source.
   - Ask about a claim when the main point rests on it.
   - With no way to ask, mark the term or the claim as open in the page.
   - Then name each gap in the first sentence of your reply, under any diagram. End with one question that covers them all.
   - Stop after two rounds. Name each finding that is still open to the owner.
   - After the last fix, run step 6 once more. It starts no new round.

## Styles that the owner turned off

- [ ] Before you draft, run `python3 -I <skill>/scripts/settings.py` in the document's folder.
- [ ] Use only its `checks-off` line, and the faults about it. Ask nothing about the rest.
- [ ] Keep the owner's style for each name there, in every step. With `spelling` off, British spelling stays.
- [ ] Links, sources, References, and a research finding's confidence and evidence always stay.

## When the user asks for Simple English or STE

[The full rule set](../writing-standard/references/simple-english/README.md) is where [section 4](../writing-standard/references/rules.md#4-write-short-plain-sentences) takes its sentence rules from.

| They want | Read |
|---|---|
| A test against all 53 rules | [The rule catalog](../writing-standard/references/simple-english/references/rule-catalog.md). Quote each rule number from it, never from memory |
| STE, ASD-STE100 or compliance | [The strict vocabulary](../writing-standard/references/simple-english/references/strict-vocabulary.md). Say once that no tool guarantees compliance |
| An error message, a runbook, release notes or a commit message | [The use cases](../writing-standard/references/simple-english/references/use-cases.md) |

## Done when

- The last `--review` run ends with exit code 0. A page that it calls NOT FINISHED does not go to the owner.
- Step 2 or step 7 can let the figure stay out. Then name the missing figure first in the hand-over.
- Steps 7 and 8 have run on the finished file. A clean scan alone does not finish this phase.
- The last change to the file came before the last `--review` run.
- The Draft and Edit rows of [the six-step table](references/write.md#102-draft) are met.
- So is its [Test](../review-doc/references/review.md#104-test) row: each finding is fixed, or has its reason, within 2 review rounds.

## Next

If step 7 has not run on the finished file, do it now. Then hand over, by [Hand over](../writing-standard/references/common.md#115-hand-over).
