# Chart library guide

This is the 1 guide to the plugin's charts. Every chart below has finished, tested code in `deck-builder/scripts/exhibits.py` (named on its **Code** line), built to a published consulting finish. Pick the chart by the question the page answers (index below), feed it the source's numbers, and let the code place the labels. Hand-build only when no chart here fits, and then keep the craft rules. Colours always come from the deck's palette (`K.configure(colours=K.make_palette(accent))`), chosen from the user's request or by the builder; no chart fixes a colour. Each entry states what the chart proves, when to use it, when not to, its design rules, its native rebuild route ("think-cell" and "Excel" name the chart type) and its code. After any change to the code, run `scripts/library_selftest.py`: every page must print OK and be checked at full size.

## Craft rules (every chart, coded or hand-built)

The rules every slide meets are in `../../deck-builder/references/checklist.md`. Charts add 5 more.

1. Geometry is exact to the numbers, on 1 scale per measure; bars start at zero.
2. Labels align to a grid; labels that would collide move to a clean column with thin leader lines.
3. Thin lines, no shadows, no gradients; white space separates groups.
4. Totals close: bridges end where their steps say, sources equal uses, flows conserve, shares add up (the code asserts this where it can).
5. Compare 3 charts from 3 families before choosing. Take the one that is true to the data, is read in 5 seconds and shows more than the others. Give it a comparison: a second measure, a benchmark, a share or a total. 2 charts may be lined up on shared rows.

## Choose by the question

| The page asks | Charts |
|---|---|
| Which items matter most, or how they rank | 1 ranked bar, 5 dot plot, 38 Pareto |
| How 2 or 3 series compare within categories | 2 clustered column, 25 variance |
| How each item changed between 2 points | 3 dumbbell, 8 slope, 35 arrow plot |
| Gains against losses item by item | 4 butterfly |
| How a measure moved over time | 6 line, 7 column over time, 9 indexed growth, 10 small multiples |
| How parts build a total over time, or a projection | 11 stacked area, 39 projection band, 37 nested circles |
| What moved a total from 1 value to another | 12 waterfall |
| What a total is made of, or how the mix differs | 13 stacked column, 14 100% stacked bar, 15 Mekko, 17 donut, 36 zoom bars |
| Where margin or return sits when segments differ in size | 51 bar Mekko, 23 cost curve |
| How many out of a whole, or the status of every item | 16 waffle, 42 unit map, 34 fill gauge |
| The range or spread of outcomes | 18 floating range, 19 strip |
| How 2 measures relate, or where items fall against thresholds | 20 scatter, 21 bubble, 22 measured 2x2, 43 iso-share rays |
| How amounts of very different size compare | 44 log ladder |
| Which levers drive an outcome | 24 driver tree |
| Where a volume goes, or how the same groups split across views | 26 flow columns, 27 share-shift columns |
| Where something concentrates geographically | 28 tile map |
| How spending was funded | 52 sources and uses, 56 balance |
| Whether progress is on pace for a target | 53 path to target, 54 target clock |
| What happens when, and how value builds with the plan | 29 Gantt, 30 value build |
| What a company does and where it earns | 55 value chain with figures |
| Capability gaps, or what changes from old to new | 31 capability matrix, 32 from-to table |
| The deck's headline numbers | 33 summary micro-exhibits |
| How well responses cover problems, or how strong the evidence is | 40 link diagram, 41 evidence shelf |
| Which items matter most across several lenses (risks, initiatives, capabilities, units, options) | 57 profile matrix, 48 mark matrix |
| How big each item is against past events or peers, and where items cluster | 58 exposure map, 22 measured 2x2, 21 bubble |
| The range of outcomes, and what to watch in each case | 59 spectrum grid, 18 floating range |
| What could go wrong, how big, and where it bites | 60 risk matrix when the source or the user rates likelihood and impact; 57 profile matrix of every material risk; 58 exposure map of the sized risks against past events (never a value chain); 52 sources and uses over the period commitments fall due; 29 Gantt for when exposures fall due |
| Which option fits which situation (qualitative sources) | 45 decision path, 46 trade-off balance, 47 positioning, 48 mark matrix, 49 fit zones, 50 factor wheels |

| How something works, step by step, without figures | 61 slim value chain |
| How an experience changes from step to step | 62 customer journey map, to the standard in `journey.md` |
| Where the places are, and how they are linked | 63 map with places, only when the location decides something |
| Which ideas survive the tests, and where the others stop | 64 ideas against tests, for 5 to 9 ideas and 2 to 4 tests |
| What feeds itself, or repeats | 65 cycle |
| Which way something moves, when the source gives no figures | 66 concept curve |
| What is connected to what, and which node matters most | 67 network |
| Which steps of the work are slow today, and which ones a new way takes over | 68 process steps, 1 picture for today and the same picture for the new way |

