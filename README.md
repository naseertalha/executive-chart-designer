# Executive Chart Designer

By Talha Naseer

Version 1.4.0

Executive Chart Designer turns a report, paper, data set or idea, quantitative or qualitative, into a consulting-grade executive deck, or helps with a single exhibit. It works out what the reader has to decide, thinks the answer through and attacks it before anything is drawn. Then it records every figure with its source, draws each finding with the chart that shows it best, and checks the pages before delivery.

## Purpose

**This plugin does not produce the final slide. It helps you imagine how the slide should look,** so that you can communicate with ease and lead your reader to a decision.

- **What you get:** each slide as a PNG picture, with a PDF of the whole deck.
- **What you do with it:** use the picture as the model for your own slide.
- **What you need for an editable slide:** a PowerPoint add-in that captures the picture, such as Claude in PowerPoint or think-cell. A PNG cannot be edited in PowerPoint by itself. The build sheet and the data workbook that come with each deck give you the chart type, the figures and the colours.

## What the slides look like

[![Tea company: blending brings 43% of the profit with 14% of the capital](skills/deck-builder/references/gallery/05-value-chain-figures.jpg)](skills/deck-builder/references/gallery/05-value-chain-figures.jpg)

| | |
|---|---|
| [![Food banks: 2 of the 4 districts hold less than a third of what they need](skills/deck-builder/references/gallery/01-numbers.jpg)](skills/deck-builder/references/gallery/01-numbers.jpg) | [![Electric bicycles: 9-fold growth by 2030, to 2 in every 5 bicycles](skills/deck-builder/references/gallery/03-market.jpg)](skills/deck-builder/references/gallery/03-market.jpg) |
| [![City theatres: concerts bring 52% of the profit and receive 15% of the investment](skills/deck-builder/references/gallery/06-strategy.jpg)](skills/deck-builder/references/gallery/06-strategy.jpg) | [![Night bus: Milton brings 77% of the passengers](skills/deck-builder/references/gallery/04-market.jpg)](skills/deck-builder/references/gallery/04-market.jpg) |
| [![Ice cream maker: it relies more on 1 farm, 3 shop chains and 1 season than a year ago](skills/deck-builder/references/gallery/02-numbers.jpg)](skills/deck-builder/references/gallery/02-numbers.jpg) | [![Garden group: 3 of the 5 businesses grew by more than 50%](skills/deck-builder/references/gallery/07-structure.jpg)](skills/deck-builder/references/gallery/07-structure.jpg) |

Click a slide to see it in full size. Every company and figure in these examples is invented.

## Skills

| Skill | Ask for it like this | What you get |
|---|---|---|
| Deck builder | "Turn this report into an executive deck", or "Give me 1 slide on the risks in this filing." That is all it needs. | It says in 1 line how it understood the request. A headline that leads to a decision gets a few questions, each with a proposed answer, so "go" is a full reply. A difficult pack stops 1 time, with the outline and 1 finished slide (say "just build it" to skip this). Then it delivers a PDF with slide images, a build sheet and data workbook to rebuild every exhibit in think-cell or Excel, a working record, an evidence ledger and an icon inventory |
| Chart chooser | "Which chart should I use to show that our margin gap with competitors is closing?" | The best chart family for the message, 1 alternative, what to avoid and the data layout it needs |
| Slide review | "Review this deck before it goes to the board." | Every slide graded against the checklist and the deck tests, with the slides to rebuild and ranked fixes |
| Build brief | "Write the build brief for this chart so I can make it in PowerPoint." | Title line, sub-headline, chart type, data table, labels, legend, icons, colours and placement, ready for PowerPoint, think-cell or Excel |

## Design standard

Every page meets 1 short checklist (`skills/deck-builder/references/checklist.md`) and is set beside a finished page of its kind (`skills/deck-builder/references/gallery/gallery.md`): the builder matches their finish and logic, never their layout. Each deck gets its own design. The thinking comes first: the builder works out the answer and the reader's next step, then compares 3 kinds of chart for every page, from a coded library of 68. If a document has too few figures to carry its message, it says so. With no document at all, it uses your figures, finds published ones, or draws a concept slide marked "Illustrative", whichever the request needs. Pages are delivered as images, and every exhibit comes with its think-cell and Excel chart type and its data, so you can rebuild it as a native, editable chart in your own template.

## What it needs

The deck builder renders pages with Python and a headless browser. It needs Python 3.9 or later. The first time, Claude runs `skills/deck-builder/scripts/setup.sh`: in a folder of its own, `~/.ecd`, it installs Playwright (with Chromium), Pillow and openpyxl, and downloads the Roboto Condensed font (SIL Open Font Licence 1.1), the Tabler icon set (MIT) and country outlines (public domain data); under 1 GB in all, and nothing outside that folder except the browser of Playwright. The other 3 skills need nothing installed.

## What it does not do

It never presents an invented number as a fact: every figure comes from the source or from a published one, with its page or link. Its own estimates are marked as estimates, with their basis. Its scripts send no data anywhere: they install the packages above and render pages on your own machine. When a deck needs published figures, Claude searches the web for them. It never puts an author's name on a slide and publishes nothing. The method was developed by the author.

## Install

**In Claude Code,** type these 2 lines, 1 after the other:

```
/plugin marketplace add naseertalha/executive-chart-designer
/plugin install executive-chart-designer@executive-chart-designer
```

**In the Claude app,** where your plan allows custom plugins, download this repository as a zip (green **Code** button, then **Download ZIP**) and upload it.

**Then ask for a slide in a new chat,** for example `/deck-builder Show me the strategy of a company I want to understand`.

## Licence

MIT. See `LICENSE`. The font, the icons and the country outlines are downloaded under their own licences (SIL OFL 1.1, MIT and ISC).
