# AI Prompt Optimizer · Retrieval and offline review of draft prompts

AI Prompt Optimizer is a private Python application in development. It explores how a prompt can be improved while retaining the user’s requirements and keeping retrieved guidance traceable to its source.

## My role

I directed development with Codex and reviewed the decisions that govern how the backend handles sources, drafts and private data. I approved the boundary for offline review and use fixture evidence to distinguish checks we can reproduce from behavior that still requires a provider evaluation.

## From source material to a review result

```mermaid
flowchart LR
    A["Markdown sources"] --> B["Chunks with source links"]
    B --> C["Full-text and vector retrieval"]
    C --> D["Prompt assembly with selected guidance"]
    D --> E["Fixture draft admission"]
    E --> F["Offline review and validation"]
    F --> G["Outcome codes and evidence counts"]
```

The Python backend supports Markdown ingestion and hybrid retrieval with PostgreSQL full-text search and pgvector. The offline review coordinator ties fixture output to the source, selected guidance and prompt assembly. It checks linkage before calling a reviewer, then validates the shape of the returned evidence, including requirement coverage, citation accounting and source spans.

The reviewer needs access to private input to do its job. A review outside the private boundary returns an outcome and evidence metadata. One failure found during local review was that dictionary conversion could expose draft text even when the ordinary serialized output was redacted. A regression test verifies the nested draft stays redacted after the fix.

## What was verified

A focused local run passed 115 tests across output admission and review. Those tests cover the fixture contract and privacy behavior. Provider performance, model judgment and live execution require separate evaluation. The project keeps generation and saving readiness false for this fixture workflow.

## What to try

[Run the synthetic demo](README.md#run-the-examples). The citation check accepts an ID in the selected fictional source set and rejects an unknown ID. The example verifies membership. Whether a passage supports a statement is a separate review question, and the public demo uses no provider or private source data.

[Compare retrieval and inspect the negative cases](README.md#compare-retrieval-methods-offline) on a fictional corpus with hand-labeled concepts.
