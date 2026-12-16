# DeepEval + Confident AI — source snapshots

Captured on **2026-09-21** from the official documentation. These PDFs preserve
the key pages linked by the [case study](../../README.md). The capture date is
separate from the case's review date and the original workflow screenshot's
[source information](../../README.md#seeing-the-cycle-in-deepeval).

| Source | Local copy | Evidence for the case |
| --- | --- | --- |
| [AI Agent Evaluation](https://deepeval.com/guides/guides-ai-agent-evaluation) | [PDF](agent-evaluation-2026-09-21.pdf) · 14 pages | Evaluation spans development, CI/CD, and production monitoring. |
| [Multi-Turn Evaluation](https://deepeval.com/guides/guides-multi-turn-evaluation) | [PDF](multi-turn-evaluation-2026-09-21.pdf) · 10 pages | Production conversations feed back into development datasets. |
| [Annotation Queues](https://www.confident-ai.com/docs/human-in-the-loop/annotation-queues) | [PDF](annotation-queues-2026-09-21.pdf) · 8 pages | Selected interactions are assigned to reviewers for annotation. |
| [Manage Datasets](https://www.confident-ai.com/docs/llm-evaluation/dataset-management/manage-datasets) | [PDF](dataset-management-2026-09-21.pdf) · 7 pages | Review and finalization prepare goldens for evaluation. |

Printed from the rendered articles in Chromium, with navigation omitted and
layout adjusted for paper. Native HTML disclosure sections were expanded. Captured
tabs are **Manual Instrumentation** in the agent guide, **Threads** in annotation
queues, and **Single-Turn** in both dataset-management tab groups. Other examples
retain their default views; alternative tabs and linked pages are not included.
Text and images come from the original pages; the capture header and footer were
added locally.

Embedded videos are represented only by their static player. Custom FAQ
accordions remain collapsed; consult the online pages for those answers and videos.
The central return path is preserved in **“Feed production data back to
development”**, on page 9 of the multi-turn guide.

These are dated web snapshots, not documentation pinned to a software release.
Keep these files when adding newer captures, so the evidence remains available.

## Additional sources captured on 2026-11-08

[Combined PDF](confident-ai-monitoring-2026-11-08.pdf) · 23 pages, from the
official Markdown exports supporting the expanded monitoring and curation
analysis:

| Source | Evidence for the case |
| --- | --- |
| [Documentation index](https://www.confident-ai.com/docs/llms.txt) (opening description only) | Confident AI builds and maintains DeepEval. |
| [Evaluate Traces & Spans](https://www.confident-ai.com/docs/llm-tracing/online-evals) | Online evaluations run only metrics that need no expected output. |
| [Classifiers](https://www.confident-ai.com/docs/metrics/classifiers) | LLM classifiers label traces and conversations; labels can be marked "Less is better". |
| [Signals](https://www.confident-ai.com/docs/llm-tracing/features/signals) | Spikes and trends in classifier labels, linked to the underlying traces. |
| [Failure Modes](https://www.confident-ai.com/docs/llm-tracing/features/failure-modes) | Recurring problems grouped from flagged traces, with evidence and suggested fixes. |
| [Drift](https://www.confident-ai.com/docs/llm-tracing/features/monitors) | Production comparisons between application versions and a baseline version. |
| [Workflows](https://www.confident-ai.com/docs/llm-tracing/workflows) | Automatic routing of matching traces into datasets, annotation queues, evaluations, and classifiers. |

The PDF renders each page's Markdown export as text, tables, and code. Source
URLs and the capture date appear before each article. Images are marked as
omitted; interactive behavior and linked pages are not captured. The capture
footer was added locally.

## Additional sources captured on 2026-11-15 and 2026-11-16

Dated Markdown and text exports supporting the result-interpretation, CI, and
runner-configuration analysis:

| Source | Local copy | Captured | Evidence for the case |
| --- | --- | --- | --- |
| [Experiment with AI Apps](https://www.confident-ai.com/docs/llm-evaluation/experiments) | [Markdown](confident-ai-experiments-2026-11-15.md) | 2026-11-15 | Comparing uploaded test runs against a base run in the Confident AI UI (single-turn view). |
| [Unit Testing in CI/CD](https://deepeval.com/docs/evaluation-unit-testing-in-ci-cd) | [Text](deepeval-ci-2026-11-15.txt) | 2026-11-15 | Metric thresholds in CI, the `flaky` option, and designating an official reference run. |
| [Flags and Configs](https://deepeval.com/docs/evaluation-flags-and-configs) | [Text](deepeval-flags-and-configs-2026-11-16.txt) | 2026-11-16 | Repeated runs per case, test-run hooks, and error-tolerant execution options. |

Separate regression-testing views linked from the guides were not captured in
these snapshots.
