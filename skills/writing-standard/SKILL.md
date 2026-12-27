---
name: writing-standard
description: Write, edit and review business and technical documents and their figures, to the writing standard in this skill. A reader who scans the page then gets the point. Use it to draft or restructure a decision doc, one-pager, research write-up, design document, threat model, security sign-off, PRD, BRD, explainer or reference guide. Use it for a handoff, a build plan, a merge doc or an outcome review. Use it for any document that the user has their own template for. Use it for a README, and for the install page, how-to guides and architecture pages of a codebase. Also use it to turn rough notes or a wall of text into a document, or to draw a figure for one. Use it to review a draft against house writing rules. Use it even when the user only says "write this up", "make this scannable" or "turn my notes into a page". Load it first, before you open or search the input files, so that the standard decides what to look for in them. Do not use it for chat replies, commit messages or code comments.
---

# Writing standard

Who starts it: the agent.

## Load

- The custom-file lookup: [lookup.md](references/lookup.md)

## Route

Before you route, read [lookup.md](references/lookup.md) and run its lookup, unless this conversation already holds its result. Then route at once: the phase skill opens and searches the input files.

Find the request below, and run the skill on its row. Each row names the skill and the fallback for a harness that cannot load a skill from a skill.

- Write a new document, or turn notes into one: run the `choose-doc-type` skill. If your harness cannot load a skill from a skill, read `../choose-doc-type/SKILL.md`, relative to this skill's folder, and follow it. Then run the `write-doc` skill, with the fallback `../write-doc/SKILL.md`.
- Write or rewrite a README, or another page of a codebase's docs: take the same two skills as a new document, for each page. A small fix to such a page is an edit.
- Edit, shorten or restructure a document: run the `write-doc` skill in edit mode, which skips the draft steps. If your harness cannot load a skill from a skill, read `../write-doc/SKILL.md`, relative to this skill's folder, and follow it.
- Draw a figure: run the `draw-figure` skill. If your harness cannot load a skill from a skill, read `../draw-figure/SKILL.md`, relative to this skill's folder, and follow it.
- Review a document against the standard: run the `review-doc` skill. If your harness cannot load a skill from a skill, read `../review-doc/SKILL.md`, relative to this skill's folder, and follow it.
- Prepare a document to publish: run the `publish-doc` skill. If your harness cannot load a skill from a skill, read `../publish-doc/SKILL.md`, relative to this skill's folder, and follow it.
- Simple English, or Simple Technical English (STE): run the `write-doc` skill, and its Simple English path. If your harness cannot load a skill from a skill, read `../write-doc/SKILL.md`, relative to this skill's folder, and follow it.
- The main point needs facts that you do not have: run the `research-sources` skill. If your harness cannot load a skill from a skill, read `../research-sources/SKILL.md`, relative to this skill's folder, and follow it.

A request that says "review", "what to fix" or "don't edit" is a review. A request that says "rewrite", "apply", "edit", "shorten" or "restructure" is an edit. Ask the owner only when it says both or neither.