## What the data looks like

Start here to find 3 candidates from 3 different families.

| What the data looks like | Charts to consider | Avoid when |
|---|---|---|
| 1 fact for each item | Ranked bar, dot plot | The order is fixed, such as months |
| 2 facts for each item | Scatter, dumbbell, paired bars | The 2 facts are not linked |
| 3 facts for each item, about 6 to 15 items | Bubble, bars on shared rows | The exact size matters more than the pattern |
| Size of a segment and share within it | Mekko, stacked bar | There are many tiny segments |
| Share of 1 whole, or market share | Ranked bar, 100% bar, donut with few parts | The total is not known |
| Change between 2 or 3 dates | Slope, arrow plot, dumbbell | Many lines cross |
| Change over many dates | Line, indexed line, small multiples | There are only 2 dates |
| Steps from 1 total to another | Waterfall | The steps do not add up |
| Movement from sources to uses | Flow columns, sources and uses | The volumes are not published |
| Places | Tile map, ranked bar | Location does not matter to the decision |
| Options against several tests | Mark matrix, decision path, trade-off balance | The scores would be invented |
| Events and moves over time | Gantt, path to target | The dates are not known |

**Present the chosen chart well:** the headline states the pattern the chart shows; every item is labelled on or beside its mark with the 1 figure that matters; reference lines and zones have plain names, such as "Growing" and "Shrinking", and are drawn only where the data supports them; at most 3 short facts stand beside it. A bubble chart has exact areas, both axes named in full, a size key with 2 sample circles, and leader lines to the smallest bubbles.

**Not new.** Never call these a new way of picturing something: bars, columns, lines, tables, donuts and rings, columns of different width, Mekko, squares and circles with true areas, pictogram fields, dials.

**Qualitative pages and single slides, any topic.** Designed with `../../deck-builder/references/qualitative-design.md`: a data table from the source, 3 candidate findings, the strongest one and the frame from its form catalogue. A likelihood and impact grid is drawn whenever the source or the user rates the risks, and never from ratings nobody gave.

## A. Comparing items

### 1. Ranked bar
- **Proves:** which items matter most.
- **Use when:** 1 measure across 5 to 15 items, especially with long names.
- **Do not use when:** the order of items is fixed (months, stages); use columns.
- **Design rules:** sort largest first; value at the end of each bar; 1 bar in the accent colour if 1 item is the story, the rest in grey; bars start at zero.
- **Build:** think-cell bar chart; Excel clustered bar with the category axis reversed.
- **Code:** `X.ranked_bar()`

### 2. Clustered column
- **Proves:** how 2 or 3 series compare within each category.
- **Use when:** few categories (up to 6) and 2 or 3 series, such as actual, budget and prior year.
- **Do not use when:** more than 3 series; split into small multiples instead.
- **Design rules:** actual first, then budget, then prior year; labels on top of each column; add a difference arrow where the gap is the message.
- **Build:** think-cell clustered chart with a level difference arrow; Excel clustered column.
- **Code:** `X.clustered_column()`

### 3. Dumbbell
- **Proves:** where the gap between 2 values is largest.
- **Use when:** exactly 2 values per item (before and after, plan and actual, 2 years).
- **Do not use when:** 3 or more time points; use a slope or line chart.
- **Design rules:** grey dot for the start, accent dot for the end; sort by the gap or the end value; the axis may start above zero because distance carries the meaning.
- **Build:** Excel scatter with 2 series joined by error bars; think-cell scatter with connectors.
- **Code:** `X.dumbbell()`

### 4. Diverging (butterfly) bar
- **Proves:** gains against losses, or a top against a bottom performer, item by item.
- **Use when:** each item has a positive and a negative amount on the same scale.
- **Do not use when:** the 2 sides use different units.
- **Design rules:** 1 shared zero line; same scale both sides; net or gap labelled at the end; sort by net or gap.
- **Build:** think-cell bar chart with negative values; Excel clustered bar with overlap 100%.
- **Code:** `X.butterfly()`

### 5. Dot plot
- **Proves:** precise position of each item on 1 scale.
- **Use when:** values are close together and bars would look identical.
- **Do not use when:** the audience needs to sense totals; use bars.
- **Design rules:** 1 dot per item, labelled directly; highlight the item under discussion.
- **Build:** Excel scatter; think-cell scatter.
- **Code:** `X.dot_plot()`

## B. Change over time

### 6. Line
- **Proves:** the direction and pace of a trend.
- **Use when:** a measured series at regular intervals.
- **Do not use when:** there are only 2 points (use a slope chart) or gaps in the data that a line would hide.
- **Design rules:** label each line at its end instead of a legend; mark actual against forecast with a solid and a dashed line; no gridlines.
- **Build:** think-cell line chart; Excel line.
- **Code:** `X.line()`

