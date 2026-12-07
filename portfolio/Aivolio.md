# Aivolio · A release workflow for a Bulgarian AI publication

Aivolio is a pre-launch site for finding AI tools, comparing models and reading Bulgarian AI news and guides. The engineering problem is that an approved entry can become inaccurate before publication. A tool can change its pricing or availability, and a build can contain files that were never meant for readers.

## My role

I designed and orchestrated the Codex setup, with help from Codex on implementation and verification. I organized the repository around project instructions, milestone records, scoped agent roles and an Obsidian project wiki. Research and release review have separate jobs. Research collects and checks sources. Release review checks proposed outputs and points out what would block publication. I approve what advances.

The wiki connects the decisions and status to the underlying code and sources. A returning session can read the relevant decision and check the actual build, with the project status pointing to the next unresolved dependency. The site uses an Astro and TypeScript build with structured content and Pagefind search.

## From editorial input to public output

```mermaid
flowchart LR
    A["Draft and source evidence"] --> B["Evidence review"]
    B --> C["Human approval for exact inputs"]
    C --> D["Local staged build"]
    D --> E["Route, search and output checks"]
    E --> F["Separate release decision"]
```

The local release procedure checks the approved data against recorded digests. It stages a release candidate, runs the normal site build and checks expected routes and search membership. When a handled staging failure occurs, the procedure restores the earlier inputs and build. A change to the material triggers a new review. The Codex hooks add session-recovery guidance and a narrower publishing preflight that flags private paths in supported local commands.

## What was verified

Eleven local tests passed for the hooks. The suite covered resume guidance, private-path detection and reporting unsupported command forms as unverified. Separate staged-build rehearsals checked the route and search boundaries. These checks cover documented local behavior. Hook dispatch depends on the client and project trust, and the workflow has yet to complete its first public release.

## What to try

[Run the synthetic demo](README.md#run-the-examples). An approved fictional article passes. An edit changes its digest and returns `review_required`. The real staging process checks a package of inputs and generated outputs. This short example makes one part of that decision easy to follow without access to the private repository.
