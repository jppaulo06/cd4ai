# MLflow figure sources

[The annotated figure](mlflow-cd4ai-annotated.png) combines three screenshots
published in MLflow's documentation:

| Original screenshot | Source |
| --- | --- |
| [Trace selection](mlflow-traces-source.png) | [Review queues](https://mlflow.org/docs/latest/genai/assessments/review-queues/) |
| [Focused review](mlflow-review-source.png) | [Review queues](https://mlflow.org/docs/latest/genai/assessments/review-queues/) |
| [Regression results](mlflow-tests-source.png) | [Regression testing](https://mlflow.org/docs/latest/genai/eval-monitor/regression-testing/) |

The figure adapts the screenshots with CD4AI labels and arrows; consult the
originals for exact interface details. They show separate documentation examples,
not one failure followed through the cycle. The arrow from review to evaluation
summarizes case preparation; submitting feedback does not itself create a test.
