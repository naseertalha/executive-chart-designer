# Designing qualitative and single-slide exhibits

This file is the method for qualitative findings on any topic (strategy, markets and competition, operating models, capabilities, transformation, people, governance, sustainability, stakeholders, policy, risks) and for every request of 1 to 3 slides, whatever the topic. The aim is the exhibit a top strategy consulting firm would publish: a finding worth a decision, on a form the reader already knows, exact, read in 5 seconds.

## 1. What a strong exhibit is, and what fails

Strong exhibits in published consulting reports use forms every executive already reads: ranked, paired or mirrored bars, a bridge, a scatter with named corners, a stage path, a comparison of options, rows of items with aligned columns. Their strength is in what they carry:

- **A finding the reader did not have,** reached by grouping, comparing or relating the data, not by restating it.
- **Real data, and enough of it:** 2 or 3 measures lined up on the same rows, with a benchmark, a total or a share that gives the result.
- **Meaning on every item:** a figure, or 1 line saying what it did, costs or changes.
- **1 result in large type,** 1 accent, greys for the rest, the measure, unit and date under each heading, and a legend.

What fails is in `checklist.md`, lines 7, 8, 14 and 15. 3 more failures belong here: a matrix, 2x2 or scale with positions that neither the source nor the user gives; anything that would look the same for any other company or subject; and a known fact dressed in an unusual shape.

## 2. Turn the text into data first

Qualitative does not mean data-free. Before any sketch, write a data table in the Working Record: 1 row per item (each risk, initiative, capability, unit, market, option, stakeholder) and 1 column for every attribute the source states, each cell with its page.

- **Where:** the stage of the business, function, unit, geography or layer of the plan it acts on.
- **When:** now, a dated event or a horizon.
- **State:** happening or possible; in place, planned or missing; reported or estimated.
- **Direction:** rising, falling, improving or worsening, as the source reports it.
- **Size:** any money, count or share the source gives.
- **Links:** what it causes, depends on, blocks or offsets, as the source states it or as strict logic from stated facts (labelled as analysis).
- **Control:** inside management's reach, shared or outside it.
- **Response:** the action the source names, and how much of the item it covers.

Empty cells stay empty; never fill one with a guess. The exhibit encodes this table, and nothing outside it appears on the slide. When the subject is a whole (all risks, all units, all options), the table covers the whole: every material item, with the rule that decided materiality stated.

## 3. Name the relationship that carries the message

A list shows items; a reader needs the relationship between them. Name the 1 relationship the slide must make visible and write it as 1 sentence, which becomes the sub-headline.

- **Ranking across lenses:** which items matter most once size, status and direction are read together.
- **Concentration:** items cluster at one stage, owner, market, quadrant or date.
- **Exposure against scale:** how big each item is against past events, peers or the business.
- **Transmission:** one item passes its effect to the next.
- **Dependency or sequence:** one item cannot happen until another does; the order and timing matter.
- **Coverage:** responses cover some items and leave others bare.
- **Range:** how far outcomes could spread, and what moves them.
- **Tension or fit:** items pull against each other; options fit some situations and not others.
- **Containment:** what management controls and what it does not.

## 4. Choose the frame from the form catalogue

Pick the frame by the relationship, and compare 3 from different families (`method.md`, section 4). Each has finished code in `scripts/exhibits.py` and an entry in `../../chart-chooser/references/chart-families.md`; an ordinary chart from that guide is as good a frame as any here.

| Relationship | Frame | Code |
|---|---|---|
| Ranking across lenses, coverage | Profile matrix: items in grouped rows, 2 to 5 lenses as columns, each with its own encoding | `X.profile_matrix()` |
| Risks rated for likelihood and impact | Risk matrix: numbered dots coloured by category on a quiet grid, with 1 plain line per risk beside it | `X.risk_matrix()` |
| Exposure against scale, concentration | Exposure map: 2 measured quantities, bubble area to a third, filled for happening and outlined for possible, past events or peers in grey, zones named | `X.exposure_map()`, `X.measured_2x2()`, `X.scatter()` |
| Where along the business each item acts | The value chain with each item set on its stage and its figure in a fixed row | `X.chain()` |
| How something works, step by step, without figures | Slim value chain: chevrons with 1 icon each, the flow and any way back beneath, 2 or 3 aligned rows | `X.flow_chain()` |
| Which steps of the work are slow today, and what a new way takes over | Process steps: 1 row for each process, the same picture 2 times | `X.process_map()` |
| What a customer lives through | Customer journey map (`journey.md`) | `X.journey_map()` |
| A cycle that feeds itself | Cycle with 3 to 6 stages | `X.cycle()` |
| A direction or an order the source states, without figures | Concept curve, heading ends with "Illustrative" | `X.concept_curve()` |
| What touches what, and which node matters most | Network, node area to the count of links | `X.network()` |
| Which ideas survive the tests | Ideas against tests | `X.ideas_against_tests()` |
| Range, what to watch | Spectrum grid: cases on 1 axis, the same rows for every case | `X.spectrum_grid()` |
| Tension or fit between options | Decision path, fit zones, mark matrix, positioning, trade-off balance | `X.decision_path()`, `X.fit_zones()`, `X.mark_matrix()`, `X.positioning()`, `X.trade_off()` |
| Coverage of problems by responses | Link diagram, or a profile matrix with a coverage lens | chart-families.md, entry 40; `X.profile_matrix()` |
| Dependency or sequence | Gantt with milestones, value build, path to target | chart-families.md, entries 29, 30 and 53 |
| What changes from now to the target | From-to table, capability matrix | chart-families.md, entries 31 and 32 |
| How levers add up to a result | Driver tree, waterfall | chart-families.md, entries 12 and 24 |
| Status of every unit in a whole, when the units are the point | Unit map (100 units at most) | chart-families.md, entry 42 |

