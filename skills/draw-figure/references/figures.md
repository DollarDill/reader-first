# figures: reader-first writing standard

Contents:

- [7 Draw a figure only when it shows what text cannot](#7-draw-a-figure-only-when-it-shows-what-text-cannot)

---

## 7 Draw a figure only when it shows what text cannot

> [!IMPORTANT]
> Lead each document with a figure for what connects, flows or changes. Draw each figure to the bar in [What a figure holds](#75-what-a-figure-holds), and save it as one `.drawio.svg` file.

A table holds exact values, and a sentence holds one fact. [A diagram puts related facts side by side](https://mechanism.ucsd.edu/bill/teaching/F12/cs200/Readings/larkin.whyadiagramissometimesworth.1987.pdf) and a table supports lookup. [What each part carries](../../writing-standard/references/rules.md#57-what-each-part-carries) sets what the figure, the text and the table each hold.

### 7.1 Choose the form

| The content is | Use |
|---|---|
| One fact | A sentence |
| Exact values that a reader looks up | A table |
| What connects to what, what flows where, or what changes when | A figure |
| Both a shape and its values | A figure for the shape, and a table for the values |

### 7.2 The diagram families

Pick the family by the question that the reader asks. The families come from [Microsoft's diagram types](https://learn.microsoft.com/en-us/azure/well-architected/architect-role/design-diagrams) and [C4](https://c4model.com/diagrams). The threat-model data-flow diagram follows [Microsoft's STRIDE conventions](https://learn.microsoft.com/en-us/archive/msdn-magazine/2006/november/uncover-security-design-flaws-using-the-stride-approach) and the [OWASP threat modeling cheat sheet](https://cheatsheetseries.owasp.org/cheatsheets/Threat_Modeling_Cheat_Sheet.html).

| Family | The reader asks | Diagram types |
|---|---|---|
| Context | What is in scope, and what sits outside it? | C4 system context, system landscape |
| Structure | What are the parts, and how do they connect? | C4 container, C4 component, block diagram |
| Behavior | What happens, in what order? | Numbered steps on the component layout, state diagram, short sequence diagram |
| Process | Who does what, and where does work hand over? | Flowchart, swimlane, BPMN, user flow |
| Data | What data exists, and where does it move? | Data-flow diagram, entity-relationship diagram |
| Security | Where does data cross a trust boundary? | Threat-model data-flow diagram |
| Infrastructure | Where does it run, and how does traffic reach it? | Deployment diagram, network diagram |
| Time | When does each thing happen? | Timeline, roadmap, Gantt chart |
| Decision | Which option, or which path? | Option grid, decision tree |
| Concept | How do the ideas relate? | Layered model, concept map |
| Customer | What does the customer go through, and where does it hurt? | Customer journey map, service blueprint |
| Opportunity and scope | Which problems matter, and what is in or out? | Opportunity solution tree, impact map, story map |
| Root cause | Why does it go wrong? | Fishbone diagram, affinity map |
| Strategy | Where do we stand, and what do we build or buy? | Wardley map, business model canvas |
| Measurement | Did the outcome change? | Funnel, metric trend chart, burn-up chart, value stream map |
| People and roles | Who decides, who does the work, and who needs to know? | Responsible, accountable, consulted and informed (RACI) matrix, power-interest grid |

The last six families serve business, product and strategy questions. They come from practitioner sources: [Teresa Torres on opportunity solution trees](https://www.producttalk.org/opportunity-solution-trees/), [suppliers, inputs, process, outputs and customers (SIPOC)](https://en.wikipedia.org/wiki/SIPOC), [Wardley mapping](https://resources.rework.com/libraries/strategic-management/wardley-mapping) and [the RACI matrix](https://umbrex.com/resources/frameworks/strategy-frameworks/raci-matrix/).

Draw every figure in a document in draw.io. A Mermaid sketch stays in chat.

### 7.3 Which diagram for which part of a document

| Document part | Draw | Avoid |
|---|---|---|
| Scope | A [system context diagram](https://c4model.com/diagrams/system-context) | Internal parts |
| Current state or problem | The current structure or process, with the problem marked | A drawing of the proposal |
| Proposed design | A container diagram, then a component diagram for the part that changes | Every component in one figure |
| A request or flow | Numbered steps on the component layout | A sequence diagram with more than 4 participants or 6 messages |
| A lifecycle | A state diagram | A flowchart of states |
| Data and storage | A data-flow diagram, or an entity-relationship diagram for the model | Tables of fields in a figure |
| Security | A threat-model data-flow diagram, with trust boundaries | An architecture diagram with locks on it |
| Failure handling | A flowchart from fault to impact to recovery | Prose only |
| Hosting | A deployment diagram | Hosting detail on the container diagram |
| Options | An option grid, one column per option | A full diagram for each option |
| Rollout or plan | A timeline | A Gantt chart for fewer than five tasks |

### 7.4 Which diagrams each document type needs

| Document type | Required | Recommended | Figures, at most |
|---|---|---|---|
| Decision doc | The question map | One small diagram for each option | 3 |
| Research document | A lead figure that sums up the findings | A figure for each finding that shows a relationship | One for each finding, and the lead figure |
| Design document | Context and container | Deployment, numbered flows, state | 6 |
| Threat model | A threat-model data-flow diagram | Deployment, network | 4 |
| Product requirements document (PRD) | None | User flow, wireframe, linked | 4 |
| BRD | Context, and a swimlane flowchart for each business process | None | One for each process, and the context |
| Knowledge-sharing explainer | One figure of the mental model | One figure for each part | 5 |
| Reference guide | None | A map of the parts | 1 |
| Handoff | None | One figure of where the work stands, when it has several stages | 2 |
| Plan | A timeline or a dependency graph, or a numbered list for small work | A figure for each complex part | 2, and one for each complex part |
| Merge doc | None | One figure of what changed, or a short diff or a tree as a code block | 2 |
| Outcome review | A funnel of how far customers get | None | 2 |
| README | The context diagram | The main path as a flow | 5 |
| Context page | C4 level 1: the system, its people and the systems around it | None | 1 |
| Containers page | C4 level 2: the parts that run or store something | None | 1 |
| Component page | C4 level 3: the pieces inside one part | A flow, for what happens when it fails | 2 |
| Install page | The routes, as a choice | None | 1 |
| How-to guide | The steps, as a flow | None | 1 |

### 7.5 What a figure holds

- Title each figure with its finding, not its topic: "Figure 2: The IdP signs every token with one KMS key", not "Figure 2: Signing". In APA style, the image [sits underneath the number and title](https://owl.purdue.edu/owl/research_and_citation/apa_style/apa_formatting_and_style_guide/apa_tables_and_figures.html).
- Give each figure one idea. If it needs two captions, split it. [Layer, do not overload](https://learn.microsoft.com/en-us/azure/well-architected/architect-role/design-diagrams).
- Keep a figure to about 12 parts, or 4 labeled groups. Split a larger figure into an overview and a detail figure, or move the detail to a table.
- Draw a sequence diagram only when it has at most 4 participants and 6 messages. Draw anything longer as numbered steps on the component layout.
- Draw every component that the text explains with the figure.
- Write alt text that states the point.
- Run the [five-second test](../../writing-standard/references/rules.md#12-the-scan-tests) on every figure: a reader who sees the figure for five seconds names its point. Run the [stuck test](../../writing-standard/references/rules.md#12-the-scan-tests) on every box, arrow, label, badge and key entry. Cut a status label, such as "untested", once the fact is confirmed, and cut a category that the reader does not need.

Every figure carries the marks of the bar. A figure that misses one is not finished.

| Mark | Rule |
|---|---|
| Numbers | A number badge on each flow, as [Codes](../../writing-standard/references/rules.md#65-codes) sets out |
| Letters, all or none | A letter badge on the top-left corner of each part, actor and store when the text uses a letter, and no letter in the figure when it does not. With the drawing helper, `Doc(..., letters=False)` leaves them all out |
| Status dot | A dot on each part's top-right corner: green if the part exists today, amber if it is new |
| Legend | A framed legend under the figure, with a sample of every color, shape, line, badge and dot that the figure uses |
| Verdict marks | In a grid that judges options, one of four marks in each cell: ✓ meets, ~ partly, ✗ misses, ? unknown |

### 7.6 How to draw it

- [Label every box, and every arrow](https://learn.microsoft.com/en-us/azure/well-architected/architect-role/design-diagrams) whose meaning is not obvious.
- Draw a flow that goes both ways, such as a read or a request and its reply, as one arrow with a head at each end. Give a one-way flow one head, from the caller to the dependency.
- Keep sentences out of a figure. Move an explanation to a one-line bullet under the figure, and show in it the symbol or color that it refers to, as the legend draws it.
- Leave room around each part, badge and label, so that no text touches a line, a shape or other text.
- Draw the headers of a grid, such as an option grid, as text, not as parts. A grid compares things, and its headers name them.
- Lay the figure out to read left to right, or top to bottom.
- Draw the figure at most 1,250 px wide on the draw.io canvas, so that a 2x preview stays at most 2,500 px wide.

### 7.7 Visual style

- Slate by default. Use color only where it carries a meaning, and label it.
- Use one shape for one kind of thing, in every figure of the document.
- On an architecture or deployment diagram, draw each product with its vendor's official icon, such as the [Google Cloud product icons](https://cloud.google.com/icons), and name the product in its label.
- Draw every other part as the thing that it stands for, with its `kind` from [Shapes](#shapes). A part with no row there, such as a step, an option or a queue, stays a plain box.
- Save each figure as one `.drawio.svg` file, exported with the light theme and the diagram embedded. The file is the picture and the editable diagram in one. A doc shows it with no PNG and no editor extension, and the draw.io app opens it for editing.
- Draw with the house colors. Keep text at [4.5:1 contrast](https://www.w3.org/TR/WCAG22/#contrast-minimum) with its fill, or more.

| Use | Color |
|---|---|
| Text | `#1E293B` |
| Borders and arrows | `#475569` |
| Quiet text | `#64748B` |
| A plain part: fill and border | `#F8FAFC` and `#94A3B8` |
| The one accent, for what to look at first or what is new: fill and 2 px border | `#DBEAFE` and `#2563EB` |
| Letter badge, number badge | `#7C3AED`, `#2563EB` |
| Status dot: exists, new | `#16A34A`, `#F59E0B` |

#### Shapes

The drawing helper draws each shape from the `kind` that you give a part, and the legend samples it as `shape:<kind>`. The dot, colors, arrows and any letter stay the same on every shape.

| The part is | It looks like | `kind` | Room outside its box |
|---|---|---|---|
| A person | A stick figure, with the name under it | `person` | None |
| A coding agent | A robot's head | `agent` | 22 px above |
| A repository or a folder | A folder | `folder` | None |
| A database or another data store | A cylinder | `database` | None |
| A plug-in | A block with two connectors | `plugin` | 8 px on the left |
| A script or a command | A terminal window | `script` | None |
| A set of text files | A stack of pages | `documents` | None |
| One document | A page with a folded corner | `page` | None |
| A web page or a web app | A browser window | `browser` | None |
| A spoken or typed request | A speech bubble | `speech` | 18 px below |

- Make a shape 84 px high for a name and two lines, and a person 110 px. `check()` names a shape that is too small for its words.
- Pass the id that `part()` returns to `flow()`, for a person too. The helper then ends each arrow at the edge that the reader sees.
