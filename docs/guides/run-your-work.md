# Run your work from a plan to a merge

Do this when your agent builds something over more than one session. You end with tested work, a page that proves it, and a merge that waited for your yes.

![You set it up once, say what you want, approve the plan, and accept the finished work. The agent plans, builds and proves it in between](../assets/guides/run-your-work.drawio.svg)

## Set it up once

In your project, say:

> Set up reader-first for this project

It asks at most four questions. Or say "use the defaults".

| Question | Default | You can also say |
|---|---|---|
| Where do you track work? | A board in this project | No board, or a board that you have |
| How does finished work merge? | Into your main branch, on your machine | By pull request, with GitHub's `gh` |
| How do I open a document for you? | It gives you the path | Your editor's command |
| Where do plans and handoffs go? | A folder named `.internal` in the project | Another folder |

- It shows the file that it would write, and saves nothing before your yes.
- The board needs [Backlog.md](https://github.com/MrLesk/Backlog.md). With GitHub Issues or Jira, choose no board, and update your own tool.
- Your answers hold for all your projects. In another project, run it again only to make its board.

## Use it

1. Say what you want, in plain words:

   > I want customers to use a discount code. Plan it, and show me the plan

2. Approve the plan, or change it. The agent builds nothing before that.
3. Let it build. It works on a branch, tests first, and gets two fresh reviews.
4. Read the merge doc. It shows what changed, the proof and what the merge risks. Then say yes, or say what to fix.
5. Stop when you like:

   > Hand off

6. Start the next session with:

   > Carry on where we left off

For a small change, only ask for it. The agent makes and tests it.

## What waits for you

The agent never merges, pushes or closes a story without your yes. It also stops for a plan, and for an idea that would add work.

## Make sure that it worked

> Which reader-first settings are in force here?

The agent prints each one, and where it came from.

## Undo it

Delete the `Settings` section from `~/.config/reader-first/ways-of-working.md`. The work skills then use their defaults, with no board. The board's cards stay in the `backlog/` folder.

Next: [set how your team builds and merges](work-settings.md)
