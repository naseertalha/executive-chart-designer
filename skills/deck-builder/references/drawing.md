# Drawing the pages

Claude draws every page itself. Nothing is installed and no program comes with this skill. A page is 1 HTML document with inline SVG, at exactly 1600 x 900, turned into a PNG with whatever the session already offers for viewing a page and taking a picture of it.

**Which route.** Use the first that works: the browser or page renderer of the session; any other tool of the session that turns HTML or SVG into an image; an artifact or file with the pages as HTML. On the last route the user gets the pages to open and save as PDF, and Claude says so in 1 line. Never install anything without asking the user first, and never deliver a page nobody has looked at when a picture can be taken.

## 1. The page

Every content page has the same frame. Only the space between the sub-headline and the footnote is composed afresh.

| Part | Place and size on 1600 x 900 |
|---|---|
| Margins | Left 56, right 1544, so the content is 1488 wide |
| Title line: deck, 2 spaces, a thin upright line, 2 spaces, topic | Top 42, size 25, weight 400, accent |
| Sub-headline, the finding in 1 sentence of at most 24 words | Top 80, size 22, weight 400, ink |
| Exhibit | From 124 to about 780 |
| Exhibit heading with units, thin grey rule beneath | Size 15 to 16, weight 400, ink |
| Legend, 1 row | Top 800, size 13 |
| Footnote, "Source" in ink and the rest in grey, 1 line | Top 857, size 11 |
| Page number | Right 1544, top 856, size 13, accent |

Start from this frame and replace the words in capitals:

```html
<!DOCTYPE html>
<html><head><meta charset="utf-8"><style>
*{box-sizing:border-box}
body{margin:0;width:1600px;height:900px;position:relative;overflow:hidden;background:#fff;color:#2D2926;
font-family:"Roboto Condensed","Arial Nova Cond","Arial Narrow","Liberation Sans Narrow",sans-serif;font-weight:300}
svg{position:absolute;left:0;top:0}
.t{position:absolute;line-height:1.26;text-wrap:balance}
</style></head><body>
<svg width="1600" height="900" viewBox="0 0 1600 900">
<defs><marker id="arrow" viewBox="0 0 10 10" refX="8.5" refY="5" markerWidth="5.5" markerHeight="5.5" orient="auto">
<path d="M0,1 L9,5 L0,9 z" fill="ACCENT"/></marker></defs>
SHAPES
</svg>
<div class="t" style="left:56px;top:42px;font-size:25px;font-weight:400;color:ACCENT">DECK&nbsp;&nbsp;|&nbsp;&nbsp;TOPIC</div>
<div class="t" style="left:56px;top:80px;width:1488px;font-size:22px;font-weight:400">FINDING</div>
LABELS
<div class="t" style="left:56px;top:857px;font-size:11px;white-space:nowrap;color:GREY"><span style="color:#2D2926;font-weight:400">Source</span>&nbsp;&nbsp;SOURCES</div>
<div class="t" style="left:1484px;top:856px;width:60px;font-size:13px;font-weight:400;text-align:right;color:ACCENT">NUMBER</div>
</body></html>
```

An arrowhead has the colour of its line: add 1 marker for each colour of line that has one.

Shapes and lines go into the SVG. All words go into positioned blocks above it, because they wrap there. Every block has a left, a top and a width.

**Light type needs a real light face.** When the picture shows the text heavier than the frame asks for, or in a wide face, the session has no condensed light font. Then use the closest sans serif it has, take 1 px off body text (never under 13), and check every line for overflow again.

## 2. Colours

1 accent for the subject of the headline, greys for everything else, 1 problem colour for a problem, a gap or a loss and nothing else. Ink is `#2D2926`. For another accent, mix it with white by the same steps: 25%, 50%, 80% and 90% white.

| Role | Navy | Indigo and copper | Forest and brick |
|---|---|---|---|
| Accent | `#17365D` | `#34357F` | `#14574A` |
| Accent, half | `#8B9AAE` | `#9A9ABF` | `#8AABA4` |
| Accent, pale | `#D1D7DF` | `#D6D7E5` | `#D0DDDB` |
| Accent, tint behind the 1 row or stage that matters | `#E8EBEF` | `#EBEBF2` | `#E8EEED` |
| Main grey: notes, icons that are not the subject | `#4F565E` | `#525562` | `#5C5850` |
| Grey shapes for comparison | `#9EA4AA` | `#A1A3AE` | `#A9A59F` |
| Rules between rows | `#C3C7CB` | `#C5C6CD` | `#CAC8C4` |
| Pale grey shapes | `#E1E3E5` | `#E2E3E6` | `#E4E3E1` |
| Problem | `#A8472E` | `#B4652A` | `#A8472E` |

Text on white is ink, the accent, the problem colour or the main grey. Never lighter.

## 3. Work out the geometry before writing a shape

