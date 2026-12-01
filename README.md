# OKF Explorer

Use knowledge you can inspect with your AI. Open Knowledge Format (OKF) keeps
source-linked notes, records and relationships in a reusable bundle. Explorer
helps you browse that material and check what supports an answer.

**New to OKF Explorer? [Read the beginner guide (HTML, with chapter contents)](https://chris-page-gov.github.io/okf-explorer/docs/beginners/index.html).**

[Open the website](https://chris-page-gov.github.io/okf-explorer/) for examples,
learning guides and a route into Explorer, or use the
[documentation map](docs/index.md) to find a specific task.

## Start here

The [preserved-work reconciliation](docs/reviews/preserved-work-reconciliation-2026-11-30.md)
records the 18-file review and remaining gates.

[Try an existing bundle with AI](docs/onboarding/try-a-bundle.md), then inspect
its evidence and limits. You can use a human browser route if your AI cannot
access page tools, links or files. Explorer does not itself run an AI model.

| Your next task | Guide |
| --- | --- |
| Get oriented | [Start here](docs/onboarding/index.md) |
| Find a relevant collection | [Example catalogue](docs/onboarding/examples.md) |
| Review public roots and walkthrough coverage | [Public OKF walkthrough register](docs/walkthrough-register.md) |
| Find exact web and GitHub bundle routes | [Public bundle access directory](docs/public-bundle-access.md) |
| Connect evidence to your tools | [AI access routes](docs/ai-okf-usage.md) |
| Find an answer, review a subject, work or learn | [Audience journeys](docs/onboarding/audience-journeys.md) |
| Create a small collection | [First bundle: files, commands and expected answers](docs/onboarding/first-bundle.md) |
| Search, select and inspect records | [Use Explorer](docs/use-okf-explorer.md) |
| Compare selected evidence with its source and propose corrections | [Evidence workbench](docs/evidence-workbench.md) |
| Inspect retained evidence with a compatible AI client | [Workbench page tools and shared views](docs/workbench-page-tools.md) |

The catalogue includes the experimental **govuk-webmcp** application as a
submitted, frozen competition candidate. Its introduction lives here; no
changes to that candidate are required. [Watch Chris Page’s AI and WebMCP
demonstration](https://www.youtube.com/watch?v=mPk-vv1LfIU), then follow the
[first exercise](docs/onboarding/try-a-bundle.md#watch-the-webmcp-demonstration).
Bundle status, source review and AI host compatibility are different things.

## Documentation

The reconciler installs [versioned semantic guidance](docs/okf-0.2-yaml-ld-semantic-authoring.md)
for offline use: v1 for core 0.2 and v1 plus v2 for core 0.3. Divergent local
references are refused before contract changes; installation does not migrate
producer content or execute its declared commands.

Use the [central standards register and bundle catalogues](docs/okf-standards.md)
for current and historical OKF specifications and version-specific source pins.

Read the [OKF 0.3 migration guide](docs/okf-0.3-migration.md) to import a directory, share a graph with an AI or assess bundle sources.

The [documentation map](docs/index.md) separates getting started, task guides,
the optional [project studio](docs/project-studio/index.md),
[beginner reference](docs/beginners/index.md), technical contracts and historical
reviews. You can finish with a sourced answer or a private bundle; building an
app and publishing are optional later steps.

To pick up an existing task, [resume a workstream](docs/resume-work.md).

The [architecture and implementation plan](docs/architecture-and-implementation-plan.md)
separates implemented, experimental and proposed capabilities, with prioritised
work, acceptance criteria and a whole-implementation review scope.

[Governed context assembly](docs/context-assembly.md) adds a separate Ask OKF
evidence workflow for bundles that declare a compatible index. It follows
explicit relationships, retains provenance and reports missing context; it
does not run a model or make a domain decision. The
[A–H evaluation method](docs/context-assembly-evaluation.md) separates source,
semantic, retrieval, traversal, assembly, provenance, boundary and answerability
checks from lexical search scores and later model-answer assessment.

[Remote Ask OKF](docs/remote-mcp.md) exposes the same context engine to external
AI clients through a read-only MCP service. The guide separates source coverage,
transport tests, actual ChatGPT invocation and Voice compatibility.

[Retained evidence examples](docs/adr-retained-evidence-examples.md) add an
offline export and small static reader for approved fixed packages. Follow the
[seven-step recorded-evidence demonstration](docs/retained-evidence-demo.md)
to inspect source text, provenance, relationships and gaps without a live AI
call. Publication and an actual public-host check remain separate gates.

[Analytical Data profile v1](profiles/analytical-data/v1/index.md) provides a
candidate contract and local validator for versioned CSV distributions.
[The rollout note](docs/analytical-data-profile-rollout.md) maps producer and
Reader checks across the estate.
[The Warwickshire and NDL trial](docs/analytical-data-trial-2026-11-11.md)
records a passed 333-observation local projection, a denied catalogue download
route, unresolved rights and geography gaps, and the existing Reader boundary.
[The NDL curation and DEFRA review](docs/analytical-data-curation-review-2026-11-11.md)
adds evidence about human selection, data currency, ownership, access contracts
and service-specific engineering controls.

[The live Defra trial and NDL link-scope audit](docs/analytical-live-trial-2026-11-11.md) validate a Warwick locality API snapshot and scope the legacy host across the public directory. They retain datetime, CRS, rights and national link-health gaps.

## Contribute

Use the [development guide](docs/development.md) for locked setup, local builds,
testing and the governed publication process. The [repository guide](docs/repository-guide.md)
explains authored/generated boundaries. Preserve source authority, derivation,
rights, freshness and lifecycle; a passing build does not establish truth.

Follow [dependency maintenance](docs/dependency-maintenance.md) when reviewing
updates, including verification against current main and preservation of
independent documentation changes.

## Open The Hosted Explorer

[Open the learning hub](https://chris-page-gov.github.io/okf-explorer/) or follow
a task in the [example catalogue](docs/onboarding/examples.md).

## Python Toolchain

See [the locked Python toolchain](docs/development.md#python-toolchain).

## Read Locally

See [local builds and serving](docs/development.md#read-locally).

## Relationship To The CKAN Fixture

See [the CKAN fixture boundary](docs/development.md#relationship-to-the-ckan-fixture).

## Svelte Explorer

See [the application and compatibility routes](docs/development.md#svelte-explorer).

## Validate And Build

See [validation and build commands](docs/development.md#validate-and-build).

## License

[Content licence](LICENSE.md) · [code licence](LICENSE-CODE.md).
Third-party sources retain their own rights and attribution.

## GitHub Pages

See [governed Pages publication](docs/development.md#github-pages).

For Ask OKF ambiguity and input limits, see [alternative meanings and bounded loading](docs/context-alternatives-and-bounded-loading.md).

## Feature and remaining-work review — 15 November 2026

[Feature, plan and acceptance status](docs/feature-status.md) now starts with a [current remaining-work table](docs/feature-status.md#remaining-work-and-closure-conditions), covering help/facet intermittency, local Firefox startup, broader producer Reader/package proofs, data compatibility, dependency PRs and independent acceptance. REM-05 records the TOM as **Restricted — HMG only**, with original OFFICIAL marking preserved. The user approved the existing private storage and collaborators; new recipients/destinations and wider circulation require separate approval. Changed producer digests also make the earlier scoped AI/ORUK Reader receipt historical; broader Reader/package proof remains open. Optional v2 datetime/spatial/CSV features are implemented and experimental; their adoption remains separate. WCC follow-up stays parked.

The [experimental v2 profile and local CSV preview](docs/analytical-data-v2-preview.md) add bounded datetime/spatial checks on a separate versioned route. Frozen RC.1 and its historical trial evidence remain unchanged; no automatic estate migration or WCC follow-up is performed.

## Main assurance — 15 November 2026

The reviewed inventory and optional analytical v2 changes are merged. A manual **OKF Explorer CI** run uses the planner’s explicit `--full` option so unchanged main still checks every declared plane and job. Pull requests retain impact routing. Full registered browser coverage keeps conditional external-corpus skips explicit; standalone producer integration, local Firefox startup, help/facet intermittency and independent acceptance remain separate.
