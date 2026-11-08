# Case study: DeepEval + Confident AI

**Last reviewed:** 2026-11-08

**Evidence basis:** official DeepEval and Confident AI documentation. This case
maps a documented workflow to CD4AI; no application or platform account was used
to execute the cycle. This revision uses the retained September 21 snapshots.

Key sources: [dated PDF snapshots](assets/sources/README.md).

## Context

DeepEval is an open-source framework for evaluating LLM applications. It
integrates with Confident AI, a separate platform for observability, evaluation
reports, and collaborative dataset management. In the workflow examined here,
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
Conversations → Async Evaluations → Monitor Trends** path. Confident AI also
ingests user feedback through its API, providing another source of candidates.

### Curation: Reviewing Interactions and Preparing Cases

Through [annotation queues](https://www.confident-ai.com/docs/human-in-the-loop/annotation-queues)
([PDF](assets/sources/annotation-queues-2026-09-21.pdf)), reviewers annotate
selected traces or conversations with a rating, an explanation, and the expected
output or outcome. Items can be added by hand or by ingestion tasks that route
matching production data into a queue.

Failing conversations can then be converted into goldens, DeepEval's evaluation
cases, and added to the development dataset. In Confident AI's
[dataset editor](https://www.confident-ai.com/docs/llm-evaluation/dataset-management/manage-datasets)
([PDF](assets/sources/dataset-management-2026-09-21.pdf)), team members review
goldens and finalize them once they are approved for use in evaluations.

The diagram also has a local **Iterate** path, which refines scenarios from
development results. The **Feed back to datasets** path adds cases discovered
during use; this path corresponds to curation in CD4AI.

### Evaluation: Assessing Changes and Informing Delivery

In development, DeepEval simulates conversations from the goldens and scores
them with multi-turn metrics, as in the diagram's four development steps.

For delivery, DeepEval's [agent evaluation guide](https://deepeval.com/guides/guides-ai-agent-evaluation)
([PDF](assets/sources/agent-evaluation-2026-09-21.pdf)) shows pytest tests that
call `assert_test` with metric thresholds. In CI, "failing metrics will fail the
build," and the team can require that check to pass before merging. A golden
that captures a still-unfixed failure would therefore also fail the build; the
guides do not say how a team keeps such known limitations in the dataset.
