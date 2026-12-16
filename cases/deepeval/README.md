# Case study: DeepEval + Confident AI

**Last reviewed:** 2026-12-16

**Evidence basis:** official DeepEval and Confident AI documentation. This case
maps a documented workflow to CD4AI; no production account was used to execute
the cycle. Sources include the September 21 PDF snapshots, the November 8
Confident AI monitoring captures, and the November 15–16 Experiments, CI/CD,
and runner-flag snapshots.

Key sources: [dated snapshots](assets/sources/README.md).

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
([PDF](assets/sources/confident-ai-monitoring-2026-11-08.pdf))
run on this traffic.

[Classifiers](https://www.confident-ai.com/docs/metrics/classifiers)
([PDF](assets/sources/confident-ai-monitoring-2026-11-08.pdf)) label
traces and conversations, for example as a tool-call failure or negative
sentiment, and [Signals](https://www.confident-ai.com/docs/llm-tracing/features/signals)
([PDF](assets/sources/confident-ai-monitoring-2026-11-08.pdf))
highlights sudden increases in a label.
[Failure Modes](https://www.confident-ai.com/docs/llm-tracing/features/failure-modes)
([PDF](assets/sources/confident-ai-monitoring-2026-11-08.pdf))
groups flagged traces into recurring problems, each with evidence and a
suggested fix. [Drift](https://www.confident-ai.com/docs/llm-tracing/features/monitors)
([PDF](assets/sources/confident-ai-monitoring-2026-11-08.pdf))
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
[Workflows](https://www.confident-ai.com/docs/llm-tracing/workflows)
([PDF](assets/sources/confident-ai-monitoring-2026-11-08.pdf)). A workflow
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

In development, DeepEval runs retained goldens directly for single-turn inputs
or via a simulated user for multi-turn scenarios, scoring outputs with
code-based checks or LLM judges and saving results as a *test run*, as
described in the [agent evaluation guide](https://deepeval.com/guides/guides-ai-agent-evaluation)
([PDF](assets/sources/agent-evaluation-2026-09-21.pdf)) and the
[multi-turn evaluation guide](https://deepeval.com/guides/guides-multi-turn-evaluation)
([PDF](assets/sources/multi-turn-evaluation-2026-09-21.pdf)).

## Delivery decisions

### Interpretation

In the reviewed [CI/CD guide](https://deepeval.com/docs/evaluation-unit-testing-in-ci-cd)
([Text](assets/sources/deepeval-ci-2026-11-15.txt)), pull-request checks
interpret each metric against a **static reference** (fixed metric thresholds).

For dynamic cross-run comparison, Confident AI's
[Experiments](https://www.confident-ai.com/docs/llm-evaluation/experiments)
([Markdown](assets/sources/confident-ai-experiments-2026-11-15.md)) compare
uploaded test runs—including CI runs—against a chosen base run in the UI,
showing average scores, diffs, and per-case outputs.

### Policy

In the reviewed CI guide, every required metric must pass its threshold for
each case, and failing metrics fail the CI job. Teams that want to block a
decline relative to a stored run can add custom comparisons using saved outputs
or test-run hooks, as documented in
[Flags and Configs](https://deepeval.com/docs/evaluation-flags-and-configs)
([Text](assets/sources/deepeval-flags-and-configs-2026-11-16.txt)).

DeepEval supports marking cases or metrics as `flaky` so failures remain
visible without failing CI, and Confident AI supports designating an *official
reference run* for comparisons. In the reviewed CI guide, however, no PR check
is shown failing based on comparison with that reference run; separate
regression-testing views linked from the guides were outside the archived
snapshots.

## Limitations

- **Static thresholds vs. known limitations:** a fixed threshold (e.g., `0.70`)
  does not separate a new regression from a persisting known limitation and can
  miss declines that stay above the cutoff (e.g., `0.95` to `0.75`).
- **Tolerating limitations without missing further decline:** marking a case
  `flaky` keeps it from blocking unrelated PRs, but also stops CI from catching
  further decline (such as an intermittent issue becoming permanent) unless the
  team adds separate tracking.
- **Run-to-run variability and incomplete runs:** DeepEval can repeat each case
  several times and offers error-tolerant options to continue past errors or
  missing inputs, as documented in
  [Flags and Configs](https://deepeval.com/docs/evaluation-flags-and-configs)
  ([Text](assets/sources/deepeval-flags-and-configs-2026-11-16.txt)),
  leaving statistical regression rules and incomplete-run blocking policies to
  the team.
