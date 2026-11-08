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
production logs, human annotation, datasets, and experiments. Braintrust's
annotation tools let reviewers assess interactions and record expected behavior.
Selected interactions can then become evaluation cases, corresponding to the
curation stage in CD4AI.

## Seeing the cycle in Braintrust

![CD4AI in Braintrust: 1. Evaluation runs retained cases and applies CI acceptance rules; 2. Monitoring uses logs, dashboards, Patterns, and user feedback to select interactions; 3. Curation reviews interactions and prepares cases that return to evaluation.](assets/braintrust-cd4ai-annotated.png)

*Evaluation (blue), monitoring (teal), and curation (amber), with supporting
excerpts from official interface screenshots. The arrows represent CD4AI workflow
connections, not automatic transitions between Braintrust features. The excerpts
show separate published examples; the playground illustrates configuration,
not completed evaluation results.*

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

### Monitoring: Finding Candidates for Review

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

### Curation: Reviewing Interactions and Preparing Cases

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

### Evaluation: Assessing Changes and Informing Delivery

Braintrust's [experiment workflow](https://docs.braintrust.dev/evaluate/run-in-code)
combines a dataset, a task that runs the application behavior being evaluated,
and scorers that assess its outputs. The task receives the retained inputs,
and the scorers assess the resulting outputs according to the configured criteria.
The experiment records the results for inspection and comparison with other runs.
This is how cases prepared during curation return to evaluation when the team
assesses a proposed change.

The [comparison guide](https://docs.braintrust.dev/evaluate/compare-experiments)
([October snapshot](assets/sources/compare-experiments-2026-10-31.pdf)) describes
case-level score differences against a selected baseline, alongside output
inspection and repeated trials. These mechanisms can help investigate continuing
limitations and deterioration without requiring separate datasets.

The selected baseline may still contain known defects, so matching its results
does not necessarily mean that a version is ready for delivery. A lower score
can indicate a regression, but the team must investigate whether the difference
reflects an application change or variation between runs.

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
