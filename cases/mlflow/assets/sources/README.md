# MLflow + Databricks — source snapshots

Captured on **2026-09-21** from MLflow's official `latest` documentation. These
PDFs preserve the pages supporting the [case study](../../README.md), independently
of subsequent changes to `latest`.

| Source | Local copy | Evidence for the case |
| --- | --- | --- |
| [Regression Testing and CI/CD](https://mlflow.org/docs/latest/genai/eval-monitor/regression-testing/) | [PDF](regression-testing-2026-09-21.pdf) · 6 pages | The testing loop connects observed failures to regression cases and CI. |
| [Review Queues](https://mlflow.org/docs/latest/genai/assessments/review-queues/) | [PDF](review-queues-2026-09-21.pdf) · 7 pages | Reviewers inspect traces and record feedback or expected behavior. |
| [Building MLflow evaluation datasets](https://mlflow.org/docs/latest/genai/datasets/) | [PDF](evaluation-datasets-2026-09-21.pdf) · 6 pages | Traces and expectations become retained records for later evaluation. |

Printed from the rendered articles in Chromium, with navigation omitted and
layout adjusted for paper, including code wrapping and contrast. Native HTML
disclosure sections were expanded. The dataset guide captures **From existing
traces**; alternative tabs and linked pages are not included. Text and images
come from the original pages; the capture header and footer were added locally.
Embedded videos are represented only by their static player; watch them online.

`latest` does not pin these snapshots to a software release. The earlier interface
screenshots used in the case have their own [source information](../../README.md#seeing-the-cycle-in-mlflow). Keep these
PDFs when adding newer captures.

## Additional source captured on 2026-11-08

| Source | Local copy | Evidence for the case |
| --- | --- | --- |
| [What is agent observability and quality?](https://docs.databricks.com/aws/en/mlflow3/genai/agent-observability-and-quality) (Databricks) | [PDF](agent-observability-and-quality-2026-11-08.pdf) · 3 pages | Databricks' quality loop: finding issues, curating datasets, writing scorers, evaluating fixes, and monitoring production. |

Printed in Chromium from the server-rendered article of the AWS version of the
page, last updated October 8, 2026. Navigation and the table of contents were
omitted; interactive behavior and linked pages are not captured. The page embeds
the quality-loop diagram as a vector image, which the PDF preserves; the
[original diagram](../databricks-quality-loop-source.svg) is also kept
separately. Text and images come from the original page; the capture header and
footer were added locally.

## Additional source captured on 2026-11-16

| Source | Local copy | Evidence for the case |
| --- | --- | --- |
| [`mlflow.genai.compare_evaluations`](https://mlflow.org/docs/3.18.0/api_reference/python_api/mlflow.genai.html#mlflow.genai.compare_evaluations) (MLflow 3.18.0 Python API Reference) | [Text](mlflow-compare-evaluations-3.18.0-2026-11-16.txt) | Experimental paired statistical comparison across shared inputs (McNemar's test for binary values, Wilcoxon signed-rank otherwise), unpaired-row reporting, minimum 6 pairs, and improvement assertion helper. |
