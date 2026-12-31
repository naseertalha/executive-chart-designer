# Executive Chart Designer

**Turns a report, a data set or an idea into executive slides, designed around the decision the reader has to make.**

Built by Talha Naseer, a strategic finance director with 15 years in finance.

[![Tea company: blending brings 43% of the profit with 14% of the capital](skills/deck-builder/references/gallery/05-value-chain-figures.jpg)](skills/deck-builder/references/gallery/05-value-chain-figures.jpg)

*Example slide. The company and its figures are invented.*

## Why I built it

AI tools can already produce a PowerPoint file. In my experience, the slides come out basic. This plugin works in a different order: it settles the message first, then chooses the chart that shows it best and draws the slide last.

## What you get

- **The slides:** each one as a picture (PNG), and the whole deck as a PDF.
- **The build sheet:** the chart type, figures and colours of every exhibit, for rebuilding it in think-cell or Excel.
- **The evidence:** a record of where each figure comes from. Estimates are marked as estimates.

The picture shows how the finished slide should look. It is not an editable PowerPoint file; the build sheet covers that step.

## Try it

In Claude Code, type these 2 lines, 1 after the other:

```
/plugin marketplace add naseertalha/executive-chart-designer
/plugin install executive-chart-designer@executive-chart-designer
```

Then attach a report and ask: "Turn this report into an executive deck."

## What the slides look like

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

The deck builder renders pages with Python and a headless browser. It needs Python 3.9 or later. The first time, Claude runs `skills/deck-builder/scripts/setup.sh`: in a folder of its own, `~/.ecd`, it installs Playwright, Pillow and openpyxl, downloads the browser Chromium when no Chrome or Chromium is found, and downloads the Roboto Condensed font (SIL Open Font Licence 1.1), the Tabler icon set (MIT) and country outlines (public domain data); under 1 GB in all, and nothing outside that folder except the browser of Playwright. The other 3 skills need nothing installed.

## What it does not do

It never presents an invented number as a fact: every figure comes from the source or from a published one, with its page or link. Its own estimates are marked as estimates, with their basis. Its scripts send no data anywhere: they install the packages above and render pages on your own machine. When a deck needs published figures, Claude searches the web for them. It never puts an author's name on a slide and publishes nothing. The method was developed by the author.

## Install

**In the Claude app,** where your plan allows custom plugins, download this repository as a zip (green **Code** button, then **Download ZIP**) and upload it.

**Then ask for a slide in a new chat,** for example `/deck-builder Show me the strategy of a company I want to understand`.

## Licence

MIT. See `LICENSE`. The font, the icons and the country outlines are downloaded under their own licences (SIL OFL 1.1, MIT and ISC).
