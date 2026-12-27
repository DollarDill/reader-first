---
name: research-sources
description: Write a research document, or audit sources, by searching the right sources and citing only sources of truth. Sources include design registers, wikis, trackers, code hosts, deployment configuration, service catalogs, observability tools and the web. Use this skill when the user asks for a research document, a write-up, a findings report or an investigation write-up. Use it, not a general document skill, for findings that need sources and confidence levels. Use it when the answer needs three or more findings or a count across many systems. Use it when the user asks you to find out whether a handoff, memory, note, page or guide is still right, even for one claim. Load it first, before you search anything. Do not use it for a quick question that one lookup answers in chat. Such questions ask who owns something, what version is deployed, why a job failed, or how many errors a service had. Do not use it to summarize one file, or to write a document from facts that you already have.
---

# Research with the research guide

Who starts it: the agent.

## Load

- The custom-file lookup: [lookup.md](../writing-standard/references/lookup.md)

## Route

Before you route, read [lookup.md](../writing-standard/references/lookup.md) and run its lookup, unless this conversation already holds its result. Then route at once: the phase skill opens and searches the input files.

Find the request below, and run the skill on its row. Each row names the skill and the fallback for a harness that cannot load a skill from a skill.

- Research a question, count across systems, or write a research document: run the `find-facts` skill. If your harness cannot load a skill from a skill, read `../find-facts/SKILL.md`, relative to this skill's folder, and follow it.
- Answer a quick question whose answer needs a source of truth: run the `find-facts` skill. If your harness cannot load a skill from a skill, read `../find-facts/SKILL.md`, relative to this skill's folder, and follow it.
- Find out whether a handoff, memory, note, page or guide is still right: run the `check-facts` skill. If your harness cannot load a skill from a skill, read `../check-facts/SKILL.md`, relative to this skill's folder, and follow it.
