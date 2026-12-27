# publish: reader-first writing standard

### 6.3 Versions, quotes and local links

- Pin the version: a commit for code, a branch for configuration, a page version for a wiki page, and a read date for a web page. Each source's form is under "Cite as" in the [research guide](../../research-sources/references/research-guide.md).
- Quote the exact words when the wording matters, such as a policy, a control or an error message.
- Copy a name, a title or an error word for word. If it holds punctuation that [section 4](../../writing-standard/references/rules.md#4-write-short-plain-sentences) bans, put it in quotation marks, so that the reader and the checker know that the words are not yours.
- In a local draft, link a repository file by its relative path. Before you publish, replace each local link with a source that the reader can open.
- A page of a codebase's docs, such as a README, is published with its repository. Keep its relative links, and replace only a link that leaves the repository.
- Before you publish to a target that cannot show a `<details>` block, flatten each fold: its summary becomes a heading, and its content follows it.

### 10.6 Maintain

The Maintain row of the six-step table:

| Step | Do | Done when |
|---|---|---|
| [Maintain](#106-maintain) | Update the document when its subject changes, and on its review date | The review date is in the future, or the status is RETIRED |

The Maintain row of the agent table:

| Step | The agent | The owner |
|---|---|---|
| Maintain | Reports each document that it finds past its review date | Updates or retires the document |

- Update the document when its subject changes. Update a design until its system ships, as [Google advises](https://www.industrialempathy.com/posts/design-docs-at-google/#the-design-doc-lifecycle).
- On the review date, read the document again. Update it and set a new review date, or set the status to RETIRED and link the document that replaces it.
