# CD4AI: Continuous Evaluation for AI-Enabled Systems

**CD4AI (Continuous Delivery for Artificial Intelligence)** is a practical
pattern for evolving AI-enabled systems through a feedback loop of
**evaluation, monitoring, and curation**. Real failures observed in use become
reusable evaluation cases that guide future changes—tracking known limitations,
testing fixes, and catching regressions before release.

```mermaid
flowchart LR
    E["1. Evaluation"] -->|Approved change deployed| M["2. Monitoring"]
    M -->|Candidate interactions| C["3. Curation"]
    C -->|Reusable cases| E
```

## Why CD4AI?

Teams building LLM applications change behavior constantly through prompts,
retrieval, tools, and orchestration—without retraining models. Two practical
problems show up quickly in CI/CD:

1. **Pre-release tests miss real usage.** You cannot anticipate every user input
   or failure mode up front, so your evaluation suite has to grow from real
   interactions.
2. **Pass/fail breaks down with known limitations.** If a suite keeps failing
   cases for bugs you have not fixed yet, a plain pass/fail check cannot tell a
   new regression apart from an existing limitation.

## How the loop works

CD4AI separates the loop into three stages, leaving specific tools and
techniques up to the team:

1. **Evaluation (in CI/CD)**
   - **Run retained cases:** execute both requirement-based and curated cases on
     proposed changes.
   - **Compare against a reference:** interpret results against a reference—from
     fixed thresholds or assertions up to a recorded baseline of past behavior
     or known-limitation markers—to see what held, improved, or regressed.
   - **Apply a delivery policy:** let the team define what blocks release, how
     known limitations stay visible without blocking unrelated changes, and how
     incomplete runs (timeouts, invalid judge outputs) are handled.
2. **Monitoring (in production)**
   - Log enough context to inspect failures (inputs, history, retrieved
     passages, tool calls, outputs) and nominate candidates for review via user
     feedback, deterministic detectors, automated scorers, or unflagged
     sampling. A flag only raises suspicion; it does not confirm a defect.
3. **Curation (review → reusable case)**
   - Review candidates to separate real defects from noise and turn selected
     problems into reusable cases (scenario, expected behavior, and grading
     criteria). Cases can enter the suite before a fix exists; product fixes
     happen through normal development.

### Key trade-offs

- **Evidence vs. Cost:** repeated runs reduce noise from probabilistic outputs,
  but multiply API cost and CI time.
- **Discovery vs. Review effort:** broader monitoring surfaces more failures,
  but increases human review workload.
- **Visibility vs. Blocking:** keeping known-failing cases exposes limitations
  and tests fixes, but naive gating blocks unrelated pull requests.

CD4AI makes evaluation repeatable and grounded in real use, at the ongoing cost
of storing traces, reviewing candidates, and maintaining a growing suite.
Detectors, reviewers, and judges can still miss failures, so the pattern reduces
risk rather than guaranteeing perfection.

## Reference implementation: Divination

To show how CD4AI works end-to-end without commercial evaluation platforms, we
extended **[Divination](https://github.com/jppaulo06/Divination)** (a RAG
assistant for Dungeons & Dragons spellcasting rules, originally created by Luiz
Carlos Costa da Silva) with:

- version-stamped interaction logging and five zero-LLM-cost detectors,
- a 50/50 stratified review UI for curating defects,
- 25 curated DeepEval cases with a versioned multi-attempt baseline, and
- a two-stage Fisher exact test pull-request gate (`make eval-ci`).

Read the [implementation notes](cases/divination/README.md), browse the pinned
submodule (`24db217`) in
[cases/divination/implementation](cases/divination/implementation/README.md), or
check the [file index](cases/divination/assets/sources/README.md).

## How existing platforms fit CD4AI

We also mapped the official workflows of three widely used platforms to CD4AI:

- **[DeepEval + Confident AI](cases/deepeval/README.md)** ([archived sources](cases/deepeval/assets/sources/README.md) · [official repo](https://github.com/confident-ai/deepeval))
- **[Braintrust](cases/braintrust/README.md)** ([archived sources](cases/braintrust/assets/sources/README.md) · [official docs](https://www.braintrust.dev/docs/workflow))
- **[MLflow + Databricks](cases/mlflow/README.md)** ([archived sources](cases/mlflow/assets/sources/README.md) · [official docs](https://mlflow.org/docs/latest/genai/eval-monitor/regression-testing/))

| CD4AI element | DeepEval + Confident AI | Braintrust | MLflow + Databricks |
| --- | --- | --- | --- |
| **Evaluation: run cases** | **Supported** — DeepEval runs retained goldens in CI. | **Supported** — CLI or GitHub Action on PRs. | **Supported** — `pytest` evaluation tests in CI. |
| **Evaluation: compare with a reference** | **Supported** — Fixed thresholds in PRs; UI run diffs in Experiments. | **Supported** — PR diffs against a manual or automatic baseline run. | **Supported** — Fixed assertions in PRs; paired comparison API across runs. |
| **Evaluation: delivery policy** | **Team-defined** — Thresholds fail CI; `flaky` skips blocking. | **Team-defined** — PR comments by default; custom reporter to block. | **Team-defined** — Failing test check blocks PR; known-limitation rule left to team. |
| **Monitoring** | **Supported** — Online metrics, classifiers, Signals, Failure Modes, Drift, feedback. | **Supported** — Traces, Dashboards, Patterns, and user feedback. | **Supported** — Traces and user feedback; Databricks adds live scorers. |
| **Curation** | **Supported** — Annotation queues, workflow routing, dataset editor. | **Supported** — Human review queues and versioned datasets. | **Supported** — Review queues; export to datasets or tests. |

All three platforms cover the feedback loop, while diverging mainly on whether
pull requests compare against **dynamic baselines** (Braintrust) or **static
thresholds/assertions** (DeepEval, MLflow)—and leaving policies for known
limitations, variability, and incomplete runs up to the team.

### Scope of the case studies

Each case study maps documented capabilities using dated snapshots stored in
`cases/<name>/assets/sources/` (following [cases/TEMPLATE.md](cases/TEMPLATE.md)).
They show how the loop can be supported—not empirical measurements of teams in
production. Missing details mean something was not documented in the reviewed
material, not that a tool cannot support it.

## Background and papers

CD4AI was developed as an undergraduate Computer Science capstone project at
IME-USP. If you want the full formalization, methodology, and analysis:

- **[Capstone thesis (PDF, 60 pages)](files/capstone-cd4ai.pdf)** — full pattern
  definition, Divination implementation, platform studies, and discussion.
- **[XP 2026 MiniPLoP paper (PDF)](files/miniplop-cd4ai.pdf)** — earlier
  workshop presentation of the pattern.
- **[Work plan (PDF, Portuguese)](files/workplan.pdf)** — initial project plan.
