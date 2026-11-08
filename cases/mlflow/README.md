# Case study: MLflow

**Last reviewed:** 2026-11-08

**Evidence basis:** official MLflow documentation and its interface screenshots.
This case maps documented capabilities to CD4AI; no MLflow server or evaluation
was run for this review. This revision uses the retained September 21 snapshots.

Key sources: [dated PDF snapshots](assets/sources/README.md).

## Context

MLflow is an open-source platform whose GenAI features include tracing,
evaluation, review, and datasets. Its
[regression-testing guide](https://mlflow.org/docs/latest/genai/eval-monitor/regression-testing/)
([PDF](assets/sources/regression-testing-2026-09-21.pdf))
describes a loop in which observed failures become tests that run on subsequent
changes. This provides a direct connection to CD4AI.

## Seeing the cycle in MLflow

![CD4AI in MLflow: 1. Evaluation runs retained cases and checks acceptance criteria; 2. Monitoring captures traces and uses feedback to select candidates; 3. Curation reviews interactions and prepares cases that return to evaluation.](assets/mlflow-cd4ai-annotated.png)

*Evaluation (blue), monitoring (teal), and curation (amber), illustrated with
excerpts from official interface screenshots. The screenshots show separate
examples; the arrows represent CD4AI workflow connections.*

Original screenshots: [Trace selection](assets/mlflow-traces-source.png) and
[Focused review](assets/mlflow-review-source.png), from the
[review-queue guide](https://mlflow.org/docs/latest/genai/assessments/review-queues/);
[Regression results](assets/mlflow-tests-source.png), from the
[regression-testing guide](https://mlflow.org/docs/latest/genai/eval-monitor/regression-testing/).

## How the CD4AI cycle appears

### Monitoring: Finding Candidates for Review

[Traces](https://mlflow.org/docs/latest/genai/tracing/prod-tracing/)
record application interactions so the team can inspect what happened.
[User feedback](https://mlflow.org/docs/latest/genai/tracing/collect-user-feedback/)
attached to traces, such as a negative rating, helps identify interactions
that need review.

### Curation: Reviewing Interactions and Preparing Cases

[Review queues](https://mlflow.org/docs/latest/genai/assessments/review-queues/)
let reviewers inspect selected traces and record feedback or expected behavior.
For an incorrect answer, a reviewer can specify what the application should
have produced.

To make the interaction reusable, the team can add its input and expectations
to an [evaluation dataset](https://mlflow.org/docs/latest/genai/datasets/)
or write a test that checks the desired behavior. Submitting review feedback
alone does not create this check: preparing the case connects review to
subsequent evaluation.

### Evaluation: Assessing Changes and Informing Delivery

Retained cases can be used to assess proposed fixes, compare application
versions, and check whether established behavior is preserved. MLflow's
[dataset guide](assets/sources/evaluation-datasets-2026-09-21.pdf)
describes these uses, including evaluation on problematic production examples.

The [regression-testing guide](assets/sources/regression-testing-2026-09-21.pdf)
illustrates two ways to use evaluation results. A dataset evaluation measures
performance across a collection of cases. A test adds assertions that require
particular criteria to pass. In the guide's example, every scorer must pass
for every case; a failed assertion fails the CI job. Requiring that job to pass
before merging connects these checks to delivery decisions.

## Evidence and limits

This case examines documented capabilities, not a team observed completing the
cycle. The reviewed sources do not establish how a particular team handles
unresolved failures or demonstrate a measured quality improvement.
