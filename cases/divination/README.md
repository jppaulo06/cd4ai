# Reference implementation: Divination

**Last reviewed:** 2026-12-16

**Evidence basis:** source code, documentation, and live pipeline execution at
Divination commit `24db217` (`24db2173a11229de4b6c44cfa5b1cb3ca56bd38d`).
The local English screenshots under `assets/` were captured earlier against
base commit `44e6194` using the [English admin changes](assets/capture/admin-english.patch)
and synthetic demonstration data; their provenance is preserved in
[assets/capture/README.md](assets/capture/README.md).

Key sources: [versioned source index](assets/sources/README.md).

## Context

Divination is a conversational assistant for Dungeons & Dragons spellcasting
questions originally developed by Luiz Carlos Costa da Silva using
retrieval-augmented generation (RAG). This work extended Divination with
decoupled monitoring, five offline candidate detectors, stratified human
curation, single-turn and multi-turn DeepEval suites over 25 curated cases, a
versioned multi-attempt reference baseline, and a pure-Python delivery-policy
runner independent of commercial evaluation platforms.

## Seeing the cycle in Divination

![Divination through CD4AI: monitoring collects interaction signals, curation compares an answer claiming 10d6 with a reference stating 8d6, and a manual return path adds evaluation cases to evaluation.](assets/divination-cd4ai-annotated-en.png)

*Annotated adaptation of earlier local screenshots (base commit `44e6194`):
blue identifies evaluation, teal monitoring, and amber curation, using the same
colors as the [DeepEval case](../deepeval/README.md). The screenshots use
synthetic demonstration data, and the dashed arrow represents manual promotion
of confirmed defects into the evaluation dataset.*

Original screenshots: [Monitoring](assets/divination-monitoring-en.png),
[Curation](assets/divination-curation-en.png), and
[Confirmed defects](assets/divination-defects-en.png). The review compares an
answer claiming **10d6** with a reference stating **8d6** and records the defect
through Divination's review API. See the
[capture guide](assets/capture/README.md) to reproduce the screenshots.

## How the CD4AI cycle appears

| Stage | Behavior in Divination (`24db217`) | Supporting evidence |
| --- | --- | --- |
| Evaluation | Single-turn PR suite and weekly multi-turn suite over 25 goldens in `.dataset.json`, backed by a committed multi-attempt baseline (`baselines/single-turn.json`) and a two-stage Fisher exact delivery policy (`policy.json`). | [Evaluation guide](implementation/backend/tests/evals/README.md), [CI guide](implementation/docs/ci.md), [CI runner](implementation/scripts/ci.py), [policy engine](implementation/scripts/eval_policy.py) |
| Monitoring | Hexagonal ports (`InteractionSink`, `SignalDetector`) write every turn synchronously to PostgreSQL (with SQLite fallback) across 5 relational tables, stamping active prompt hash, model, and corpus version. Five deterministic detectors run in background tasks at zero LLM cost; negative user feedback writes a signal atomically. | [Monitoring guide](implementation/backend/MONITORING.md), [Interaction storage](implementation/backend/src/project/adapters/monitoring/SqlInteractionSink.py), [detector runner](implementation/backend/src/project/adapters/monitoring/DetectorRunner.py) |
| Curation | Vue `/admin` views (`Monitoring` aggregate dashboard, `Sampling` review queue, `Defects` grouped failures) backed by `CurationStore`, which builds a stratified 50/50 queue (flagged and unflagged), records `defect`/`noise` verdicts, and exposes precision and weighted recall via the curation API. Promotion from confirmed defects to `.dataset.json` remains manual. | [Curation storage](implementation/backend/src/project/adapters/monitoring/CurationStore.py), [curation API](implementation/backend/src/project/adapters/routers/CurationRouter.py), [Sampling view](implementation/frontend/src/views/CurationView.vue) |

Sampling, offline detectors, and the review UI are implementation choices.
CD4AI defines the stage responsibilities and feedback loop while leaving
concrete mechanisms as options.

## Result interpretation and delivery decisions

At revision `24db217`, pull-request evaluation (`make eval-ci`) is governed by
[policy.json](implementation/backend/tests/evals/policy.json)
(`baseline_attempts: 20`, `confirmation_attempts: 5`, `regression_below: 0.01`,
`change_below: 0.05`) and the committed 25-case reference in
[baselines/single-turn.json](implementation/backend/tests/evals/baselines/single-turn.json):

