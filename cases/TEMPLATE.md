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
| Testing | <what is evaluated and how results affect delivery> | <reference> |
| Monitoring | <what is observed and how interactions are selected> | <reference> |
| Curation | <how candidates are reviewed and become regression cases> | <reference> |

Explain the connections between stages. Distinguish implemented behavior from
available tooling, proposed steps, and your interpretation through CD4AI. Do not
attribute explicit adoption of the pattern without supporting evidence.

## A concrete interaction through the cycle

Follow a shareable interaction from observation through review, creation of a
regression case, and evaluation of a subsequent change. Link to evidence where
available. If the available material only demonstrates part of that path, identify
where it ends. Label illustrative scenarios as such.

## Implementation choices

Describe the choices that help explain this case: for example, human sampling,
AI-assisted review, evaluation criteria, or the cadence of each stage. These are
decisions of this implementation, not additional requirements of CD4AI.

## Limitations and lessons

Explain what the case demonstrates, what remains unverified or incomplete, and
what it suggests for refining or applying the pattern. Separate measured outcomes
from expected benefits.

## References

Link to the documentation, articles, source files, or shareable evidence supporting
the analysis. Prefer versioned links when available. For closed-source cases,
describe the accessible evidence and its scope.

Archive the key external pages in `assets/sources/` as dated PDFs. Keep an index
with the original URL, capture date, relevant evidence, and any selected tabs or
other capture limits. Preserve older snapshots when updating a source. For sources
already retained in a submodule, record the commit and file paths instead.

If an executable example is available, link to its setup guide here.
