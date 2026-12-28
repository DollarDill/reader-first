# codebase-docs: reader-first writing standard

### 9.13 Codebase docs

Codebase docs are the pages that people read in a repository or on its docs site. Six page types cover them: a README, three C4 pages, an install page and how-to guides. [C4](https://c4model.com/diagrams) draws a system one level at a time, and is the spine that explains how it is built. Every other page stands alone beside it.

- Use them when: the reader is a user of the codebase, or a developer who will change it.
- Do not use them when: the page waits on a decision or an approval. Write a decision doc or a design document.

#### The path

Write the README first, then the context page and the containers page. Add any other page only when readers have a need that no page meets.

| Page | File | Question it answers | Opens with | Write it when |
|---|---|---|---|---|
| README | `README.md` | What is this, and do I want it? | The context diagram | Always |
| Context page | `docs/architecture/context.md` | What is around it? | C4 level 1 | Always |
| Containers page | `docs/architecture/containers.md` | What are its parts? | C4 level 2 | Always |
| Component page | `docs/architecture/<part>.md` | How does this part work? | C4 level 3 | People get this part wrong |
| Install page | `INSTALL.md` | How do I get it, update it and remove it? | The routes, as a choice | There is more than one way to install |
| How-to guide | `docs/guides/<task>.md` | How do I do this task? | The steps, as a flow | Users ask how |
| [Reference guide](reference-guide.md#98-reference-guide) | `docs/reference/<things>.md` | What is the exact value? | A map of the entries | Readers look up the same facts |
| [Explainer](explainer.md#97-knowledge-sharing-explainer) | `docs/understand/<idea>.md` | Why is it so? | The mental model | Readers ask why |

- Two C4 levels [are enough for most teams](https://c4model.com/diagrams). C4 advises against a code-level page [for all but the most important parts](https://c4model.com/diagrams/code).
- When the user asks for one page, write that page. Name the "Always" pages that are missing in one line, and leave the choice to the user.
- When the repository already has a folder for a kind of page, such as `docs/how-to/`, keep it. Otherwise use the paths above.
- LICENSE, CONTRIBUTING and CODE_OF_CONDUCT keep the names that [GitHub looks for](https://docs.github.com/en/communities/setting-up-your-project-for-healthy-contributions/about-community-profiles-for-public-repositories), and so does [SECURITY.md](https://docs.github.com/en/code-security/getting-started/adding-a-security-policy-to-your-repository). None of them needs a page type.

#### Write or rewrite a page

- Start both from the page's template. The README's template is `repository-readme.md`: the `README.md` in the templates folder is the guide to that folder.
- To rewrite a page, set the template's sections, then move in each fact of the old page that is still true. Tell the user which facts you left out.
- Leave out a section that the repository holds no facts for, such as where to get help, and tell the user. Never invent one.
- Link only pages that exist. Delete each template row or line that links a page which the repository does not have.

#### The page form

A page is public, and its reader arrives from a search or a link. This form replaces the [page order](../../../writing-standard/references/rules.md#51-page-order) of an internal document.

1. Title: the subject alone, such as "Install Kestrel", or the task, such as "Upgrade the database".
2. Main point: one or two sentences, straight under the title.
3. Lead figure: straight under the main point, with no figure heading. Its alt text says in words what it shows.
4. Body: short sections with plain headings.
5. Next: on a C4 page, a link to the page one level up or down. On any other page, a link only when the reader has a next step.

These rules hold for each part:

- Leave out the owner line, the status, the Contents list, section numbers, takeaway callouts, "Figure N:" headings and the References section. Git holds the author, the date and the approval, and GitHub [builds a table of contents](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/about-readmes) from the headings.
- Link each source where the text names it. Link another file in the repository with a [relative link](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/about-readmes), which also works in a clone.
- A reference guide or an explainer in the codebase's docs takes this form too. Keep the body sections of its own type, with no numbers.
- On an install page or a how-to guide, a heading can open with its step, such as "1. Install the command".
- Keep the front matter that the docs site needs above the title.
- Name a figure `.svg` when the docs site needs that, if the file still holds its draw.io source.
- A link to the code is the source of a fact about the code. One link in a table row covers the row.
- The figure file holds its own source, so keep the script that drew it out of the repository.
- Every other rule of the standard still holds, such as those for words, lists and what a figure shows.

Scan a page with its type: `python3 <skill>/scripts/scan_check.py --page "How-to guide" <file>`, where `<skill>` is the folder of the writing-standard skill. The type is a name from the first column of [the types table](../../../writing-standard/references/rules.md#9-write-each-document-type-in-its-own-shape), such as "README".

#### C4 pages

- Draw one diagram at one level, and say what each arrow does with a verb. A reader who sees only the diagram still gets the point.
- Name the type of each part in brackets, such as "[container]", and what each container is built with, as the [C4 notation](https://c4model.com/diagrams/notation) asks.
- A container is [an application or a data store](https://c4model.com/abstractions/container). A script and a folder of files both count.
- Draw each part as its [shape](../../../draw-figure/references/figures.md#shapes), and give it a letter, as the table under the diagram uses them. Keep that letter on every level: a part inside D is D1, and a part inside D1 is D1a.
- C4 asks for one-way lines. This standard wins there: draw a request and its reply as one arrow with two heads.
- Put a table under the diagram with one row for each part. On the containers page and a component page, link each part to its folder in the code.
- On the containers page, draw a frame round the parts of the system, and name the frame after it. A frame has no letter.
- Write an exception, a limit or a security boundary as a bullet, never in the diagram.

#### README

- Keep the order that GitHub names: [what the project does, why it is useful, how to start, where to get help and who maintains it](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/about-readmes).
- Show the most common install, the main flow as a diagram, and a table of what the project offers. Move longer material to its own page, and link it.
- Show the context diagram with no letters, as the README does not use them. Draw it from the same script as the context page's copy, and save it as its own file.
- When an install page exists, the README repeats only its most common route. No other fact sits on two pages.
- Start the first example where a user starts, with what they type and what they then see.
- A public repository can add a banner and badges above the first sentence. Use a badge only for a fact that a reader acts on: the license, the latest release, the test status or the docs.

#### Before you publish a page

1. A new reader answers the page's question from that page alone.
2. Each part in a diagram exists in the code today. Open the file that the page links.
3. Each command ran, on a clean copy.
4. No fact repeats one on another page, apart from the README's install steps. Link it.
5. A C4 diagram passes the [C4 review list](https://c4model.com/diagrams/checklist), apart from its one-way lines.
