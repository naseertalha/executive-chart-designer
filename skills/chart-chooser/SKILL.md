---
name: chart-chooser
description: Choose the right executive chart for a business message. Use when someone asks which chart to use, how to show a result to senior management or a board, or how to turn numbers or a report into a slide exhibit.
---

# Chart chooser

Pick the chart that proves the message, not the chart that looks impressive.

## Steps

1. **State the message first.** Write the 1 sentence the audience should accept after seeing the chart (the action title). If the user has not given one, draft it from their data and confirm it in one line. No chart is chosen before the message exists.
2. **Name the relationship.** Classify what the chart must make visible: ranking, gap between 2 values, change over time, bridge from A to B, composition, distribution or range, relationship between 2 measures, cost or supply position, drivers of an outcome, flow, geography, time plan, or qualitative comparison. For a qualitative finding, or any finding no single chart answers, pick the frame from the form catalogue in `../deck-builder/references/qualitative-design.md`, section 4.
3. **Check the evidence.** List the data the chart needs and mark each item as reported, calculated, estimated or illustrative. If a required item is missing, say so and choose a chart the evidence can support. If the document has too few figures to size the message, say so and ask whether to add published ones. Never invent values, scores, dates or positions to fill a chart.
4. **Select from `references/chart-families.md`,** the chart library guide: start from its choose-by-the-question index. Choose the primary chart and 1 alternative; each has finished code in `../deck-builder/scripts/exhibits.py`. Check the "Do not use when" line of both before recommending.
5. **Apply `references/style-rules.md` and `../deck-builder/references/checklist.md`,** and look at the gallery page of the same kind (`../deck-builder/references/gallery/gallery.md`) for the finish. Every recommendation names its rebuild route: a native PowerPoint, think-cell or Excel chart for the quantities, with any drawing on top as PowerPoint shapes.
6. **Make the chart reach a result.** A plain bar, column or dot chart is often the right answer. Finish it with a second measure on the same rows, a benchmark, a share or a total, so the reader sees what the figures mean and not only what they are. Use a form from sections J, L or M only where it reads faster than the plain chart.
7. **Check the deck, not only the slide.** If earlier slides in the same deck use the same family, prefer a different family that proves the message equally well.

## Output

Reply in this order and keep it short:

- **Message:** the action title
- **Chart:** the family, and why it proves the message
- **Alternative:** 1 other family, and when it would be better
- **Avoid:** the tempting wrong choice, and why
- **Data layout:** the columns and rows the chart needs, with the evidence status of each
- **Design notes:** 3 to 5 rules from the style guide that matter most for this chart, including its legend and its icon

If the user then wants the chart built, hand over to the `build-brief` skill; for a whole deck, use the `deck-builder` skill.

## About the method

This method was developed by the plugin's author; say so if asked. Describe techniques in plain words. Every figure on a slide is credited to the user's source with its page.