### 7. Column over time
- **Proves:** the size of each period's amount.
- **Use when:** discrete totals per period (revenue per year, units per quarter).
- **Do not use when:** the message is the trend shape across many periods; use a line.
- **Design rules:** values on top; growth rate arrow (CAGR) between first and last column where growth is the point.
- **Build:** think-cell column chart with a CAGR arrow; Excel column.
- **Code:** `X.column_time()`

### 8. Slope chart
- **Proves:** who rose and who fell between 2 dates.
- **Use when:** 2 points in time for several items.
- **Do not use when:** the path between the dates matters.
- **Design rules:** start and end values labelled; accent colour only for the items that change the story.
- **Build:** Excel line chart with 2 categories; think-cell line chart.
- **Code:** `X.slope()`

### 9. Indexed growth
- **Proves:** which measures grow faster from a common start.
- **Use when:** comparing growth of items with different units or sizes.
- **Do not use when:** the base value is zero or negative.
- **Design rules:** state the base period (base = 100); show actual values separately if they matter.
- **Build:** Excel line on an index column; think-cell line.
- **Code:** `X.indexed_growth()`

### 10. Small multiples
- **Proves:** the same pattern, or a different pattern, across several units.
- **Use when:** 4 to 9 series that would tangle on 1 chart.
- **Do not use when:** the audience must read exact values across panels.
- **Design rules:** identical scales and order in every panel; 1 panel highlighted if it carries the message.
- **Build:** repeated think-cell or Excel charts with locked axes.
- **Code:** `X.small_lines()` for series; `X.small_multiples()` for several measures across the same rows.

### 11. Stacked area
- **Proves:** how parts build a growing total over time.
- **Use when:** cumulative value from several sources, waves or segments.
- **Do not use when:** the reader must compare the upper layers precisely.
- **Design rules:** stable, meaningful layer order; label each layer at its right end; no vertical gridlines.
- **Build:** think-cell area chart; Excel stacked area.
- **Code:** `X.stacked_area()`

## C. Bridges and composition

### 12. Waterfall (bridge)
- **Proves:** what explains the move from a starting value to an end value.
- **Use when:** drivers are additive and reconcile exactly.
- **Do not use when:** drivers overlap or do not reconcile; show them separately.
- **Design rules:** start and end in full colour; increases and decreases in 2 distinct colours; subtotals where they help; a residual labelled as such.
- **Build:** think-cell waterfall; Excel 2016+ waterfall.
- **Code:** `X.waterfall()`

### 13. Stacked column
- **Proves:** the total and what it is made of.
- **Use when:** both size and mix matter.
- **Do not use when:** only the mix matters; use 100% stacked.
- **Design rules:** total on top; segment labels inside; same segment order in every column.
- **Build:** think-cell stacked chart; Excel stacked column.
- **Code:** `X.stacked_column()`

### 14. 100% stacked bar
- **Proves:** how the mix differs between groups.
- **Use when:** 2 to 4 segments and several groups.
- **Do not use when:** the size of each group matters.
- **Design rules:** order segments so the segment to be read first comes first; label inside; keep the order identical.
- **Build:** think-cell 100% chart; Excel 100% stacked bar.
- **Code:** `X.stacked_100()`

### 15. Mekko (variable-width stacked)
- **Proves:** market size and share at the same time.
- **Use when:** segments differ in size and each has a mix.
- **Do not use when:** the bars are dates or items that do not add to 1 whole (use a connected scatter or paired columns); or the audience is unfamiliar with area reading and the point can be made with 2 simpler charts.
- **Design rules:** width = size of the segment, height = share; label the largest blocks only.
- **Build:** think-cell Mekko; not native in Excel.
- **Code:** `X.mekko()`

### 16. Dot grid (waffle)
- **Proves:** how many out of a whole, item by item.
- **Use when:** a count out of a fixed total (for example 18 of 25 sites).
- **Do not use when:** values are not whole items.
- **Design rules:** 1 dot per item, filled row by row; 2 or 3 colours at most; the count printed large.
- **Build:** Excel scatter on a grid of coordinates; think-cell not native.
- **Code:** `X.waffle()`

### 17. Donut
- **Proves:** 1 share of a whole.
- **Use when:** 1 accent slice against the rest.
- **Do not use when:** more than 3 slices; use a bar.
- **Design rules:** the share printed in the centre; the rest in grey.
- **Build:** think-cell pie; Excel doughnut.
- **Code:** `X.donut()`

## D. Ranges and distributions

