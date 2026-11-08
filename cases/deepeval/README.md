# Case study: DeepEval + Confident AI

**Last reviewed:** 2026-11-08

**Evidence basis:** official DeepEval and Confident AI documentation. This case
maps a documented workflow to CD4AI; no application or platform account was used
to execute the cycle. This revision uses the retained September 21 snapshots and
Confident AI monitoring documentation captured on November 8, 2026.

Key sources: [dated PDF snapshots](assets/sources/README.md).

## Context

DeepEval is an open-source framework for evaluating LLM applications. It
integrates with Confident AI, a platform from the same company for observability,
evaluation reports, and collaborative dataset management. In the workflow examined here,
DeepEval runs evaluations, while monitoring and the review of production data
take place on Confident AI.

DeepEval's [multi-turn evaluation guide](https://deepeval.com/guides/guides-multi-turn-evaluation#workflows-for-multi-turn-evals)
([PDF](assets/sources/multi-turn-evaluation-2026-09-21.pdf)) describes two
environments that feed into each other, development and production. Failing
production conversations return to the development dataset, "creating a
continuous improvement loop." This provides a direct connection to CD4AI.

## Seeing the cycle in DeepEval

![CD4AI mapping of the DeepEval workflow: evaluation in the development panel, monitoring in the production panel, and curation along the return path from production to evaluation datasets.](assets/deepeval-cd4ai-annotated.png)

*Evaluation (blue), monitoring (teal), and curation (amber), marked on the
workflow diagram from the multi-turn guide (page 4 of the PDF). Curation is
implicit in the "Feed back to datasets" path. The figure's "Testing" and
"regression cases" labels predate the current terminology; they correspond to
evaluation and evaluation cases.*

Original screenshot: [workflow diagram](assets/deepeval-workflow-original.jpg).

## How the CD4AI cycle appears

### Monitoring: Finding Candidates for Review

In production, conversations are logged to Confident AI as threads, and a metric
collection evaluates them asynchronously. This is the diagram's **Live
Conversations → Async Evaluations → Monitor Trends** path. Because production
data has no expected output, only
[metrics that do not need one](https://www.confident-ai.com/docs/llm-tracing/online-evals)
run on this traffic.

[Classifiers](https://www.confident-ai.com/docs/metrics/classifiers) label
traces and conversations, for example as a tool-call failure or negative
sentiment, and [Signals](https://www.confident-ai.com/docs/llm-tracing/features/signals)
highlights sudden increases in a label.
[Failure Modes](https://www.confident-ai.com/docs/llm-tracing/features/failure-modes)
groups flagged traces into recurring problems, each with evidence and a
suggested fix. [Drift](https://www.confident-ai.com/docs/llm-tracing/features/monitors)
compares application versions in production and flags sustained deterioration
against a baseline version. Because each version handles different
conversations, such a finding shows where to look; it does not by itself
establish that the change caused the difference. Confident AI also ingests user
feedback through its API.

### Curation: Reviewing Interactions and Preparing Cases

Through [annotation queues](https://www.confident-ai.com/docs/human-in-the-loop/annotation-queues)
([PDF](assets/sources/annotation-queues-2026-09-21.pdf)), reviewers annotate
selected traces or conversations with a rating, an explanation, and the expected
output or outcome. Items can be added by hand or through
[Workflows](https://www.confident-ai.com/docs/llm-tracing/workflows). A workflow
rule can automatically send matching traces, such as those a classifier labels
as an escalation, to an annotation queue for review, or straight to a dataset as
new goldens, which can then be reviewed in the dataset editor.

Failing conversations can then be converted into goldens, DeepEval's evaluation
cases, and added to the development dataset. In Confident AI's
[dataset editor](https://www.confident-ai.com/docs/llm-evaluation/dataset-management/manage-datasets)
([PDF](assets/sources/dataset-management-2026-09-21.pdf)), team members review
goldens and finalize them once they are approved for use in evaluations.

The diagram also has an **Iterate** path that stays within development: the
team analyzes results, adjusts the application or its scenarios, and runs the
evaluation again. The **Feed back to datasets** path instead brings in cases
discovered in production; this is the path that corresponds to curation in
CD4AI.

### Evaluation: Assessing Changes and Informing Delivery

In development, DeepEval simulates conversations from the goldens and scores
them with multi-turn metrics, as in the diagram's four development steps.

For delivery, DeepEval's [agent evaluation guide](https://deepeval.com/guides/guides-ai-agent-evaluation)
([PDF](assets/sources/agent-evaluation-2026-09-21.pdf)) shows pytest tests that
call `assert_test` with metric thresholds. In CI, "failing metrics will fail the
build," and the team can require that check to pass before merging. A golden
that captures a still-unfixed failure would therefore also fail the build; the
guides do not say how a team keeps such known limitations in the dataset.
