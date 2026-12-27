<p align="center"><img src="assets/banner.svg" alt="reader-first: documents that a busy reader can act on, written by your coding agent" width="100%" /></p>

[![License: MIT](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)
[![Latest release](https://img.shields.io/github/v/release/DollarDill/reader-first)](https://github.com/DollarDill/reader-first/releases/latest)
[![Tests](https://github.com/DollarDill/reader-first/actions/workflows/tests.yml/badge.svg?branch=main)](https://github.com/DollarDill/reader-first/actions/workflows/tests.yml)

# reader-first

reader-first is a plugin that teaches your coding agent to write documents that a busy reader can scan, trust and act on. It is tested on Claude Code, and also installs on Codex and GitHub Copilot CLI.

![You ask your coding agent for a document and get a draft. The agent uses the rules, templates and tests of reader-first. It reads your notes, sources and settings, writes the document into your project, and draws the figures with draw.io](docs/assets/architecture/context.drawio.svg)

## Install

You need Python 3.8 or newer. To get figures too, install the [draw.io app](https://www.drawio.com/). On Claude Code, run:

```bash
claude plugin marketplace add DollarDill/reader-first
claude plugin install reader-first@dollardill
```

[Install on Codex or Copilot CLI, update and remove](INSTALL.md)

## How it flows

You ask in plain words. One skill picks the others that the request needs.

![A request to write goes to writing-standard, then choose-doc-type and write-doc. write-doc works with draw-figure and review-doc until the document is ready. A request for research goes to research-sources, then find-facts for a new document, or check-facts for a verdict on each claim](docs/assets/flow.drawio.svg)

- A short request can take fewer steps. Ask for the figures or the review when you want them.
- Nothing is published until you ask for it and approve where it goes.

## The skills

| When you | Skill | What the agent does |
|---|---|---|
| Want a document written, edited or reviewed | `writing-standard` | Picks the skills that the request needs |
| Start a document | `choose-doc-type` | Names the reader, the type and the main point |
| Write or edit | `write-doc` | Fills the template for the type, then edits in passes |
| Need a figure | `draw-figure` | Draws it in draw.io, and tests it before you see it |
| Want a second look | `review-doc` | Lists each broken rule, and changes nothing |
| Want to share it | `publish-doc` | Replaces links that only work on your machine |
| Have a question that needs sources | `research-sources` | Picks between the next two |
| Research something | `find-facts` | Links each fact to the source that decides it |
| Doubt an old page | `check-facts` | Gives each claim a verdict, with a link |

[Every type of document](skills/write-doc/assets/templates/README.md) has a template, from a decision doc to a threat model. You can [replace any of them with your own](docs/guides/customize.md), and add new types.

## Find your way

| I want to | Read |
|---|---|
| Install, update or remove it | [Install](INSTALL.md) |
| Write a document from my notes | [Write a document](docs/guides/write-a-doc.md) |
| Get an answer with proof, or test an old page | [Research a question](docs/guides/research-a-question.md) |
| Use my own templates, sources or settings | [Customize it](docs/guides/customize.md) |
| See how it is built | [Architecture](docs/architecture/context.md) |
| See every writing rule | [The writing standard](skills/writing-standard/references/rules.md) |
| Ask a question or share an idea | [Discussions](https://github.com/DollarDill/reader-first/discussions) |
| Report a bug | [Issues](https://github.com/DollarDill/reader-first/issues) |
| Report a security problem | [Security policy](SECURITY.md) |

## Check out my other work

- [beads-superpowers](https://github.com/DollarDill/beads-superpowers): a plugin that makes your coding agent agree the design with you, test first, prove its work and remember yesterday.
- [algocents.com](https://algocents.com/): my website, with my open source projects and their docs.

## Contribute

[DollarDill](https://github.com/DollarDill) maintains reader-first. Pull requests go to the `dev` branch: start with [CONTRIBUTING.md](CONTRIBUTING.md).

The sentence rules come from [Simple English](https://github.com/AminBlg/SimpleEnglish) by AminBlg.

[MIT license](LICENSE)
