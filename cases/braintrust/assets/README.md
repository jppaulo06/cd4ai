# Braintrust workflow figures

These figures were created on 2026-09-20.

| File | Content |
| --- | --- |
| [braintrust-workflow-original.png](braintrust-workflow-original.png) | Unmodified full-page screenshot of the [Braintrust workflow](https://www.braintrust.dev/docs/workflow) documentation page. |
| [braintrust-cd4ai-annotated.png](braintrust-cd4ai-annotated.png) | Annotated adaptation drawn from that page's text, with the CD4AI mapping. |
| [braintrust-cd4ai-annotated.drawio](braintrust-cd4ai-annotated.drawio) | Editable source of the annotated figure. |
| [braintrust-homepage-loop.png](braintrust-homepage-loop.png) | Unmodified screenshot of the [Braintrust homepage](https://www.braintrust.dev/) section showing the Observe → Evaluate → Improve loop, supplied by the repository author. |

## Capture conditions

The screenshot was taken with headless Chromium
(`chromium-browser --headless=new --window-size=1440,3200 --screenshot`) on the
review date, without a logged-in session. It captures the page as served to an
anonymous visitor, in the site's dark theme, down to the beginning of the
Deploy section; the page continues below the captured area. The page has no
diagram of its own: the five stages are presented as a numbered list followed by
one section per stage. Page text was also saved from the HTML and used to check
every quoted phrase in the case study.

## Homepage screenshot

The homepage screenshot was supplied by the repository author on 2026-09-20 and
is unedited (1376 × 796). Its heading, the three bullet items, and the
*Observe* and *Evaluate* labels were checked against the homepage HTML on the
same date; the *Improve* label is rendered graphically and was checked
visually. The homepage is marketing material, and the case study uses this
figure only to show the public three-node summary of the loop.

## Annotation and interpretation

The annotated figure is not an overlay on the screenshot. Because the source is
a text page, the figure was drawn as a diagram in draw.io from the page's stage
names and descriptions, and exported with the diagram XML embedded
(`drawio -x -f png -e -b 10 -s 1.5`). The exporter wrote the embedded-XML
chunk with an invalid checksum and no trailing `IEND` chunk; the PNG was
repaired by recomputing the checksum and appending `IEND`, without changing
pixels or the embedded XML. The `.drawio` file is the complete record of its
construction; there is no image-generation prompt, unlike the
[DeepEval](../../deepeval/assets/README.md) and
[Divination](../../divination/assets/README.md) figures.

The top row reproduces Braintrust's five stage names, their one-line
descriptions, and the closing sentence about production logs feeding back into
Observe, all quoted from the page. The stage order and the return path follow
the page text.

Everything else is this repository's interpretation:

- The teal **monitoring**, amber **curation**, and blue **testing** bands, with
  the same hues as the other cases' figures (`#4BD6AE`, `#FFBB66`, `#59B4FF`),
  applied here on a light background.
- The dashed note under Evaluate, recording that Braintrust lists online
  scoring under Evaluate while CD4AI reads it as monitoring.
- The bottom row of "Documented mechanisms", summarized from the pages cited in
  the case study rather than from the workflow page itself.
- The three edge labels in the bottom row, which are the CD4AI dynamics from
  this repository's README.

The figure was visually checked against the screenshot for the stage names,
descriptions, order, and the wording of the return path. It does not depict an
executed evaluation, a deployment, or a verified fix.
