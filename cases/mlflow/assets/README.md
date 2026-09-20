# MLflow figures

These figures were created on 2026-09-20.

| File | Content |
| --- | --- |
| [mlflow-regression-testing-original.png](mlflow-regression-testing-original.png) | Unmodified screenshot of the [Regression Testing and CI/CD](https://mlflow.org/docs/latest/genai/eval-monitor/regression-testing/) documentation page, including "The testing loop". |
| [mlflow-review-queues-original.png](mlflow-review-queues-original.png) | Unmodified screenshot of the [Review queues](https://mlflow.org/docs/latest/genai/assessments/review-queues/) documentation page. |
| [mlflow-cd4ai-annotated.png](mlflow-cd4ai-annotated.png) | Annotated adaptation of the testing loop, with the CD4AI mapping. |
| [mlflow-cd4ai-annotated.drawio](mlflow-cd4ai-annotated.drawio) | Editable source of the annotated figure. |

## Capture conditions

The screenshots were taken with headless Chromium
(`chromium-browser --headless=new --window-size=1440,2600 --screenshot`) on the
review date, without a logged-in session, as served to an anonymous visitor in
the site's dark theme. The page header identifies the documentation as
"Version: 3.16.1 (latest)". Each capture covers the top 2600 pixels; both pages
continue below. Page text was also saved from the HTML and used to check every
quoted phrase in the case study.

## Annotation and interpretation

The annotated figure is not an overlay on the screenshot. The regression-testing
page presents "The testing loop" as a vertical list of five steps with icons;
the figure was drawn in draw.io from those step names and descriptions, and
exported with the diagram XML embedded (`drawio -x -f png -e -b 10 -s 1.5`).
The exporter wrote the embedded-XML chunk with an invalid checksum and no
trailing `IEND` chunk; the PNG was repaired by recomputing the checksum and
appending `IEND`, without changing pixels or the embedded XML. The `.drawio`
file is the complete record of the figure's construction.

The top row reproduces the five step names and quotes from their descriptions.
The dashed return arrow carries the page's sentence about suites *"grown from
real failures"*; it is dashed because the page states a loop in prose but draws
no arrow.

Everything else is this repository's interpretation:

- The teal **monitoring**, amber **curation**, and blue **testing** bands, with
  the same hues as the other cases' figures (`#4BD6AE`, `#FFBB66`, `#59B4FF`).
- The bottom row of "Documented mechanisms", summarized from the pages cited in
  the case study rather than from the regression-testing page alone.
- The three edge labels in the bottom row, which are the CD4AI dynamics from
  this repository's README.

The figure was visually checked against the screenshot for the step names,
order, and quoted descriptions. It does not depict an executed evaluation, a
deployment, or a verified fix.
