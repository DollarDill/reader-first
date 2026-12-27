# merge-doc: reader-first writing standard

### 9.11 Merge doc

A merge doc asks a reviewer to approve a finished change. It says what changed, then the proof, then what the merge risks, as [Matt Pocock's pull request body](https://github.com/mattpocock/skills/blob/6634aff3416b/skills/engineering/pr/SKILL.md) does. The same text works as the body of a pull request.

- Use it when: a change is built and tested, and waits on approval to merge.
- Do not use it when: someone must still choose how to build it. Write a decision doc, a design document or a plan.

Body sections of a merge doc, in order:

1. What changed: the smallest view that makes the point: a figure for a flow or a structure, or a short diff or a tree as a code block.
2. Evidence, before and after: the run that failed before the change and passes after it, with the command.
3. Merge danger: how hard the change is to undo, and what it can break.
4. Ready to merge: the team's own checklist, each item ticked only with its evidence.
5. Decision: what the reviewer approves, and what happens after.

Merge docs follow these rules as well:

- Mark a change a one-way door when it is hard to undo: a deletion, a data migration, a release, or a change to a contract that others use.
- Say which tests did not run, and why. Never tick an item with no evidence.
- For a small change, keep what changed, the evidence and the merge danger. Leave out each section that has nothing to say.

End the merge doc with References: each issue, design and source that it links, as [The References list](../../../writing-standard/references/rules.md#67-the-references-list) sets.
