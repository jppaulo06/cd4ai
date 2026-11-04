# Case study: DeepEval + Confident AI

**Last reviewed:** 2026-10-31

**Evidence basis:** official documentation and selected files from DeepEval's
public `main` branch in the original September 20 review. The October 31
reassessment uses the retained September 21 documentation snapshots; it does not
claim a fresh inspection of the upstream implementation. This is an analysis of a
documented workflow and its supporting tools. No application or platform account
was used to execute the cycle during this review. Upstream links are mutable.

Key sources: [dated PDF snapshots](assets/sources/README.md).

## Context

DeepEval is an open-source framework for evaluating LLM applications. It supports
local evaluations and integrates with Confident AI, a separate platform for
observability, evaluation reports, and collaborative dataset management. Either
can be used independently. This case examines their combined workflow, as
described in the [official FAQ](https://deepeval.com/docs/faq).

The connection to CD4AI is particularly clear in the
[multi-turn evaluation guide](https://deepeval.com/guides/guides-multi-turn-evaluation#feed-production-data-back-to-development)
([PDF](assets/sources/multi-turn-evaluation-2026-09-21.pdf)):
it recommends turning failing production conversations into conversational
goldens and adding them to the development dataset. This analysis maps that
documented feedback loop to CD4AI; it does not imply that the maintainers use the
CD4AI name.

## Reading the development–production loop through CD4AI

The [AI agent evaluation guide](https://deepeval.com/guides/guides-ai-agent-evaluation)
organizes evaluation around development, CI/CD, and production monitoring. The
[multi-turn workflow](https://deepeval.com/guides/guides-multi-turn-evaluation#workflows-for-multi-turn-evals)
also explicitly connects production failures back to development datasets.

The workflow screenshot supplied for this study shows two environments and two
feedback paths. The annotated adaptation below highlights the CD4AI stages:

![CD4AI mapping of the DeepEval workflow: evaluation in the development panel, monitoring in the production panel, and curation along the return path from production to evaluation datasets.](assets/deepeval-cd4ai-annotated.png)

*Annotated adaptation of the supplied screenshot, corresponding to DeepEval's
[multi-turn evaluation workflow](https://deepeval.com/guides/guides-multi-turn-evaluation#workflows-for-multi-turn-evals).
The CD4AI labels are our interpretation; curation is implicit in the return path.
See the [original screenshot](assets/deepeval-workflow-original.jpg) and
[image provenance](assets/README.md).*

Its labels map to CD4AI as follows:

| Workflow element | CD4AI interpretation |
| --- | --- |
| Define Scenarios → Simulate Conversations → Run Multi-Turn Metrics → Analyze Results | Evaluation: exercise retained scenarios and inspect evaluation results. |
| Live Conversations → Async Evaluations → Monitor Trends | Monitoring: observe deployed behavior and look for problems. |
| Feed back to datasets | The connection where curation selects useful interactions and prepares new evaluation cases. |

The local **Iterate** path improves the development benchmark. The path from
production back to datasets adds cases discovered during use. The second path is
the key correspondence with CD4AI.

The DeepEval workflow groups activities into development and production. CD4AI
makes curation explicit in the transition from observed failures to reusable evaluation
cases. The tools and techniques in this workflow are examples of how to implement
these stages, not requirements of the pattern. CD4AI describes the responsibilities
of the three stages and their feedback loop; each implementation chooses how to
carry them out.

## How the CD4AI cycle appears

| Stage | Behavior in this workflow | Supporting evidence |
| --- | --- | --- |
| Evaluation | DeepEval evaluates application behavior against datasets and metrics, with assertions that can run in CI. | [Unit testing in CI/CD](https://deepeval.com/docs/evaluation-unit-testing-in-ci-cd) |
| Monitoring | Instrumentation captures executions; Confident AI evaluates incoming data using configured metrics and sampling rules. | [Tracing](https://www.confident-ai.com/docs/llm-tracing/quickstart), [online evaluations](https://www.confident-ai.com/docs/llm-tracing/online-evals) |
| Curation | Reviewers inspect selected interactions and record expected behavior. Dataset tools prepare cases for future evaluations. | [Annotation queues](https://www.confident-ai.com/docs/human-in-the-loop/annotation-queues), [dataset management](https://www.confident-ai.com/docs/llm-evaluation/dataset-management/manage-datasets) |

This mapping describes a workflow a team can assemble and operate; installing
DeepEval alone does not establish the complete cycle.


## Result interpretation and delivery decisions

The archived [agent guide](assets/sources/agent-evaluation-2026-09-21.pdf), in
“Evaluating AI agents In CI/CD,” describes metric thresholds and `assert_test`:
failing metrics fail the build. This supports a policy that requires the selected
checks to pass. Enforcing a merge or deployment restriction additionally depends
on the surrounding pipeline configuration.

The [multi-turn guide](assets/sources/multi-turn-evaluation-2026-09-21.pdf), in
“Feed production data back to development,” returns failing conversations to
development datasets. The [dataset guide](assets/sources/dataset-management-2026-09-21.pdf)
provides expected outputs, context, metadata, and review/finalization of goldens.
Finalizing a golden concerns the evaluation data; it does not demonstrate that
the application now satisfies the case.

These sources connect observed failures to subsequent evaluation, but do not
specify how a team retains unresolved failing cases while enforcing CI assertions,
or how its reports separate continuing failures from newly worsened behavior.
A threshold establishes whether a criterion was met; attributing a failure to a
change requires additional historical or comparative evidence. Metadata could
support that process, but the existence of metadata is not evidence of its use.

## Evidence and limits

The case supports a documented production-to-development loop, reviewed dataset
preparation, and an assertion-based CI mechanism. It does not establish a complete
known-issue lifecycle or an observed deployment decision. The review leaves those
responsibilities unverified rather than assuming the tools cannot support them.
The supplied workflow image uses the earlier testing terminology; its return
path is interpreted here as preparing evaluation cases, including cases whose
expected behavior may not yet be achieved.
