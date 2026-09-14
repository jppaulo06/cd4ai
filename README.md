# Capstone project

This repository explains and shows examples of the usage of the pattern CD4AI, thought
to be useful for AI-enabled systems that want to iterate fast through the development of
agents by taking advantage of evals.

# CD4AI

The pattern is designed to help Continuous Integration.
It is based on 3 simple parts:

- evaluation
- monitoring
- curation

We can operate these parts with the following steps: 

1. On the evaluation part, we run the evals over the LLMs in our system.
2. On monitoring, we get the data.
3. On curation, we evaluate selected data and gather the failing runs.
4. Finally, we build more evals with that problems we got from curation.

With that, we have the following loop



