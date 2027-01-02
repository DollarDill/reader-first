# prd: reader-first writing standard

### 9.5 PRD

A product requirements document (PRD) gets the product team to agree what a feature must do for its users, and why. Its shape follows [Atlassian's PRD guide](https://www.atlassian.com/agile/product-management/requirements). From [Kevin Yien's PRD template](https://docs.google.com/document/d/1mEMDcHmtQ6twzNlpvF-9maNlAcezpWDtCnyIqWkODZs/edit) at Square, it adds the problem first, non-goals with their reasons, and an exit test for each phase. From [Cagan's "How To Write a Good PRD"](https://www.svpg.com/wp-content/uploads/2024/07/How-To-Write-a-Good-PRD.pdf), it adds requirements with tests.

- Use it when: the team must agree the scope and the user needs before it builds.
- Do not use it when: the question is how to build it. Write a design document.

Build a PRD one decision at a time, as [Write each document type in its own shape](../../../writing-standard/references/rules.md#9-write-each-document-type-in-its-own-shape) sets.

Body sections, in order:

1. Problem: who has the problem, the evidence that it is real, and why now. If a decision doc already makes the case, state the problem in 1 or 2 sentences and link the decision doc.
2. Context and scope: the products and tools that other teams already run for the same users, and what this product does with each. Then what is in scope, and what is out.
3. Goals and non-goals: each business objective, stated as the result that its users get rather than the feature, with its metric and its target, then each reasonable goal that the product chooses not to meet, and why. If a metric has no baseline yet, give the date when its target will be set.
4. User stories: the user flow figure, then each story with its measure, linked to its item in the team's tracker.
5. Requirements: links to any wireframes, then a table of what the product must do, not how. Each row has an acceptance test that anyone can run before release. Include the bars that release must meet, such as performance, reliability or data handling.
6. Release plan: each phase, its date, and the exit test that it must pass before the next phase starts.
7. Questions: a table of what the team must still decide, research or test, each with its owner. An assumption that the team has not tested is a question.

Write the user stories in a table, with the columns #, When, I want, So that and Measure. Add an As a column when the stories have more than one role. Each phase of the release plan runs the whole delivery loop, from discovery to learning.

Write the PRD with an engineer and a designer, never alone.

End the PRD with References, after the Appendix: each source that the problem, a goal or a requirement links, such as the decision doc or a tracker item, as [The References list](../../../writing-standard/references/evidence.md#67-the-references-list) sets.
