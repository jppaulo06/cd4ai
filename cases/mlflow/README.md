# Case study: MLflow

**Last reviewed:** 2026-09-21

**Evidence basis:** official MLflow documentation and its interface screenshots.
This case maps documented capabilities to CD4AI; no MLflow server or evaluation
was run for this review. Links to `latest` may change.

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
monitoring, amber curation, and blue testing. The screens show separate examples;
their results do not represent a cycle executed for this study. See the
[originals and image sources](assets/README.md).*

## How the CD4AI cycle appears

| Stage | Behavior in MLflow | Supporting evidence |
| --- | --- | --- |
| Testing | Evaluation datasets and regression tests exercise retained cases; tests can run in CI to check application changes. | [Regression testing](https://mlflow.org/docs/latest/genai/eval-monitor/regression-testing/), [Evaluation datasets](https://mlflow.org/docs/latest/genai/datasets/) |
| Monitoring | Traces record application behavior, and attached user feedback helps identify interactions to investigate. | [Production tracing](https://mlflow.org/docs/latest/genai/tracing/prod-tracing/), [User feedback](https://mlflow.org/docs/latest/genai/tracing/collect-user-feedback/) |
| Curation | Review queues support inspection and questions about expected behavior. Reviewed traces can supply evaluation dataset records or regression tests. | [Review queues](https://mlflow.org/docs/latest/genai/assessments/review-queues/), [Evaluation datasets](https://mlflow.org/docs/latest/genai/datasets/) |

The return path connects an observed failure to an input and its expected
behavior. A team can retain these in an evaluation dataset or write a regression
test, then exercise the changed application against that case. The pictured
review form collects feedback; the documented review workflow also supports
expectations. Defining the case and acceptance criteria remains an implementation
choice within the CD4AI cycle.
