<p align="center">
  <img src="assets/banner.jpg" alt="reader-first. Documents that a busy reader can scan, trust and act on. A robot hands a reader one page" width="100%" />
</p>

<a href="https://github.com/DollarDill/reader-first/discussions"><img align="right" width="230" src="assets/we-want-you.jpg" alt="Poster: a builder points at you, beside a robot. We want you. Put your name on it" /></a>

## We want you

**Use it, break it, make it better, and put your name on it.**

We are building a community of nerds, and that's all there is to it. It is called [AlgoCents](https://algocents.com), and it is free.

**Building something? Tell us, even if it has nothing to do with this plugin.** Show it off, find your first users, get a second pair of eyes, or just talk shop.

- **Come and hang out:** [join the Discord](https://discord.gg/WPq95Z5acd)
- **Want people to see your project?** [Show us](https://github.com/DollarDill/reader-first/discussions/new?category=show-and-tell), whatever it is. We help you spread the word, on [algocents.com](https://algocents.com) too. It's free
- **Have an idea for the plugin?** [Add it here](https://github.com/DollarDill/reader-first/discussions/new?category=ideas), and we shape it together
- **Something broke?** [Tell us in two minutes](https://github.com/DollarDill/reader-first/issues/new/choose)
- **Want to build it with us?** [Take a piece that is ready](https://github.com/users/DollarDill/projects/3/views/1), then [send your change](CONTRIBUTING.md)

### See what we are building

We are opening up our work, piece by piece. Follow it, comment on it, or take a piece.

- **Ready to take:** [work that anyone can pick up now](https://github.com/users/DollarDill/projects/3/views/1)
- **The board:** [what is planned, in progress and done](https://github.com/users/DollarDill/projects/3/views/2)
- **The roadmap:** [what comes next](https://github.com/users/DollarDill/projects/3/views/3), and [which release it is for](https://github.com/DollarDill/reader-first/milestones)
- **Everything open:** [all the issues](https://github.com/DollarDill/reader-first/issues)

<br clear="both" />

---

# reader-first

**Your coding agent writes things that people actually want to read: the point first, a picture, and a source for each fact.**

[![Latest release](https://img.shields.io/github/v/release/DollarDill/reader-first?color=c8321f)](https://github.com/DollarDill/reader-first/releases/latest)
[![GitHub stars](https://img.shields.io/github/stars/DollarDill/reader-first?style=social)](https://github.com/DollarDill/reader-first/stargazers)
[![License: MIT](https://img.shields.io/badge/license-MIT-14284b.svg)](LICENSE)
[![Docs](https://img.shields.io/badge/docs-algocents.com-14284b.svg)](https://algocents.com/reader-first/)

Works with Claude Code, Codex and GitHub Copilot CLI. **[Install it](#install)**

![You ask your coding agent for a document and get a draft. The agent uses reader-first, reads your notes, sources and settings, and writes the document into your project. draw.io draws the figures](docs/assets/context.drawio.svg)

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

## What you get

| Without it | With it |
|---|---|
| A wall of text | The point first, with a picture of it |
| Guesses that read like facts | Each fact with its source, and each gap named |
| Names that nobody explains | Each one explained where it first appears |
| You find the faults | The agent checks its own page before you see it |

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

[Every type of document](skills/write-doc/assets/templates/README.md) has a template, from a decision doc to a threat model. [Replace any of them with your own](docs/guides/customize.md), or add new types.

## Find your way

| I want to | Read |
|---|---|
| Install, update or remove it | [Install](INSTALL.md) |
| Write a document from my notes | [Write a document](docs/guides/write-a-doc.md) |
| Get an answer with proof, or test an old page | [Research a question](docs/guides/research-a-question.md) |
| Stop it from flagging my spelling or style | [Style checks](docs/guides/style-checks.md) |
| Use my own templates, sources or settings | [Customize it](docs/guides/customize.md) |
| See how it is built | [Architecture](docs/architecture/context.md) |
| See every writing rule | [The writing standard](skills/writing-standard/references/rules.md) |
| Get help | [SUPPORT.md](SUPPORT.md) |

[algocents.com](https://algocents.com/reader-first/) has the docs too, and can be a release behind.

## Love it?

- **Star it,** so that other people find it: [the button is at the top](https://github.com/DollarDill/reader-first).
- **Share it** with one person whose agent writes walls of text.
- **Join the nerds.** [Your role grows](GOVERNANCE.md#how-your-role-can-grow) with what you do, and each release names you.
- **See what else we build:** [beads-superpowers](https://github.com/DollarDill/beads-superpowers) turns your coding agent into a teammate. The rest is on [algocents.com](https://algocents.com).

## Thanks

- [Simple English](https://github.com/AminBlg/SimpleEnglish) by AminBlg: the sentence rules

[MIT license](LICENSE)
