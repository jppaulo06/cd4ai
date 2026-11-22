# CD4AI: A Pattern for Continuous Evaluation of AI-Enabled Systems

**Continuous Delivery for Artificial Intelligence (CD4AI)** is a software pattern
for evolving AI-enabled systems through a feedback loop of **evaluation, monitoring,
and curation**. Selected failures discovered during use become evaluation cases
that guide future changes. Cases may document unresolved limitations, help assess
proposed fixes, or protect established behavior against regressions.

This repository describes the pattern and documents case studies, with executable
examples where available. CD4AI is being developed and refined as part of a
capstone project at the University of São Paulo (USP).

## Intent

Support frequent delivery while preserving established behavior in AI-enabled
systems. The pattern connects validation before deployment with learning from
real-world interactions, allowing the evaluation suite to evolve with the product.

## Motivation and problem

Changes to prompts, tools, models, and workflows can affect behavior beyond the
feature being developed. Initial evaluations help validate expected behavior, but
cannot anticipate every interaction users will have with a system. Building a
comprehensive evaluation dataset before each release can also delay feedback.

**How can a team validate rapidly evolving AI behavior when its initial evaluation
suite cannot cover the situations that will emerge during use?**

CD4AI addresses this problem by making observed failures a recurring source of
evaluation cases. It applies to AI-enabled applications, including workflows and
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

### 1. Evaluation

Run automated tests and evaluations as part of the delivery pipeline. The suite
combines cases prepared from requirements with cases derived from
previously observed failures. Retaining a case does not imply that its defect
has been fixed. Evaluation results inform whether a change is ready for
deployment under the implementation's delivery policy.

The team chooses the metrics, approval criteria, and treatment of critical
failures according to the application. The pattern does not prescribe a numerical
threshold or a particular evaluation framework.

A failing case does not by itself establish a regression. Interpreting it requires
evidence about previous behavior, compatible assessment criteria, and attention
to variability. An unresolved problem may itself have originated in a regression.
The delivery policy defines which outcomes prevent deployment and how other
results remain visible and inform follow-up work. It can require all cases to
pass or permit failures under stated conditions; separate datasets are optional.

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
selected confirmed failures into reusable evaluation cases. Curation may involve
a person reading sampled conversations, an AI evaluator, or a combination of both.

The implementation determines what information to retain and how to prepare a
test with an expected behavior and an evaluation criterion. This can be a manual
engineering activity or an automated workflow. The resulting cases return to the
evaluation stage, where they help track limitations, assess fixes, and detect
possible regressions. Curation prepares cases; application changes are made
through the development process.

### Dynamics

```mermaid
flowchart LR
    T["1. Evaluation"] -->|Approved change deployed| M["2. Monitoring"]
    M -->|Candidate interactions| C["3. Curation"]
    C -->|Curated evaluation cases| T
```

The cycle connects previously unknown failures to future validation. Monitoring
and curation should remain stable enough to provide consistent feedback across
releases, while allowing refinements as the team learns about the system.

## Consequences and limits

The intended benefit is an evaluation suite informed by actual use and a repeatable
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
| Divination | RAG assistant for D&D questions | [Case study](cases/divination/README.md) — implemented stages, a manual dataset handoff, and remaining evidence gaps | [Local implementation](cases/divination/implementation/README.md) |
| DeepEval + Confident AI | Evaluation framework and platform for production feedback | [Case study](cases/deepeval/README.md) — documented workflow connecting evaluations, monitoring, and curation | [External framework](https://github.com/confident-ai/deepeval) |
| Braintrust | Commercial platform for logging, human review, and evaluation | [Case study](cases/braintrust/README.md) — documented five-stage cycle with an explicit annotation stage read as curation | [External documentation](https://www.braintrust.dev/docs/workflow) |
| MLflow | Open-source platform with tracing, review queues, datasets, and pytest-based regression tests | [Case study](cases/mlflow/README.md) — documented "testing loop" from captured failures to a CI gate | [External documentation](https://mlflow.org/docs/latest/genai/eval-monitor/regression-testing/) |

Each case lives in `cases/<case-name>/`, with its analysis in `README.md` and an
optional local implementation in `implementation/`. Cases can also link to
external documentation or source code.

Key supporting pages are preserved as dated PDFs in each case's `assets/sources/`,
with an index of original URLs and capture details. Sources already retained in a
Git submodule are indexed at the referenced commit.

### Scope of the case studies

The cases map documented capabilities and, where available, inspected source
code to CD4AI. They show how the feedback loop can be supported; they do not
report a team observed completing the cycle or demonstrate measured quality
improvements. Each case identifies its evidence sources and review dates.

Available tooling does not establish how a particular team handles unresolved
failures or enforces delivery decisions. Missing evidence means a practice was
not verified in the reviewed material, not that the product cannot support it.
Case-specific gaps are noted alongside the relevant claims.

## Project documents

- [Capstone thesis (current draft)](files/capstone-cd4ai.pdf): compiled monograph
  presenting the pattern, Divination reference implementation, external tool
  case studies, and cross-case analysis.
- [CD4AI paper draft](files/miniplop-cd4ai.pdf): academic presentation of the pattern.
- [Capstone work plan](files/workplan.pdf): research objectives and methodology
  (in Portuguese).

The pattern is under refinement. The PDFs are document snapshots; this README
records the working description, including implementation-defined delivery
policies. The case reassessment distinguishes evidence for the feedback loop
from evidence for result interpretation and delivery decisions; it does not
claim that every documented workflow demonstrates every responsibility.
