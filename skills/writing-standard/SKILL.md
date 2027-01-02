---
name: writing-standard
description: Write, edit and review business and technical documents and their figures, to the writing standard in this skill. A reader who scans the page then gets the point. Use it to draft or restructure a decision doc, one-pager, research write-up, design document, threat model, security sign-off, PRD, BRD, explainer or reference guide. Use it for a handoff, a build plan, a merge doc or an outcome review. Use it for any document that the user has their own template for. Use it for a README, and for the install page, how-to guides and architecture pages of a codebase. Also use it to turn rough notes or a wall of text into a document, or to draw a figure for one. Use it to review a draft against house writing rules. Use it even when the user only says "write this up", "make this scannable" or "turn my notes into a page". Load it first, before you open or search the input files, so that the standard decides what to look for in them. Do not use it for chat replies, commit messages or code comments.
---

# Writing standard

```text
request ──► lookup ──► one row below ──► that skill ──► it opens the files
```

Who starts it: the agent.

## Load

- The custom-file lookup: [lookup.md](references/lookup.md)

## Route

Before you route, run the lookup of [lookup.md](references/lookup.md), unless you have it. Then route at once: the phase skill opens and searches the input files.

Run the skill on the request's row. When your harness cannot load a skill from a skill, read the file in the last column.

| The request | Run | Or read |
|---|---|---|
| Write a new document, or turn notes into one | `choose-doc-type`, then `write-doc` | `../choose-doc-type/SKILL.md`, then `../write-doc/SKILL.md` |
| Write or rewrite a README, or a page of a codebase's docs | The same two, for each page. A small fix is an edit | The same two |
| Edit, shorten or restructure a document | `write-doc`, in edit mode | `../write-doc/SKILL.md` |
| Draw a figure | `draw-figure` | `../draw-figure/SKILL.md` |
| Review a document against the standard | `review-doc` | `../review-doc/SKILL.md` |
| Prepare a document to publish | `publish-doc` | `../publish-doc/SKILL.md` |
| Simple English, or Simple Technical English (STE) | `write-doc`, and its Simple English path | `../write-doc/SKILL.md` |
| The main point needs facts that you do not have | `research-sources` | `../research-sources/SKILL.md` |

| They say | It is |
|---|---|
| "Review", "what to fix" or "don't edit" | A review |
| "Rewrite", "apply", "edit", "shorten" or "restructure" | An edit |
| Both, or neither | A question for the owner |