### 18. Floating range column
- **Proves:** the low-to-high range of an outcome for each item.
- **Use when:** low and high cases, reported ranges, scenarios.
- **Do not use when:** only a midpoint is known.
- **Design rules:** label low at the bottom and high at the top; mark open-ended highs with a chevron and a footnote; order items by a meaningful attribute (time to impact, size).
- **Build:** think-cell stacked column with an invisible base series; Excel stacked column with the first series set to no fill.
- **Code:** `X.floating_range()`

### 19. Strip (dot distribution)
- **Proves:** how widely results spread and where the cluster is.
- **Use when:** many observations of 1 measure.
- **Do not use when:** the reader needs exact values.
- **Design rules:** median marked; outliers labelled.
- **Build:** Excel scatter with jitter; think-cell scatter.
- **Code:** `X.strip()`

## E. Relationships

### 20. Scatter
- **Proves:** how 2 measures relate across items.
- **Use when:** both axes are measured, not scored.
- **Do not use when:** 1 axis is an invented rating.
- **Design rules:** label key points directly; a reference line only if it has meaning (target, average, hurdle rate).
- **Build:** think-cell scatter; Excel scatter.
- **Code:** `X.scatter()`

### 21. Bubble
- **Proves:** the same as a scatter, plus size.
- **Use when:** a third measured quantity matters.
- **Do not use when:** the size is decorative.
- **Design rules:** bubble area (not radius) proportional to value; a size legend.
- **Build:** think-cell bubble; Excel bubble.
- **Code:** `X.scatter(sizes=...)`; `X.bubble_matrix()` when both axes are shares and a parity line carries the point.

### 22. Measured 2x2
- **Proves:** where items fall against 2 thresholds.
- **Use when:** both axes are measured and the thresholds are justified.
- **Do not use when:** positions or quadrant lines are arbitrary.
- **Design rules:** quadrant names in small capitals in the corners; no coloured quadrant fills.
- **Build:** think-cell scatter with value lines; Excel scatter.
- **Code:** `X.measured_2x2()`

## F. Economics and drivers

### 23. Cost curve (capacity-weighted)
- **Proves:** which producers or assets are above or below the market price.
- **Use when:** unit cost and capacity are known for each asset.
- **Do not use when:** capacities are unknown; equal widths would mislead.
- **Design rules:** width = capacity, height = unit cost, sorted low to high; price as a labelled line.
- **Build:** think-cell Mekko or area chart; Excel stacked area with step data.
- **Code:** `X.cost_curve()`

### 24. Driver tree
- **Proves:** which levers move the outcome and by how much.
- **Use when:** an outcome breaks into additive or multiplicative drivers.
- **Do not use when:** the links are not real; a list is more honest.
- **Design rules:** root on the left; straight right-angle connectors; values or ranges at the leaves.
- **Build:** PowerPoint shapes with elbow connectors; ranges as a think-cell bar chart aligned to the leaves.
- **Code:** `X.driver_tree()`

### 25. Variance chart
- **Proves:** where actual departs from budget or plan.
- **Use when:** monthly or unit-level actual against budget.
- **Do not use when:** periods or definitions differ.
- **Design rules:** actual first; favourable and unfavourable in 2 colours explained once; cumulative variance shown if it matters.
- **Build:** think-cell clustered chart with difference arrows; Excel column with a variance series.
- **Code:** `X.variance()`

## G. Flows and geography

### 26. Flow columns
- **Proves:** where a measured volume goes and how much reaches each destination.
- **Use when:** flows are measured and conserve the total.
- **Do not use when:** only the direction is known; use labelled straight arrows.
- **Design rules:** 2 or 3 stacked columns (source, stage, destination) with straight series connectors between matching segments; values inside segments; 6 segments per column at most. Never a Sankey or curved band.
- **Build:** think-cell stacked columns with series connectors; Excel stacked columns with straight connector lines.
- **Code:** `X.flow_columns()`

### 27. Share-shift columns
- **Proves:** how the same population splits differently across 2 or 3 views (for example products, attention, profit).
- **Use when:** each view is a 100% split of comparable groups.
- **Do not use when:** the views are not shares of the same base.
- **Design rules:** 2 groups, 2 colours; percentages inside each block; straight connectors between the views.
- **Build:** think-cell 100% stacked columns with series connectors.
- **Code:** `X.share_shift()`

### 28. Tile map
- **Proves:** where something is concentrated geographically.
- **Use when:** location drives the decision (reps, outlets, routes) across about 50 or more small units of similar size.
- **Do not use when:** fewer than 15 units (use a ranked bar) or the reader needs exact values.
- **Design rules:** equal-size tiles; 5 shades of 1 colour plus 1 accent for priority tiles; legend from low to high.
- **Build:** Excel grid of merged cells coloured by conditional formatting, pasted into PowerPoint as a linked picture; Excel's built-in map chart only for recognised geographies.
- **Code:** `X.tile_map()`

