# Case study: MLflow

**Last reviewed:** 2026-10-31

**Evidence basis:** official MLflow documentation and its interface screenshots.
This case maps documented capabilities to CD4AI; no MLflow server or evaluation
was run for this review. The October 31 reassessment uses the retained September 21 snapshots.
Links to `latest` may change.

Key sources: [dated PDF snapshots](assets/sources/README.md).

## Context

MLflow is an open-source platform whose GenAI features include tracing,
evaluation, review, and datasets. Its
[regression-testing guide](https://mlflow.org/docs/latest/genai/eval-monitor/regression-testing/)
([PDF](assets/sources/regression-testing-2026-09-21.pdf))
describes a loop in which observed failures become tests that run on subsequent
changes. This provides a direct connection to CD4AI.

## Seeing the cycle in MLflow

![CD4AI in MLflow: traces are selected for review, a reviewer inspects an interaction, and regression-test results show checks on retained cases.](assets/mlflow-cd4ai-annotated.png)

*Annotated adaptation of screenshots from MLflow's documentation. Teal marks
monitoring, amber curation, and blue evaluation. The screens show separate examples;
their results do not represent a cycle executed for this study. The arrow from
review to evaluation summarizes case preparation; submitting feedback does not
itself create a test.*

Original screenshots: [Trace selection](assets/mlflow-traces-source.png) and
[Focused review](assets/mlflow-review-source.png), from the
[review-queue guide](https://mlflow.org/docs/latest/genai/assessments/review-queues/);
[Regression results](assets/mlflow-tests-source.png), from the
[regression-testing guide](https://mlflow.org/docs/latest/genai/eval-monitor/regression-testing/).

## How the CD4AI cycle appears

| Stage | Behavior in MLflow | Supporting evidence |
| --- | --- | --- |
| Evaluation | Evaluation datasets and regression tests exercise retained cases; tests can run in CI to check application changes. | [Regression testing](https://mlflow.org/docs/latest/genai/eval-monitor/regression-testing/), [Evaluation datasets](https://mlflow.org/docs/latest/genai/datasets/) |
| Monitoring | Traces record application behavior, and attached user feedback helps identify interactions to investigate. | [Production tracing](https://mlflow.org/docs/latest/genai/tracing/prod-tracing/), [User feedback](https://mlflow.org/docs/latest/genai/tracing/collect-user-feedback/) |
| Curation | Review queues support inspection and questions about expected behavior. Reviewed traces can supply evaluation dataset records or regression tests. | [Review queues](https://mlflow.org/docs/latest/genai/assessments/review-queues/), [Evaluation datasets](https://mlflow.org/docs/latest/genai/datasets/) |

The return path connects an observed failure to an input and its expected
behavior. A team can retain these in an evaluation dataset or write a regression
test, then exercise the changed application against that case. The pictured
review form collects feedback; the documented review workflow also supports
expectations. Defining the case and acceptance criteria remains an implementation
choice within the CD4AI cycle.


## Result interpretation and delivery decisions

The archived [regression-testing guide](assets/sources/regression-testing-2026-09-21.pdf),
in “Regression test vs a dataset evaluation,” distinguishes measuring dataset
performance from enforcing particular behaviors with pass/fail assertions.
Its example requires every scorer on every row to pass; a failed assertion fails
the CI job. A mandatory merge gate still depends on repository configuration.

The [dataset guide](assets/sources/evaluation-datasets-2026-09-21.pdf) identifies
testing proposed fixes on problematic production examples, preserving behavior,
and comparing application versions as evaluation uses. It also describes adding
traces and expectations to datasets. These uses are compatible with CD4AI's
broader evaluation stage; they do not require two physically separate datasets.

The inspected material does not specify a policy for retaining unresolved cases
whose failures are temporarily permitted. Nor does the strict assertion itself
distinguish an existing limitation from a new regression. In this analysis,
the guide's regression terminology identifies an intended protective use; the
discovery of a failing case alone does not show that a fix has been confirmed.

## Evidence and limits

The documented loop connects failure capture, case preparation, and a CI check.
The distinction between measurement and gating provides a concrete variation in
how evaluations support decisions. The sources do not show a particular team
managing an unresolved case through a confirmed fix, nor a cycle executed for
this study. Separate published screenshots should retain their illustrative
status. Earlier “Testing” annotations correspond to evaluation in the revised
pattern.
