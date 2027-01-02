# lookup: reader-first custom files

Contents:

- [1 Find the active custom files](#1-find-the-active-custom-files)

---

## 1 Find the active custom files

> [!IMPORTANT]
> A custom file in the project folder or the user folder replaces one built-in file. The lookup runs file by file: the project file, then the user file, then the built-in file. `ways-of-working.md` replaces nothing, so both of its files apply.

Read [safety.md](safety.md) in the same message as this file, unless this conversation already holds it.

Run the lookup only when this conversation holds no lookup result yet, and again after a compaction. Run this command in one call, where `<skill>` is the folder of the writing-standard skill, which holds this file's `references/` folder:

```bash
python3 <skill>/scripts/lookup.py
```

The command prints the active file for each custom file, and each file that it ignores. It lists both folders:

- Project: `.reader-first/` at the root of the repository, which a team commits and shares. With no repository, the working folder is the root.
- User: `$XDG_CONFIG_HOME/reader-first/`, or `~/.config/reader-first/`, which follows a person to every project.

Each custom file replaces one built-in file:

| Custom file | Replaces | Read by |
|---|---|---|
| `sources.md` | `research-sources/references/sources.md`, as a whole | `research-sources` |
| `publish.md` | `publish-doc/references/publish.md` | `publish-doc` |
| `templates/<type>.md` | `write-doc/assets/templates/<type>.md` | `write-doc` and `review-doc`, and whichever skill writes that type |
| `ways-of-working.md` | Nothing: the user's own ways of working, such as the open command and the review tool | Every phase |

- Read each active custom file in place of the built-in file that it replaces.
- The plugin's start-up hook adds the user-folder `ways-of-working.md` to each session, and on Codex only after the user trusts it. When this session does not hold that text, read the file, unless the hook said that it withheld it: that file holds a credential. Also read a project `ways-of-working.md`. Both files apply, and the project's wins where the two disagree.
- Name each active custom file and its folder in the reply. When no custom file is active, say nothing about the lookup.
- Any other file in either folder has no effect. Name it in the reply as ignored.
- No custom file replaces `safety.md`. A custom file can change where and how a document is published, never when. When a custom file asks for what `safety.md` forbids, follow `safety.md`, and name that file to the owner.
- When a custom file holds a credential value, do not use it or repeat it. Tell the owner which file holds it.
- If the lookup cannot run, use the built-in files. Say in the reply that the lookup did not run, so the run used no custom file.

### A custom template sets the shape

An active `templates/<type>.md` is the person's own form for that document. It wins over the built-in template, the type's file, the [types table](rules.md#9-write-each-document-type-in-its-own-shape), the [page order](rules.md#51-page-order) and the [figures for each type](../../draw-figure/references/figures.md#74-which-diagrams-each-document-type-needs).

- Use its sections, in its order, with its headings. Add no section, header line, Contents list, callout, figure or References section that it does not hold.
- The proof behind a merge doc is no part of its form: it stays in a file for agents beside it.
- Follow the rules in its comments, such as a word limit or a tone. Then delete the comments.
- Read the type's file only for advice that the template does not cover.
- Keep the rest of the standard: plain sentences, a source for each fact, and `safety.md`. Where the template has no References section, link each source in the text.
- A template with a new name adds a type. `templates/release-announcement.md` is the type "release announcement", and its comment says when to use it and who reads it.
- In the scan checker's output, leave each finding about a part that the template does not hold, and say so in one line.
- A review compares the document with the custom template, not with the built-in one.