1. **Write the scale down first.** For each measure: the lowest and highest value of the axis, the pixel where each stands, and the pixels for 1 unit. Then list every mark with its value and its pixel position, and only then write the shapes. When the session can run a calculation, let it work out the positions.
2. **Bars start at zero.** Length = value x pixels for 1 unit. A value below zero runs the other way from the same zero line, and a share of a total that includes a loss says so in the footnote. The same measure keeps the same scale on the whole page.
3. **Circles show a value by area.** Radius = the largest radius x the square root of (value / largest value).
4. **A share of a whole** adds up to the full length to the pixel. The last part takes the rounding.
5. **Text width.** In a condensed face, 1 line holds about width / (size x 0.43) characters; in a normal face, width / (size x 0.52). A block that needs 1 line more than planned moves everything beneath it, so count before placing.
6. **A row** needs 22 px for each line of size 15 and 18 px of air above and below. Labels sit on their mark, or 10 to 14 px beside it. When 2 labels come closer than 6 px, move both to a clean column with thin leader lines.
7. **Fill the space.** The exhibit reaches from 124 to about 780 and from margin to margin. When it ends early, make it larger or add the second measure that explains it. No empty area is over a quarter of the content.

## 4. Parts used on many pages

- **Large figure with a note:** the figure at size 26 in weight 300, accent or problem colour, and 1 line of size 15 beneath it. A 48 px icon stands 56 px to the left. A thin rule stands between 2 of them.
- **Slim value chain:** 4 to 7 chevrons, 64 px high, from 200 to 1544, with names of the rows in the 144 px on the left. Each has an indented left edge of 16 px and a pointed right edge, 8 px apart from the next. The first has a flat left edge, the last a flat right edge. For a chevron from x to x + w, with top y and height h, the points are (x, y), (x + w - 16, y), (x + w, y + h/2), (x + w - 16, y + h), (x, y + h), (x + 16, y + h/2); the next one starts at x + w - 8. Pale grey, except the 1 stage the headline names. In each stand a 48 px icon and the name at size 17. Beneath: the flow as a straight line with a dot for each stage, then 2 or 3 aligned rows with thin rules. A tint runs down behind the 1 stage in the accent.
- **Dumbbell row:** the start as a hollow or grey dot of radius 5, the end as a filled dot of radius 8, a straight line between them, both values beside their dots, the change in a column on the right.
- **Risk matrix:** 3 to 5 levels each way, cells in quiet tints that darken towards the serious corner, each risk a numbered dot in the colour of its category, and beside it 1 plain line for each number.
- **Legend:** at the bottom. Each mark has the shape it has in the exhibit: a 12 px square, a dot, a ring, a line. 20 px from mark to label, 30 px to the next.
- **Rule:** 1 px, in the grey for rules. No grid, no frame, no box around text.

## 5. Icons

The folder `icons` beside this file holds the line icons named in `icons.md`, 1 SVG for each name. Open the file, take the lines inside it, and place them in the SVG of the page in a group that moves them to their place and enlarges them: 48 px is a scale of 2, 60 px is 2.5, on a base of 24. Give the group no fill, the colour as stroke, and a stroke width of 0.75 at scale 2, so that every line on the page is about 1.5 px. When no icon shows the thing, draw the object in the same way: few lines, round ends, right proportions.

## 6. Look, then correct

Take the picture and open it at full size. Read it as the reader does, then go through this list, and draw again until every line is true. Never report a page as finished from the code alone.

1. Every line of text is inside its place. Nothing is cut off, nothing lies on another text or on a line, and the footnote is on 1 line.
2. Each mark stands where its value says. Check 3 marks against the scale, the largest and the smallest among them.
3. Every figure on the page is in the list of facts or estimates, with its qualifier (about, over, up to).
4. The finding is clear in 5 seconds with the sub-headline covered. If not, the exhibit is wrong and not the wording.
5. The accent marks only what the headline names.
6. 1 to 6 icons, or 1 for each stage of a chain, each 48 to 90 px, none 2 times, each showing the thing its label names.
7. Nothing but the footnote is under 13 px, and no grey text is hard to read from 3 metres.
8. No box, card, banner, table grid, arrow without a direction, dash, colon or full stop in the slide text.
9. No large hole, and the left and right edges line up with the title and the page number.
10. Beside the gallery page of its kind, this page is as clear and as finished.

At least 2 rounds are normal: the first picture shows what the plan did not.

## 7. The files

- **Slides:** 1 PNG for each page, 1600 x 900 or 2 times that size, named `Slide 01`, `Slide 02` and so on.
- **The deck:** 1 PDF with all pages in order, when the session can make one.
- **Build Sheet:** for each exhibit its heading, the closest think-cell and Excel chart, the shapes to add on top and the colours.
- **Exhibit data:** for each exhibit the exact numbers drawn, as an Excel file when the session can make one, otherwise as a table in the Build Sheet.
