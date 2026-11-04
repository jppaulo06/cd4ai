# Case study: Divination

**Last reviewed:** 2026-10-31

**Evidence basis:** source and documentation at Divination commit `44e6194`,
plus local screenshots with the [English admin changes](assets/capture/admin-english.patch)
and synthetic demonstration data. This is an analysis of work in progress, not
a report of a completed deployment experiment. The October 31 reassessment
uses the same source revision and preserves the existing screenshot provenance.

Key sources: [versioned source index](assets/sources/README.md).

## Context

Divination is a conversational assistant for Dungeons & Dragons questions. It
uses retrieval-augmented generation (RAG) to answer from a document corpus.
Its monitoring and curation features let the team identify problems during use
and prepare new evaluation cases, connecting observed behavior to evaluation.

## Seeing the cycle in Divination

![Divination through CD4AI: monitoring collects interaction signals, curation compares an answer claiming 10d6 with a reference stating 8d6, and a manual return path adds evaluation cases to evaluation.](assets/divination-cd4ai-annotated-en.png)

*Annotated adaptation of local screenshots: blue identifies evaluation, teal
monitoring, and amber curation, using the same colors as the
[DeepEval case](../deepeval/README.md). The screenshots use synthetic data;
the testing panel depicts documented commands, not an executed evaluation.
The dashed arrow represents manual case creation; no model or evaluation suite
was run, and no case was added to the evaluation dataset.*

Original screenshots: [Monitoring](assets/divination-monitoring-en.png),
[Curation](assets/divination-curation-en.png), and
[Confirmed defects](assets/divination-defects-en.png). The review compares an
answer claiming **10d6** with a reference stating **8d6** and records the defect
through Divination's review API. See the
[capture guide](assets/capture/README.md) to reproduce the screenshots.

## How the CD4AI cycle appears

| Stage | Behavior in Divination | Supporting evidence |
| --- | --- | --- |
| Evaluation | Single-turn and simulated conversational evaluations exercise the application's RAG flow. The CI runner provides commands to execute them. | [Evaluation guide](implementation/backend/tests/evals/README.md), [CI runner](implementation/scripts/ci.py) |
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

## Result interpretation and delivery decisions

The [manual case-creation guide](implementation/backend/tests/evals/README.md#adding-a-regression-case-manually)
instructs the developer to exercise the case before and after a fix and commit
the case with the fix. This describes a path to confirmation and subsequent
regression protection. It does not specify how unresolved failing cases enter
the active suite or how their continued failures are distinguished from new ones.

The [CI workflow](implementation/.github/workflows/ci.yml) invokes single-turn
evaluations on pull requests to `main`. The [runner](implementation/scripts/ci.py)
propagates failed subprocess status. The [CI guide](implementation/docs/ci.md)
also documents `--ignore-errors` and `--skip-on-missing-params`: success does not
establish that every metric was assessed. This is a material qualification when
describing the acceptance rule. Repository branch protection and an actual
deployment gate were not verified; a failing job alone does not prove enforcement.

## Evidence and limits

The inspected implementation supplies monitoring, human review, and executable
evaluations, with a documented manual handoff to the dataset. The source supports
these connections, but the synthetic screenshots do not demonstrate that one
observed failure completed the cycle. A reproducible execution and an explicit
policy for unresolved cases would strengthen this case. These are identified
gaps, not changes made to the implementation during this reassessment.

The older illustration uses testing/regression terminology. Here, case creation
belongs to evaluation preparation; regression protection requires evidence that
the relevant behavior was previously established.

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
