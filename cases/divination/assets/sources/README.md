# Divination — versioned sources

The [implementation notes](../../README.md) refer to commit
[`24db2173a11229de4b6c44cfa5b1cb3ca56bd38d`](https://github.com/jppaulo06/Divination/tree/24db2173a11229de4b6c44cfa5b1cb3ca56bd38d)
(`24db217`), retained by this repository's `implementation/` Git submodule. Its
documentation and source files are versioned, so this index references them
directly.

The English screenshots under `assets/` were captured earlier against base
commit [`44e61946d70b729ec939dc42ccf4c1bba697d11b`](https://github.com/jppaulo06/Divination/tree/44e61946d70b729ec939dc42ccf4c1bba697d11b)
using the preserved [admin-interface patch](../capture/admin-english.patch).
The [capture guide](../capture/README.md) records how to reproduce that capture.

| Source | Evidence for the implementation |
| --- | --- |
| [Evaluation guide](../../implementation/backend/tests/evals/README.md) | Single-turn and multi-turn DeepEval suites, metrics (`NOT_COVERED_METRICS`), 25-case dataset, and manual case promotion. |
| [Committed baseline](../../implementation/backend/tests/evals/baselines/single-turn.json) and [policy](../../implementation/backend/tests/evals/policy.json) | 25-case multi-attempt reference (`schema_version: 2`) and statistical policy thresholds (`baseline_attempts`, `confirmation_attempts`, `regression_below`, `change_below`). |
| [CI guide](../../implementation/docs/ci.md), [CI runner](../../implementation/scripts/ci.py), and [policy engine](../../implementation/scripts/eval_policy.py) | Portable execution, rate-limit retries, two-stage suspect confirmation, pure-Python Fisher exact test, and blocking verdicts. |
| [Monitoring and curation guide](../../implementation/backend/MONITORING.md) | Hexagonal ports, 5 SQLAlchemy tables, per-turn version stamping, 5 offline detectors, stratified 50/50 sampling, and `/admin` views. |
| [Interaction storage](../../implementation/backend/src/project/adapters/monitoring/SqlInteractionSink.py) and [detector runner](../../implementation/backend/src/project/adapters/monitoring/DetectorRunner.py) | Collection of interactions, retrieved chunks, and candidate failure signals. |
| [Curation storage](../../implementation/backend/src/project/adapters/monitoring/CurationStore.py), [curation API](../../implementation/backend/src/project/adapters/routers/CurationRouter.py), and [Sampling view](../../implementation/frontend/src/views/CurationView.vue) | Stratified review queue, verdicts, rationales, precision, and weighted recall (*blind spots*). |

Initialize the submodule using the [setup instructions](../../README.md#run-the-implementation)
to read the local files. The commit link above also provides access to revision
`24db217` online.
