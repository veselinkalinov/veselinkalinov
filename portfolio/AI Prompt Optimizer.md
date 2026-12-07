# AI Prompt Optimizer · Reviewing a draft against its inputs

AI Prompt Optimizer is a private Python project in development. It explores how to preserve requirements when rewriting a prompt, retrieve relevant guidance and verify the information carried into the proposed output.

## What I worked on

I directed development with Codex and reviewed the decisions that govern how the backend handles sources and draft outputs. The backend supports Markdown ingestion and hybrid retrieval with PostgreSQL full-text search and pgvector. In an offline fixture workflow, the review stage checks that the draft belongs to the expected source and assembly, and validates requirement coverage and citation accounting.

## How I checked it

A targeted local run passed 115 tests across output admission and review. The tests use fixtures to check validation, decision rules and privacy handling. Live model evaluation and production operation are pending.

A case I can walk through is a draft that looks plausible but cites an ID outside the selected source set. Another is a review result that would expose private draft text through serialization. Both make the boundary between validation and model judgment concrete.

## Demo

Run the [synthetic workflow demo](README.md) and follow the citation rejection. It uses fictional source IDs and an illustrative validator.
