# Contribute to reader-first

You do not need to be an expert, and a person helps you if you get stuck. There are three ways in:

- **A small fix,** such as a typo or a broken link: send it. You do not need to ask.
- **Work that is ready to take:** pick one from [Ready to take](https://github.com/users/DollarDill/projects/3/views/1), and write "I'll take this" on its issue.
- **Something new,** such as a type of document: [share the idea](https://github.com/DollarDill/reader-first/discussions/new?category=ideas) first. We shape it with you.

Nothing ready to take? [Say hello](https://github.com/DollarDill/reader-first/discussions), and we find you something.

Work from the `dev` branch, and open your pull request against `dev`.

When you fork, clear the box that copies only the default branch. Your fork then has `dev` too.

![Your pull request goes to dev. The maintainer reviews it and carries it into the next release on main. A script then fills dist, which is what an install gets](docs/assets/contributing.drawio.svg)

## Which branch is which

| Branch | What it holds | Do you use it? |
|---|---|---|
| `dev` | Changes for the next release | Yes. Start here, and send your pull request here |
| `main` | Releases, with their docs and tests | No. A pull request against `main` must change to `dev` |
| `dist` | Only the files that an install needs. A script writes them | No. The next release overwrites any edit |

The maintainer builds each release in a private repository, and carries your change into it. Your commit stays in the history of `main`, and the release page names you.

## Set up

```bash
git clone git@github.com:<your-user>/reader-first.git
cd reader-first
git switch dev
git switch -c fix/<what-you-fix>
```

To try your change, start a session with it:

```bash
claude --plugin-dir .
```

## Make your change

Keep each pull request to one change.

| You change | Do this |
|---|---|
| A rule of the writing standard | Say which reader it helps, and link the source that supports it |
| A template | Change its type file in `skills/write-doc/references/types/` too |
| A script | Add a test that fails without your change. Never run a file from the user's project |
| What a skill does | Say what an agent did before and after. The maintainer runs the longer evals |
| A skill's description | Say which request it must load for |
| A version number | Leave it. The maintainer sets it at the release |
| A file that the plugin needs | Say so, as the maintainer must add it to `dist` |

A choice that is yours or your team's belongs in [your own settings, templates and sources](docs/guides/customize.md).

## Run the tests

You need Python 3 and [uv](https://docs.astral.sh/uv/). The figure tests also need the [draw.io app](https://www.drawio.com/).

```bash
sh tools/run_tests.sh
```

GitHub runs them on your pull request too. Scan each page that you changed in `docs/`, with its type:

```bash
python3 skills/writing-standard/scripts/scan_check.py --page "How-to guide" docs/guides/customize.md
```

## Open the pull request

The template asks what changes for a user, who or which agent wrote it, and what the tests said. A person must have read the whole diff.

## Ask or report

- Stuck? [Ask on Discord](https://discord.gg/WPq95Z5acd), or in [Discussions](https://github.com/DollarDill/reader-first/discussions).
- Bugs: [tell us in two minutes](https://github.com/DollarDill/reader-first/issues/new/choose).
- Security problems: follow [SECURITY.md](SECURITY.md). Never open a public issue for one.

Your contribution is licensed under [MIT](LICENSE).
