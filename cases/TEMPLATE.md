# Case study: <project or workflow>

> Copy this file to `cases/<case-name>/README.md`, replace the prompts, and add a link in
> the main README. Adapt or omit sections where appropriate. A case can document
> a complete cycle, selected stages, or tooling that supports an implementation.
> Code availability is optional. Place a local implementation in the case's
> `implementation/` directory, or link to external code and documentation.

**Last reviewed:** <YYYY-MM-DD>

**Evidence basis:** <documentation, source revision, observation, interview, or
shareable internal material; note any limits on what can be verified>

## Context

Describe the system, its users, and the quality problem. Explain the role of AI
and why feedback from actual interactions matters for this case.

## How the CD4AI cycle appears

| Stage | Behavior in this case | Supporting evidence |
| --- | --- | --- |
| Evaluation | <what is evaluated and how results affect delivery> | <reference> |
| Monitoring | <what is observed and how interactions are selected> | <reference> |
| Curation | <how candidates are reviewed and become reusable evaluation cases> | <reference> |

Explain the connections between stages. Distinguish implemented behavior from
available tooling, proposed steps, and your interpretation through CD4AI. Do not
attribute explicit adoption of the pattern without supporting evidence.

## A concrete interaction through the cycle

Follow a shareable interaction from observation through review, creation of an
evaluation case, and evaluation of a subsequent change. Link to evidence where
available. If the available material only demonstrates part of that path, identify
where it ends. Label illustrative scenarios as such.

## Result interpretation and delivery decisions

Explain what evidence distinguishes continuing limitations from new or worsened
behavior. Identify any comparison reference, case history, assessment criteria,
or review process. Do not infer a regression solely from a failing result.

Describe the documented delivery rule: which results block a change, which
remain visible without blocking, and how the decision is enforced. Distinguish
an evaluation command failing from a required merge check or deployment gate.
Do not assume that known issues are optional or that separate datasets are used.

For each claim, identify whether it is documented guidance, an available
capability, inspected implementation, or an observed execution. Record missing
evidence as not documented in the reviewed sources, rather than as absent from
the product. Separate an actual case lifecycle from an illustrative example. Keep
case-specific limitations alongside the claims they qualify. The shared
[scope of the case studies](../README.md#scope-of-the-case-studies) is
stated in the repository README and need not be repeated in each case.

## Implementation choices

Describe the choices that help explain this case: for example, human sampling,
AI-assisted review, evaluation criteria, or the cadence of each stage. These are
decisions of this implementation, not additional requirements of CD4AI.

## References

Link to the documentation, articles, source files, or shareable evidence supporting
the analysis. Prefer versioned links when available. For closed-source cases,
describe the accessible evidence and its scope.

Archive the key external pages in `assets/sources/` as dated PDFs or text/Markdown
exports. Keep an index with the original URL, capture date, relevant evidence,
and any selected tabs or other capture limits. Preserve older snapshots when
updating a source. For sources already retained in a submodule, record the
commit and file paths instead.

If an executable example is available, link to its setup guide here.
