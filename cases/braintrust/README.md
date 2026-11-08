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

### Monitoring: Finding Candidates for Review

Logs preserve application interactions.
[Dashboards](https://docs.braintrust.dev/observe/dashboards) show trends in
quality and other metrics, helping reviewers find the interactions behind a
concerning change.

[Patterns](https://docs.braintrust.dev/observe/patterns) investigates recurring
behavior, including problems that existing scorers may miss. Its findings include
supporting traces that help the team select interactions for review.
[User feedback](https://docs.braintrust.dev/instrument/user-feedback), such as
ratings and comments attached to traces, provides another source of candidates.

### Curation: Reviewing Interactions and Preparing Cases

Through [human review](https://docs.braintrust.dev/annotate/human-review),
reviewers assess selected interactions and record expected behavior. For an
incorrect answer, they specify what the application should have produced.

Selected traces can then be [added to a dataset](https://www.braintrust.dev/docs/annotate/datasets/create)
from **Logs** or **Review**. These cases make the reviewed situations available
for subsequent evaluations.

### Evaluation: Assessing Changes and Informing Delivery

Braintrust [experiments](https://docs.braintrust.dev/evaluate/run-in-code) run
the application against a dataset and score its outputs. Cases prepared during
curation can therefore be used to assess subsequent application changes.

Results can be [compared with a reference experiment](https://docs.braintrust.dev/evaluate/compare-experiments)
to inspect which cases improved or deteriorated. These comparisons help
investigate potential regressions.

Experiments can also [run in CI](https://docs.braintrust.dev/evaluate/run-in-ci)
and report results on pull requests. Low scores do not automatically fail the
check: the team can define a custom reporter that applies its acceptance rules.
Those rules connect evaluation results to delivery decisions.

## Evidence and limits

This case examines documented capabilities, not a team observed completing the
cycle. The reviewed sources do not establish a particular team's policy for
unresolved failures or demonstrate a measured quality improvement.
