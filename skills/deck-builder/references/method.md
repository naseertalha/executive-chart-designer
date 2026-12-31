# Method

The order of authority is fixed. The user's instructions always win; this method comes second; the builder's own judgement may add to both but never removes, shrinks, softens or reinterprets an instruction. If an instruction seems wrong for a page, ask before building.

## 1. Settings (decided by Claude on the recommendations below and stated, not asked, unless the user asks to choose)

1. **Palette.** For a deck about 1 company, start from its own colours, darkened until text in the accent is easy to read on white. Otherwise take 1 from the tested list in `house-style.md`, section 3. A palette may repeat.
2. **Data basis.** "The document only" or "the document plus the sources it cites". Recommend the second when the document carries few numbers and its references can be opened (reports, articles, case studies, data pages); recommend the first when the references are mostly books or theses, and say that the deck will then rest on qualitative analysis. **Currency check:** for every deck on a company or any other organisation (a regulator, agency or public body), and whenever the deck adds any outside figure such as a share price or market data, first check whether the issuer has published a report newer than the source (later quarter, full year) and read its latest investor materials. If one exists, build on it or say on the summary page and in the source notes that the source is superseded; never set an old quarter's run-rate against today's price without stating the gap. Where the issuer's newer materials restate a figure the deck uses (an exposure, a guarantee, a limit), show the newer figure or flag the difference. When the source is more than a year old, every slide states its as-at date under the exhibit heading, and the currency check reports what has happened since: a date now past is shown as done or overdue, with the outcome where the issuer has reported it. The cover states the date the facts are as at; an event dated before the build date is shown as done or as due at that date, never listed as a next milestone. When the deck cites several dated sources for the same measure (a rating, net debt, a target), every mention of that measure uses the latest cited source, with its date, on the cover, dividers and close as well as content pages (an ownership share, a headcount). When the issuer's latest materials give a forward plan (capex to a target year, funding sources and uses, a debt maturity profile), it gets its own exhibit, not only a line of verdict text.
3. **Length.** A short pack (8 to 12 pages) or a long-form guide (about 20 pages). Recommend the length the source can fill without padding. Every deck, short or long, has an executive summary.
4. **Where to save**, only when the session can write to a folder on the user's computer: offer the connected folders and save into a new subfolder named after the deck. Ask for folder access now, not at the end. Otherwise deliver in the chat and do not ask.

## 2. Reading and the evidence ledger

**Classify the source first.** Quantitative: tables, series, figures with values. Qualitative: concepts, frameworks, lists, arguments, cases. Mixed: both. Every deck handles both kinds of finding; the classification sets the balance.

**Find the main message before planning any page.** For a request to present a document, write in 1 sentence what the document concludes, in the reader's terms, with the page. For a request that leads to a decision, write the answer reached through `reasoning.md`, and label it as a recommendation. Add the 3 to 5 supporting messages that prove it. The main message is never a summary of the contents and never the document's structure. The executive summary opens with it, every sub-headline proves 1 supporting message, and a page that proves none is cut. When the reader is an expert who knows the document, build the pack around their decision (`coverage.md`).

- Read every page, footnotes included, and view figures at readable size.
- Evidence Ledger: 1 row per finding with the exact wording, the page, the year, the currency and the original author when the source quotes someone else.
- Cited sources: open each reference that carries data. Grade it as supports, partly supports, weak, off-topic, not verified, or book (not opened). Only figures from opened sources are used, and each is credited to that source with its page.
- List the source's own exhibits; none is redrawn. The deck regroups, compares or adds to their data to reach a result the source does not state.

**Qualitative findings.** Where the source argues rather than measures:
- Keep a **claim register** beside the fact register: each claim in the source's words, with its page.
- Derive structure only from what the text states: counts (how many advantages or risks the source lists for each option), conditions the source sets ("suitable only if operations are routine") and positions on dimensions the source names. Write a scoring rule for each, quote the page behind each score and label the result "derived from the text". Never invent a number or a score. Prefer what the source states about the thing itself: money, dates, owners, conditions, dependencies and the programmes and decisions it names.
- Picture the argument, not the list: decision paths, trade-off balances, positioning on the source's own dimensions, option-by-factor mark matrices without table grids (chart-families.md, section K).
- A source with few or no figures is still drawn from facts it states: counts of what it lists, orders and conditions it states, positions on dimensions it names, each with its page, under a written rule (`qualitative-design.md`). Never invent a number, score or weight. A drawing that encodes no fact from the source (a decision path, a flow, an org chart) can carry the story but is never called data. When the source has too few figures to size its own message, say so and ask about published figures (deck-builder SKILL, "With no document").

## 3. Brief

The question, the reader and the decision; what the reader already knows; the level of language that follows; the subject in plain words; the question tree; the first answer and what must be true; the benefits table when money or time is involved; the options compared; for a decision, the 10 board questions with the page that answers each; the 10 main terms with 1 meaning each; the storyline as a list of conclusions, with the question that links each page to the next.

## 4. Registers (written before the first page is built)

