# Case study: Divination

**Last reviewed:** 2026-09-20

**Evidence basis:** source and documentation at Divination commit `44e6194`,
plus local screenshots of its monitoring and curation interface using synthetic
demonstration data. This is an analysis of work in progress, not a report of a
completed deployment experiment.

## Context

Divination is a conversational assistant for Dungeons & Dragons questions. It
uses retrieval-augmented generation (RAG) to answer from a document corpus. Its
evaluation guide describes the current corpus as a spell reference, which makes
both accurate answers and appropriate acknowledgment of missing information
relevant behaviors to test.

The application is a case for CD4AI because initial evaluations cannot anticipate
every question, retrieval problem, or conversational behavior. Its monitoring and
curation features provide material for extending those evaluations.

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

## Seeing the cycle in Divination

![Divination through CD4AI: monitoring collects interaction signals, curation reviews sampled answers against their context, and a manual return path adds regression cases to testing.](assets/divination-cd4ai-annotated.png)

*Annotated adaptation of local screenshots: blue identifies testing, teal
monitoring, and amber curation, using the same colors as the
[DeepEval case](../deepeval/README.md). The screenshots use synthetic data;
the testing panel depicts documented commands, not an executed evaluation.
See [image provenance and originals](assets/README.md).*

The screenshots follow one deliberately incorrect demonstration answer:

1. **Monitoring:** a stored answer says `10d6`, while its retrieved reference
   says `8d6`. A detector flags the unsupported value; negative feedback provides
   another signal. The [monitoring screen](assets/divination-monitoring.png)
   summarizes these observations alongside the other synthetic interactions.
2. **Curation:** the [sampling screen](assets/divination-curation.png) displays
   the answer, retrieved context, signals, and review rationale. Accepting the
   reported problem records a confirmed defect. Sampling also includes
   interactions without signals, so detectors do not define the entire review pool.
3. **Return to testing:** the confirmed defect preserves evidence for preparing
   a new regression case. Following the manual guide would turn the expected
   behavior into a dataset entry and exercise it with `make eval` or
   `make eval-conversations`. This capture session stops at the recorded review;
   it does not add a case, run an evaluation, or demonstrate a correction.

<details>
<summary>Original screenshot: the demonstration answer after confirmation</summary>

![Confirmed defects in the synthetic demonstration: the reviewed Fireball answer retains the rationale and retrieved context; the promoted-to-test counter remains zero.](assets/divination-defects.png)

The expanded entry retains the answer, diagnosis, and retrieved context. The
“Já viraram teste” counter remains zero in this demonstration; recording a
verdict does not itself create an evaluation case.

</details>

## A concrete observation that became a test

The monitoring documentation and refusal-detector tests preserve a smaller,
traceable example of learning from an interaction:

1. A user asked in Portuguese about advantage on a dice roll.
2. The answer said the supplied context did not provide the general rule. The
   first version of the refusal detector missed that wording.
3. The detector was revised to recognize a broader structure of refusals.
4. The recorded answer became a regression fixture, with an assertion that the
   detector flags it.

The [test file](implementation/backend/tests/monitoring/test_refusal_hedge.py)
identifies the fixture as originating from a live session. This demonstrates an
observed interaction informing a detector regression test. It does not demonstrate
promotion through the curation panel into the chatbot's evaluation dataset, nor
does a refusal signal alone establish that the chatbot's answer was defective.

## Implementation choices

- **Human review with sampling:** curation includes flagged and unflagged
  interactions, allowing reviewers to discover defects the detectors missed.
- **Context available during review:** the current interface shows the retrieved
  context and any detector signals alongside the answer, supporting a recorded
  verdict and rationale.
- **Heuristic detection:** candidate signals can be produced without an LLM call.
  The reviewer is responsible for separating a suspicion from a confirmed defect.
- **Two evaluation suites:** single-turn and conversational evaluations provide
  different ways to check behavior as the application evolves.

These choices illustrate this implementation; CD4AI also allows other selection,
review, and evaluation mechanisms.

## Limitations and lessons

The case currently provides concrete implementations of testing, monitoring, and
human review. It still needs an evidenced walkthrough connecting a reviewed
application defect to a new evaluation and a subsequent correction.

The monitoring guide records limitations in detector calibration and describes
synthetic traffic generation for the demo. Any future results should identify the
traffic source and evaluation conditions. The material reviewed here does not
establish measured improvements in delivery speed or application reliability.

An immediate lesson is that recording signals and reviewing defects are useful
parts of the cycle, while the documented manual return path makes the connection
to regression testing explicit. Automating that handoff is an implementation
choice, rather than a requirement of CD4AI.

## Run the implementation

Divination is included in `implementation/` as a Git submodule. From this
repository's root, initialize it before following the
[application setup guide](implementation/README.md):

```sh
git submodule update --init --recursive
cd cases/divination/implementation
```

The submodule uses HTTPS, so initialization does not require an SSH key.

## References

- [Application overview and setup](implementation/README.md).
- [Monitoring and curation guide](implementation/backend/MONITORING.md).
- [Evaluation guide](implementation/backend/tests/evals/README.md).
- [Single-turn evaluation consuming the dataset](implementation/backend/tests/evals/test_answer_unit.py).
- [Upstream repository](https://github.com/jppaulo06/Divination).

The application guides remain the source for operational instructions. This case
study focuses on the connection to CD4AI.
