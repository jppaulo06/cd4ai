# Case study: Braintrust

**Last reviewed:** 2026-09-21

**Evidence basis:** official documentation and published interface screenshots.
This case maps a documented workflow to CD4AI; no platform account was used to
execute the cycle.

Key sources: [dated PDF snapshots](assets/sources/README.md).

## Context

Braintrust is a platform for observing, reviewing, and evaluating AI applications.
Its [documented workflow](https://www.braintrust.dev/docs/workflow) ([PDF](assets/sources/workflow-2026-09-21.pdf)) connects
production logs, human annotation, datasets, and experiments. The **Annotate**
stage makes the preparation of evaluation data explicit, providing a clear
connection to curation in CD4AI.

## Seeing the cycle in Braintrust

![CD4AI in Braintrust: the Logs interface supports monitoring, Human review records judgments and expected values, and Playgrounds compares changes on a selected dataset.](assets/braintrust-cd4ai-annotated.png)

*Annotated adaptation of official interface screenshots. Teal marks monitoring,
amber curation, and blue testing. These are separate published examples, not
successive steps of one observed interaction; the playground shows a configured
comparison, not completed results. See the [originals and image sources](assets/README.md).*

## How the CD4AI cycle appears

| Stage | Behavior in Braintrust | Supporting evidence |
| --- | --- | --- |
| Testing | Experiments evaluate application changes on retained datasets and can run in CI. | [Evaluation](https://www.braintrust.dev/docs/evaluate), [CI integration](https://www.braintrust.dev/docs/evaluate/run-in-ci) |
| Monitoring | Logs preserve interactions; filters, scores, and user feedback help identify candidates for review. | [Observability](https://www.braintrust.dev/docs/observe) |
| Curation | Reviewers inspect interactions, record judgments and expected behavior, and add selected examples to datasets. | [Human review](https://www.braintrust.dev/docs/annotate/human-review), [Creating datasets](https://www.braintrust.dev/docs/annotate/datasets/create) |

The return path is concrete: from **Logs** or **Review**, selected traces can be
added to a dataset. For a defective answer, the expected value must capture the
desired behavior, so later evaluations check the correction. The review mechanism
and acceptance criteria are implementation choices; the CD4AI correspondence is
the feedback loop from observed interactions to future tests.
