# decision-doc: reader-first writing standard

### 9.1 Decision doc

A decision doc gets one or more decisions from the person who decides. It agrees the problem first, then settles each open question, one at a time.

- Use it when: a person must choose, and the choice has two or more options.
- Do not use it when: the choice needs a design. Write a design document.
- Reader: the person who decides, never the author.

Build it one decision at a time. Write the Problem section first, and show it to the reader. Write nothing below it until the reader agrees the problem. Then write each section once the decision that it waits on is settled.

Body sections, in order. Head each section with its name, so that the reader finds each part in the same place in every decision doc:

0. Problem: a figure of the problem first: today's state, with the pain marked. Diagrams are the main medium of a decision doc, and the text carries only what a figure cannot. Then, under a "Problem statement" heading, the problem in one bold sentence, then a table of fields, one line each: customer, trigger, problem, cost today, outcome, in scope and out of scope. Leave the team's history out of the statement. Then, under a "User stories" heading, a table with the columns #, As a, When, I want and So that, one line for each story.
0.5. Open questions: a question map, then a table with each question, why it matters, and its answer. Answer each question that the author can as "Author's call", which the reader can veto. Leave the rest to the reader, each with a recommended answer.
1. Executive summary: the decision, the recommendation and its one reason, what happens if nothing is done, and the date to decide by.
2. The picture: one to three figures, such as one small diagram for each option.
3. Decision points: one row for each choice, with its options and the recommended option.
4. Trade-offs: one column for each option, and the same rows for each: gain, cost, risk, and whether it can be reversed. Link the evidence for each cell.
5. Decision: blank until the reader decides. Then the choice, its date, its conditions and the next steps. Record a changed decision as a new one, and keep the old one.

End the decision doc with References, after the Appendix, as [The References list](../../../writing-standard/references/rules.md#67-the-references-list) sets.
