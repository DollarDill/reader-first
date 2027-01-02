# brd: reader-first writing standard

### 9.6 BRD

A business requirements document (BRD) gets the business to agree what it needs and why, before anyone chooses a system. Its shape follows the business requirements specification in [ISO/IEC/IEEE 29148](https://www.iso.org/standard/72089.html), clause 9.3.

- Use it when: a business change needs agreement on its processes and rules before anyone chooses a product or a system.
- Do not use it when: the product is already chosen. Write a PRD.

Build a BRD one decision at a time, as [Write each document type in its own shape](../../../writing-standard/references/rules.md#9-write-each-document-type-in-its-own-shape) sets.

Body sections, in order:

1. Purpose: why the business makes the change, and the objectives that it serves.
2. Scope: the business activities in scope, and what is outside.
3. Context: the divisions and the external parties, and how they connect, in a context diagram.
4. Stakeholders: each stakeholder group, and its influence on the change.
5. Processes: each business process with a code such as `BP-01`, drawn as a swimlane flowchart.
6. Rules and constraints: each business rule with a code such as `BR-01`, linked from the processes that use it.
7. Operations: how work continues when the system is down, and the level of quality that the business needs.

End the BRD with References, after the Appendix: each source that a process or a rule links, as [The References list](../../../writing-standard/references/evidence.md#67-the-references-list) sets.
