<p align="center"><img src="assets/banner.svg" alt="reader-first: documents that a busy reader can act on, written by your coding agent" width="100%" /></p>

[![License: MIT](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)
[![Latest release](https://img.shields.io/github/v/release/DollarDill/reader-first)](https://github.com/DollarDill/reader-first/releases/latest)
[![Tests](https://github.com/DollarDill/reader-first/actions/workflows/tests.yml/badge.svg?branch=main)](https://github.com/DollarDill/reader-first/actions/workflows/tests.yml)

# reader-first

reader-first is a plugin that teaches your coding agent to write documents that a busy reader can scan, trust and act on. It can also run the work behind them, from a plan to a merge that you approve. It supports Claude Code, Codex and GitHub Copilot CLI. If you run into a problem, [open an issue](https://github.com/DollarDill/reader-first/issues).

![You ask your coding agent for a document and get a draft. The agent uses the rules, templates and tests of reader-first. It reads your notes, sources and settings, writes the document into your project, and draws the figures with draw.io](docs/assets/context.drawio.svg)

## Install

You need Python 3.8 or newer. To get figures too, install the [draw.io app](https://www.drawio.com/). On Claude Code, run:

```bash
claude plugin marketplace add DollarDill/reader-first
claude plugin install reader-first@dollardill
```

[Install on Codex or Copilot CLI, update and remove](INSTALL.md)

## How a document is made

You ask in plain words. One skill picks the others that the request needs.

![A request to write goes to writing-standard, then choose-doc-type and write-doc. write-doc works with draw-figure and review-doc until the document is ready. A request for research goes to research-sources, then find-facts for a new document, or check-facts for a verdict on each claim](docs/assets/flow.drawio.svg)

- A short request can take fewer steps. Ask for the figures or the review when you want them.
- Nothing is published until you ask for it and approve where it goes.

## The skills that write and research

They need no setup.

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

## The skills that run the work

![You ask, and the agent plans the build, builds each part test first, and writes a merge doc. You say yes before it merges. A handoff keeps your place, and the next session starts from it](docs/assets/work.drawio.svg)

Say "set up reader-first for this project" once. It asks at most four questions, and shows you the file before it saves it. [Run your work with it](docs/guides/run-your-work.md)

| When you | Skill | What the agent does |
|---|---|---|
| Start using these skills | `setup` | Asks where you track work and how it merges |
| Begin or continue work | `session-start` | Finds where the work stands, and names the next step |
| Do not know which step comes next | `router` | Shows the whole path, and joins it at the right step |
| Want a plan | `planning` | Cuts the work into small parts, and stops for your approval |
| Want a design tested hard | `stress-test` | Questions each part of it with you, one at a time |
| Want it built, or a bug found | `building` | Writes the failing test first, and gets two fresh reviews |
| Have a new idea halfway | `scope-gate` | Says what the idea would cost before it adds work |
| Want to accept finished work | `delivering` | Proves it done in a merge doc, and merges after your yes |
| Stop for today | `handoff` | Writes down where you are, for the next session |
| Keep a board | `tracking` | Keeps your [Backlog.md](https://github.com/MrLesk/Backlog.md) cards current |
| Finish something large | `learning` | Compares the result with the goal, and proposes what to change |
| Teach it a lesson | `memory` | Keeps notes for later sessions, and clears old ones |

## Find your way

| I want to | Read |
|---|---|
| Install, update or remove it | [Install](INSTALL.md) |
| Write a document from my notes | [Write a document](docs/guides/write-a-doc.md) |
| Get an answer with proof, or test an old page | [Research a question](docs/guides/research-a-question.md) |
| Plan, build and hand off work with it | [Run your work](docs/guides/run-your-work.md) |
| Set my team's rules, and how it merges | [Work settings](docs/guides/work-settings.md) |
| Use my own templates, sources or habits | [Customize it](docs/guides/customize.md) |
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

The sentence rules come from [Simple English](https://github.com/AminBlg/SimpleEnglish) by AminBlg. The skills that run the work take parts from [Matt Pocock's skills](https://github.com/mattpocock/skills), [Ponytail](https://github.com/DietrichGebert/ponytail) by DietrichGebert, and [Superpowers](https://github.com/obra/superpowers) by Jesse Vincent. [Their notices](NOTICES.md)

[MIT license](LICENSE)
