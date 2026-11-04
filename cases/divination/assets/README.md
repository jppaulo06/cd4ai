# Divination figure sources

[The annotated figure](divination-cd4ai-annotated-en.png) adapts screenshots of
Divination's English admin interface:

| Original screenshot | Content |
| --- | --- |
| [Monitoring](divination-monitoring-en.png) | Interactions and candidate signals. |
| [Curation](divination-curation-en.png) | Review of an answer against its retrieved context. |
| [Confirmed defects](divination-defects-en.png) | The defect recorded after submitting the review. |

The captures use synthetic data with Divination's monitoring and review APIs.
The illustrated answer says **10d6**, while its supplied reference says **8d6**.
No model or evaluation suite was run, and no case was added to the evaluation
dataset. The figure's dashed arrow represents the documented manual case-creation
step. Consult the original screenshots for exact interface details.

See the [capture guide](capture/README.md) to reproduce the screenshots.