## H. Plans and timing

### 29. Gantt with milestones
- **Proves:** what happens when, and what depends on what.
- **Use when:** real start and end dates per activity.
- **Do not use when:** dates are unknown; use a phase list.
- **Design rules:** activity names in a left column; milestones as diamonds in their own row; no vertical lines through the chart.
- **Build:** think-cell Gantt; Excel stacked bar with an invisible start series.
- **Code:** `X.gantt()`

### 30. Value build with plan
- **Proves:** how value accumulates as the plan unfolds.
- **Use when:** a programme in waves whose value builds over time.
- **Do not use when:** the value curve would be invented without labelling it illustrative.
- **Design rules:** stacked area on top, Gantt below, 1 shared time axis; layer labels at the right end.
- **Build:** think-cell area chart and Gantt aligned on the same slide.
- **Code:** `X.value_build()`

## I. Qualitative comparison

### 31. Capability matrix
- **Proves:** where capability gaps are largest.
- **Use when:** a defined scale is applied consistently to each capability.
- **Do not use when:** the ratings have no basis.
- **Design rules:** partly filled circles with a legend; "today" and "target" columns; the gap shown as a bar.
- **Build:** PowerPoint table with think-cell Harvey balls or symbol fonts.
- **Code:** `X.capability_matrix()`

### 32. From-to table
- **Proves:** what changes between the old and the new model.
- **Use when:** 3 to 6 dimensions change at once.
- **Do not use when:** the change is a single number; chart it.
- **Design rules:** "from" in grey, "to" in the accent colour; evidence for each row on the right.
- **Build:** PowerPoint text placed in 2 columns separated by white space (no table grid), with a 48 px line icon per row.
- **Code:** `X.from_to()`

### 33. Summary micro-exhibits
- **Proves:** the deck's 3 to 6 headline numbers, each at a glance, in the executive summary.
- **Use when:** opening the deck or closing a chapter.
- **Do not use when:** the numbers need comparison with each other; chart them together.
- **Design rules:** each number sits beside a tiny exhibit drawn to scale (a share square, a 2-bar gap, a dot on a range, a fill gauge); no tiles, cards or boxes; each with its footnote marker.
- **Build:** small think-cell charts placed beside text.
- **Code:** `X.micro_exhibits()`; `X.callouts()` for large figures without exhibits.

## K. Forms for qualitative findings

Use these when the source argues rather than measures. Every position or mark comes from a written scoring rule with the page behind it, labelled "derived from the text". Choose among them by the relationship the page must show (deck-builder qualitative-design.md, section 4).

### 45. Decision path (a story page; it does not count as a new chart type)
- **Proves:** which option fits which situation, by the source's own conditions.
- **Design rules:** 2 to 4 yes or no questions along 1 line; each "yes" exits to an option with its accepted drawback; a default end for "no clear fit"; how to judge the choice afterwards beneath the path.
- **Build:** PowerPoint shapes with straight connectors; no boxes around the questions.
- **Code:** `X.decision_path()`

### 46. Trade-off balance
- **Proves:** that every option buys an advantage at a stated cost.
- **Design rules:** 1 column per option; 1 block per advantage above a centre line and per drawback below it, each labelled in the source's words, shortened; the drawback that decides the choice in the accent; the counts at each end.
- **Build:** think-cell or Excel stacked columns either side of zero, labels beside the blocks.
- **Code:** `X.trade_off()`

### 47. Positioning on stated dimensions
- **Proves:** how options differ on 2 dimensions the source itself names.
- **Design rules:** each option a labelled point; axes run low to high with no numbers unless the source gives them; the scoring rule in a note.
- **Build:** Excel scatter with fixed ordinal positions.
- **Code:** `X.positioning()`

### 48. Option-by-factor mark matrix
- **Proves:** which factors favour which option, and where the source is silent.
- **Design rules:** full, half or empty marks from the source's statements; an open space where the source says nothing; no table grid or cell fills; a legend for the marks.
- **Build:** Excel scatter of markers on a category grid, or think-cell Harvey balls.
- **Code:** `X.mark_matrix()`

### 49. Fit-zone plane
- **Proves:** where each option fits, on 2 dimensions the source itself names.
- **Design rules:** each option a shaded zone, not a point; a zone edge only where the source states a condition, with the page beside it; an open edge where the source is silent; axes run low to high with no numbers unless the source gives them.
- **Build:** Excel scatter frame with fixed ordinal positions; zones as PowerPoint freeform shapes.
- **Code:** `X.fit_zones()`

