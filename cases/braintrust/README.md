# Case study: Braintrust

**Last reviewed:** 2026-10-31

**Evidence basis:** official documentation and published interface screenshots.
This case maps a documented workflow to CD4AI; no platform account was used to
execute the cycle. The reassessment retains the September 21 snapshots and
adds comparison and CI documentation captured on October 31, 2026.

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
amber curation, and blue evaluation. These are separate published examples, not
successive steps of one observed interaction; the playground shows a configured
comparison, not completed results.*

Original screenshots: [Logs](assets/braintrust-logs-source.png), from the
[observability documentation](https://www.braintrust.dev/docs/observe);
[Human review](assets/braintrust-review-source.png) and
[Playground](assets/braintrust-playground-source.png), from
[Evals for PMs](https://www.braintrust.dev/blog/evals-for-pms).

## How the CD4AI cycle appears

| Stage | Behavior in Braintrust | Supporting evidence |
| --- | --- | --- |
| Evaluation | Experiments evaluate application changes on retained datasets and can run in CI. | [Evaluation](https://www.braintrust.dev/docs/evaluate), [CI integration](https://www.braintrust.dev/docs/evaluate/run-in-ci) |
| Monitoring | Logs preserve interactions; filters, scores, and user feedback help identify candidates for review. | [Observability](https://www.braintrust.dev/docs/observe) |
| Curation | Reviewers inspect interactions, record judgments and expected behavior, and add selected examples to datasets. | [Human review](https://www.braintrust.dev/docs/annotate/human-review), [Creating datasets](https://www.braintrust.dev/docs/annotate/datasets/create) |

The return path is concrete: from **Logs** or **Review**, selected traces can be
added to a dataset. For a defective answer, the expected value must capture the
desired behavior, so later evaluations assess whether the desired behavior has been achieved. The review mechanism
and acceptance criteria are implementation choices; the CD4AI correspondence is
the feedback loop from observed interactions to future evaluations.


## Result interpretation and delivery decisions

The [comparison guide](https://docs.braintrust.dev/evaluate/compare-experiments)
([October snapshot](assets/sources/compare-experiments-2026-10-31.pdf)) describes
case-level score differences against a selected baseline, alongside output
inspection and repeated trials. These mechanisms can help investigate continuing
limitations and deterioration without requiring separate datasets.

That correspondence is our interpretation. A baseline is a comparison reference;
the documentation does not establish that a particular team has accepted its
behavior. Likewise, a lower score is evidence to investigate, not sufficient
proof that an application change caused a regression.

The [CI guide](https://docs.braintrust.dev/evaluate/run-in-ci)
([October snapshot](assets/sources/run-in-ci-2026-10-31.pdf)) documents reporting
results on pull requests and custom reporters that determine the process outcome.
Its default error behavior concerns evaluation exceptions. A team must define
how quality results affect acceptance and configure enforcement accordingly.
Reporting scores alone does not establish a quality gate.

## Evidence and limits

The sources support a documented feedback loop and configurable comparison and
delivery mechanisms. They do not document a particular team's unresolved-issue
policy or follow one observed case through discovery, a confirmed fix, and later
regression protection. No outcome or improvement is measured in this study.

The existing illustration predates the terminology refinement. Any “Testing”
label in it corresponds to the broader evaluation stage; the image remains an
illustration of separate interface examples, not evidence of an executed cycle.
