# plan: reader-first writing standard

### 9.10 Plan

A plan sets the order in which a piece of work is built, for the person who approves it. A timeline or a dependency graph shows the order, and a table says what each part delivers.

- Use it when: the problem and the scope are agreed, and the build waits on its order.
- Do not use it when: someone must still choose between options, or approve how a system works. Write a decision doc or a design document.

Body sections of a plan, in order:

1. The order of the work: a timeline or a dependency graph, which marks what blocks what.
2. What each part delivers: one row for each part, with what it builds and the test that proves it done.
3. The complex parts: a figure for each part whose pieces work together in a complex way. Leave the section out when there is none.
4. Choices in this plan: each engineering choice that shapes the build, with its reason.
5. Out of scope, and waiting: what the plan leaves out, and what the build waits on.
6. Decision: what the approver approves, PROPOSED until they do.

Plans follow these rules as well:

- Give each date or size its source, or leave it out.
- Leave out the detail that only the builder needs, such as file paths. It belongs with the work item.
- For a small piece of work, a numbered list of the parts can replace Figure 1.

End the plan with References: each decision doc, design and source that it links, as [The References list](../../../writing-standard/references/evidence.md#67-the-references-list) sets.