### 50. Factor wheels
- **Proves:** that each option gains on some factors and pays on others.
- **Do not use when:** an option has more than 8 factors or there are more than 4 options; use the mark matrix. Never write factor names around the wheel.
- **Design rules:** 1 small wheel per option; 1 equal segment per factor the source lists; a segment filled where the source states a gain, hatched where it states a cost, empty where it is silent; each mark traceable to a page; the counts of gains and costs in the centre; a legend for fill, hatch and empty.
- **Build:** Excel doughnut or think-cell pie with equal values, 1 per factor, recoloured by mark.
- **Code:** `X.factor_wheels()`

## J. Forms that passed executive review

These combine real quantities with a picture of the subject drawn to scale. Use them as patterns of thinking, never as layouts to copy.

### 34. Fill gauge
- **Proves:** how much of a need is met, group by group (for example the share of demand supplied).
- **Design rules:** 1 container per group drawn as an object from the subject (the thing the business handles: a vial for a drug, a hopper for grain), filled to the share; the value at the fill line; a legend for filled and empty.
- **Build:** think-cell 100% stacked column (filled and empty) with the container outline placed over it.
- **Code:** `X.fill_gauge()`

### 35. Arrow plot on an index axis
- **Proves:** which way each group moved on a scale whose zones carry meaning (for example a concentration index from favouring the poor to favouring the rich).
- **Design rules:** 1 row per group, an arrow from the start to the end value, zones labelled along the axis, values at both ends.
- **Build:** Excel scatter with error bars drawn as arrows.
- **Code:** `X.arrow_plot()`

### 36. Zoom bars
- **Proves:** that a small slice of a large total is the part that matters.
- **Design rules:** the total as 1 bar, the slice magnified as a second bar beside it, joined by 2 straight guide lines; values on both.
- **Build:** 2 think-cell stacked bars with straight connectors.
- **Code:** `X.zoom_bars()`

### 37. Nested area circles
- **Proves:** how a total and its parts grow over time when the values span a wide range.
- **Design rules:** circle area (never radius) proportional to value; circles share a bottom point; values beside each circle; a legend for the years or parts.
- **Build:** Excel bubble chart with fixed positions.
- **Code:** `X.nested_circles()`

### 38. Pareto with running total
- **Proves:** that a few causes or items account for most of the effect.
- **Design rules:** ranked columns plus a cumulative line on a 0 to 100% scale; the cut-off item marked in the accent.
- **Build:** think-cell combination chart; Excel Pareto chart.
- **Code:** `X.pareto()`

### 39. Projection band
- **Proves:** how far a projection extends an actual series, and what drives it.
- **Design rules:** actual in solid tones, projection in hatched or lighter tones of the same series; the boundary year labelled; the growth rate on the band.
- **Build:** think-cell stacked area chart.
- **Code:** `X.projection_band()`

### 40. Link diagram
- **Proves:** how far a set of responses covers a set of problems, and which problems are left unanswered.
- **Design rules:** problems in 1 column, responses in another, 1 straight line per link; a count at each end; unanswered items in the accent.
- **Build:** PowerPoint straight connectors between 2 aligned lists, counts as labels.
- **Code:** `X.link_diagram()`

### 41. Evidence shelf
- **Proves:** how strong the evidence behind a document is.
- **Design rules:** each reference a spine on a shelf, ordered and shaded by grade (supports, partly, weak, off-topic, not verified); counts per grade; a legend for the grades.
- **Build:** think-cell stacked columns of unit height.
- **Code:** `X.evidence_shelf()`

### 42. Unit map
- **Proves:** the status of every item in a set at once (for example 1 die on a wafer per deliverable).
- **Design rules:** 1 cell per item inside a shape from the subject; cells shaded by status; counts per status; a legend.
- **Build:** Excel scatter with square markers on a grid.
- **Code:** `X.unit_map()`

### 43. Iso-share rays
- **Proves:** whether a player gained or lost share against a market, not only whether it grew.
- **Design rules:** scatter of market against player values with rays of constant share; points above a ray gained share; ray labels at the ends.
- **Build:** Excel scatter with line series for the rays.
- **Code:** `X.iso_share_rays()`

### 44. Log-scale ladder
- **Proves:** the relative size of amounts that span several orders of magnitude.
- **Design rules:** 1 log axis; each amount a labelled rung; decades marked lightly; a note that the scale is logarithmic.
- **Build:** Excel scatter with a logarithmic axis.
- **Code:** `X.log_ladder()`

## L. The business, funding and progress

