# DeepEval workflow figures

- `deepeval-workflow-original.jpg`: unmodified screenshot supplied by the repository
  author, originally named `Sem título.jpg`.
- `deepeval-cd4ai-annotated.png`: AI-assisted annotated adaptation created on
  2026-09-20 using the built-in `image_gen` tool. The figure was visually checked
  against the screenshot for node labels and arrow directions. It is an adapted
  rendering, not a pixel-preserving overlay.

The screenshot's workflow corresponds to the
[DeepEval multi-turn evaluation guide](https://deepeval.com/guides/guides-multi-turn-evaluation#workflows-for-multi-turn-evals).
The blue testing, teal monitoring, and amber curation annotations express this
repository's interpretation through CD4AI. They are not labels added by the
DeepEval maintainers. In particular, curation is mapped to the return path from
production into the evaluation dataset, rather than to an original diagram node.

The original is retained for comparison. The exact generation instructions are
recorded in [the edit prompt](deepeval-cd4ai-annotated.prompt.txt).
