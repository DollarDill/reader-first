# Simple English: the rule set inside the writing standard

This folder holds a copy of the Simple English agent skill. Section 4 of the [writing standard](../rules.md#4-write-short-plain-sentences) takes its sentence rules from it, and links the rule catalog and the word swaps. The files here are the full source, to test text against all 53 rules, and for Strict mode. It sits inside the writing-standard skill, so that the skill holds every rule that it applies.

## Source

- Repository: [AminBlg/SimpleEnglish](https://github.com/AminBlg/SimpleEnglish) at commit [`300432a`](https://github.com/AminBlg/SimpleEnglish/tree/300432a9e4c473229a7049ab61b8ca2522d9214c), skill version 2.1.2, ASD-STE100 Issue 9.
- License: MIT, Copyright (c) 2026 AminBlg. The full license text is in `LICENSE`. Keep it with every copy.

## Files

| File | Upstream path | Use |
| --- | --- | --- |
| `simple-english.md` | `skills/simple-english/SKILL.md` | The full rules for documents and replies |
| `system-prompt.md` | `prompts/system-prompt.md` | The condensed always-on version |
| `references/rule-catalog.md` | `skills/simple-english/references/rule-catalog.md` | The 53 rules, for CHECK mode |
| `references/strict-vocabulary.md` | `skills/simple-english/references/strict-vocabulary.md` | Strict mode vocabulary |
| `references/word-swaps.md` | `skills/simple-english/references/word-swaps.md` | Plain words for overused words |
| `references/use-cases.md` | `skills/simple-english/references/use-cases.md` | Patterns for runbooks, errors, commits and release notes |

## Changes from upstream

- The house punctuation rule bans the em-dash, the en-dash and the ellipsis character in every file. The copy writes them as the notation `U+2014` and `U+2013`, and as `...`. The upstream text used them only as examples of what to remove.
- No other text changed. The upstream text uses American spelling, as the writing standard does.
- `SKILL.md` is renamed `simple-english.md`, so that an agent tool does not load it as a second skill.
- The copy leaves out the upstream evals, hooks, plugin manifests and README.

## Update

1. Read the upstream changelog after the pinned commit.
2. Copy the six files again at the new commit.
3. Apply the punctuation change above, then run a search for U+2014, U+2013 and U+2026 to make sure that none remains.
4. Update the commit in this file, and in the References list of the writing standard.

## References

Each source that this file links, in the order of its first link.

| Source | Publisher | Version |
|---|---|---|
| [The writing standard: rules for business and technical documents, and their diagrams](../rules.md) | This repository | Branch `main` |
| [AminBlg/SimpleEnglish](https://github.com/AminBlg/SimpleEnglish) | AminBlg | Read 2026-11-15 |
| [SimpleEnglish at 300432a](https://github.com/AminBlg/SimpleEnglish/tree/300432a9e4c473229a7049ab61b8ca2522d9214c) | AminBlg | Commit `300432a` |
