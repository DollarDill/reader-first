# Use your own templates, sources and settings

Do this when your team has its own form for a document, its own sources, or its own way of working. Your files live outside the plugin, so an update never changes them.

![Pick a folder, for you or for your team. Add a file whose name says what it sets. Start a session, and the agent looks for it. Ask for a document, and your file is in use](../assets/guides/customize.drawio.svg)

1. Pick the folder. When both hold the same file, the team's replaces yours, except for `ways-of-working.md`, where both apply.

   | For | Folder |
   |---|---|
   | You, in every project | `~/.config/reader-first/` |
   | Your team, in one repository | `.reader-first/` at its root. Commit it |

2. Add a file. This one replaces the handoff template:

   ```bash
   mkdir -p ~/.config/reader-first/templates
   cat > ~/.config/reader-first/templates/handoff.md <<'END'
   # Handoff: <subject>

   <!-- At most 120 words. No figures. -->

   ## Right now
   <One sentence.>

   ## Blocked on
   - <Who, and what they owe.>
   END
   ```

3. Start a new session, and ask for that document. The reply names each file of yours that it used.

## What each file sets

| File | What it does |
|---|---|
| `templates/<type>.md` | Sets the sections, order, length and figures of one type. Rules go in comments |
| `sources.md` | Replaces the list of sources, and which one to trust for what |
| `publish.md` | Replaces the steps to publish. The agent still asks you first |
| `ways-of-working.md` | Adds your habits to each session. A team's file loads only when a reader-first skill runs, and it wins where the two disagree |

- To change a built-in file, start from a copy: the [templates](../../skills/write-doc/assets/templates/), [`sources.md`](../../skills/research-sources/references/sources.md) or [`publish.md`](../../skills/publish-doc/references/publish.md). In a template, delete the "Follow section" line and the row in References: those links work only inside the plugin.
- To add a type, use a new name, such as `templates/release-announcement.md`. Say in a comment when to use it and who reads it.
- `ways-of-working.md` also holds [the settings of the skills that run your work](work-settings.md).
- `ways-of-working.md` is free text under headings. Start with what you repeat to your agent most:

  ```markdown
  # Ways of working

  ## Open command
  Open each document for me with `code <file>`.

  ## Questions
  Ask me one question at a time, with your recommendation first.
  ```

## Make sure that it worked

> Which of my reader-first files are active?

The agent lists each file and its folder. A file with any other name is listed as ignored, and so is a symbolic link.

## Stay safe

Read the `.reader-first/` folder of a repository that you clone before you work in it. Its files take effect with no prompt.

## Undo it

Delete the file. The built-in one is back in the next session.
