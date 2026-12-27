# golden-path: reader-first writing standard

Contents:

- [7.8 Pick the start-here diagram by the stage of the work](#78-pick-the-start-here-diagram-by-the-stage-of-the-work)

---

### 7.8 Pick the start-here diagram by the stage of the work

Each stage of the work asks one question, and one start-here diagram answers it. Lead with that diagram whenever a document shows work from that stage. Add a diagram from the stage's ladder only for a question that the diagram above it cannot answer, as [C4 zooms one level at a time](https://c4model.com/diagrams).

| Stage | The question | Start here | Its family | Detail ladder, top down |
|---|---|---|---|---|
| 0 Ways of working | How does the team work, and with what? | Working-system context: the people, agents, tools and where each record lives | Context | Workflow swimlane, operating-rhythm timeline |
| 1 Discover | Whose problem is it, and why does it hurt? | Customer journey map, with the pain marked | Customer | Service blueprint, opportunity solution tree |
| 2 Decide | Which option, and is it a go? | Option grid: options as columns, criteria as rows | Decision | Decision tree, decision table |
| 3 Define | What changes, for whom, and what is out? | Scope context: what is in, what is out, who touches it | Opportunity and scope | Story map |
| 4 Design | How will it work? | C4 container diagram | Structure | Component, runtime scenario, state, data model, deployment, generated code |
| 5 Plan and build | What is next, and what blocks it? | Roadmap timeline | Time | Story map slice, activity network, kanban board, test pyramid, one scenario for each story |
| 6 Deliver | How does it reach the customer? | Rollout timeline with gates | Time | Deployment, canary stages, runbook flowchart |
| 7 Learn | Did the outcome change? | Funnel by stage | Measurement | Metric tree, metric trend, value stream map |

- At the story level, draw one scenario for each story, as numbered steps on the components that exist.
- Take the lowest rungs from tools where a tool makes them, such as a code diagram or a kanban board. Draw the rest.
