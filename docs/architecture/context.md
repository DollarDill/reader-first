# reader-first and what is around it

reader-first gives your coding agent the rules, templates and tests to write documents that people can use, and the steps to run the work behind them. You talk only to your agent.

![You ask your coding agent and get a draft. The agent uses reader-first, reads and writes files in your project, reads your sources, reads your settings, and draws figures with draw.io](../assets/architecture/context.drawio.svg)

| | What it is | What it does here |
|---|---|---|
| A. You | The person who needs the document | Asks for it, answers questions, and approves where it goes |
| B. Your coding agent | Claude Code, Codex or GitHub Copilot CLI | Reads the rules, and does all the work |
| C. reader-first | This plugin | Holds the rules, the templates and the tests |
| D. Your project | The folder where you start the agent | Holds your notes, and gets the documents |
| E. Your sources | Your wiki, code, tracker and the web | Give the facts, each with a link |
| F. draw.io | A free drawing app | Makes the figures. Text works without it |
| G. Your settings | A folder that you own | Holds your own templates, sources, habits and work settings |

- reader-first reaches a source only through the access that your agent has. It holds no account and no password.
- Nothing is published until you ask for it and approve the place.
- A [Backlog.md](https://github.com/MrLesk/Backlog.md) board is optional. It lives in your project, or in a folder that you name.
- D and G stay when you update or remove the plugin.

Next: [the parts inside it](containers.md)
