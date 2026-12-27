# sources: reader-first research guide

Contents:

- [3 Sources](#3-sources)
- [4 Routing](#4-routing)

---

## 3 Sources

> [!IMPORTANT]
> Each kind of source has a card: what it holds, its rating, how to reach it, how to cite it, and its traps. A source is read-only unless the owner asks you to write to it.

The cards below cover the kinds of source that most software teams use. Add a card for each source that your team uses, with the same five parts.

### 3.1 Design register

- Holds: architecture designs, decision records and the guides on how designs are reviewed.
- Rating: SOURCE OF TRUTH in the register that the review process uses. PROJECTION for a copy, such as an export or a git mirror.
- Access: the register's API or its MCP server.
- Cite as: the design's name, its id and its link, at its revision.
- Traps:
  - A git mirror lags the register. Never count or name designs from the mirror.
  - An environment name can mislead, such as a server called "uat" that holds the live register. Find out which register the review process reads.

### 3.2 Wiki pages and issues

- Holds: team pages, decisions and issues, in a wiki such as Confluence and a tracker such as Jira or GitHub Issues.
- Rating: SOURCE OF TRUTH for an issue, and for a page that its team owns and dates. LEAD for any other page.
- Access: the tool's API or its MCP server. Search to find a page, then read the page itself. A search excerpt is not a source.
- Cite as: the page title, its id and its version, or the issue key.
- Traps:
  - A search index can skip link addresses, attachments and macros. Read the page body before you conclude that a page does not mention something.
  - An expired authorization can look like a missing page. Find out who answered, as [Evidence rules](research-guide.md#5-evidence-rules) sets out.

### 3.3 Internal platform documentation

- Holds: how-to and reference pages for internal platforms, often in a documentation repository with a rendered site.
- Rating: SOURCE OF TRUTH for platform procedures. People keep it by hand, so it can lag the platform.
- Access: search the repository, then read the raw file at a pinned commit.
- Cite as: the page path and its version or commit. Send questions to the page's owners.
- Traps:
  - A page can include fragments that expand only on the rendered site. Read the rendered page when the source holds an include.
  - A rendered page can come from outside the repository, so a search that finds nothing here is UNRESOLVED.

### 3.4 Code

- Holds: code, workflows, pull requests, issues and repository rules on a code host such as GitHub.
- Rating: SOURCE OF TRUTH at a pinned commit.
- Access: the host's command-line tool or API, with your own credentials. A tool with a narrow token can see only public repositories, and it returns 404 for the rest. A 404 then means no access, not absence.
- Cite as: the repository, path, commit and line, or the pull request number.
- Traps:
  - Read a pull request from its own ref, such as `refs/pull/<n>/head` on GitHub, not from the default branch.
  - GitHub code search covers [only the default branch](https://docs.github.com/en/search-github/github-code-search/about-github-code-search). A search that finds nothing on another branch is UNRESOLVED.
  - GitHub [terminates a GraphQL request after 10 seconds](https://docs.github.com/en/graphql/overview/rate-limits-and-query-limits-for-the-graphql-api#timeouts). Ask for fewer items on each page, and retry.
  - Search one distinctive word at a time. A long query matches less, not more.

### 3.5 Deployment configuration

- Holds: what each environment runs, and with which settings: configuration repositories, GitOps manifests and infrastructure as code.
- Rating: SOURCE OF TRUTH on the environment's own branch or path, at a pinned commit.
- Access: the repository host's API, with the branch named in every request.
- Cite as: the repository, path, branch and commit.
- Traps:
  - Some repositories keep one branch for each environment. Read the branch for the environment that the claim is about.
  - A registry of declared assets states intent. For what exists, read the live system in [Runtime evidence](#38-runtime-evidence).

### 3.6 Local clones

- Holds: copies of repositories from past work.
- Rating: PROJECTION. Never cite a clone. Cite the remote at a commit.
- Access: the file system, after a fetch.
- Cite as: never. Cite the remote.
- Traps:
  - A shallow clone holds no history before its cut, so it answers "when did this change" wrongly.
  - Since Git 2.20, [a fetch rejects an update to an existing tag](https://git-scm.com/docs/git-fetch) unless you force it. A local tag can then point at an old commit.

### 3.7 Registers of services and owners

- Holds: services, components, owners and approvers, in a service catalog or in `CODEOWNERS` files.
- Rating: SOURCE OF TRUTH for ownership. Its coverage has gaps, so count it with a set comparison.
- Access: the catalog's API or its MCP server, or the `CODEOWNERS` file at a pinned commit.
- Cite as: the entity id, or the file path and commit.
- Traps:
  - Commit authors are not owners. The people who change a file most often are not the people who approve a change.
  - Two systems can share one name, such as a register and an analytics product. Find out which one answered.
  - An API can ignore a filter that it does not support, and return every record. Compare the count with the count that you expected.

### 3.8 Runtime evidence

- Holds: metrics, traces, logs, events and live cluster objects, in an observability tool and in the clusters themselves.
- Rating: SOURCE OF TRUTH within its retention window, for the environment that it watches.
- Access: the tool's query API or its MCP server, with read tools only. For a cluster, read-only API calls.
- Cite as: the environment, the UTC window and the query, so that the reader can run it again.
- Traps:
  - A trace or span search can sample or truncate its results. Take latency percentiles from service metrics, not from a span scan.
  - Each tool holds only what is sent to it. Find out which tool receives a kind of event, such as audit logs, before you conclude that none exist.
  - Query the environment that the claim is about. A test environment says nothing about production.

### 3.9 Public web

- Holds: public standards, vendor documentation and other pages.
- Rating: SOURCE OF TRUTH for a primary page on its read date. A secondary page, such as Wikipedia, is a LEAD to its primary page. An answer from a web search tool is a SUMMARY.
- Access: a fetch tool to read a page, and a search tool to find one.
- Cite as: the page title, its URL and the read date.
- Traps:
  - Some sites block automated readers, and a PDF can arrive as raw bytes. Use an archive copy, or extract the text with a PDF tool.
  - A request from your machine can leave through a proxy, so a 200 from your machine proves nothing about outside callers.

### 3.10 Our own knowledge

What we wrote down before is a LEAD, apart from the task tracker. The owner's word is a SOURCE OF TRUTH for a fact that no system records. Read the original source again before you reuse a finding.

| Source | Holds | Rating | Access |
|---|---|---|---|
| Research documents | Dated answers to past questions | LEAD | The repository that holds them |
| Memories | Short facts, traps and lessons that an agent saved | LEAD | The memory tool, searched by keyword |
| Handoffs | The state of a past session | LEAD | The repository |
| Past agent sessions | Turns, files and references of past sessions | LEAD | The agent tool's session history |
| Task tracker | Our tasks and their state | SOURCE OF TRUTH | The tracker |
| The owner | A fact that no system records and that the owner states, such as a plan, a team agreement or what a stakeholder said | SOURCE OF TRUTH | Ask in the chat. Cite it as "(owner, 2026-11-18)". Do not search for it in a system that cannot hold it |
| The agent tool's documentation | The features of the build that you run | SOURCE OF TRUTH | The tool's own help or documentation command |

### 3.11 Unreachable sources

List each source that your agent cannot reach, with the error that it returns. A reader then knows that the error is not an empty answer, and the agent does not retry.

---

## 4 Routing

> [!IMPORTANT]
> Search the FIRST source, then every ALSO source. Use a NOT source only to find a lead.

| Question | FIRST | ALSO | NOT |
|---|---|---|---|
| Is there a design, and what does it say? | The design register | The wiki, for older designs | A git mirror of the register |
| How does an internal platform work? | Internal platform documentation | The wiki, the platform's code | A web search answer |
| What is deployed, with which configuration? | Deployment configuration, on the environment's own branch | Live clusters, the observability tool | A registry alone, a local clone |
| Who owns this asset? | The service catalog or `CODEOWNERS` | The documentation's owners, the design register | Commit authors |
| What does the code do? | The code host, at a pinned commit | A local clone after a fetch | A code search that found nothing |
| How does it behave in production? | The observability tool, with the environment and a UTC window | Logs, cluster events | Span scans for percentiles |
| What is the process, decision or ticket? | The wiki and the tracker of the team that owns it | The design guides | A search excerpt |
| What does a public standard say? | The primary page | A web search, to find it | A secondary page, as a citation |
| What did we find before? | Research documents, memories | Past sessions, handoffs | Any of these as evidence |
| How does this agent tool work? | The tool's documentation for this build | None | Memory of an older build |