1. **Initial pass & retries:** every case runs once; incomplete attempts (for
   example, judge errors or API rate limits) are retried up to three rounds
   after a 60-second pause by [scripts/ci.py](implementation/scripts/ci.py).
2. **Two-stage suspect confirmation:** a failing case becomes a *suspect* only
   if its committed reference pass rate is high enough that failing all six
   pooled attempts (`1 + 5`) could yield $p < 0.01$ under a one-sided Fisher
   exact test implemented in pure Python (`math.comb`) in
   [scripts/eval_policy.py](implementation/scripts/eval_policy.py). Each suspect
   receives five confirmation attempts, and the pooled six attempts are tested
   against the reference.
3. **Delivery decision:** the policy blocks if and only if any case receives
   `regression` ($p < 0.01$), `no_reference`, or `incomplete`. Chronic failing
   cases remain in the suite and are reported as `consistent` without wasting
   confirmation calls or blocking unrelated pull requests.

Rebuilding the baseline (`make eval-baseline [CASE=<name>]`) is explicit and
version-controlled, using `change_below: 0.05` to highlight cases that improved
or worsened relative to the prior committed reference. GitHub Actions
([ci.yml](implementation/.github/workflows/ci.yml),
[conversational-eval.yml](implementation/.github/workflows/conversational-eval.yml))
and `.githooks/pre-push` act as thin adapters over the same portable scripts.

## Verification and observed findings (`24db217`)

- **Offline checks (`make check`):** Ruff lint clean and **215 deterministic
  tests** passing across monitoring, curation, result recording, CI runner, and
  policy logic.
- **25-case reference distribution:** 24 cases recorded on 2026-11-23 and the
  25th (`revivify-vs-raise-dead`) added on 2026-12-15 (`20`–`31` attempts per
  case). Nine cases pass 100%, seven pass between 64% and 96.4% (16 total able
  to trigger a hard block at `0/6`, $p < 0.01$), and nine pass at most 55% (4
  chronic limitations at `0/28`–`1/22`, 3 low-reliability cases at 16%–25%, and
  2 intermediate cases at `11/26` and `11/20`).
- **Rate-limit resilience (2026-12-15):** generating the 25th baseline
  (`revivify-vs-raise-dead`) hit `RateLimitError` on `46/58` attempts at
  `EVAL_WORKERS=2` (and the runner refused to save an incomplete baseline), then
  completed `19/20` + `1/1` retry at `EVAL_WORKERS=1` (`11/20`).
- **Live pull-request run (`EVAL_WORKERS=1 make eval-ci`, 2026-12-15):**
  completed in 8 min 26 s with zero rate-limit errors across 30 total attempts
  (`25` initial + `5` confirmation). Twenty-four cases matched their reference
  (keeping all nine low-reliability cases non-blocking); `counterspell-mechanics`
  (reference `17/20` recorded on 2026-11-23) failed `0/6` ($p = 0.0004$) despite
  zero edits to prompts, code, or spell corpus, producing
  `Decision: BLOCK (1 regression)`. In five of the six attempts, the assistant
  refused to answer citing missing spell context—staying faithful to the
  retrieved text without inventing false details, yet failing rules correctness
  and scoring zero on answer relevancy (illustrating silent external retrieval
  or hosted-model drift).
- **Known limits:** Fisher power floor requires reference pass rates $\ge 13/20$
  ($p = 0.0075$ at `0/6`) at the 20-attempt baseline minimum ($n_{\text{ref}} = 20$)
  to hard-block at $\alpha = 0.01$ (larger baselines allow slightly lower ratios
  such as `16/25`), and Stage-1 single-attempt screening ($n_1 = 1$) lets a
  degraded case with pass rate $q$ escape confirmation on a fraction $q$ of pull
  requests; dataset promotion and baseline rebuilds are manual; monitoring uses
  synthetic traffic (`generate_traffic.py`, 59 questions across 53 threads);
  `/admin` is unauthenticated; and repository branch protection enforcement was
  not verified on live production deploys.

## Run the implementation

Divination is included in `implementation/` as a Git submodule. From this
repository's root:

```sh
git submodule update --init --recursive
cd cases/divination/implementation
```

Follow the [application setup guide](implementation/README.md), the
[monitoring and curation guide](implementation/backend/MONITORING.md), or the
[portable CI guide](implementation/docs/ci.md) to run checks locally.
