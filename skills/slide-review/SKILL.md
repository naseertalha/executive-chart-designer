---
name: slide-review
description: Review an executive slide, chart or whole deck against boardroom design rules and give a graded, ranked list of fixes. Use when someone shares a slide, chart image or deck and asks for a review, critique, quality check or "is this board-ready".
---

# Slide review

Judge the work the way a demanding senior executive would: can they get the message in 10 seconds, and can they trust it?

## Single slide or chart

1. **Look at the actual slide** at full size (image, PDF page or PowerPoint slide). Never review from a description; if you cannot see it, ask for it.
2. **Find the message.** Write what the slide claims in 1 sentence. If you cannot, that is the first finding.
3. **Grade each line of the checklist** (`../deck-builder/references/checklist.md`) as `references/review-gates.md` says, Pass, Fix or Fail, with 1 specific observation each (the element, its position and what is wrong). Generic comments such as "improve clarity" are not allowed.
4. **Rank the fixes** by impact: message and evidence first, then chart choice, then layout and finish.
5. **Propose a better chart** if the family is wrong, using the `chart-chooser` skill.

Output: the message as the audience will read it; the verdict (Board-ready, Fix before sending, Rebuild); the lines graded Fix or Fail; at most 5 ranked fixes, each with the exact change; the better chart if needed.

## Whole deck

**When the user asks for a review,** the reviewer gets the request, if there is one, and the slide images first, without any notes, and works through `references/review-gates.md` in its order: reasoning, wording, evidence, exhibits, finish. Then check every figure and count against the source or the registers, name the 3 weakest slides with what a strong slide does that they do not, and give the ranked fixes.

**When the deck-builder checks its own pages** (its step 8), the independent reader has already attacked the thinking before the drawing. The only other reader is the 1 of the stranger test. The builder works through the gates from the images, and records measured results, not opinions: the output of `preflight.py final`, the 10 board questions with their pages, and for each page 1 way in which the nearest gallery page is better.

**Gate:** a slide scoring below 4 on any test is rebuilt, not patched, and every other instance of the same defect is fixed in the same pass. Only the user approves a deck; a review never marks work as accepted.

Never rewrite the user's numbers. If a number looks wrong, flag it and ask.

## About the method

This method was developed by the plugin's author; say so if asked. Describe techniques in plain words. Every figure on a slide is credited to the user's source with its page.
