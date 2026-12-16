# CD4AI: A Pattern for Continuous Evaluation of AI-Enabled Systems

**Continuous Delivery for Artificial Intelligence (CD4AI)** is a software pattern
for integrating automated evaluation into the delivery pipeline of AI-enabled
systems through a feedback loop of **evaluation, monitoring, and curation**.
Selected failures discovered during use become reusable evaluation cases that
guide future changes—documenting unresolved limitations, testing proposed fixes,
and protecting established behavior against regressions.

This repository is the companion archive for the MAC0499 undergraduate capstone
project at the Institute of Mathematics and Statistics, University of São Paulo
(IME-USP). It hosts the pattern overview, the **Divination** reference
implementation (as a Git submodule), three external platform case studies with
dated documentation snapshots, and compiled project documents. The thesis LaTeX
source lives in [cd4ai-capstone](https://github.com/jppaulo06/cd4ai-capstone).

## Context and problem

Applications built around language foundation models can change behavior through
edits to prompts, retrieved context, tools, and orchestration without retraining
the underlying model. Because behavioral changes enter the regular software
development workflow, evaluating AI-dependent behavior becomes part of the
application team's delivery pipeline.

Pre-deployment evaluations cannot anticipate every interaction that will occur
in real use. Teams need a repeatable way to spot candidate failures during use,
review them, and turn confirmed defects into reusable evaluation cases.

A second problem arises when a suite tracks both established behavior and
unresolved known limitations: a plain pass/fail summary cannot tell whether a
change introduced a regression or an existing limitation persists. Evaluation
must retain enough context to interpret results against a reference and guide a
delivery decision.

## Forces

Addressing this problem requires balancing three tensions:

- **Evidence vs. Evaluation Cost:** a single run of a probabilistic system
  provides weak evidence about a change, yet repeated runs and larger suites
  multiply API cost and CI wait time.
- **Discovery vs. Review Effort:** broad observation surfaces more unanticipated
  failures from use, yet each candidate must be checked against product
  expectations, so selecting more candidates increases review workload.
- **Visibility vs. Blocking:** keeping failing cases for unresolved defects
  makes them visible and helps test fixes, yet requiring every case to pass
  blocks unrelated changes, whereas removing those cases hides further decline.

## Intent

Support frequent delivery of AI-enabled systems by turning failures observed
during use into reusable pipeline evaluations, preserving established behavior
while keeping unresolved limitations visible.

## Solution

CD4AI connects three stages in a recurring feedback loop so that failures
observed during use inform the evaluations run on later changes:

### 1. Evaluation (before delivery)

Runs inside the delivery pipeline and carries three required responsibilities:

- **Execution (`1a`):** evaluate proposed changes against retained cases
  (combining cases prepared from requirements with cases curated from observed
  failures).
- **Result interpretation (`1b`):** interpret results against a *reference*—ranging
  from static pass criteria (fixed thresholds or assertions calibrated from team
  expectations or earlier runs) to a recorded baseline of previous behavior or a
  known-limitation marker—to assess whether behavior meets expectations,
  improves, or regresses, or whether the comparison is inconclusive.
- **Delivery policy (`1c`):** apply a team-defined policy specifying which
  outcomes block delivery, how unresolved known limitations remain visible
  without blocking unrelated changes, and how incomplete assessments (such as
  API timeouts or invalid judge responses) are handled.

### 2. Monitoring

Observes interactions in the deployed system, records enough context to inspect
what happened (such as inputs, conversation history, retrieved passages, tool
calls, and outputs), and selects candidate interactions for review. Teams may
combine explicit flags (user feedback, deterministic detectors, or automated
scorers) with sampling of unflagged interactions. A flag only nominates a
candidate; it does not confirm a defect on its own.

### 3. Curation

Reviews candidate interactions to distinguish real failures from noise and turns
selected problems into reusable evaluation cases specifying scenario, expected
behavior, and assessment criteria. Review may involve domain specialists,
engineers, automated assistance, or both. Curated cases return to the evaluation
stage—even before a fix exists—so the team can track limitations, assess fixes,
and catch regressions. Application changes happen through normal development;
curation prepares cases rather than editing product code.

### Dynamics

```mermaid
flowchart LR
    T["1. Evaluation"] -->|Approved change deployed| M["2. Monitoring"]
    M -->|Candidate interactions| C["3. Curation"]
    C -->|Curated evaluation cases| T
```

Beyond these required stages and responsibilities, CD4AI leaves concrete
mechanisms as team-owned options: candidate selection methods, review workflows,
reference representations, variability handling (such as repeated runs and
statistical tests), policy rules, and scheduled runs to detect external model or
retrieval drift.

## Consequences and limits

CD4AI provides an evaluation suite grounded in real use and a repeatable path
from observed defects to validation of subsequent changes. In return, teams take
on the ongoing cost of storing interactions, reviewing candidates, and running
and maintaining a growing suite.

Coverage still depends on which interactions are observed and selected for
review. Detectors can miss failures, reviewers and automated judges can make
mistakes, and probabilistic behavior complicates pass/fail decisions. Applying
the pattern does not guarantee that every failure will be discovered or that a
tested failure can never recur.

## Reference implementation: Divination

To validate CD4AI concretely without depending on commercial evaluation
platforms, we extended **Divination**—a retrieval-augmented generation (RAG)
assistant for Dungeons & Dragons spellcasting rules originally created by Luiz
Carlos Costa da Silva—across all three stages of the pattern.

| Artifact | Summary | Links |
| --- | --- | --- |
| Divination (`24db217`) | Decoupled monitoring with five zero-LLM-cost detectors, stratified 50/50 human curation UI, 25 curated DeepEval cases, a versioned multi-attempt reference baseline (`20`–`31` attempts/case), and a two-stage Fisher exact pull-request delivery policy (`make eval-ci`). | [Implementation notes](cases/divination/README.md) · [Submodule](cases/divination/implementation/README.md) · [Source repo](https://github.com/jppaulo06/Divination) · [Versioned file index](cases/divination/assets/sources/README.md) |

Divination is kept separate from the external case studies below so that an
author-built reference implementation is not scored alongside independent
industry platforms.

## External case studies

The three external case studies examine how widely used AI evaluation platforms
document end-to-end workflows that exhibit CD4AI's stages, without referencing
the pattern itself.

| Platform | Context | Analysis | Official docs |
| --- | --- | --- | --- |
| DeepEval + Confident AI | Open-source evaluation framework paired with a hosted observability and annotation platform | [Case study](cases/deepeval/README.md) · [Archived sources](cases/deepeval/assets/sources/README.md) | [DeepEval](https://github.com/confident-ai/deepeval) |
| Braintrust | Commercial platform for tracing, human review, datasets, and baseline-diffed CI evaluations | [Case study](cases/braintrust/README.md) · [Archived sources](cases/braintrust/assets/sources/README.md) | [Braintrust Workflow](https://www.braintrust.dev/docs/workflow) |
| MLflow + Databricks | Open-source tracing, review queues, datasets, and `pytest`-based regression checks (with Databricks live scorers) | [Case study](cases/mlflow/README.md) · [Archived sources](cases/mlflow/assets/sources/README.md) | [MLflow Regression Testing](https://mlflow.org/docs/latest/genai/eval-monitor/regression-testing/) |

### Cross-case comparison

Across the archived vendor guides, all three external workflows fit CD4AI's five
core elements—supporting CI execution (`1a`), reference comparison (`1b`),
monitoring (`2`), and human-assisted curation (`3`), while leaving release
blocking policies (`1c`) to the team:

| CD4AI Element | DeepEval + Confident AI | Braintrust | MLflow + Databricks |
| --- | --- | --- | --- |
| **1a. Evaluation:** Run retained cases | **Supported** — DeepEval runs retained goldens in CI. | **Supported** — CLI or GitHub Action on PRs; merge-gate setup left to team. | **Supported** — Evaluation tests run via `pytest` in CI on PRs. |
| **1b. Evaluation:** Compare against a reference | **Supported** — Fixed thresholds in PR checks; UI diffs against a reference run in Experiments. | **Supported** — PR diffs against a manual or automatic baseline experiment. | **Supported** — Fixed assertions in PR checks; paired comparison API across runs. |
| **1c. Evaluation:** Release decision (policy) | **Team-defined** — Thresholds fail CI; `flaky` option; decline rule unspecified. | **Team-defined** — PR comment by default; score blocking needs custom reporter. | **Team-defined** — Required test check blocks PR; known-limitation rule unspecified. |
| **2. Monitoring:** Select candidates from use | **Supported** — Online metrics, classifiers, Signals, Failure Modes, Drift, feedback. | **Supported** — Traces, Dashboards, Patterns, and user feedback. | **Supported** — Traces and user feedback; Databricks adds live-traffic scorers. |
| **3. Curation:** Turn problems into cases | **Supported** — Annotation queues, workflow routing, dataset finalization. | **Supported** — Human review queues; team adds traces to versioned datasets. | **Supported** — Review queues; export traces to datasets or write tests. |

The main divergence lies in the *kind of reference* reaching pull-request checks
(dynamic baseline diffs in Braintrust versus static thresholds or assertions in
DeepEval and MLflow) and in how teams govern unresolved known limitations,
run-to-run variability, and incomplete assessments.

### Repository layout

Each entry lives in `cases/<case-name>/`, structured around
[cases/TEMPLATE.md](cases/TEMPLATE.md) with its analysis in `README.md` and
archived vendor documentation (dated PDFs and text/Markdown snapshots with
original URLs and capture dates) in `assets/sources/`. For Divination,
`cases/divination/implementation/` is a Git submodule pinned to commit
`24db217`.

### Scope of the case studies

The external cases map documented platform capabilities to CD4AI; they show how
the feedback loop can be supported, not an empirical observation of a production
team completing the cycle or measured quality gains. Each case records its
archived evidence sources and review dates.

Available tooling does not establish how a particular team handles unresolved
failures or enforces delivery decisions. Missing evidence means a practice was
not verified in the reviewed material, not that the product cannot support it.
Case-specific limitations are noted in each study.

## Project documents

- [Capstone thesis (final version, 58 pages, 2026-12-16)](files/capstone-cd4ai.pdf):
  complete MAC0499 monograph presenting the CD4AI pattern, Divination reference
  implementation, three external case studies, cross-case analysis, and
  discussion ([LaTeX source](https://github.com/jppaulo06/cd4ai-capstone)).
- [XP 2026 MiniPLoP paper](files/miniplop-cd4ai.pdf): earlier workshop
  presentation of the CD4AI pattern.
- [Capstone work plan](files/workplan.pdf): initial research objectives and
  methodology (in Portuguese).
