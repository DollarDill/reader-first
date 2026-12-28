---
name: draw-figure
description: Draw a figure for a reader-first document in draw.io, to the figure rules of the writing standard. Use it when the writing-standard skill sends you here, or when the user names this phase. Do not use it to export, convert or restyle a diagram that already exists.
---

# Figures

Who starts it: the agent, when `writing-standard` or another skill's step sends it here, or the user names this phase.

## Load

Read these files in one message, as parallel calls. Skip a file only when its full text is visible in this conversation, and read it again after a compaction.

- Rules for every document: [common.md](../writing-standard/references/common.md)
- The security floor: [safety.md](../writing-standard/references/safety.md)
- The custom-file lookup: [lookup.md](../writing-standard/references/lookup.md)
- The figure rules: [figures.md](references/figures.md)
- The start-here diagram for each stage: [golden-path.md](references/golden-path.md)

## Steps

Before step 1, run the lookup in [lookup.md](../writing-standard/references/lookup.md), unless this conversation already holds its result.

1. Test that the content needs a figure, and choose its form, by [Draw a figure only when it shows what text cannot](references/figures.md#7-draw-a-figure-only-when-it-shows-what-text-cannot) and [Choose the form](references/figures.md#71-choose-the-form).
2. Choose the diagram by the stage of the work, from the [golden path](references/golden-path.md#78-pick-the-start-here-diagram-by-the-stage-of-the-work). For any other question, choose the family by [The diagram families](references/figures.md#72-the-diagram-families) and [Which diagram for which part of a document](references/figures.md#73-which-diagram-for-which-part-of-a-document).
3. Decide what the figure holds by [What a figure holds](references/figures.md#75-what-a-figure-holds).
4. Draw it by [How to draw it](references/figures.md#76-how-to-draw-it) and [Visual style](references/figures.md#77-visual-style).
5. Draw it with the drawing helper, `scripts/drawio.py`, from a generator script beside the document, or in the draw.io app. Pass `letters=False`, unless the text names a part by its letter. Give each part that is a thing its `kind`, from [Shapes](references/figures.md#shapes). Export one `.drawio.svg` with the helper's `export()`, which runs `check()` and refuses a figure that misses the bar. For a figure drawn in the app, run `check()` on the saved file:
   `python3 -c "import sys; sys.path.insert(0, '<this skill>/scripts'); import drawio; print(drawio.check('<name>.drawio.svg'))"`
   The helper finds draw.io at `$DRAWIO`, or at the usual path on macOS, Linux and Windows. Then export a PNG preview to a scratch folder with `export(path, fmt="png")`, and read it for what a test cannot see.

## Done when

The figure meets [What a figure holds](references/figures.md#75-what-a-figure-holds) and [How to draw it](references/figures.md#76-how-to-draw-it), and `check()` returns no fault for its `.drawio.svg`.

## Next

Back to its caller.
