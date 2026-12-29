# Set how your team builds and merges

Do this when your team has its own rules for finished work, merges by pull request, or keeps its papers in another folder.

![Open the file for you or for your team. Write the settings. Add your rules for finished work. Start a session, and they are in force](../assets/guides/work-settings.drawio.svg)

1. Open `ways-of-working.md` in one of two folders. [Setup](run-your-work.md#set-it-up-once) writes the first one for you.

   | For | Folder |
   |---|---|
   | You, in every project | `~/.config/reader-first/` |
   | Your team, in one repository | `.reader-first/` at its root. Commit it |

2. Put the settings in a code block, under this heading:

   ````markdown
   ## Settings

   ```text
   merge: pull-request
   papers: docs/work
   ```
   ````

3. List your team's rules for finished work under a second heading. Your list replaces the built-in one, and each merge doc must prove each rule:

   ```markdown
   ## Definition of done

   - Every acceptance criterion passes
   - The tests pass on the branch
   - The README shows how to use the change
   - A teammate has looked at it (can wait)
   ```

4. Start a new session.

## What each setting does

| Setting | What it does | Can a team's file set it? |
|---|---|---|
| `board` | Your Backlog.md board: a folder, `.` for this project, or `none` | Only `.` or `none` |
| `papers` | The folder for plans, handoffs and merge docs | Yes, inside the project |
| `merge` | `local`, or `pull-request` with GitHub's `gh` command | Yes |
| `open` | The command that opens a document. `{file}` and `{line}` stand for the place | No |
| `notes` | The command that lists your notes on files | No |
| `labels` | The file that gives each project's label, on a board for several projects | No |
| `waiting` | The board's column for what needs you | No |
| `trusted` | The projects whose own board you trust | No |

- A team's file wins over yours, for the settings that it can set.
- A rule that ends in "(can wait)" does not hold up the merge doc.
- A rule that a project cannot meet can say that it does not apply, with its reason. You see the reason before you say yes.

## Make sure that it worked

> Which reader-first settings are in force here?

The agent prints each one, where it came from, and each line that it refused.

## Stay safe

A board can name a command that Backlog.md runs when a card moves. So the skills use a project's own board only after you trust that project. Look inside its `backlog/` folder first.

## Undo it

Delete the line. In the next session, your own value is back for a team's line, and the default for one of yours.
