# Case study: Divination

**Last reviewed:** 2026-09-20

**Evidence basis:** source and documentation at Divination commit `44e6194`,
plus local screenshots of its monitoring and curation interface using synthetic
demonstration data. This is an analysis of work in progress, not a report of a
completed deployment experiment.

Key sources: [versioned source index](assets/sources/README.md).

## Context

Divination is a conversational assistant for Dungeons & Dragons questions. It
uses retrieval-augmented generation (RAG) to answer from a document corpus.
Its monitoring and curation features let the team identify problems during use
and prepare new regression cases, connecting observed behavior to testing.

## Seeing the cycle in Divination

![Divination through CD4AI: monitoring collects interaction signals, curation reviews sampled answers against their context, and a manual return path adds regression cases to testing.](assets/divination-cd4ai-annotated.png)

*Annotated adaptation of local screenshots: blue identifies testing, teal
monitoring, and amber curation, using the same colors as the
[DeepEval case](../deepeval/README.md). The screenshots use synthetic data;
the testing panel depicts documented commands, not an executed evaluation.
See [image provenance and originals](assets/README.md).*

## How the CD4AI cycle appears

| Stage | Behavior in Divination | Supporting evidence |
| --- | --- | --- |
| Testing | Single-turn and simulated conversational evaluations exercise the application's RAG flow. The CI runner provides commands to execute them. | [Evaluation guide](implementation/backend/tests/evals/README.md), [CI runner](implementation/scripts/ci.py) |
| Monitoring | Stored interactions include answers and retrieved chunks. Detectors produce candidate signals; negative user feedback also raises a signal. | [Interaction storage](implementation/backend/src/project/adapters/monitoring/SqlInteractionSink.py), [detector runner](implementation/backend/src/project/adapters/monitoring/DetectorRunner.py) |
| Curation | A human reviewer judges sampled interactions, with and without signals, and records verdicts and rationales. Confirmed defects can be inspected separately. | [Curation storage](implementation/backend/src/project/adapters/monitoring/CurationStore.py), [curation API](implementation/backend/src/project/adapters/routers/CurationRouter.py) |

The evaluation suites read a versioned dataset. The
[manual regression-case guide](implementation/backend/tests/evals/README.md#adding-a-regression-case-manually)
connects a confirmed defect to a new evaluation: a developer records the expected
behavior in `backend/tests/evals/.dataset.json`, runs the relevant suite, and
commits the case with the fix. The curation API records reviews; adding the case
to the dataset is a separate manual action.

Sampling, detectors, and human review are implementation choices. CD4AI describes
the responsibilities of the stages and their feedback loop.

## Run the implementation

Divination is included in `implementation/` as a Git submodule. From this
repository's root:

```sh
git submodule update --init --recursive
cd cases/divination/implementation
```

Follow the [application setup guide](implementation/README.md) to run it, or the
[monitoring and curation guide](implementation/backend/MONITORING.md) for details
of those features.
