# MLflow figures

The current figure was composed on 2026-09-21 from interface images published
in MLflow's documentation. The downloaded source files below are unmodified.

| Original | Source and role |
| --- | --- |
| [Trace selection](mlflow-traces-source.png) | [Review queues](https://mlflow.org/docs/latest/genai/assessments/review-queues/), [image file](https://mlflow.org/docs/latest/images/assessments/review-queue-assign-to-reviewers.png). Monitoring: inspect stored interactions and select review queues. |
| [Focused review](mlflow-review-source.png) | [Review queues](https://mlflow.org/docs/latest/genai/assessments/review-queues/), [image file](https://mlflow.org/docs/latest/images/assessments/review-queue-focus-mode.png). Curation: read the interaction and record feedback. |
| [Regression results](mlflow-tests-source.png) | [Regression testing](https://mlflow.org/docs/latest/genai/eval-monitor/regression-testing/), [image file](https://mlflow.org/docs/latest/images/mlflow-3/eval-monitor/regression-test-result-table.png). Testing: retained cases with individual assertion results. |

[The annotated figure](mlflow-cd4ai-annotated.png) was created with the built-in
`image_gen` tool in image-edit/compositing mode, using those three files. The
[exact prompt](mlflow-cd4ai-annotated.prompt.txt) records the layout and
constraints. The composition trims blank space and adds the CD4AI labels and
arrows. It was visually checked for the stage mapping, arrow directions,
review controls, and example pass/fail results.

This is an AI-assisted adaptation, not a pixel-preserving overlay. Use the source
images for exact interface text and values. The screenshots show different
examples from the documentation, not successive steps of one observed failure.
The displayed test results belong to MLflow's example, not an evaluation run by
this repository. No server or evaluation was run to produce this figure.

The pictured review form contains a feedback question. The review-queue guide
also documents expectation questions for recording desired behavior. The arrow
to testing summarizes that preparation and the creation of a retained case;
it does not imply that submitting feedback automatically creates a test. The
return arrow expresses the conceptual return to application use. Blue testing,
teal monitoring, and amber curation match the other case studies.

## Earlier material

The [previous diagram](archive/mlflow-cd4ai-annotated.png) and its
[draw.io source](archive/mlflow-cd4ai-annotated.drawio) are retained as an archive.
The draw.io file describes that earlier diagram, not the current image. The
[regression-guide capture](mlflow-regression-testing-original.png) and
[review-queue-guide capture](mlflow-review-queues-original.png) from 2026-09-20
are also retained; neither is an input to the current figure.