Where no frame fits, line up 2 or 3 proven encodings on shared rows under sections 5 and 6.

## 5. Encode attributes, at most 3 at once (a value chain page may carry more, stage by stage)

- **Position:** where, when, or a measured quantity.
- **Length or area, to scale:** money or a count the source gives; never size an item without a figure.
- **Fill:** state (solid for happening or in place, outline for possible or planned).
- **Mark:** full, half or empty from the source's statements; a trend arrow as the source reports it.
- **Accent:** the items the sub-headline names; everything else is grey.
- **Connector:** a stated link; an arrow runs from cause to effect.

Labels name the marks; they never replace them.

## 6. Restraint: the rules that keep the exhibit readable

- **Count the encodings.** List them in the Working Record; more than 3 means simplify before building.
- **Length, not tiles, for amounts.** Unit marks only when the units themselves are the point, at most about 100.
- **Draw the relationship, do not label it.** An arrow joins the cause to the mark it changes.
- **Ink follows the message.** The marks the sub-headline names are the largest and darkest; context is grey.

## 7. Find the finding before the form

Work the data table before drawing anything: group the items, set 2 columns against each other, and compute shares, ratios, totals and gaps. Then write 3 candidate findings in the Working Record, each as a sub-headline with its figures and pages, and judge them on 3 questions: is it true for the whole the slide claims, would it change what the reader decides, and does the source leave it unsaid? Build the strongest. If all 3 only repeat the source, the table is too thin: read again for more attributes, or say the document cannot carry the slide and ask about published figures (deck-builder SKILL, "With no document").

Then compare 3 forms of 3 different families for that finding (`method.md`, section 4). The clearest one wins, however ordinary it is.

## 8. Patterns by topic

Patterns of thought, never templates; each slide composes its own exhibit from its own facts.

- **Risks:** the reader must see the risks themselves at a glance: which they are, which matter most and why. Where the source or the user rates likelihood and impact, in words, bands, colours, scores, or how often and how much, **the risk matrix is the first choice**: the risks numbered from the most serious, 10 at most with the rest grouped, each with 1 plain line of up to 14 words, and a sub-headline that says which ones need attention. Bands are used as given, with who rated them and when in the footnote. Where nobody rates them, offer the user the chance to, or use the measured exposures below. In that case, cover every material category the source names, sized by what each touches or has cost: money lost in past events, the share of revenue, costs, assets, debt or customers exposed, sensitivities and commitments, as the filing states them in its notes, segment data and market-risk section. Compare like with like: every bar names its base, shares sit on 1 scale from 0 to 100%, a ratio that can pass 100% is its own measure, and a balance or commitment is never ranked against money at stake. A risk the source does not size keeps its status only. Say who bears the cost and what the response covers where the source says so. The quantitative slide carries only measured risks; the qualitative slide carries every category with status, direction and response, with no figures repeated. Never a value chain, and no likelihood or impact rating that neither the source nor the user gives.
- **Value chains and processes:** 1 row of slim chevrons, the last with an indented left edge and a flat right edge; 1 thin line icon in each, all the same size; the physical flow drawn beneath as straight lines, return routes included; 2 or 3 aligned rows on what matters at each stage, such as how each player is paid; 1 accent, on the stage the headline names; no figures, unless the user supplies them or asks for them.
- **Strategy and plans:** where to play set out by measured market facts (size, growth, share); options read across the source's own criteria; a path through the conditions that decide each choice; for a plan, the named programmes and decisions on the plan's own timeline, with owners, dependencies and the outcome each delivers.
- **Markets and competition:** players placed by 2 measured quantities with peers in grey; share shift between 2 dates; the profile of each player across lenses.
- **Operating model and transformation:** what changes from now to target by unit; the sequence of moves against the dates the plan needs them; levers adding up to the target.
- **Capabilities and people:** a gap profile by capability across current, target and owner; a build sequence in which each capability unlocks the next.
- **Stakeholders and governance:** each placed by stated stance and influence; who decides what at each stage.
- **Sustainability and policy:** progress against published targets; exposure by site or segment against measured thresholds.

## 9. Text budget

An item has a name of up to 5 words and 1 line of up to 14 words saying what it did, costs or means, with its figure where there is one. No paragraphs or bullet lists inside the exhibit. A frame of more than 6 items puts that line on each group instead of each row, so marks and bars, not words, fill the frame. Count the text in the Working Record against checklist line 14.

## 10. Requests for 1 to 3 slides

Most users ask for 1 or 2 slides, on any topic, and each slide is judged alone. Build the number and kind of slides asked for, no more and no fewer. What to ask is settled in the deck-builder skill ("What to ask"); "both" means 2 slides with 2 messages, never 1 slide split in half. Each slide carries 1 hero exhibit designed by sections 2 to 7 and the largest thing on the page; supporting blocks are short and stay on its topic. The hero proves the sub-headline on its own: if the sub-headline is about 1 item, the hero is about that item and the rest of the whole is context; if the hero shows the whole, the sub-headline is about the whole. A supporting element never carries the message the hero cannot. The pack rules do not apply (page count, executive summary, variety across pages, form counts per deck). Everything else does: the gallery pages of its kind, the currency check with the latest figures leading, the registers, the short Thinking Paper with its attack, and the page check. What is delivered is in `method.md`, section 8.

## 11. Check before delivery

Run `checklist.md`, then ask 3 more questions. Any "no" means rebuild, not patch.

1. Does the reader learn something the source does not say outright, and could the slide be about no other subject?
2. Does every mark have a fact behind it, and does the exhibit cover the whole it claims?
3. Would a top strategy consulting firm publish it unchanged?
