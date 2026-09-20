# CD4AI — Regression Testing for AI-Enabled Systems

**Continuous Delivery for Artificial Intelligence (CD4AI)** is a software pattern
for evolving AI-enabled systems through a feedback loop of **testing, monitoring,
and curation**. Failures discovered during use become regression tests that guide
future changes.

This repository describes the pattern and documents case studies, with executable
examples where available. CD4AI is being developed and refined as part of a
capstone project at the University of São Paulo (USP).

## Intent

Support frequent delivery while preserving established behavior in AI-enabled
systems. The pattern connects validation before deployment with learning from
real-world interactions, allowing the regression suite to evolve with the product.

## Motivation and problem

Changes to prompts, tools, models, and workflows can affect behavior beyond the
feature being developed. Initial evaluations help validate expected behavior, but
cannot anticipate every interaction users will have with a system. Building a
comprehensive evaluation dataset before each release can also delay feedback.

**How can a team validate rapidly evolving AI behavior when its initial evaluation
suite cannot cover the situations that will emerge during use?**

CD4AI addresses this problem by making observed failures a recurring source of
regression tests. It applies to AI-enabled applications, including workflows and
agents, whose behavior is partly delegated to AI components.

## Forces

- **Testability:** meaningful checks must cover behavior with multiple valid
  outcomes and interaction paths.
- **Robustness:** teams need to identify regressions despite variability in model
  responses and retain tests for previously discovered defects.
- **Evolvability:** evaluations need to keep pace with changing capabilities and
  emerging usage patterns.

These forces must be balanced with the time and effort available for validation
and review in a frequent delivery cycle.

## Solution

The pattern organizes that feedback into three stages.

### 1. Testing

Run automated tests and evaluations as part of the delivery pipeline. The suite
combines cases prepared for expected behavior with regression cases derived from
previously observed failures. Its results inform whether a change is ready for
deployment under the implementation's acceptance policy.

The team chooses the metrics, approval criteria, and treatment of critical
failures according to the application. The pattern does not prescribe a numerical
threshold or a particular evaluation framework.

### 2. Monitoring

Observe interactions in the deployed system and collect material for analysis.
Use signals such as user feedback, unexpected tool behavior, or guardrail
violations to identify candidate failures.

Candidate discovery favors broad coverage: accepting some false positives can
help expose failures that the existing test suite misses. A signal raises a
suspicion; it does not establish that an interaction is defective. Sampling
interactions can also provide material for review, including cases that automated
signals did not flag.

### 3. Curation

Review selected interactions to distinguish actual defects from noise and turn
confirmed failures into useful regression cases. Curation may involve a person
reading sampled conversations, an AI evaluator, or a combination of both.

The implementation determines what information to retain and how to prepare a
test with an expected behavior and an evaluation criterion. This can be a manual
engineering activity or an automated workflow. The resulting cases return to the
testing stage, where they help validate fixes and detect future regressions.

### Dynamics

```mermaid
flowchart LR
    T["1. Testing"] -->|Approved change deployed| M["2. Monitoring"]
    M -->|Candidate interactions| C["3. Curation"]
    C -->|New regression cases| T
```

The cycle connects previously unknown failures to future validation. Monitoring
and curation should remain stable enough to provide consistent feedback across
releases, while allowing refinements as the team learns about the system.

## Consequences and limits

The intended benefit is a regression suite informed by actual use and a repeatable
path from observed defects to validation of subsequent changes. Teams also take
on the cost of collecting interactions, reviewing candidates, and maintaining and
running the growing suite.

Coverage depends on the interactions observed and selected for review. Detectors
can miss failures, reviewers and AI evaluators can make mistakes, and stochastic
behavior can complicate evaluation. Applying the pattern does not guarantee that
every failure will be discovered or that a tested failure can never recur.

## Case studies

Case studies explain how the stages connect in a particular system or workflow.
They can cover public or closed-source projects and do not require a local copy
of the implementation.

| Case | Context | Analysis | Implementation |
| --- | --- | --- | --- |
| Divination | RAG assistant for D&D questions | [Case study](cases/divination/README.md) — current stages and remaining connection to the eval dataset | [Local implementation](cases/divination/implementation/README.md) |
| DeepEval + Confident AI | Evaluation framework and platform for production feedback | [Case study](cases/deepeval/README.md) — documented workflow connecting evaluations, monitoring, and curation | [External framework](https://github.com/confident-ai/deepeval) |
| Braintrust | Commercial platform for logging, human review, and evaluation | [Case study](cases/braintrust/README.md) — documented five-stage cycle with an explicit annotation stage read as curation | [External documentation](https://www.braintrust.dev/docs/workflow) |
| MLflow | Open-source platform with tracing, review queues, datasets, and pytest-based regression tests | [Case study](cases/mlflow/README.md) — documented "testing loop" from captured failures to a CI gate | [External documentation](https://mlflow.org/docs/latest/genai/eval-monitor/regression-testing/) |

To add a case, start from the [case study template](cases/TEMPLATE.md), adapting
its level of detail to the evidence available. Explain which behavior is observed,
documented by the project, or interpreted through CD4AI. A case may illustrate only
part of the cycle; state the extent of its coverage.

Each case lives in `cases/<case-name>/`, with its analysis in `README.md` and an
optional local implementation in `implementation/`. Cases can also link to
external documentation or source code.

## Project documents

- [CD4AI paper draft](files/miniplop-cd4ai.pdf): academic presentation of the pattern.
- [Capstone work plan](files/workplan.pdf): research objectives and methodology
  (in Portuguese).

The pattern is under refinement. The PDFs are document snapshots; this README
records the working description, including implementation-defined acceptance
criteria.
