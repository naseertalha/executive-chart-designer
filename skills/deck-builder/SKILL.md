---
name: deck-builder
description: Build a consulting-grade executive slide deck (PDF plus slide images, drawn with the plugin's own kit) from any report, paper, article or data set, quantitative or qualitative, or from an idea with no document. Use when someone sends a document or describes an idea and asks for a deck, a board pack, 1 or 2 slides on any topic (a risk slide, a strategy, a value chain, a customer journey), a pitch, an investment case, a turnaround plan, an executive summary in slides, "help me imagine" or "visualise this", however briefly they ask.
---

# Deck builder

Turn a request, however short, into slides an executive would put in front of a board unchanged. The user may write 1 line. The builder does the thinking of an expert in that field and never hands it back.

**Order of importance:** the right question, the reasoning, the wording, the evidence, the exhibits, the finish. **Order of work:** understand, think, attack the thinking, then facts, form and pixels. Good slides, correct sums and tidy pages do not save a pack that answers another question or whose thinking nobody attacked.

`work.json` holds the thinking as data. Run `scripts/setup.sh` once with bash when `~/.ecd/ready` is missing, and tell the user that it installs the drawing kit. Run every script with the Python named in `~/.ecd/ready`, with `PYTHONUTF8=1` set. `scripts/preflight.py new` writes the empty file, and each field says what goes in. The scripts read it and stop the build while a step is missing, so fill it as you go and never afterwards to satisfy a check.

**Every page is drawn with this plugin's own kit.** Never draw a page in Claude Slides, in an artifact, in Canva, in PowerPoint or with another chart library, unless the user names that format. The checks run only inside the kit, so a slide made elsewhere has not been checked. When the setup fails, tell the user in 1 line what failed and ask whether to go on without the kit. Never change the tool in silence.

## What to read

Open a file when its step comes, not all at the start.

| When | Files in `references/` |
|---|---|
| Always, from step 4 | `checklist.md`, `language.md`, and the gallery pages of the kinds in the plan (`gallery/gallery.md`) |
| Step 2, thinking | `structure.md`; `reasoning.md` when the request asks for a decision, a plan or a recommendation; `coverage.md`, then only the 1 list it names |
| Step 3, the attack | `attack.md` |
| Step 4, planning a pack | `method.md`, section 4 only, and `house-style.md` |
| Steps 6 to 8, a pack | The rest of `method.md`, `icons.md` |
| 1 to 3 slides, or a qualitative finding | `qualitative-design.md` |
| A customer journey | `journey.md` |
| Choosing a chart | `../chart-chooser/references/chart-families.md`, the index first |

Open the gallery page for every kind of page in the plan before you draw it, and note in `work.json` what was taken from it. A kind without a gallery page is drawn first.

## Order of work

1. **Understand the request. No search, no page and no chart before this step is finished.** Read the request 2 times. Take the topic from the task itself: a folder, file or test name says where to save and nothing else. Fill in the request card (`request_card`), 1 line each:
   - **Words.** The 2 to 5 phrases of the user that carry the request, copied.
   - **Role.** Who am I in this scene, who pays me, and whose interest do I protect?
   - **Moment.** What has happened at this point, and what has not happened yet?
   - **Scene.** "Set by the user" when they write imagine, as if, let us say, you are, or give a time. Otherwise "the present day". Inside a scene of the user, the scene wins over the news.
   - **Reader and decision.** Who reads this, and what must they be able to decide afterwards?
   - **Product.** What does a professional in this role deliver at this moment? Use the profession's name for it: investment case, turnaround plan, customer journey map, board paper, pitch (`coverage.md`, section 2).
   - **Contents.** The 6 to 9 things any professional expects in this product, from your own knowledge, before you have read anything. Mark the 1 the user named or cares about most.
   - **Not wanted.** What would the user call a waste of time here?

   Test the card. Would somebody who does this job every day say "Yes, this is what I would be asked for"? Would the user find their own words in the list of contents? Is there a second reading? If both are likely, take the one that fits the role and name the other in 1 line.

   Send the user 1 line and go on: "I am the adviser of X, before any offer. You get the investment case: thesis, value levers, price limit, return, tests." Run `preflight.py request`. Then ask only what "What to ask" allows. When something is asked, wait for the reply. When nothing is asked, go on at once.

   **Settle the date of the facts.** In a scene set by the user, use facts up to its date; later news never becomes the subject and never stands on a slide. In the present day, run 1 search for the latest news on each company, person or law named, and never present decided things as open or announced things as new ideas. When the brief holds an error (a wrong term, a wrong figure, an aim that cannot be reached), correct it in 1 sentence and go on. News may add facts. It never changes the role, the moment or the product.

2. **Think, on 1 page of plain text.** Write the Thinking Paper (`paper`) before any page is planned. No chart names, no layout, no icons. Become the most experienced person in this field and write: the request in 1 line, the reader and what they believe now; what they do after the last slide, with a verb, and what they must bring; the 3 to 5 questions on the way, which are the sections; at least 2 structures and the choice (`structure.md`); the answer in 1 sentence; the 3 to 7 claims that carry it, in the order the reader needs them; and what would change the answer. A first look at public facts is allowed here. A figure from a first look is marked "to prove", and step 6 opens its source before it is drawn. Then answer 8 questions for every claim, each in 1 line with a figure or a source:
   1. **Meaning.** What does the main word mean here, and how is it measured? Which other measure would give another answer?
   2. **Known.** Does the reader know or do this already? Then it is not a finding. Leave it out or use it as the starting point.
   3. **Cause.** What does a person, a machine or a customer do differently, and why does that give this amount?
   4. **Compared.** Compared with what, for how many, over which time, at which price? What happens if nobody does anything?
   5. **Price.** What does it cost to get, in money, time and trouble, and what is left?
   6. **Reaction.** Who will react, and how: customers, staff, competitors, the regulator?
   7. **Next.** What will the reader ask straight after this claim? Is that the next claim?
   8. **Expert.** Say it aloud to somebody who has done this job for 20 years. Where do they laugh?

   A claim without an answer is cut, or turned into a question the pack puts openly. A claim is never kept because a good fact, a famous case or a nice picture exists for it. For a plain report on a document, or an explanation of how something works, answer questions 1, 2, 4, 7 and 8.

3. **Attack.** Give the request first, then the paper, and nothing else, to 1 fresh reader with the text in `attack.md`. This is the 1 independent review of the thinking. Where no other agent can be started, do it yourself in that role, say so in `attack`, and say so at delivery. Change the paper after every objection that is right. If nothing was cut or changed, the attack was too soft: do it again. Record only what really changed, never an easy objection written to have something to correct. For 1 to 3 easy slides (0 or 1 point in `structure.md`), the paper is 3 lines and the builder does the attack.

4. **Plan the pages, then pass the gate.** Go through the list from `coverage.md` question by question and give each a page or a reason. Fill `sections`, `uses` and `pages`: for each page the conclusion, the content of the card it serves, its link to the next page, its layout, 3 charts of 3 different families with the choice and the reason, and what the reader compares (`method.md`, section 4). Run `preflight.py plan`. The kit renders no page before it passes.

5. **The 1 stop.** A pack with 4 points or more in `structure.md`: send the outline, what is assumed or missing, and 1 finished slide, in 1 message, and wait (`structure.md`, section 6). Research only the facts of that slide and of the outline before it. With 2 or 3 points, send the outline as information and go on. With 0 or 1 point, and for 1 to 3 slides, do not stop.

6. **Research in depth, led by the card.** Each search answers 1 of the contents; a fact that fits none is left out, however striking. Read a source document in full, footnotes and tables included; when its text layer is empty or scrambled, read the page images. Write each fact into `facts` when it is found, with its source, link, date and page: the kit checks every figure against that list. List each important fact you do not use, with the reason; a measured loss of customers, money or time is never left out because its cause is unknown. When a finding breaks a claim, go back to step 2 and not to the drawing.

7. **Build.** Draw the page that holds the main idea first, in 2 different forms, and keep the better one; then the hardest page, then the rest. 1 of the 2 forms is the plainest chart that can carry the message, such as paired bars, ranked bars or a short table. The other form is kept only when a stranger reads it as fast. Start from the chart library (`scripts/exhibits.py`), and hand-build when no chart fits. Every length, width and area comes from a listed fact. Run each page through the page check and look at it at full size before starting the next. Never copy the page code, layout or look of an earlier deck.

8. **Check the finished pages.** Look at every page, and at all of them as thumbnails on 1 sheet. Read the sub-headlines alone in order. Read the pack for numbers only, for dates only, then for promises only. Work through `../slide-review/references/review-gates.md`. A finding that touches a claim goes back to step 2. Run `scripts/finalize.py`: it runs the last checks first and writes no PDF while 1 fails.

   **The stranger test, before a slide is shown.** Give the picture alone, without the request, the notes or the source, to 1 fresh reader. Ask: What does this slide say, in 1 sentence? What does each large number count, in which unit, for whom? Which 2 things do you compare? What did you have to work out? The slide stops when the first answer is not the sub-headline, when 1 number cannot be explained, or when anything had to be worked out. Where no other agent can be started, do it yourself with the notes closed, and say so at delivery. Use 1 reader and 1 round, and in a pack only the page with the main idea and the hardest page. A slide redrawn after the test is read again by you, with the notes closed. Write the answers into `work.json` under `stranger`.

9. **Deliver** to the folder the user named, otherwise to a new subfolder named after the deck, otherwise in the chat at once. A revision gets a new file name (v2, v3), and the earlier version moves to its own subfolder; `finalize.py` does both. Report in a few lines: what came out, the action it leads to, whether an independent reader attacked the thinking, which figures are estimates, the weakest assumption, and 1 line on what the pack does not cover. A pack that rests on the deck's own estimates comes with an Excel model with live formulas. When the user asks for changes, rebuild only the slides they name and any page that repeats the changed fact. When the user rejects the pack, the next message is a new outline.

## What to ask

Settle the kind of request first. It decides what is asked. All questions go in 1 message, and each carries a proposed answer, so that "go" is a full reply.

| Kind of request | Ask |
|---|---|
| A document and a clear request | Nothing |
| How something works: a value chain, a supply chain, a process | Nothing. Build it without figures, unless the user gives some |
| A topic that works in figures or in relationships, such as risks | Figures, relationships, or both as 2 slides? |
| A broad topic: a strategy, a company, a market, an industry | How much detail: high level (1 slide), detailed (a pack of about 12 to 15 slides, with its pages named), or both? A plural ("slides"), "explain" or "cover" is a sign that detail is wanted |
| A pitch, or a scene in which the user plays a role | Nothing. The 1 stop shows them the outline before anything else is drawn. When the seller or the product is not named, pitch the use and not a brand |
| A headline that leads to a decision, or a problem to solve: "we want to", "should we", an investment, a budget, a market entry, the user's own strategy | Up to 6 questions from the list for that kind (`coverage.md`, section 5) |

- Ask only what would change the work and what the request does not already answer. Never ask for a definition, a formula or a method.
- For a headline that leads to a decision, 1 question is always about the result: what the user hopes to gain, and what should happen to any time or money saved.
- Say what each proposed answer rules out. Never propose an answer that only makes the builder's own work easier.
- When the user says "your choice", "go", "just build it" or "I will not help you", or sets a scene that already holds the answer, ask nothing: use the proposed answers and list them as assumptions.
- When the user has no figures of their own, build the case on 1 stated example ("for each 1,000 staff", "for each $100m of revenue"), show every such figure as an estimate, and name the 3 figures that the user must replace first. A sub-headline then states what holds for any size, and never a result that only the user's own figures can prove.
- The look is restrained by default: white space, thin lines, small icons, pale greys and 1 accent. Offer an illustrated look only when the user asks about style.

## With no document

Text pasted into the chat is a document. Otherwise the kind of request decides:

- **The user has figures:** these are the source, credited as the user's own with the date given.
- **Published figures,** the default for a company, a market, a decision or any request that needs sizes: find official statistics, company filings or named studies, open each one, and record it. Never use a figure from memory.
- **Concept slide,** the default for "help me imagine" and for how something works: 1 slide unless the user asks for more, showing how the parts of the idea relate. It carries no figure, score, date or named fact the user did not give. Its exhibit heading ends with "Illustrative", and its footnote reads "Illustrative, no source data".

## Never

- Invent or upgrade a figure, or round it so its meaning changes. "Expected" stays expected, and "over 500" never becomes 500.
- Deliver a slide that the kit did not draw, unless the user asked for another format.
- Draw a size that no figure stands behind, or show an estimate as a fact.
- Reuse the look, page layouts or page code of an earlier deck or a gallery page.
- Add the user's document to any reference library, or publish anything. Files go to the user only.

## About the method

This method was developed by the plugin's author; say so if asked. Describe techniques in plain words. Every figure on a slide is credited to its source.
