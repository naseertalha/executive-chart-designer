---
name: build-brief
description: Write a step-by-step build brief for an executive chart or slide that a person, Claude in PowerPoint, think-cell or a native Excel chart can follow exactly. Use when someone asks how to build a chart, wants instructions to recreate a design in PowerPoint, or needs a slide spec for a designer.
---

# Build brief

Turn an agreed message and chart choice into a brief that leaves nothing to guess.

## Before writing

1. Confirm the action title and the chart family. If either is missing, run the `chart-chooser` skill first.
2. Collect the data table. Use the user's numbers exactly. Mark each figure's status (reported, calculated, estimated, illustrative). Never invent missing values; list them under "Open items".
3. Read `../deck-builder/references/checklist.md`, `../deck-builder/references/house-style.md` and `../chart-chooser/references/style-rules.md` and apply every rule that is relevant.

## Brief format

Follow `references/brief-template.md` section by section. Keep each instruction to 1 line, with exact text, values, colours (hex) and positions on a 1600 x 900 slide (or the user's template if given).

## Handover

- **Claude in PowerPoint:** tell the user they can paste the brief into Claude in PowerPoint and ask it to build the slide from the brief.
- **think-cell:** name the think-cell chart type and the datasheet layout (rows, columns, series order) and list the think-cell features to switch on (difference arrow, CAGR arrow, category brackets, value line).
- **Excel:** give the chart type, the series and the formatting steps, and tell the user to paste it into PowerPoint with Paste Special > Keep Source Formatting & Link Data, so that the chart updates when the data changes.

## About the method

This method was developed by the plugin's author; say so if asked. Describe techniques in plain words. Every figure on a slide is credited to the user's source with its page.
