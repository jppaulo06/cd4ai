# Divination — versioned sources

The [case study](../../README.md) refers to commit
[`44e61946d70b729ec939dc42ccf4c1bba697d11b`](https://github.com/jppaulo06/Divination/tree/44e61946d70b729ec939dc42ccf4c1bba697d11b),
retained by this repository's `implementation/` Git submodule. Its documentation
and source files are already versioned, so this index references them directly.

The English screenshots additionally use the preserved
[admin-interface patch](../capture/admin-english.patch) against that base commit.
The [capture guide](../capture/README.md) records how to reproduce the demonstration.

| Source | Evidence for the case |
| --- | --- |
| [Evaluation guide](../../implementation/backend/tests/evals/README.md) | Evaluation suites and the manual path from a confirmed defect to a regression case. |
| [CI runner](../../implementation/scripts/ci.py) | Commands that execute the evaluation suites. |
| [Monitoring and curation guide](../../implementation/backend/MONITORING.md) | Interaction records, signals, sampling, and human review. |
| [Interaction storage](../../implementation/backend/src/project/adapters/monitoring/SqlInteractionSink.py) and [detector runner](../../implementation/backend/src/project/adapters/monitoring/DetectorRunner.py) | Collection of interactions and candidate failure signals. |
| [Curation storage](../../implementation/backend/src/project/adapters/monitoring/CurationStore.py) and [curation API](../../implementation/backend/src/project/adapters/routers/CurationRouter.py) | Review verdicts and rationales retained for inspected interactions. |

Initialize the submodule using the [case's setup instructions](../../README.md#run-the-implementation)
to read the local files. The commit link above also provides access to the same
revision online. The [capture guide](../capture/README.md) documents the local screenshots.
