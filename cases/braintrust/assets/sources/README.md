# Braintrust — source snapshots

Captured on **2026-09-21** from Braintrust's official documentation. These PDFs
preserve the pages supporting the [case study](../../README.md); the online
versions may change.

| Source | Local copy | Evidence for the case |
| --- | --- | --- |
| [Braintrust workflow](https://www.braintrust.dev/docs/workflow) | [PDF](workflow-2026-09-21.pdf) · 3 pages | Observation, annotation, evaluation, and deployment form a feedback loop. |
| [Set up human review](https://www.braintrust.dev/docs/annotate/human-review) | [PDF](human-review-2026-09-21.pdf) · 5 pages | Reviewers record judgments and expected values for production traces. |
| [Create datasets](https://www.braintrust.dev/docs/annotate/datasets/create) | [PDF](create-datasets-2026-09-21.pdf) · 6 pages | Selected traces are promoted from logs into evaluation datasets. |

Printed from the rendered articles in Chromium, with navigation omitted and
layout adjusted for paper. Native HTML disclosure sections were expanded. The
dataset guide captures the **UI** tab; other examples retain their default views.
Alternative tabs and linked pages are not included. Text and images come from the
original pages; the capture header and footer were added locally.

These are dated web snapshots, not documentation pinned to a software release.
Keep these files when adding newer captures, so the evidence remains available.


## Additional sources captured on 2026-10-31

| Source | Local copy | Evidence added |
| --- | --- | --- |
| [Compare experiments](https://docs.braintrust.dev/evaluate/compare-experiments) | [PDF](compare-experiments-2026-10-31.pdf) | Case-level comparisons, baseline selection, repeated trials, and CI reporting. |
| [Run experiments in CI/CD](https://docs.braintrust.dev/evaluate/run-in-ci) | [PDF](run-in-ci-2026-10-31.pdf) | Evaluation exception behavior and customizable reporters for CI outcomes. |

These are **text snapshots**, extracted from the downloaded article HTML and
printed with Chromium. The extraction selects the article content, removes
navigation and images, and retains text and code blocks present in the HTML,
including multiple language examples when present. Image omissions are marked.
They are not screenshots of the original rendered layout and do not capture
interactive behavior or linked pages. The source URL and capture date appear
inside each PDF. The previous `www.braintrust.dev/docs/` addresses redirected to
`docs.braintrust.dev` during capture. September snapshots are retained unchanged.

## Additional sources captured on 2026-11-08

[Combined PDF](monitoring-review-ci-2026-11-08.pdf) of the official Markdown
exports supporting the expanded monitoring and CI analysis:

| Source | Evidence for the case |
| --- | --- |
| [Patterns](https://docs.braintrust.dev/observe/patterns) | Recurring findings, supporting traces, and automated investigation. |
| [Dashboards](https://docs.braintrust.dev/observe/dashboards) | Moving from aggregate trends to the underlying traces. |
| [Capture user feedback](https://docs.braintrust.dev/instrument/user-feedback) | Attaching ratings, corrections, and comments to traces. |
| [Human review](https://docs.braintrust.dev/annotate/human-review) | Recording judgments and expectations; use in curation and evaluation. |
| [Run experiments in CI/CD](https://docs.braintrust.dev/evaluate/run-in-ci) | Default exception handling and custom reporters for acceptance rules. |

The PDF renders each page's Markdown export as text, tables, and code. Source
URLs and the capture date appear before each article. Images are marked as
omitted; interactive behavior and linked pages are not captured.

## Additional sources captured on 2026-11-10

[Combined PDF](datasets-and-evaluations-2026-11-10.pdf) of two official
documentation pages supporting the explanation of datasets and experiment setup:

| Source | Evidence for the case |
| --- | --- |
| [Datasets](https://docs.braintrust.dev/annotate/datasets) | Versioned collections of cases; inputs, optional expectations, metadata, and tags. |
| [Use datasets in evaluations](https://docs.braintrust.dev/annotate/datasets/use-in-evaluations) | Selecting a named dataset or a specific version and configuring the application task and scorers. |

The PDF renders the official Markdown exports as text and code. Source URLs and
the capture date appear before each article. Interactive behavior and linked
pages are not captured.

## Additional sources captured on 2026-11-15 and 2026-11-16

Dated Markdown exports supporting the scorer, repeated-trial, error-handling,
and custom-reporter analysis:

| Source | Local copy | Captured | Evidence for the case |
| --- | --- | --- | --- |
| [Evaluate Output Quality with Scorers and Classifiers](https://docs.braintrust.dev/evaluate/write-scorers) | [Markdown](braintrust-write-scorers-2026-11-15.md) | 2026-11-15 | Code-based and LLM-judge scorers comparing outputs against expected values. |
| [Braintrust Python SDK Reference, Version 0.50.0](https://docs.braintrust.dev/sdks/python/versions/0.50.0) | [Markdown](braintrust-sdk-python-0.50.0-2026-11-16.md) | 2026-11-16 | Experiment `trial_count`, scorer error handlers, and custom reporters. |
| [Braintrust TypeScript SDK Reference, Version 3.44.0](https://docs.braintrust.dev/sdks/typescript/versions/3.44.0) | [Markdown](braintrust-sdk-typescript-3.44.0-2026-11-16.md) | 2026-11-16 | TypeScript SDK equivalents for repeated trials, error handling, and custom reporters. |
