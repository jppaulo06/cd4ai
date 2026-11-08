# Case study: Braintrust

**Last reviewed:** 2026-11-08

**Evidence basis:** official documentation and published interface screenshots.
This case maps a documented workflow to CD4AI; no platform account was used to
execute the cycle. Sources include the September and October snapshots and
monitoring, human-review, and CI documentation reviewed on November 8, 2026.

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
| Monitoring | Logs preserve interactions; dashboards, Patterns, and user feedback help identify candidates for review. | [Dashboards](https://docs.braintrust.dev/observe/dashboards), [Patterns](https://docs.braintrust.dev/observe/patterns), [User feedback](https://docs.braintrust.dev/instrument/user-feedback) |
| Curation | Reviewers inspect interactions, record judgments and expected behavior, and add selected examples to datasets. | [Human review](https://www.braintrust.dev/docs/annotate/human-review), [Creating datasets](https://www.braintrust.dev/docs/annotate/datasets/create) |

### Finding candidates for review

[Dashboards](https://docs.braintrust.dev/observe/dashboards) show trends in
scores, latency, costs, and other metrics. A reviewer can move from a concerning
trend to the traces behind it. This supports candidate selection: the chart
helps identify where to investigate, while the interactions provide the material
for review.

[Patterns](https://docs.braintrust.dev/observe/patterns) uses Loop to investigate
traces and save recurring findings with supporting evidence, explanations, and
suggested next steps. It can identify behavior that existing scorers do not
measure. In CD4AI, these findings can help select and prioritize candidates for
curation. The investigation can also overlap with review when it checks findings
against application requirements; the mapping depends on the activity performed,
not just the feature's location in the interface.

[User feedback](https://docs.braintrust.dev/instrument/user-feedback) provides
another source of candidates. The application collects ratings, corrections, or
comments and attaches them to the relevant trace through `logFeedback()` in
TypeScript or `log_feedback()` in Python. Negative feedback can direct attention
to an interaction without establishing that its behavior was incorrect.

### Reviewing interactions and preparing cases

[Human review](https://docs.braintrust.dev/annotate/human-review) lets reviewers
record judgments, comments, and expected behavior. Reviewing production
interactions and preparing expectations supports curation. The same feature can
also support evaluation when people assess experiment outputs or check automated
scores.

From **Logs** or **Review**, selected traces can be added to a dataset through
the [dataset workflow](https://www.braintrust.dev/docs/annotate/datasets/create).
For a defective answer, the expected value should describe the desired behavior.
Subsequent experiments then assess whether the application meets that expectation,
connecting observed interactions to future evaluations.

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

The [CI guide](https://docs.braintrust.dev/evaluate/run-in-ci) describes a
GitHub Action that runs evaluations and reports results on pull requests, as well
as the `bt eval` CLI for other CI systems. By default, the CLI returns a nonzero
exit status when an evaluation raises an exception, such as an unhandled error
in a model request or scorer. A low score alone does not fail the command: an
evaluation can complete successfully while finding poor application behavior.

Teams can define a custom reporter that applies their acceptance criteria to
the results and determines whether the command succeeds or fails. For example,
a reporter could fail the command when a selected correctness score is below
0.8. This threshold is an illustrative policy choice, not a Braintrust default.
The reporter provides one mechanism for implementing CD4AI's delivery policy;
preventing a merge additionally requires the repository to enforce the check.

## Evidence and limits

The sources support a documented feedback loop and configurable comparison and
delivery mechanisms. They do not document a particular team's unresolved-issue
policy or follow one observed case through discovery, a confirmed fix, and later
regression protection. No outcome or improvement is measured in this study.

The existing illustration predates the terminology refinement. Any “Testing”
label in it corresponds to the broader evaluation stage; the image remains an
illustration of separate interface examples, not evidence of an executed cycle.
