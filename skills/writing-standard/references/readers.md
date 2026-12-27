# readers: reader-first writing standard

Contents:

- [2 Write for a named reader](#2-write-for-a-named-reader)

---

## 2 Write for a named reader

> [!IMPORTANT]
> Name one reader, and give them [what they need, minus what they already know](https://developers.google.com/tech-writing/one/audience).

### 2.1 Name the reader

Know three things about the reader: who they are, what they will do after reading, and what they already know.

- Name the reader in the header line by role, for example "Reader: the security reviewer for this design".
- Before you write, list what the reader will do or decide after reading. Write only what serves that list.
- Explain every term that a reader outside your team does not know. Experts forget what novices do not know, which Google calls [the curse of knowledge](https://developers.google.com/tech-writing/one/audience). The wider the audience, the more you explain.
- Write as a colleague who wants the reader to succeed: [conversational, friendly and respectful](https://developers.google.com/style/tone). Say what each fact or limit means for the reader, and what they can do. Not "The staging environment does not enforce the quota", but "In staging, a job can exceed the quota with no error, so test the quota check in production before release".
- Never assume that the reader knows the background. At its first mention, say what each document, system, scale, rating or label that you coined is. Not "SEC-412 rates four of them Very Low", but "The security assessment for this change, SEC-412, rates four of them Very Low likelihood: not expected within five years".

### 2.2 The six readers

| Reader | Comes to | Needs first | Reads as far as |
|---|---|---|---|
| Executive or approver | Decide or approve, from the top | The decision, its cost and its risk, and only what serves them, with each detail behind a link | The main point and the figures |
| Architect or security reviewer, such as an architecture review board or a security team | Judge a design against a standard | The scope, the risks and how each control works | The body and the evidence |
| Engineer who builds or integrates | Build or connect to it | Interfaces, steps, configuration and examples | The body and the reference tables |
| On-call engineer or site reliability engineer (SRE) | Fix something now | The symptom, the test to run and the action | The steps that fix it |
| New joiner or non-specialist | Understand it | What it is and why it matters, in plain words | The main point and the figures |
| AI agent | Act on it | Facts, commands and links that it can use | All of it, by search |

### 2.3 Several readers in one document

- Layer the document. The main point serves the approver, the body serves the builder, and the Appendix holds the evidence for the reviewer.
- Never write a separate section for each reader. Each layer serves every reader who reads that far.

### 2.4 AI agents as readers

- State every fact in words. Never let layout, color or position carry the only copy of a fact.
- Keep headings and codes stable, so that an agent can find and link to them.
- Give every reference a target that an agent can open: a URL, a path or a command.
- Write in markdown, the format that [language models read most easily](https://llmstxt.org/).
