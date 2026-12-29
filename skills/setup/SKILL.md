---
name: setup
description: Set up the skills that plan, build and hand off work, with at most four questions, a settings file and a board. Use it when the user wants to set up or change the board, how work merges, how documents open or where papers go. Use it after a yes to an offer of setup.
---

# Set up the work skills

Who starts it: the owner, who is the user here. The agent offers it once, in one line, when setup has not run, and it never starts until the owner asks or says yes.

The skills for writing and research need no setup. The skills that run the work need to know four things about the user's project. Each has a default, so a user in a hurry can say "use the defaults".

## Load

- The security floor: [safety.md](../writing-standard/references/safety.md)

## Steps

1. See what is there. In the project's folder, run `python3 -I <the writing-standard skill's folder>/scripts/settings.py`. It prints the settings that are in force, and whether this project has a board.
2. Ask the questions below, one at a time, with the default first. Skip each one that the user has already answered.
3. Show the result: run `python3 -I <this skill>/scripts/setup.py --board <answer> --merge <answer> --open "<answer>" --papers <answer>` without `--write`. It prints the settings file and what the board would get, and changes nothing. Give `--open ""` when the user wants no command.
4. Say what a yes does, in one or two lines: which file it writes, and whether it makes a board. For a board in this project, or beside a separate board, say too that it marks this project as one that the user trusts, as Backlog.md can run a command that a board names. For a project that the user did not make, look at its `backlog/` folder with them first.
5. Run the same line with `--write`, only after the user's yes. It ends with the settings as each skill now reads them. Tell the user each fault that it prints.
6. When it made or changed a board in the project, ask whether you can commit the `backlog/` folder to the main branch, and nothing else with it: each new worktree starts from there, and has only what is committed. Commit it there after a yes. If the user wants a branch, say that the board is on that branch alone until it merges. With `merge: pull-request`, commit it on a branch in every case, and offer it as the first pull request: a main branch here that is ahead of the one on the host would block the next pull.
7. Tell the user that the next session starts with the rules for this setup, and what they can ask for now, such as "plan this", "build this" or "hand off". The answers hold for every project of this user. In another project, run setup again only to make its board, with the same answers. A team that wants other papers, merging or rules for done in one project puts them in `.reader-first/ways-of-working.md` there.

| # | Ask | Default | Other answers |
|---|---|---|---|
| 1 | Where do you track work? | `.`: a Backlog.md board in this project, made for you | `none`: no board. Or the folder of a board that you have |
| 2 | How does finished work merge? | `local`: into your main branch on this machine, after your yes | `pull-request`: you merge it on your code host |
| 3 | How do I open a document for you? | No command: I give its path | A command with `{file}` and `{line}`, such as `code -g {file}:{line}` |
| 4 | Where do handoffs, plans and merge docs go? | The folder that step 1 printed as `papers` | Another folder in the project |

- When `setup.py` says that Backlog.md is not installed, show the user its install command, and ask before you run it. A user who does not want it can take `none`.
- A team that tracks work in another tool, such as GitHub Issues or Jira, takes `none` for now: the skills then run with no board, and the team updates its own tool.
- For a fault about a separate board's columns or types, show the user the words that its `config.yml` lacks, and add them only after a yes: that board can serve other projects.
- To set more, such as the rules for done or another name for the column that waits on the user, edit the same file. `settings.py` describes each setting at its top.

## Done when

The settings reader prints `setup: done` and no fault, or the user has said no.
