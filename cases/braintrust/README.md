# Case study: Braintrust

**Last reviewed:** 2026-09-20

**Evidence basis:** official Braintrust documentation under
`braintrust.dev/docs`, accessed on the review date. Quoted phrases were
checked against the page HTML, not against search summaries. This is an
analysis of a documented workflow; no Braintrust account was used to execute
the cycle during this review. Braintrust also publishes articles under
`braintrust.dev/articles` that describe turning production failures into
regression tests; they are cited only as context because they are editorial
content rather than product documentation. Upstream links are mutable and the
documentation's URL structure changed between our fetches.

## Context

Braintrust is a commercial platform for logging, evaluating, and reviewing LLM
applications. Its documentation describes product development as a
[five-stage cycle](https://www.braintrust.dev/docs/workflow): Instrument,
Observe, Annotate, Evaluate, and Deploy. The page states that *"Effective AI
development follows a continuous improvement cycle with five key stages"* and
closes with *"The cycle repeats as you deploy changes. New production logs feed
back into the Observe stage, creating a continuous improvement loop."*

This case is relevant to CD4AI for a specific reason. In the
[DeepEval case](../deepeval/README.md), curation is implicit: it is mapped to a
return arrow rather than to a node of the documented workflow. Braintrust names
the equivalent activity as a stage of its own, **Annotate**, described as
*"Review and improve with human feedback"* and, in its own words, *"Annotation
transforms raw logs into high-quality evaluation data."* This is independent
evidence that a practitioner, without reference to CD4AI, found it useful to
separate curation from monitoring and testing. The mapping below is our
interpretation; Braintrust does not use the CD4AI name.

## Seeing the cycle in Braintrust

![Braintrust workflow read through CD4AI: the five documented stages in the top row; teal, amber, and blue bands mark monitoring, curation, and testing; a bottom row lists documented mechanisms per stage, connected by the CD4AI dynamics.](assets/braintrust-cd4ai-annotated.png)

*Annotated adaptation of the documented workflow, drawn from the page text.
Blue identifies testing, teal monitoring, and amber curation, using the same
colors as the [DeepEval](../deepeval/README.md) and
[Divination](../divination/README.md) cases. The top row and the quoted phrases
are Braintrust's; the bands, the bottom row, and the CD4AI edge labels are ours.
See the [original page screenshot and provenance](assets/README.md).*

The five stages map to CD4AI as follows:

| Braintrust stage | Documented description | CD4AI interpretation |
| --- | --- | --- |
| Instrument | *"Capture traces from your application"* | Monitoring: collecting interactions. |
| Observe | *"Find issues and trends in your data"* | Monitoring: identifying candidate failures through filters, user feedback, Topics, and Patterns. |
| Annotate | *"Review and improve with human feedback"* | Curation: human review of selected traces and promotion to datasets. |
| Evaluate | *"Test and validate improvements"* | Testing: experiments on datasets, run in CI/CD. |
| Deploy | *"Ship changes and monitor impact"* | The transition from an approved change back to monitoring. |

Two documented details do not fall neatly into one stage and are worth
stating. Braintrust lists *"Score production traces continuously with online
scoring"* under **Evaluate**, because it uses the same scorers as offline
experiments; CD4AI reads online scoring as a monitoring signal, since it runs on
deployed traffic and raises suspicions rather than gating a release. Likewise,
*"Monitor production with dashboards and alerts"* appears under **Deploy**. The
figure marks the first of these explicitly.

## The same loop, as presented to the public

The Braintrust homepage presents a shorter version of the cycle.

![Braintrust homepage section: "Agents fail differently than normal software. You need active observability to monitor and fix them." with a three-node loop Observe → Evaluate → Improve.](assets/braintrust-homepage-loop.png)

*Unmodified screenshot of [braintrust.dev](https://www.braintrust.dev/),
supplied by the repository author. See [provenance](assets/README.md).*

This figure is useful in two ways. It confirms the loop: Improve returns to
Observe, and *"Block bad releases before they hit production"* names the
testing gate. But it collapses the workflow to three nodes, and the one that
disappears is **Annotate**. Observe corresponds to monitoring, Evaluate to
testing, and Improve to the fix and redeploy that CD4AI treats as a transition
rather than a stage. Nothing in the public loop represents reviewing an
observed failure and preparing it as a test case.

The contrast supports a point CD4AI makes by naming curation: the step is easy
to leave out of a summary and reappears as soon as the workflow is described
for practitioners. The documentation page is therefore the primary evidence
for this case; the homepage figure is a secondary illustration of the loop.

## How the CD4AI cycle appears

| Stage | Behavior in this workflow | Supporting evidence |
| --- | --- | --- |
| Testing | Experiments run a task over a versioned dataset with scorers. A GitHub Action runs evals on every pull request and posts results; `bt eval` serves other CI systems, and a custom `Reporter` decides the pass/fail exit code. The evaluation page lists *"Automate in CI/CD — Run evals on every pull request to catch regressions"*. | [Evaluate systematically](https://www.braintrust.dev/docs/evaluate), [Run in CI/CD](https://www.braintrust.dev/docs/evaluate/run-in-ci) |
| Monitoring | Online scoring *"evaluates production traces automatically as they're logged"*; each automation rule sets a scope, a filter, and a sampling rate. User feedback is captured from production and logs can be filtered by it (e.g. `metadata.thumbs_up = false`). Topics and Patterns cluster recurring problems. | [Score production traces](https://www.braintrust.dev/docs/platform/logs/score), [Create datasets → Curate from user feedback](https://www.braintrust.dev/docs/annotate/datasets/create) |
| Curation | Human review scores (categorical, continuous, or free-form) are recorded row by row; a free-form score can write corrections to `expected.<path>`. Selected traces are added to a dataset, where the span's `input` becomes the row's `input` and its `output` *"typically becomes the row's `expected` value"*; an `origin` field links the row back to its source span. | [Set up human review](https://www.braintrust.dev/docs/guides/human-review), [Create datasets → Promote traces from logs](https://www.braintrust.dev/docs/annotate/datasets/create) |

The connections between stages are documented, not only implied. The
evaluation page describes a cycle whose last step is *"Feed back — Pull
interesting production traces into datasets to improve offline test coverage"*,
and describes online scoring as a way to *"surface real user interactions that
become new test cases."* The human review page lists *"Curate production logs
into evaluation datasets"* as a purpose and *"Run evaluations with
human-reviewed datasets"* as a next step. Together these state the
monitoring → curation → testing path in the product's own terms.

## A concrete interaction through the cycle

No production interaction from a Braintrust user is available to us. The
following path is **illustrative**, assembled from the documented steps; each
step names the page that describes it.

1. **Observation.** A deployed request is traced. An online scoring rule with a
   filter and a sampling rate scores it asynchronously, and the user gives
   negative feedback. A reviewer filters logs with `metadata.thumbs_up = false`
   and finds the trace ([Score production traces](https://www.braintrust.dev/docs/platform/logs/score),
   [Curate from user feedback](https://www.braintrust.dev/docs/annotate/datasets/create)).
2. **Review.** On the Review page, the reviewer records a categorical verdict and
   a free-form correction configured to write to `expected.answer`
   ([Set up human review](https://www.braintrust.dev/docs/guides/human-review)).
3. **Regression case.** The reviewer selects the trace and chooses **Add to
   dataset**. Because the promotion step copies the span's output into
   `expected`, a defective answer must be corrected here; the `origin` field
   keeps the link to the source span
   ([Promote traces from logs](https://www.braintrust.dev/docs/annotate/datasets/create)).
4. **Validation of a subsequent change.** A pull request that changes the
   prompt triggers the `braintrustdata/eval-action`, which runs the experiment on
   the dataset, now including the new row, and posts the scores to the pull
   request ([Run in CI/CD](https://www.braintrust.dev/docs/evaluate/run-in-ci)).

The documentation covers each step; it does not report a team having run this
specific sequence, and this review did not execute it.

## Implementation choices

These are Braintrust's choices, not requirements of CD4AI:

- **Signals.** Online scoring uses the same scorers as offline experiments, run
  asynchronously with a sampling rate; user feedback and Topics/Patterns
  clustering are additional signals. Review can be assigned across a team.
- **Curation product.** Human review is a first-class feature with configurable
  score types, conditional visibility, and blind reviews. The documentation
  notes that human review scores are *"only available on Pro and Enterprise
  plans"*, so the curation stage as described depends on the commercial tier.
- **Regression case shape.** A dataset row is `input`, `expected`, `metadata`,
  and `tags`. Rows can copy span data or reference a trace; datasets are
  versioned, and an experiment can pin a version.
- **Acceptance policy.** The GitHub Action posts scores as a comment; a
  `Reporter` returning `false` makes `bt eval` exit non-zero. Whether a score
  gates a merge is left to the team, consistent with CD4AI's implementation-
  defined acceptance criteria.
- **AI assistance.** The documentation offers Loop, an assistant that can build
  datasets from log patterns or feedback. CD4AI allows curation by a person, an
  AI evaluator, or both.

## Limitations and lessons

- The case demonstrates a **documented** workflow with an explicitly named
  curation stage and documented links in both directions. It does not measure
  outcomes; the expected benefit (a regression suite grown from production) is
  the product's claim and CD4AI's intended consequence, not a result observed
  here.
- Promoting a trace copies its output into `expected`. For a confirmed defect,
  the reviewer's correction is what turns the trace into a regression case; the
  promotion step alone would enshrine the wrong answer. This supports CD4AI's
  point that curation must record expected behavior, not only select
  interactions.
- Braintrust groups online scoring with evaluation rather than with
  observation. CD4AI separates the two by their role (gating a release versus
  raising a suspicion). The figure and the mapping table state where the
  documented layout and the pattern disagree.
- Evidence is a vendor's documentation of its own product, with a
  Pro/Enterprise dependency for human review. Statements about how teams use
  the workflow would need user reports or an executed deployment.

## References

- [Braintrust workflow](https://www.braintrust.dev/docs/workflow): the five stages
  and the closing feedback loop.
- [Evaluate systematically](https://www.braintrust.dev/docs/evaluate): the
  evaluation cycle, including *"Automate in CI/CD"* and *"Feed back"*.
- [Run in CI/CD](https://www.braintrust.dev/docs/evaluate/run-in-ci): GitHub
  Action, `bt eval`, and reporters.
- [Score production traces](https://www.braintrust.dev/docs/platform/logs/score):
  online scoring rules, scopes, filters, and sampling rate.
- [Set up human review](https://www.braintrust.dev/docs/guides/human-review):
  review score types, writing to `expected`, plan requirement.
- [Datasets](https://www.braintrust.dev/docs/guides/datasets) and
  [Create datasets](https://www.braintrust.dev/docs/annotate/datasets/create):
  row structure, promoting traces from logs, curating from user feedback.
- Editorial context, not product documentation:
  [How to turn LLM production failures into regression tests](https://www.braintrust.dev/articles/turn-llm-production-failures-into-regression-tests).
- [Figure provenance](assets/README.md).
