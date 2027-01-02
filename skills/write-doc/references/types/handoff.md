# handoff: reader-first writing standard

### 9.9 Handoff

A handoff lets the next person or agent pick up the work where this one stopped. It says where the work stands, gives one next action, and lists what to read.

- Use it when: a session or a shift ends, or the work changes hands, at a clean stopping point.
- Do not use it when: the reader must decide, or must understand how a system works. Write a decision doc or an explainer.

Body sections of a handoff, in order:

1. Where the work stands: a table of each item and its state. Add a figure when the work has several stages.
2. What this session did: one row for each change or choice, with the place that records it.
3. The next step: one action, where it starts, and what it needs.
4. What waits, and on whom: each blocked item, and the person or event that it waits on.
5. What to read, in order: the few files that the next reader needs first, each linked.

Handoffs follow these rules as well:

- Stamp the header line with the date, the branch and the commit. A claim can go out of date, so the next reader tests it against the repository before they act.
- Never write a credential into a handoff. Name the file and the variable that hold it instead.
- Say what is untested. A handoff that hides a gap costs the next reader more than the gap.
- Put tool quirks and gotchas in the Appendix.
- For a small piece of work, keep the main point, the next step and what waits. Leave out each section that has nothing to say.

End the handoff with References: each file and source that it links, as [The References list](../../../writing-standard/references/evidence.md#67-the-references-list) sets.
