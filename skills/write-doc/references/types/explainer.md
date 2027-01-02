# explainer: reader-first writing standard

### 9.7 Knowledge-sharing explainer

An explainer helps the reader understand how a system works, and why it is so. It answers the question "[Can you tell me about ...?](https://diataxis.fr/explanation/)".

- Use it when: a reader needs a mental model before they work on a system.
- Do not use it when: the reader needs steps, or facts to look up. Write a how-to guide or a reference guide.

Body sections, in order:

1. The idea: the mental model in one figure, and the parts that it names.
2. How it works: one subsection for each part.
3. Why it is so: the design decisions, constraints and history behind it.
4. Alternatives: other approaches, and why the system does not use them.
5. Where to go next: links to the reference and how-to material.

Give at least one worked example, as the last subsection of How it works. Follow the common case from end to end, with real names and values that a source holds, and a code block where the reader writes code or configuration. [3 Principles](../../../writing-standard/references/rules.md#3-principles-that-apply-to-every-line) asks for an example for the common case.

Link to steps and reference tables. Do not copy them into the explainer, or into its Appendix. If no how-to guide holds the steps yet, write them as a separate how-to file beside the explainer, and link it.

End the explainer with References: each source that the idea, the worked example or the history links, as [The References list](../../../writing-standard/references/evidence.md#67-the-references-list) sets. The pages that Where to go next links are sources too.
