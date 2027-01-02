# merge-doc: reader-first writing standard

### 9.11 Merge doc

A merge doc lets a person say a real yes or no to a finished change, in one look. It leads with a picture, as [Matt Pocock's pull request body](https://github.com/mattpocock/skills/blob/6634aff3416b/skills/engineering/pr/SKILL.md) does. The same text works as the body of a pull request.

- Use it when: a change is built and tested, and waits on approval to merge.
- Do not use it when: someone must still choose how to build it. Write a decision doc, a design document or a plan.

Body sections of a merge doc, in order:

1. A picture of what changed: a figure, or a short diff in a code block for a small change.
2. A table of what was tried for real, before and now, in at most 4 rows.
3. Risk: one line, with how to undo the change.
4. Look closely at: the one thing that needs the person's eye, linked, or "nothing".
5. Still open: only when something is not fixed or not proven, what it means for the user.
6. Your call: one question, as the last line.

Merge docs follow these rules as well:

- One screen: at most 150 words, with no Contents list, section number, callout or References section.
- Mark a one-way door in the risk line: a deletion, a data migration, a release, or a change to a contract that others use.
- The proof for each rule for done, the review rounds, the commits and the logs are for agents. They go in the file beside it, `<name>.checks.md`.
- Code blocks hold at most 30 lines and 150 words. For a change to long lines, such as a guide, draw a figure.
