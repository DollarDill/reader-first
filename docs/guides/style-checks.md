# Turn off a style check

Do this when the agent flags a style that you chose, such as British spelling. The agent then keeps your style in each document.

![Find the name of the finding. Write it in your settings. Ask for a document, and the test does not run](../assets/guides/style-checks.drawio.svg)

1. Find the name in the table below.
2. Open `ways-of-working.md`: yours in `~/.config/reader-first/`, or your team's in `.reader-first/` at the root of the repository.
3. Add one line to the settings block that is there, with the names between commas. A new file needs the heading and the block too:

   ````markdown
   ## Settings

   ```text
   checks-off: spelling, word
   ```
   ````

4. Ask for a document as usual.

| Name | What it flags |
|---|---|
| `spelling` | British spelling |
| `word` | Words such as "should" and "may", contractions, dashes and semicolons |
| `voice` | "Because", "clearly", and other signs of the writer's voice |
| `pronoun`, `name` | "He" or "she", and a person's name |
| `acronym` | An acronym with no explanation |
| `bold`, `list` | Too much bold, and a list of over 7 items |
| `number`, `contents`, `takeaway` | A section with no number, no Contents list, or no opening callout |
| `project` | A line under the title that does not start with the project |
| `length`, `size` | A document that is long for its type, and a file over 60 KiB |
| `figure`, `command` | A figure in another form, and a command inside a table |
| `research`, `page` | The form of a research document, and of a page of docs. A finding with no source, confidence or evidence still shows |

- Two lines in one file add up. A team's line replaces yours. `checks-off: none` turns every test on.
- The tests for links, sources, citations and counts always run. When a line names one of them, or a name that does not exist, the agent does not use that line, and says why.

## Make sure that it worked

> Run the scan checker on my document. Which checks are off?

A line near the top of its output starts with `off:` and gives the names. A line that starts with `settings:` says why your line is not in use.

## Undo it

Delete the line.

Next: [use your own templates, sources and habits](customize.md)