### 51. Bar Mekko (margin by size)
- **Proves:** where margin or return sits when the segments differ in size; area reads as the product (profit).
- **Use when:** each segment has a size (share of revenue or assets) and a rate (margin, return).
- **Do not use when:** the sizes are similar; a ranked bar is simpler.
- **Design rules:** width = size, height = rate; the rate on top of each column, the size under it; narrow columns carry their name above the rate.
- **Build:** think-cell Mekko with 1 series; Excel stacked area with step data.
- **Code:** `X.bar_mekko()`

### 52. Sources and uses
- **Proves:** how spending was funded and where the gap was met.
- **Use when:** a cash flow statement or funding plan gives sources and uses that balance.
- **Do not use when:** the 2 sides do not balance; show them separately.
- **Design rules:** 2 columns of equal height to 1 scale; the main source in the accent; a level line where it runs out and a bracket naming the gap; draws on reserves hatched.
- **Build:** think-cell stacked columns; Excel stacked column with a level line.
- **Code:** `X.sources_uses()` (asserts that the 2 sides balance)

### 53. Path to target
- **Proves:** whether a measure is on pace for its target.
- **Use when:** reported values and a dated target exist.
- **Do not use when:** only 1 point is reported.
- **Design rules:** a true time axis; columns only for reported years, nothing drawn between them; the straight path from the first point to the target; the gap at the latest point named.
- **Build:** Excel column with a line series for the path.
- **Code:** `X.path_to_target()`

### 54. Target clock
- **Proves:** how many of a portfolio of targets are behind the share of time used.
- **Use when:** several targets share a start and an end year and each has measured progress.
- **Do not use when:** there are fewer than 4 targets; use path to target.
- **Design rules:** 1 dial; the time used shaded and the hand at it; each target a marker on the rim at its progress (a range as an arc); labels in clean columns, never on the dial; behind time in the accent; a 1-line key.
- **Build:** Excel doughnut for the dial with markers as a scatter series; labels as text.
- **Code:** `X.target_clock()`

### 55. Value chain
- **Proves:** what the company does, which stages it owns, which it buys or others operate, and where it earns.
- **Use when:** every company or industry deck, on the business pages.
- **Do not use when:** the deck is not about a company or an industry.
- **Design rules:** a chevron spine, 1 chevron per function, line icons of the real objects inside (draw what no stock icon depicts); the final chevron has an indented left edge and a flat right edge; zones named by how each part earns; 1 lane per business spanning every stage it does; operators of assets the company owns as a dashed lane; operating profit and capex in fixed columns; a total row that proves the headline; the money flowing back beneath.
- **Build:** PowerPoint chevrons and icons; figures as text in 2 columns.
- **Code:** `X.chain()` with `X.pylon()` and `X.pole()` for objects no stock icon depicts

### 56. Balance
- **Proves:** that 1 side outweighs the other, and by how much, on a summary page where 1 comparison carries the message.
- **Use when:** 2 totals with their parts (cash in against cash out, supply against demand).
- **Do not use when:** the reader needs the detail of each part; use sources and uses.
- **Design rules:** blocks to 1 scale on hanging pans, so no line crosses a block; the beam tilts toward the heavier side; the lighter total marked on the heavier block with the gap named.
- **Build:** think-cell stacked columns with the beam and pans drawn as shapes.
- **Code:** `X.balance()`

## M. Combined frames for qualitative findings

Frames that join proven encodings to show what no single chart shows. Each takes the source's own figures and statements, blank where the source is silent; a deck may compose them further for its own finding.

### 57. Profile matrix
- **Proves:** which items of a whole matter most once size, status, direction and response are read together.
- **Use when:** every risk, initiative, capability, unit or option of a whole must appear on 1 page.
- **Do not use when:** the items have only 1 attribute; use a ranked bar.
- **Design rules:** items in rows grouped by category, small capitals for groups; 2 to 5 lenses as columns, each with 1 encoding ('bar' to 1 scale per lens with its value, 'mark' full, half or empty, 'trend' arrow, 'text' of 8 words at most); the items the headline names in the accent across the whole row, the rest grey; thin rules between groups only; blank cells where the source is silent; a legend for marks and arrows.
- **Build:** think-cell bar chart for the bar lens; Harvey balls and arrows as PowerPoint shapes; text in a borderless table.
- **Code:** `X.profile_matrix()`

### 58. Exposure map
- **Proves:** how big each item is on 2 measured quantities, against past events or peers, and where items cluster.
- **Use when:** the source gives 2 figures for each item (money at stake and share touched, depth and duration, size and growth).
- **Do not use when:** positions would have to be guessed; use the profile matrix.
- **Design rules:** both axes measured, with units; bubble area to a third figure; filled for happening, outlined for possible, grey for benchmarks; split lines and zone names only where a split is justified, in small capitals in the corners; labels beside bubbles; a legend for fill and size.
- **Build:** think-cell or Excel bubble chart; zone names as text boxes.
- **Code:** `X.exposure_map()`

