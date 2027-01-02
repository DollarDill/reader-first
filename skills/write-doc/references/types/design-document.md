# design-document: reader-first writing standard

### 9.3 Design document

A design document gets agreement on how a system will be built, and it records the trade-offs. Its shape follows [Design Docs at Google](https://www.industrialempathy.com/posts/design-docs-at-google/).

- Use it when: the problem has more than one reasonable solution, and the choice has trade-offs.
- Do not use it when: the document only says how to build the one obvious solution. Write the code.

Build a design document one decision at a time, as [Write each document type in its own shape](../../../writing-standard/references/rules.md#9-write-each-document-type-in-its-own-shape) sets.

Body sections, in order:

1. Context and scope: the facts about the landscape, and what the team will build. Link the detail.
2. Goals and non-goals: a non-goal is a reasonable goal that the design chooses not to meet.
3. Design: an overview first, then the detail. Show only the parts of the APIs and the data that matter to the trade-offs.
4. Alternatives considered: each alternative, its trade-offs, and why the design does not use it.
5. Cross-cutting concerns: one short subsection each for security, privacy and observability. Link the threat model.
6. Rollout: for a change to a running system, the stages by which it reaches production, and how to undo each stage.
7. Open questions: only what a reviewer or a stakeholder must settle, each with one line on why it is open and who decides. Research and close every other question before the review.

Put the user stories under the goals, in a table with the columns #, As a, When, I want and So that. When the design is built in milestones, each milestone runs the whole delivery loop, from discovery to learning.

If the design needs more than 5,000 words, [split the problem](https://www.industrialempathy.com/posts/design-docs-at-google/#the-length-of-a-design-doc) into several designs. Update the document until the system ships.

End the design document with References, after the Appendix: each source that the context, the design or an alternative links, as [The References list](../../../writing-standard/references/evidence.md#67-the-references-list) sets.
