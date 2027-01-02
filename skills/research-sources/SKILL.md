---
name: research-sources
description: Write a research document, or audit sources, by searching the right sources and citing only sources of truth. Sources include design registers, wikis, trackers, code hosts, deployment configuration, service catalogs, observability tools and the web. Use this skill when the user asks for a research document, a write-up, a findings report or an investigation write-up. Use it, not a general document skill, for findings that need sources and confidence levels. Use it when the answer needs three or more findings or a count across many systems. Use it when the user asks you to find out whether a handoff, memory, note, page or guide is still right, even for one claim. Load it first, before you search anything. Do not use it for a quick question that one lookup answers in chat. Such questions ask who owns something, what version is deployed, why a job failed, or how many errors a service had. Do not use it to summarize one file, or to write a document from facts that you already have.
---

# Research with the research guide

```text
request ──► lookup ──┬─► a question to answer ──► find-facts
                     └─► a claim to check ──────► check-facts
```

Who starts it: the agent.

## Load

- The custom-file lookup: [lookup.md](../writing-standard/references/lookup.md)

## Route

Before you route, run the lookup of [lookup.md](../writing-standard/references/lookup.md), unless you have it. Then route at once: the phase skill opens and searches the input files.

Run the skill on the request's row. When your harness cannot load a skill from a skill, read the file in the last column.

| The request | Run | Or read |
|---|---|---|
| Research a question, count across systems, or write a research document | `find-facts` | `../find-facts/SKILL.md` |
| A quick question whose answer needs a source of truth | `find-facts` | `../find-facts/SKILL.md` |
| Is a handoff, memory, note, page or guide still right? | `check-facts` | `../check-facts/SKILL.md` |
