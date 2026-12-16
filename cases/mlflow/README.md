# Case study: MLflow + Databricks

**Last reviewed:** 2026-12-16

**Evidence basis:** official MLflow and Databricks documentation and interface
screenshots. This case maps documented capabilities to CD4AI; no production
deployment was operated for this review. Sources include the September 21
MLflow PDF snapshots, the November 8 Databricks quality-loop snapshot, and the
November 16 MLflow 3.18.0 `compare_evaluations` API snapshot.

Key sources: [dated snapshots](assets/sources/README.md).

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
([PDF](assets/sources/review-queues-2026-09-21.pdf))
let reviewers inspect selected traces and record feedback or expected behavior.
For an incorrect answer, a reviewer can specify what the application should
have produced.

To make the interaction reusable, the team can add its input and expectations
to an [evaluation dataset](https://mlflow.org/docs/latest/genai/datasets/)
([PDF](assets/sources/evaluation-datasets-2026-09-21.pdf))
or write a test that checks the desired behavior. Submitting review feedback
alone does not create this check: preparing the case connects review to
subsequent evaluation.

### Evaluation: Assessing Changes and Informing Delivery

Retained cases can be used to assess proposed fixes, compare application
versions, and check whether established behavior is preserved. MLflow's
[dataset guide](https://mlflow.org/docs/latest/genai/datasets/)
([PDF](assets/sources/evaluation-datasets-2026-09-21.pdf))
describes these uses, including evaluation on problematic production examples.

MLflow's [regression-testing guide](https://mlflow.org/docs/latest/genai/eval-monitor/regression-testing/)
([PDF](assets/sources/regression-testing-2026-09-21.pdf))
runs retained cases as `pytest` tests on pull requests.

## Delivery decisions

### Interpretation

In the reviewed CI guide, pull-request tests interpret outputs against **static
references** (fixed pass assertions).

For dynamic cross-run comparison across each scorer, MLflow provides an
experimental [`mlflow.genai.compare_evaluations`](https://mlflow.org/docs/3.18.0/api_reference/python_api/mlflow.genai.html#mlflow.genai.compare_evaluations)
function ([Text](assets/sources/mlflow-compare-evaluations-3.18.0-2026-11-16.txt))
that compares two runs over shared inputs using paired statistical tests
(McNemar's test for binary values, Wilcoxon signed-rank otherwise), reports and
excludes unpaired rows, requires at least six paired values, and includes an
improvement assertion helper. Because paired tests check systematic shifts
across shared inputs, regressions on individual inputs can be masked by
improvements on others.

### Policy

MLflow's regression guide separates measuring from enforcing: dataset
evaluations report aggregate metrics, whereas CI tests check fixed pass
criteria and do not invoke `compare_evaluations`. In the guide's example, every
scorer must pass on every case; any failed assertion fails `pytest` and blocks
the pull request when required for merging.

## Limitations

- **Known limitations in CI:** the illustrated assertion does not separate an
  unresolved known limitation from a new regression, so retaining an unfixed
  case blocks unrelated pull requests.
- **Comparison vs. regression gating:** the improvement helper checks for
  overall improvement rather than acting as a per-case regression gate that
  allows unchanged performance.
- **Variability and incomplete assessments:** the reviewed guides note
  LLM-judge non-determinism without describing per-case repetition, and leave
  pull-request handling of judge or scorer errors unspecified.

## Related workflow: Databricks' quality loop

Databricks, which created MLflow and offers it as a managed service, recommends
its own "quality loop" for improving agents in the
[Databricks observability and quality guide](https://docs.databricks.com/aws/en/mlflow3/genai/agent-observability-and-quality)
([PDF](assets/sources/agent-observability-and-quality-2026-11-08.pdf)). It differs
from MLflow's testing loop described above but builds on the same capabilities.

![The Databricks quality loop annotated with CD4AI stages: finding an issue and monitoring production as monitoring; collecting feedback, curating a dataset, and writing a scorer as curation; evaluating the fix as evaluation.](assets/databricks-quality-loop-annotated.png)

*Annotated adaptation of the diagram in the Databricks documentation; the CD4AI
labels are our interpretation. Tracing the agent is setup, and fixing it belongs
to development; neither is a CD4AI stage. See the
[original diagram](assets/databricks-quality-loop-source.svg).*

Finding an issue and monitoring production correspond to monitoring. Collecting
feedback, curating a dataset, and writing a scorer correspond to curation; the
same scorer later runs on live traffic during monitoring. Evaluating the fix
corresponds to evaluation: the team re-runs the dataset "to confirm the fix — and
that you didn't break anything else." The page does not describe how a change is
approved for deployment; MLflow's testing loop covers that step with its CI gate.
