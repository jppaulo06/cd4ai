# Case study: MLflow

**Last reviewed:** 2026-09-20

**Evidence basis:** official MLflow documentation at `mlflow.org/docs/latest`,
which identified itself as version 3.16.1 on the review date, plus the
`mlflow.genai` API reference. Quoted phrases were checked against the page
HTML. This is an analysis of documented features; no MLflow server was run and
no application was traced during this review. Two documentation pages central
to this case (regression testing and review queues) returned HTTP 403 to some
fetches and were located through the site map; upstream links are mutable.

## Context

MLflow is an open-source platform for the machine learning lifecycle, with a
GenAI section covering tracing, evaluation, human feedback, and datasets. It
can be self-hosted, and its GenAI features are also offered as a managed
service on Databricks.

This case matters to CD4AI for two reasons. First, it is the only case in this
repository based on a project that can be run entirely with open-source
components, which tests whether the pattern depends on a commercial platform.
Second, MLflow's regression-testing guide states the pattern's premise in its
own words: *"The best regression suites are not written up front, they are
grown from real failures. Each time your agent does something wrong, you capture
that case as a test so it can never regress silently again."* The mapping below
is our interpretation; MLflow does not use the CD4AI name.

## Seeing the cycle in MLflow

![MLflow's testing loop read through CD4AI: the five documented steps in the top row; teal, amber, and blue bands mark monitoring, curation, and testing; a bottom row lists documented mechanisms per stage, connected by the CD4AI dynamics.](assets/mlflow-cd4ai-annotated.png)

*Annotated adaptation of the "testing loop" in MLflow's regression-testing
guide, drawn from the page text. Blue identifies testing, teal monitoring, and
amber curation, using the same colors as the other cases. The top row and the
quoted phrases are MLflow's; the bands, the bottom row, and the CD4AI edge
labels are ours. The dashed return arrow is stated in the text as a loop but is
not drawn on the page. See the
[original page screenshots and provenance](assets/README.md).*

The guide's five steps map to CD4AI as follows:

| MLflow step | Documented description | CD4AI interpretation |
| --- | --- | --- |
| Set up | Install tracing *"so every agent run is captured"* | Monitoring: instrumentation. |
| Run & observe | *"review the resulting traces in the MLflow UI to find where it misbehaves"* | Monitoring: inspecting interactions. |
| Capture failures | *"A failure in production, a thumbs-down, or feedback logged on a trace is the raw material for your next test."* | Monitoring: the signals that make an interaction a candidate. |
| Write a regression test | *"pin its input and assert the behavior you actually wanted"* | Curation: recording expected behavior as a case. |
| Gate in CI | *"Run the suite on every pull request so the regression can never come back unnoticed."* | Testing: the delivery-pipeline gate. |

The guide presents these steps as a list. Its closing sentence, *"MLflow
supports the whole loop"*, and the sentence quoted in the Context section
describe a cycle, but the page draws no return arrow; the figure shows one as
dashed for that reason.

## How the CD4AI cycle appears

| Stage | Behavior in MLflow | Supporting evidence |
| --- | --- | --- |
| Testing | `@mlflow.test` marks a pytest function that calls `mlflow.genai.evaluate()` with scorers and asserts on `result.passed`. In CI, *"A failing assertion fails the pytest job, which fails the check, which blocks the pull request, exactly like a unit test."* Separately, `mlflow.genai.evaluate()` over an evaluation dataset yields aggregate metrics. | [Regression Testing and CI/CD](https://mlflow.org/docs/latest/genai/eval-monitor/regression-testing/), [Evaluation datasets](https://mlflow.org/docs/latest/genai/datasets/) |
| Monitoring | Tracing captures runs, with asynchronous logging for production. Automatic evaluation registers LLM judges that score traces *"as they're logged"*, with a sample rate and an optional filter string. End-user feedback is attached to traces with `log_feedback()`. `search_traces()` filters candidates (the docs' example: `tag.quality_score < 0.7`), and AI issue detection clusters recurring problems. | [Production tracing](https://mlflow.org/docs/latest/genai/tracing/prod-tracing/), [Automatic evaluation](https://mlflow.org/docs/latest/genai/eval-monitor/automatic-evaluations/), [Collect user feedback](https://mlflow.org/docs/latest/genai/tracing/collect-user-feedback/), [Issue detection](https://mlflow.org/docs/latest/genai/eval-monitor/ai-insights/detect-issues/) |
| Curation | Review queues bundle traces with questions of type *feedback* (how good was the output) or *expectation* (what should the output have been); answers are logged onto the trace, so review output reaches datasets *"with no extra export step."* Expectations are ground truth *"always created by humans"*, via the UI or `log_expectation()`. Traces with expectations become dataset records through `merge_records()` or the UI's **Add to evaluation dataset**. | [Review queues](https://mlflow.org/docs/latest/genai/assessments/review-queues/), [Expectations](https://mlflow.org/docs/latest/genai/assessments/expectations/), [Evaluation datasets](https://mlflow.org/docs/latest/genai/datasets/) |

The connections are documented in the product's own terms. The datasets page
lists, as purposes of an evaluation dataset, *"Improve quality by testing fixes
against known problematic examples from production"* and *"Prevent regressions.
Create a "golden set" of examples that must always work correctly."* The
regression-testing page's next steps point to feedback collection as *"the raw
material for new regression tests"*, and the review-queues page's next steps
point to building an evaluation dataset from the collected expectations.

### Two shapes of regression case

MLflow documents two ways of retaining a confirmed failure, and distinguishes
their roles: *"Running an evaluation against a dataset answers a measurement
question"* with aggregate scores, whereas *"A regression test answers a gating
question: 'did this specific behavior break?'"* A dataset record keeps the
input and expectations and contributes to a score; a `@mlflow.test` function
pins the input and asserts a pass. CD4AI's testing stage combines prepared
cases with regression cases under an implementation-defined acceptance policy;
MLflow's split makes that policy concrete. Which form a team chooses for a
curated failure is a choice the pattern leaves open.

## A concrete interaction through the cycle

No production interaction from an MLflow user is available to us. The following
path is **illustrative**, assembled from the documented steps; each step names
the page that describes it.

1. **Observation.** A traced request in production receives a thumbs-down,
   logged with `log_feedback()`. A registered judge, sampling a fraction of
   traces, also scores it low ([Collect user feedback](https://mlflow.org/docs/latest/genai/tracing/collect-user-feedback/),
   [Automatic evaluation](https://mlflow.org/docs/latest/genai/eval-monitor/automatic-evaluations/)).
2. **Review.** A maintainer flags the trace for review. A reviewer answers a
   Pass/Fail *feedback* question and an *expectation* question stating what
   the assistant should have said; both are written onto the trace
   ([Review queues](https://mlflow.org/docs/latest/genai/assessments/review-queues/)).
3. **Regression case.** Either the trace, now carrying its expectation, is added
   to the evaluation dataset with `merge_records()`, or the maintainer writes a
   `@mlflow.test` that pins the input and asserts the wanted behavior with a
   scorer ([Evaluation datasets](https://mlflow.org/docs/latest/genai/datasets/),
   [Regression Testing and CI/CD](https://mlflow.org/docs/latest/genai/eval-monitor/regression-testing/)).
4. **Validation of a subsequent change.** A pull request runs
   `pytest tests/regression` in GitHub Actions; a failing assertion blocks the
   merge, and the recorded MLflow run links to the trace for debugging
   ([Regression Testing and CI/CD](https://mlflow.org/docs/latest/genai/eval-monitor/regression-testing/)).

The documentation covers each step; it does not report a team having run this
sequence, and this review did not execute it.

## Implementation choices

These are MLflow's choices, not requirements of CD4AI:

- **Open-source scope.** Review queues, expectations, datasets, automatic
  evaluation, and `@mlflow.test` are documented for open-source MLflow. The
  older `mlflow.genai.labeling` module (`LabelingSession`, `ReviewApp`) is
  marked *"only available in Databricks"* in the API reference; on Databricks,
  review-queue label schemas route to that Review App. Some review input types
  are *"only fully supported on Databricks-managed tracking."*
- **Infrastructure.** Evaluation datasets require a tracking server with a SQL
  backend (SQLite suffices). Automatic evaluation supports LLM judges only, not
  code-based scorers, and requires an AI Gateway endpoint for the judge model.
  Assigning reviews by user name requires an authenticated server; otherwise
  reviews are attributed to a single default user.
- **Maturity.** Review queues are marked experimental (added in MLflow 3.14.0)
  and *"may change in a future release."* `@mlflow.test` requires
  `mlflow>=3.14`.
- **Signals.** Judges run on traces at most one hour old with a configurable
  sample rate; user feedback and AI issue detection (the CLEARS categories) are
  additional sources of candidates.
- **AI assistance.** The guide describes `mlflow agent setup`, which installs
  skills so a coding agent can *"write regression tests from your failures."*
  CD4AI allows curation by a person, an AI evaluator, or both.

## Limitations and lessons

- The case demonstrates a **documented** loop whose pieces are open source.
  It does not measure outcomes; the benefit is MLflow's claim and CD4AI's
  intended consequence, not a result observed here.
- The regression-testing guide names the loop but does not draw it, and the
  overview page presents capabilities as a list of features. Compared with the
  [Braintrust case](../braintrust/README.md), where the workflow page names a
  curation stage, MLflow's curation step is documented across several pages
  (review queues, expectations, datasets) rather than as one named stage.
- The human-review interface in open-source MLflow is recent and experimental.
  An earlier version of this review, based on the API reference alone,
  concluded that human review was available only on Databricks; the
  review-queues page corrects that. The distinction between the two features
  should be kept in mind when reading older material.
- The split between measurement (dataset evaluation) and gating
  (`@mlflow.test`) is a useful vocabulary for CD4AI's acceptance policy, but it
  also means a curated failure can live in two places. Keeping the two in sync
  is left to the team.

## References

- [Regression Testing and CI/CD](https://mlflow.org/docs/latest/genai/eval-monitor/regression-testing/):
  `@mlflow.test`, the testing loop, and the CI workflow.
- [Evaluation datasets](https://mlflow.org/docs/latest/genai/datasets/):
  purposes, creation from traces, SQL backend requirement.
- [End-to-end workflow](https://mlflow.org/docs/latest/genai/datasets/end-to-end-workflow/):
  trace, annotate with expectations, build a dataset, evaluate.
- [Review queues](https://mlflow.org/docs/latest/genai/assessments/review-queues/):
  human review in open-source MLflow.
- [Expectations](https://mlflow.org/docs/latest/genai/assessments/expectations/):
  ground truth attached to traces.
- [Collect user feedback](https://mlflow.org/docs/latest/genai/tracing/collect-user-feedback/)
  and [Production tracing](https://mlflow.org/docs/latest/genai/tracing/prod-tracing/).
- [Automatic evaluation](https://mlflow.org/docs/latest/genai/eval-monitor/automatic-evaluations/)
  and [Issue detection](https://mlflow.org/docs/latest/genai/eval-monitor/ai-insights/detect-issues/).
- [`mlflow.genai` API reference](https://mlflow.org/docs/latest/api_reference/python_api/mlflow.genai.html):
  Databricks-only notes on `mlflow.genai.labeling`.
- [Figure provenance](assets/README.md).
