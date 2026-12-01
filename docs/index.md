# OKF Explorer documentation

Start with a question, inspect the evidence, then make a small bundle of your
own. These guides serve consumers, domain experts, students and knowledge
workers as well as contributors.

New to the project? [Read the beginner guide in HTML](https://chris-page-gov.github.io/okf-explorer/docs/beginners/index.html),
with chapter contents on the left on wider screens. The
[website home page](https://chris-page-gov.github.io/okf-explorer/) links directly
to this guide, worked examples and the GitHub repository.

## Start here

- [Start with knowledge you can inspect](onboarding/index.md): choose a useful first task.
- [Try a bundle with AI](onboarding/try-a-bundle.md): a worked evidence question with a human fallback.
- [Choose an example](onboarding/examples.md): one catalogue, grouped by purpose.
- [Choose an AI access route](ai-okf-usage.md): files, public links, local agents, Copilot and experimental page tools.
- [Find a public bundle](public-bundle-access.md): exact Pages descriptors, semantic entrypoints, pinned GitHub fallbacks and a Voice prompt.
- [Choose your journey](onboarding/audience-journeys.md): different tasks and successful stopping points.
- [Make your first bundle](onboarding/first-bundle.md): a complete fictional starter, exact commands and expected checks.

## Use and learn

- [Use Explorer](use-okf-explorer.md): current search, facets, highlighting, keeping sets, panels and evidence.
- [Walk through the Explorer graph](graph-walkthrough.md) to inspect a relationship, filter nodes and open a stack.
- [Read DfE CSV and metadata](dfe-ees-reader.md): inspect an EES data/sidecar pair, exact values, field meanings and scope.
- [Inspect a retained evidence example](retained-evidence-demo.md): a seven-step demonstration of a fixed package, its source links and its limits.
- [AI Infrastructure walkthrough](ai-infrastructure-knowledge-graph-walkthrough.md): one concept across Markdown and Explorer.
- [Beginner reference](beginners/index.md): explanations when you need them, without required sequential reading.
- [Reading help for source passages](reading-help.md): check exact source wording and open help at declared occurrences.
- [Optional project studio](project-studio/index.md): research and create a larger bundle; app creation is optional.
- [Map manual](geospatial-map-manual.md) and [legislation guide](uk-legislation/index.md): specialist journeys and their limits.

## Author and maintain

- [Architecture and implementation plan](architecture-and-implementation-plan.md): current capability states, delivery priorities, acceptance criteria and the whole-implementation review scope.
- [Semantic roadmap](semantic-roadmap-review-2026-11-18.md) records the order of the ontology, vocabulary, validation and inference work, with release evidence and the remaining acceptance.
- [Learning presentation](learning-presentation.md): design goal-led journeys and conceptual filters.
- [Analytical Data profile v1](../profiles/analytical-data/v1/index.md) and [estate rollout](analytical-data-profile-rollout.md) cover versioned CSV packages, identifier declarations and validation.
- [Warwickshire and NDL compatibility trial](analytical-data-trial-2026-11-11.md) captures all 333 real observations, conversion evidence, denied catalogue access and the Explorer application boundary.
- [NDL curation and DEFRA review](analytical-data-curation-review-2026-11-11.md) assesses collection selection, currency, ownership and versioned service access, with a labelled local review proposal.

- [Live Defra API and NDL link scope](analytical-live-trial-2026-11-11.md) covers real Warwick stations and readings, pagination, timestamps, spatial metadata and the public catalogue host census.

- [Bundle authoring](okf-bundle-authoring.md): core fields, optional domain profiles and richer publication.
- [Foundry prompt kit](okf-authoring-prompt-kit.md): governed production authoring after the small starter.
- [Build and publication method](okf-build-and-publication-methodology.md): impact planning, source intake and release gates.
- [Development guide](development.md) and [repository guide](repository-guide.md): maintain Explorer itself.
- [Technical reference map](reference/index.md): contracts, domain specifications, evaluations and history.

## Quality and review

The [P0 whole-implementation review](p0-implementation-review-2026-10-23.md)
records the October baseline, validated findings, corrections and coverage limits.
The [preserved-work reconciliation](reviews/preserved-work-reconciliation-2026-11-30.md)
accounts for 18 local files and links the historical 28 November design review,
its tracker and current dispositions of all 21 findings.

Use [conformance](okf-conformance.md), the
[evaluation harness](okf-explorer-evaluation.md) and the
[technical reference map](reference/index.md#quality-and-review).
A passing structure or integrity check is not proof of correctness, freshness
or official endorsement.

## Dated review records

[Historical reviews and postmortems](reference/index.md#dated-review-records)
retain the evidence and decisions at their stated dates. Follow current task
guides for today's interface.

## Research basis

[Sources index and central bibliography](../sources-index.md) records source
identities, versioned citations and retained-copy fingerprints. Follow each
entry's review links for analysis and its source links for retrieval.

[Corpus Map implications for OKF+ and Microsoft](corpus-map-okf-microsoft-review-2026-10-26.md)
reviews entity navigation, the existing bundle design, Microsoft integration
routes and a bounded evaluation before adoption.

[Curated bounded evidence package research](bep-research.md) retains the
research briefs, reports and reconstructed examples with their provenance and
limits. The [BEP implementation status](bep-implementation-status.md) separates
existing code from research proposals and remaining gaps.

[Research and public-service references](reference/index.md#research-basis)
explain the method. The [documentation style guide](documentation-style.md)
sets British English and plain-language conventions.

## Public URLs

Use the [example catalogue](onboarding/examples.md) for named experiences,
readiness, limits and the date of verified journeys. `govuk-webmcp` remains an
external frozen competition candidate.

## Project tracking

[Resume a workstream](resume-work.md) for its next decision, dated evidence and outstanding gates.

Find [recent changes and dated releases](../CHANGELOG.md), [open work and closure conditions](feature-status.md) and [walkthroughs by producer](walkthrough-register.md).

## Review on 14 November 2026

[Feature, plan and acceptance status](feature-status.md) distinguishes shipped code, experimental profiles, proposed functionality and independent acceptance. Standards/source consolidation is producer-compatible; typed datetime, richer spatial rules and CSV previews need a separately versioned optional contract. WCC follow-up remains parked.

The [unreleased v2 candidate and local CSV preview](analytical-data-v2-preview.md) add bounded datetime/spatial checks on a separate versioned route. Frozen RC.1 and its historical trial evidence remain unchanged; no automatic estate migration or WCC follow-up is performed.
