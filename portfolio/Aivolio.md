# Aivolio · Editorial workflow for a Bulgarian AI publication

Aivolio is a pre-launch site for finding AI tools, comparing models and reading Bulgarian AI news and guides. The first release is still in preparation.

## What I worked on

I designed the Codex setup and orchestrated work with Codex. I defined scoped roles for work such as editorial research, implementation and release review, and used a project wiki to connect those roles to architecture decisions, source evidence and the current milestone. I set up lifecycle hooks to recover context after a resumed session and flag certain local publishing risks. Editorial approval remains a human decision.

## How I checked it

A local Node.js suite passed 11 tests for the hooks. It checks that resume guidance comes back with the right context, that the output scan detects private fixture paths, and that unsupported cases are reported as unverified. Those tests exercise hook code. Actual delivery depends on the client and project trust, and the checks cover specific local paths and events.

The most useful discussion is an approval that becomes stale after the source material changes. A reviewer has to verify the updated material before that revised package can advance.

## Demo

Run the [synthetic workflow demo](README.md) to see how approval binds to a specific set of inputs. The example uses fictional editorial content.
