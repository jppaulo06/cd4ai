# Divination figures

These figures illustrate the CD4AI responsibilities in Divination at commit
`44e6194`. They were created on 2026-09-20.

| File | Content |
| --- | --- |
| [divination-monitoring.png](divination-monitoring.png) | Original browser screenshot of `/admin/monitoring`, before the illustrated review. |
| [divination-curation.png](divination-curation.png) | Original browser screenshot of `/admin/curation/sampling`, with retrieved context expanded and a rationale entered. |
| [divination-defects.png](divination-defects.png) | Original browser screenshot of `/admin/curation/defects`, after confirming that answer as defective. |
| [divination-cd4ai-annotated.png](divination-cd4ai-annotated.png) | AI-assisted annotated adaptation of the first two screenshots, with the documented manual return to testing. |

## Capture conditions

The unchanged Vue frontend ran locally against a temporary FastAPI application
mounting Divination's actual `MonitoringRouter` and `CurationRouter`. Its actual
`SqlInteractionSink`, `DetectorRunner`, `CandidateQuery`, and `CurationStore`
operated on an isolated, in-memory SQLite database. The chat/RAG server and model
providers were not started. No application files or existing databases were
modified.

The database contained 12 hand-authored fixture interactions, each marked
`source="synthetic"`, `model="demo-fixture"`, `template_name="demo"`, and
`corpus_version="demo-v1"`. Answers, retrieval scores, latencies, feedback, and
initial review records were demonstration inputs. Detector signals were computed
by the implementation from those inputs. These numbers do not measure model
performance or production traffic.

The illustrated answer deliberately says `10d6` while its supplied reference says
`8d6`. The sample came from the real sampling API and was reordered in the
browser's saved sample to present that interaction first. The screenshot captures
the expanded context and entered rationale. The subsequent **Aceitar** action
submitted a review through the real API; the final screenshot shows its resulting
defect record. Another seeded defect illustrates an interaction without detector
signals. No case was promoted to the evaluation dataset.

Screenshots were captured with Playwright and Chromium at a 1440 × 1080 viewport.
The monitoring image captures the viewport; the other two capture the full page.
The three original PNGs are unedited browser captures. Temporary servers were
stopped after capture.

## Annotation and interpretation

The built-in `image_gen` tool combined the monitoring and sampling screenshots in
image-edit mode. Its exact instructions are saved in
[the edit prompt](divination-cd4ai-annotated.prompt.txt). The result is an adapted
rendering, not a pixel-preserving overlay; consult the original screenshots for
exact interface text and values. The figure was visually checked against them
for the illustrated discrepancy, stage labels, and arrow directions.

Blue **testing**, teal **monitoring**, and amber **curation** match the
[DeepEval figure](../../deepeval/assets/README.md). The added CD4AI framing belongs
to this case study. Sampling, heuristic signals, human review, and command names
are Divination implementation choices, not additional pattern requirements.

The testing card depicts the workflow in the
[evaluation guide](../implementation/backend/tests/evals/README.md#adding-a-regression-case-manually).
Its `tests/evals/.dataset.json` path is relative to Divination's `backend/`;
`make eval` and `make eval-conversations` run from the implementation root.
The dashed arrow explicitly represents manual case creation. No evaluation suite
was run for these figures, and the return arrow does not establish an automated
deployment or a verified fix.
