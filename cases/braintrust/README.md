# Case study: Braintrust

**Last reviewed:** 2026-12-16

**Evidence basis:** official documentation, SDK references, and published
interface screenshots. This case maps a documented workflow to CD4AI; no
production deployment was operated for this review. Sources include the
September, October, and November 8–10 PDF snapshots plus the November 15–16
scorer and SDK snapshots.

Key sources: [dated snapshots](assets/sources/README.md).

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

Braintrust experiments run the application against a versioned dataset
([datasets snapshot](assets/sources/datasets-and-evaluations-2026-11-10.pdf))
and grade outputs with code-based or LLM-judge
[scorers](https://docs.braintrust.dev/evaluate/write-scorers)
([snapshot](assets/sources/braintrust-write-scorers-2026-11-15.md)). Each input
can be repeated multiple times as *trials* to expose run-to-run variation
([Python SDK](assets/sources/braintrust-sdk-python-0.50.0-2026-11-16.md),
[TypeScript SDK](assets/sources/braintrust-sdk-typescript-3.44.0-2026-11-16.md)).

Experiments run via CLI or a GitHub Action that posts results as a pull-request
comment; the CI guide also suggests running a fast subset on pull requests and
the full dataset on merges ([CI snapshot](assets/sources/run-in-ci-2026-10-31.pdf)).

## Delivery decisions

### Interpretation

In Braintrust's [comparison view](https://docs.braintrust.dev/evaluate/compare-experiments)
([snapshot](assets/sources/compare-experiments-2026-10-31.pdf)) and pull-request
comments, the team compares an experiment against a chosen or automatic
*baseline* experiment. Cases are matched by input, showing side-by-side scores
and diffs; newly added inputs without a baseline counterpart appear as a dash.

### Policy

By default, the CLI returns a non-zero exit code on exceptions while score
regressions alone do not fail it; the GitHub Action posts score-change
summaries on pull requests and provides `terminate_on_failure` for evaluation
errors. The SDKs also provide error handlers that can log a zero score when a
scorer fails to run
([Python SDK](assets/sources/braintrust-sdk-python-0.50.0-2026-11-16.md),
[TypeScript SDK](assets/sources/braintrust-sdk-typescript-3.44.0-2026-11-16.md)).

To block CI on score changes, teams write a custom *reporter* that reads the
run's summary (average score changes and improvement/decline counts per scorer)
and decides whether to fail the command
([CI snapshot](assets/sources/run-in-ci-2026-10-31.pdf)).

## Limitations

- **Baseline selection discipline:** automatic baseline selection may pick a
  recent unapproved run rather than accepted production behavior unless
  configured deliberately.
- **Variability criteria:** repeated trials expose variance, but the reviewed
  guides leave the rule for separating random noise from a real regression to
  the team.
- **Known limitations and incomplete runs:** custom reporters can enforce CI
  rules, yet the reviewed workflow leaves policies for tolerating known
  limitations while catching further decline—and full PR handling of missing
  scorer verdicts—to the team.
