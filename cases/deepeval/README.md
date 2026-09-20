# Case study: DeepEval + Confident AI

**Last reviewed:** 2026-09-20

**Evidence basis:** official documentation and selected files from DeepEval's
public `main` branch, accessed on the review date. This is an analysis of a
documented workflow and its supporting tools. No application or platform account
was used to execute the cycle during this review. Upstream links are mutable.

## Context

DeepEval is an open-source framework for evaluating LLM applications. It supports
local evaluations and integrates with Confident AI, a separate platform for
observability, evaluation reports, and collaborative dataset management. Either
can be used independently. This case examines their combined workflow, as
described in the [official FAQ](https://deepeval.com/docs/faq).

The connection to CD4AI is particularly clear in the
[multi-turn evaluation guide](https://deepeval.com/guides/guides-multi-turn-evaluation#feed-production-data-back-to-development):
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

![CD4AI mapping of the DeepEval workflow: testing in the development panel, monitoring in the production panel, and curation along the return path from production to evaluation datasets.](assets/deepeval-cd4ai-annotated.png)

*Annotated adaptation of the supplied screenshot, corresponding to DeepEval's
[multi-turn evaluation workflow](https://deepeval.com/guides/guides-multi-turn-evaluation#workflows-for-multi-turn-evals).
The CD4AI labels are our interpretation; curation is implicit in the return path.
See the [original screenshot](assets/deepeval-workflow-original.jpg) and
[image provenance](assets/README.md).*

Its labels map to CD4AI as follows:

| Workflow element | CD4AI interpretation |
| --- | --- |
| Define Scenarios → Simulate Conversations → Run Multi-Turn Metrics → Analyze Results | Testing: exercise retained scenarios and inspect evaluation results. |
| Live Conversations → Async Evaluations → Monitor Trends | Monitoring: observe deployed behavior and look for problems. |
| Feed back to datasets | The connection where curation selects useful interactions and prepares new regression cases. |

The local **Iterate** path improves the development benchmark. The path from
production back to datasets adds cases discovered during use. The second path is
the key correspondence with CD4AI.

The DeepEval workflow groups activities into development and production. CD4AI
makes curation explicit in the transition from observed failures to new regression
tests. The tools and techniques described below are examples of how to implement
these stages, not requirements of the pattern. CD4AI describes the responsibilities
of the three stages and their feedback loop; each implementation chooses how to
carry them out.

## How the CD4AI cycle appears

| Stage | Behavior in this workflow | Supporting evidence |
| --- | --- | --- |
| Testing | DeepEval evaluates application behavior against datasets and metrics, with assertions that can run in CI. | [Unit testing in CI/CD](https://deepeval.com/docs/evaluation-unit-testing-in-ci-cd) |
| Monitoring | Instrumentation captures executions; Confident AI evaluates incoming data using configured metrics and sampling rules. | [Tracing](https://www.confident-ai.com/docs/llm-tracing/quickstart), [online evaluations](https://www.confident-ai.com/docs/llm-tracing/online-evals) |
| Curation | Reviewers inspect selected interactions and record expected behavior. Dataset tools prepare cases for future evaluations. | [Annotation queues](https://www.confident-ai.com/docs/human-in-the-loop/annotation-queues), [dataset management](https://www.confident-ai.com/docs/llm-evaluation/dataset-management/manage-datasets) |

### Testing: run the application against retained cases

A `Golden` describes an evaluation input and optional expectations; a
`ConversationalGolden` describes a conversational scenario. At evaluation time,
the application produces fresh outputs, which form the test cases to score.
This distinction matters for regression testing: evaluating a historical answer
again does not check the behavior of a changed application. See the
[dataset guide](https://deepeval.com/docs/evaluation-datasets).

DeepEval's `assert_test()` connects metric results to test assertions, while
`deepeval test run` provides the pytest-based CLI for CI. The team chooses its
metrics and acceptance policy. The
[CI guide](https://deepeval.com/docs/evaluation-unit-testing-in-ci-cd)
documents both single-turn and conversational tests.

### Monitoring: collect executions and identify candidates

The platform distinguishes a **trace** (an execution), a **span** (an internal
step), and a **thread** (a conversation). Its current tracing quickstart uses
`confident-trace`, an OpenTelemetry-based SDK. This is another component of the
ecosystem, separate from the DeepEval evaluation package. See the
[tracing quickstart](https://www.confident-ai.com/docs/llm-tracing/quickstart).

Online evaluations run on Confident AI. For traces and spans, the documented path
uses metrics that do not require reference answers. Collections can be selected
on the instrumentation or through platform rules with filters and sample rates.
These checks provide information for selecting interactions for review. See
[online evaluations](https://www.confident-ai.com/docs/llm-tracing/online-evals).

### Curation: review interactions and prepare regression cases

Annotation queues organize human review of traces, spans, or threads. Reviewers
can record ratings, explanations, and expected outputs or conversational outcomes.
Queue ingestion can filter incoming data and sample matching interactions. See
[annotation queues](https://www.confident-ai.com/docs/human-in-the-loop/annotation-queues).

There is also a documented return path into datasets: ingestion tasks convert
matching production traces, spans, or threads into goldens. Queue ingestion and
dataset ingestion are separate configurable workflows. Copying an interaction
into a dataset does not by itself establish that its expected behavior has been
reviewed. See [trace workflows](https://www.confident-ai.com/docs/llm-tracing/workflows).

Dataset editors can assign goldens for review and finalize approved cases.
DeepEval then pulls datasets back into evaluation code; its `pull()` method
defaults to finalized cases. These mechanisms support a handoff from curation to
testing, with the team responsible for configuring and operating that handoff.
See [dataset management](https://www.confident-ai.com/docs/llm-evaluation/dataset-management/manage-datasets)
and the [dataset implementation](https://github.com/confident-ai/deepeval/blob/main/deepeval/dataset/dataset.py).

```mermaid
flowchart LR
    T["DeepEval: regression evaluations"] -->|Approved release| A["Deployed application"]
    A -->|Instrumented interactions| M["Confident AI: monitoring"]
    M -->|Selected interactions| C["Review and dataset preparation"]
    C -->|Reviewed goldens| D["Evaluation dataset"]
    D -->|Fresh application executions| T
```

The diagram is a CD4AI interpretation of the documented capabilities. It describes
a workflow a team can assemble, rather than a default configuration enabled by
installing the framework.

## An illustrative interaction through the cycle

The following scenario is constructed for this case study, not a reported
production incident or an executed experiment.

1. A support assistant says a subscription was canceled, although it did not
   perform the cancellation.
2. Instrumentation records the conversation and tool activity. A monitoring
   result or a review sample selects the interaction for inspection.
3. A reviewer confirms the mismatch and describes the expected outcome: perform
   the cancellation through the appropriate tool before claiming success, or
   explain why it could not be completed.
4. The team prepares and reviews a conversational golden encoding that scenario
   and outcome, then finalizes it in the regression dataset.
5. After changing the application, the team runs a new conversation against the
   retained scenario and evaluates whether the expected outcome is achieved.
6. Subsequent changes continue to exercise the case in the evaluation pipeline.

This walkthrough combines the documented
[review process](https://www.confident-ai.com/docs/human-in-the-loop/annotation-queues),
[golden finalization](https://www.confident-ai.com/docs/llm-evaluation/dataset-management/manage-datasets),
and [conversational regression workflow](https://deepeval.com/guides/guides-multi-turn-evaluation).
The particular selection rule, review decision, and evaluation criterion are
choices for this illustrative application.

## Implementation choices and lessons

- **Separate discovery from judgment.** Online scores and sampled interactions
  provide candidates; review establishes what should become a regression case.
  This is the CD4AI interpretation of the monitoring and annotation capabilities.
- **Retain scenarios and regenerate behavior.** Goldens let a team preserve a
  case while obtaining fresh outputs from each application version, as described
  in the [dataset guide](https://deepeval.com/docs/evaluation-datasets).
- **Refine evaluation criteria from review.** Confident AI also documents an
  LLM-assisted error analysis process that groups annotation feedback into failure
  modes and proposes metrics to create or update. This illustrates how curation
  can inform what to measure as well as which cases to retain. See
  [error analysis](https://www.confident-ai.com/docs/human-in-the-loop/error-analysis).

## Scope and limitations

The evidence supports a documented workflow covering the three stages and the
return path from production data to evaluation datasets. It does not establish
that every DeepEval user operates this loop, that the workflow prioritizes high
recall by default, or that it has produced measured reliability or delivery gains
in a particular application.

The local framework and the platform have different responsibilities. The
collaborative review and production workflows analyzed here belong to Confident
AI, with access requirements described in their respective guides. DeepEval can
also use local datasets; a team can implement monitoring and curation elsewhere.
The [FAQ](https://deepeval.com/docs/faq) documents this independence.

## Source navigation

For a focused code review, start with these files rather than cloning the entire
repository:

- [Dataset implementation](https://github.com/confident-ai/deepeval/blob/main/deepeval/dataset/dataset.py):
  `push()` and `pull()` show the API boundary with Confident AI, including dataset
  version and finalization parameters.
- [Evaluation entry points](https://github.com/confident-ai/deepeval/blob/main/deepeval/evaluate/evaluate.py):
  `assert_test()` and `evaluate()` show how evaluation results connect to code;
  assertion behavior also depends on options such as flaky-test handling.
- [Multi-turn guide source](https://github.com/confident-ai/deepeval/blob/main/docs/content/guides/guides-multi-turn-evaluation.mdx):
  the project's explanation of production failures feeding development datasets.

These public files support inspection of the SDK and its documentation. Platform
behavior in this case is supported by the linked official guides, not by an audit
of the platform's server implementation.
