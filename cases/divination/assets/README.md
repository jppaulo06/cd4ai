# Divination figures

The current figures use the English admin interface and English demonstration
content, captured on **2026-09-21 (America/Sao_Paulo)**. The exact UTC timestamp is
in the [capture receipt](capture/capture-receipt.json).

| File | Content |
| --- | --- |
| [Monitoring](divination-monitoring-en.png) | Unedited browser capture before the illustrated review. |
| [Curation](divination-curation-en.png) | Unedited browser capture with retrieved context expanded and an English rationale entered. |
| [Confirmed defects](divination-defects-en.png) | Unedited browser capture after submitting that review through the real API. |
| [CD4AI figure](divination-cd4ai-annotated-en.png) | Annotated adaptation of monitoring and curation, with the documented manual return to testing. |

## Capture conditions

The Vue frontend ran against a temporary FastAPI app mounting Divination's actual
`MonitoringRouter` and `CurationRouter`. Its `SqlInteractionSink`, `DetectorRunner`,
`CandidateQuery`, and `CurationStore` operated on an isolated in-memory SQLite
database. The implementation base is commit `44e6194`; the English frontend
changes are retained in [admin-english.patch](capture/admin-english.patch).

The [demo server](capture/demo_server.py) creates 12 hand-authored interactions,
marked `source="synthetic"`, `model="demo-fixture"`, `template_name="demo"`, and
`corpus_version="demo-en-v1"`. Questions, answers, reference excerpts, scores,
latencies, feedback, and initial reviews are demonstration inputs. The original
detectors compute their signals from those inputs. No chat/RAG server, model
provider, production database, or evaluation suite was used.

The illustrated answer says **10d6**, while its supplied reference says **8d6**.
The capture script draws a real six-item stratified sample containing that
interaction and places it first for presentation. **Confirm defect** submits the
entered rationale through the real review API. The defects screenshot shows the
resulting record alongside a seeded defect with no detector signals. No case was
promoted to the evaluation dataset.

Playwright and Chromium captured a 1440 × 1080 viewport. Curation and defects use
full-page capture after expansion animations finish. The PNGs above are original
browser captures, with no text replacement or image retouching. The script stops
both temporary servers when finished. See [reproduction instructions](capture/README.md).

## Annotation and interpretation

The built-in `image_gen` tool composed the English monitoring and curation
captures using the earlier figure as a layout reference. The exact
[edit prompt](divination-cd4ai-annotated-en.prompt.txt) is retained. This is an
adapted rendering; the original PNGs preserve exact interface text and values.

Blue **testing**, teal **monitoring**, and amber **curation** match the other
cases. The testing card shows documented commands: `tests/evals/.dataset.json`
is relative to `backend/`; `make eval` and `make eval-conversations` run from the
implementation root. The dashed arrow denotes manual case creation, not an
automated promotion or a demonstrated fix.

The earlier Portuguese images and their [original provenance](README-pt-2026-09-20.md)
remain available. The current figure uses new browser captures of the translated
interface, rather than translated text painted over the old screenshots.
