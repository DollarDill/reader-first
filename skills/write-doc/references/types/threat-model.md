# threat-model: reader-first writing standard

### 9.4 Threat model

A threat model answers the [four questions of threat modeling](https://www.threatmodelingmanifesto.org/), one section for each. The method for each step is in the [OWASP threat modeling cheat sheet](https://cheatsheetseries.owasp.org/cheatsheets/Threat_Modeling_Cheat_Sheet.html).

- Use it when: a system is designed or changed. Start it with the design, and update it with each design change.
- Do not use it as a sign-off. Record the sign-off in the document that the security review asks for, and put the threat model in its Appendix.
- Keep the model complete. The stuck test cuts words inside each section, but never a threat, or a component or flow from the model's figure.

Build a threat model one decision at a time, as [Write each document type in its own shape](../../../writing-standard/references/rules.md#9-write-each-document-type-in-its-own-shape) sets.

Body sections, in order:

1. Scope, or what we are working on: the system as a threat-model data-flow diagram, with its trust boundaries, data flows, data stores, processes and external entities.
2. Threats, or what can go wrong: a table with one row for each threat. Give each threat a code such as `TH-01`, its [STRIDE](https://learn.microsoft.com/en-us/archive/msdn-magazine/2006/november/uncover-security-design-flaws-using-the-stride-approach) category, and the component or flow that it affects.
3. Responses, or what we do about it: for each threat, the response (mitigate, eliminate, transfer or accept), its owner, and the security requirement that it creates. Give each threat its residual risk, the risk that remains once its controls work, rated as below. For an accepted risk, name who accepted it, and why.
4. Review, or whether we did a good enough job: the answers to the review questions in the cheat sheet, who reviewed the model, and the date.

Rate the residual risk of each threat on the risk matrix that your organization uses for its other risks, so that the security reviewer reads it as they read every other risk. If the organization has none, use the severity matrix in the [OWASP Risk Rating Methodology](https://owasp.org/www-community/OWASP_Risk_Rating_Methodology).

1. Rate impact as the worst business outcome that is reasonably possible, not as a technical severity. The OWASP method uses the business impact, when it is known, "instead of the technical impact information".
2. Take the highest impact band across every business category, such as financial, reputation, compliance and privacy.
3. Rate likelihood from the attack paths that exist today. For each path, name what an attacker needs and what stops them. Cite a source for each gate.
4. Read the residual risk off the matrix. Write it in one column, as "Medium: Very Low likelihood, High impact".
5. Quote the bands that the ratings use, with their source. A reader can then test each rating on the page.
6. Change a rating only for a reason that the bands give. Never lower a rating to avoid a block: a rating that understates the risk misleads the person who accepts it.
7. Mark a gap in a platform that every product shares as out of band. Raise it with the platform's owner, who holds its rating.

End the threat model with References: each source that a threat, a response or a rating band links, such as the STRIDE and OWASP pages, as [The References list](../../../writing-standard/references/evidence.md#67-the-references-list) sets.