### 59. Spectrum grid
- **Proves:** how far outcomes could spread, what moves each case and what to watch.
- **Use when:** the source sets out scenarios, cases or stages along 1 range.
- **Do not use when:** the cases have no common questions; use a from-to table.
- **Design rules:** the range as 1 axis across the top with its 2 poles named; 1 column per case placed on it; the same rows for every case (what moves it, signal to watch, effect, response), 12 words at most per cell; the case the headline names in the accent.
- **Build:** PowerPoint line and markers for the axis; text in a borderless table.
- **Code:** `X.spectrum_grid()`

### 60. Risk matrix
- **Proves:** which risks matter most, by how likely they are and how much they would hurt.
- **Use when:** the source or the user rates each risk for likelihood and impact, in words, bands or scores.
- **Do not use when:** nobody has rated the risks; use the exposure map or the profile matrix.
- **Design rules:** likelihood across, impact up, 3 to 5 levels each as named by the source; the grid in quiet tints, darker towards the serious corner; each risk a numbered dot with its name in the cell, coloured by category; beside it the same numbers in order of seriousness, each with 1 plain line; 10 risks at most; a legend for the categories.
- **Build:** PowerPoint table for the grid, with numbered circles and a text list on top; think-cell scatter chart where the ratings are numbers.
- **Code:** `X.risk_matrix()`

## N. Processes, places and ideas

### 61. Slim value chain
- **Proves:** how something works, and which stage decides.
- **Use when:** 4 to 7 stages, no figures, 1 slide on an industry, a supply chain or a process.
- **Do not use when:** the subject is risk, or a company pack that needs profit and capital by stage (entry 55).
- **Design rules:** chevrons 64 px high, 1 icon of 48 px each, all pale except the stage the headline names; the flow beneath as straight lines, with a dashed way back; 2 or 3 aligned rows; the last chevron has a flat right edge.
- **Build:** PowerPoint shapes; no data.
- **Code:** `X.flow_chain()`

### 62. Customer journey map
- **Proves:** where a customer is lost, and why.
- **Use when:** 1 named customer, 8 to 14 steps and 1 score on 1 scale.
- **Do not use when:** no step has evidence from customers; then name the survey that would give it.
- **Design rules:** `journey.md`; run `preflight.py journey` on the data first.
- **Build:** think-cell or Excel line chart with markers; gains, pains and quotes as text.
- **Code:** `X.journey_map()`

### 63. Map with places
- **Proves:** that a location or a link between places decides something.
- **Do not use when:** the places only illustrate; use a ranked bar.
- **Design rules:** simplified lines are named as such in the legend.
- **Build:** a map shape in PowerPoint with dots and lines on top.
- **Code:** `X.rings()` then `X.place_map()`

### 64. Ideas against tests
- **Proves:** which ideas survive, and at which test the others stop.
- **Use when:** 5 to 9 ideas, 2 to 4 tests, and every test uses a fact.
- **Build:** PowerPoint lines and dots on a table without borders.
- **Code:** `X.ideas_against_tests()`

### 65. Cycle
- **Proves:** that the last stage feeds the first.
- **Use when:** 3 to 6 stages, each causing the next, as the source states it.
- **Do not use when:** the stages only follow each other; use a chain or a Gantt.
- **Build:** PowerPoint block arcs; no data.
- **Code:** `X.cycle()`

### 66. Concept curve
- **Proves:** a direction, a crossing or an order that the source states without figures.
- **Do not use when:** the source has figures; draw them.
- **Design rules:** words on the axes, no scale, heading ends with "Illustrative".
- **Build:** freeform curves in PowerPoint; no data.
- **Code:** `X.concept_curve()`

### 67. Network
- **Proves:** which node most others depend on.
- **Use when:** 6 to 14 nodes and links the source states.
- **Design rules:** node area is exact to the count of links; the accent marks the links of the node in the headline.
- **Build:** PowerPoint circles and connectors; the list of links as data.
- **Code:** `X.network()`

### 68. Process steps
- **Proves:** which steps of the work cost time today, and which of them a new way takes over.
- **Use when:** 2 to 6 processes of 3 to 6 steps, and the state of each step is known from the user or a source. As-is and new state of a technology or a change.
- **Do not use when:** only 1 process is shown (entry 61), or the state of the steps is a guess. If the steps are typical ones and not the user's own, say so on the slide.
- **Design rules:** the same rows in the same order in both pictures, so that only the colour changes; 1 colour for each picture, never both; the sub-headline states the count; the last step has a flat right edge.
- **Build:** PowerPoint chevrons; the list of steps and their state as data.
- **Code:** `X.process_map()`
