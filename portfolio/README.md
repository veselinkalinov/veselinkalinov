# AI engineering portfolio

Two projects with different engineering problems. Aivolio focuses on how people and agents prepare a release. AI Prompt Optimizer focuses on how a Python application checks draft outputs against their inputs.

| Case study | What you can inspect | Interview walkthrough |
| --- | --- | --- |
| [Aivolio](Aivolio.md) | Repository structure, scoped Codex roles, project knowledge, hooks and review gates | Follow an approved editorial example through a source change and a second approval. |
| [AI Prompt Optimizer](AI%20Prompt%20Optimizer.md) | Markdown ingestion, hybrid retrieval, output review and privacy boundaries | Follow a draft with an unknown citation ID and see what the coordinator can verify offline. |

## Run the examples

From this directory with Python 3.10 or later:

```sh
python demo.py
```

The demonstration runs offline and uses fictional input. It exercises two small rules illustrated in the case studies. The four expected outcomes are:

```text
Reviewed article: approval_matches
Edited article: review_required
Known citation: citations_valid
Unknown citation: citation_outside_source_set
```

The release example hashes sample article text. The citation example checks ID membership in a selected source set. The project repositories and their local tests cover additional inputs and behavior described in the case studies.

For public application code, see the [WC 2026 Match Outcome Predictor](https://github.com/veselinkalinov/wc2026-predictor) and [PromptVault](https://github.com/veselinkalinov/AIEngineeringRoadmap/tree/main/stage-02-python-software-design/CS50P/Final%20Project/promptvault_cs50p_final_project).

## Compare retrieval methods offline

Run `python retrieval_benchmark.py` from this directory. The script compares token overlap with a blend of token overlap and cosine similarity on hand-built concept vectors. The printed rows show expected and returned IDs.

On five answerable fictional queries, lexical retrieval finds the correct first passage in 4 cases and the hybrid scorer in 5. Both abstain on one unrelated query. Adding an alias connects “signoff” to “approval.” The fixtures and aliases were designed together. The example uses no trained embeddings, PostgreSQL, hosted provider or generated answers.

The citation check accepts a selected billing passage even though it does not support a trial-duration claim. An empty set also passes membership. Required evidence needs a separate coverage and support check.