- **Fact register** (`facts` in `work.json`). Every figure, date, status and claim the deck will use, written when it is found, with the source's exact wording, page, link, year and currency. The deck's own figures go into `estimates`, with their basis. Slide wording may shorten the register but never go beyond it: "expected" stays expected, "will seek" never becomes "must", "support" is not a commitment, and qualifiers such as over, about and up to stay in.
- **Entity register.** 1 list of every organisation, item, programme and deliverable counted anywhere, with its category. Every count on every page comes from this list. A quantity, an event or a promise that appears on 2 pages stands once in `quantities` or `events`, and a sum, ratio or percentage stands in `sums` with the parts as printed, so that the check can work it out again.
- **Scoring rules.** Any classification (for example supports, partly, weak) is written as a rule first and applied to every item, with the close calls named.
- **Page plan.** For every page: its exhibit form, the figures it carries, its icon and its legend. No layout is on more than 2 pages, the arrangement with an exhibit on 1 side and text on the other included. Before building, sketch all pages small on 1 sheet, with the layout and the chart family under each, and change the plan when they look the same. A figure appears on 1 content page plus the summary at most, unless a later page adds new analysis to it; no fact is repeated on more than 2 pages and no measure carries more than 3 content pages. An investor pack covers the top line (revenue trend and guidance) and every segment before the cash story.
- **One basis per measure.** When a measure exists on 2 bases (reported and continuing, original and restated), choose 1 for the whole deck and state the other once in the source notes. A headline and its chart never show different figures for the same measure, and a series never joins a restated figure to an unrestated history.
- **Differences** (packs only, where the user's last deck can be seen; otherwise say so in 1 line). Name how this deck differs from it in palette, exhibit geometry, illustration language and page composition.
- **Exhibits: consider every suitable chart, then the reading test.**
  1. Describe the data: the number of items, the facts for each item, the dates, and whether it shows parts of a whole, a flow, a sequence or a place.
  2. Finish this sentence with things the reader can name: "The reader compares ___ with ___." 2 amounts are 2 bars. An amount and its parts are a stacked bar or a waterfall. The same thing at several dates is a line, and only this case is a line. A place on a scale against others is a range or a dot. If the sentence needs "as ... changes" or "depends on", it is a calculation and not a comparison: choose the 2 to 4 cases the reader will ask about, and show them as bars. Never draw a formula because a model produces one.
  3. List 3 charts from 3 different families that suit the data, at least 1 of them not a bar or column. The table "What the data looks like" in `../../chart-chooser/references/chart-families.md` is the start.
  4. Choose with 4 tests, in this order: true to the data; read in 5 seconds; shows more than the other charts; fits the rest of the pack. Variety never beats clarity. Keep the simplest charts for the pages that ask for a decision.
  5. For every page that carries the argument, draw the best 2 with the real data and compare them at full size and as thumbnails.
  6. Take the strongest finding and ask which picture makes its figures visible. A new picture is welcome when every size in it is a figure. The shape never comes first, and numbers are never filled in to serve it.
  7. **The concept curve is the 1 exception:** where the source states a direction or an order and holds no figures, a curve, a cycle or a matrix may show it. Its axes carry words and no scale, its heading ends with "Illustrative", and no amount can be read from it.
  8. When a label has to be moved twice, ask first whether the chart is right.
  9. When the request names a kind of exhibit the library does not have, look at 2 or 3 good published examples first. Write down what each one shows that a plain version would leave out. Use the content standard, never the layout, and never name them.

## 5. Page check (1 line per page in the Working Record, before the next page starts)

Run `checklist.md` on the rendered page. `K.configure(work='work.json')` loads the register, so the automatic check flags any figure that is in neither list and any qualifier dropped. Draw legends with `K.legend()`. Then check what the list does not cover:

1. No figure repeats another content page without new analysis, and internal page references are correct after any reordering.
2. The exhibit is recorded with `K.exhibit()`, with what the reader compares, the numbers of the facts behind its marks and the value at which the scale of its bars starts, which is 0. The rebuild route goes in as well: the closest think-cell chart type and Excel chart type for its quantities, the datasheet of exactly the numbers drawn, and the PowerPoint shapes placed on top (icons, containers, a chain, guide lines). Choose the exhibit for what makes the finding visible, then record the route. Where no native chart fits, the Build Sheet says how to draw it as shapes from the data.
3. Progress is shown against the published target point only (done so far, left to do, years left), never against a straight-line path, run-rate or threshold the source does not publish.
4. Two series on 1 axis count the same thing at the same scope and on the same basis (shares of different bases may share a 0 to 100% axis only when each bar names its base); never claim a crossover or a ratio between measures of different things (circuits against premises, a group measure against 1 unit's).
5. A schedule at one date is never set against balances at another (maturities at a year end against cash at a later half year). Liquidity against cumulative maturities is a test for stressed issuers only; for an investment-grade issuer show the maturity profile by year as the issuer does, against annual free cash flow if a comparison is needed.
6. No headline rests on an extreme case the source does not present (an asset losing all its value, every risk happening at once); a stress case appears only as the source states it.

The kit's automatic checks (`K.run()`) must also come back clean. They prove tidiness only, never quality. A warning on a good page is rare, so read every one.

## 6. Building

- Build the page that holds the main idea first, in 2 forms, and judge both at full size and at thumbnail size before building the rest.
- If the user supplies reference decks or exhibits, open 2 per page, note the principle to take and what to do differently, and keep a side-by-side comparison (`finalize.py --refs`). Never copy a reference's layout.
- Look at every rendered page yourself before moving on. A page you have not looked at is not built.

## 7. Before delivery (each line with evidence in the Working Record)

1. The checklist is run again on every page, with nothing left open.
2. The Icon Inventory, Build Sheet and Exhibit Data.xlsx are complete, 1 entry per exhibit.
3. Every footnote is checked against the fact register.
4. Every change from the agreed outline is listed for the user.
5. The thinking was attacked before the drawing (`SKILL.md`, step 3), and `preflight.py final` gives no fault.

A known weakness is fixed before delivery; disclosing it does not make it acceptable. The only exception is a finding that cannot be fixed without rebuilding the deck: list it as open.

## 8. Delivery

1 list for every job. **1 to 3 slides:** the PDF, `Slides/`, the Build Sheet, Exhibit Data.xlsx and the Working Record (the Thinking Paper, the facts with their sources, and the workings). **A pack:** the same, with the Evidence Ledger and the Icon Inventory. The report to the user is short (`SKILL.md`, step 9).
