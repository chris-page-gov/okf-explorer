# Changelog archive, part 24

[CHANGELOG index](../../../../CHANGELOG.md) · [Previous part](part-23.md) · [Next part](part-25.md)

---

<a name="release-v0-5-2"></a>

## v0.5.2 - 2026-07-26 - Frozen runtime evidence closure

- Made the release-bound legislation runtime receipt self-contained beneath its
  external evidence directory, with safe relative paths and byte/SHA-256
  identities for the runner, both bundle descriptors, the Pages build index
  and every Chrome screenshot.
- Added exact build-index/tree and screenshot-set integrity checks, the
  canonical external receipt basename, and an explicit WCAG 2.2 AA
  accessibility gate for the Whole-Law release controller.
- Kept the Explorer UI and browser journey unchanged while making a passing
  `okf-explorer-runtime-acceptance.v2` receipt independently rehashable.

<a name="release-v0-5-1"></a>

## v0.5.1 - 2026-07-26 - Governed enrichment runtime hardening

- Added byte- and SHA-verified cross-binding for the accepted assertion
  manifest, independent audit and reviewer receipt before model-assisted
  relationships can become available.
- Made model-enrichment shard loading fail closed and retryable, with global
  assertion-ID uniqueness, exact route/predicate/target validation and
  incomplete-route recovery that cannot be hidden by cached healthy shards.
- Preserved and displayed assertion rights provenance, restored reactive
  availability state, and announced model-enrichment status and failures to
  assistive technology.
- Updated the legislation runtime and evaluation journeys for compact facets,
  bounded record hydration and the current 906,754-relationship publication.

<a name="release-v0-4-2"></a>

## v0.4.2 - 2026-07-11 - Explorer identity alignment

- Aligned the private Explorer package and citation metadata with the current
  independently published Explorer product and patch release.
- Replaced the inherited AI Infrastructure bundle citation identity with the
  generic OKF Explorer software identity, canonical repository and Pages URL.
- Updated the live GitHub repository description and homepage to describe the
  federated Explorer, registry, profile and conformance-tooling role.

## 2026-07-11 — Federated bundle publication and YAML-LD foundation

- Adopted independently published OKF bundle wikis as the production
  architecture, with the Explorer acting as a generic consumer and curated
  registry rather than the canonical corpus host.
- Added the experimental OKF Bundle Wiki Profile v1, versioned JSON-LD context,
  JSON Schemas, SHACL shapes and a YAML 1.2/YAML-LD parser with pinned context
  loading.
- Replaced the line-based Markdown frontmatter parser with structured parsing
  while retaining the legacy Explorer projection.
- Added a single YAML-LD registry source that generates Explorer JSON and
  JSON-LD projections.
- Added a machine-readable source constraint ledger and human escalation guide
  so fair-use, access-control and licensing concerns remain visible without
  silently removing prototype features.
- Added semantic identity metadata to large-corpus descriptors and deterministic
  route-scoped relationship adjacency shards, allowing the Explorer to show a
  selected concept's links without hydrating the full relationship table.
- Added governed model-assisted legislation enrichment with a reproducible
  Responses API runner, checked-in reviewed rules, explicit cost/usage logging,
  universal provenance-bearing subject/type/entity edges and compressed
  route-scoped adjacency. The initial API project quota failure is retained in
  the constraint ledger rather than reducing the prototype's feature scope.
- Published the complete legislation bundle independently at
  `chris-page-gov/okf-uk-legislation` with protected `main`, green CI, GitHub
  Pages and release `v0.2.0`; the Explorer registry now treats that publication
  as canonical.
- Published the 41,520-record UK Government APIs bundle independently at
  `chris-page-gov/okf-uk-government-apis`, with protected `main`, CI, Pages,
  276,996 relationships, route adjacency and release `v0.4.0`.
- Published the 155-concept/579-relationship AI Infrastructure Markdown wiki
  independently at `chris-page-gov/okf-ai-infrastructure` with YAML-LD,
  JSON-LD, protected `main`, CI, Pages and release `v0.4.0`.
- Renamed the product repository to `chris-page-gov/okf-explorer`, moved the
  Svelte Explorer to the Pages root, retained `/next/` as a query/hash-preserving
  compatibility redirect, and made the independent AI bundle the default.
- Released Explorer v0.4.0 support for machine-readable `okf-moved.v1`
  descriptors so legacy bundle URLs can forward to canonical independent
  publications without copying their corpora.
- Checked in and applied the standard protected-`main` policy: strict required
  CI, one approval, stale-review dismissal, conversation resolution,
  administrator enforcement, linear history, and no force pushes or deletions.
- Overrode the SvelteKit transitive `cookie` dependency to the patched 0.7
  series, closing the low-severity `GHSA-pxg6-pf52-xh8x` alert reported after
  the repository rename.

All notable changes to this repository are recorded here. Entries are grouped by
date and describe the user-visible publication effect, validation run, and any
source-of-truth changes.

<a name="release-v0-5-0"></a>

## v0.5.0 - 2026-07-26 - Whole-Law federation and bounded runtime

- Added governed metadata-term registries and closed-world validation reports
  to the bundle-wiki profile. Explorer now provides searchable bundle-wide and
  record-scoped term definitions, provenance and validation evidence; bundle
  UI terms can also supply existing `(i)` help text. Semantic-resource labels
  are derived from their actual YAML-LD or JSON-LD serialisation.
- Added a reproducible production-build acceptance runner and evidence receipt
  for the final local Whole-Law/Legislation publication. Chrome, Firefox and
  WebKit now prove federation-child completion, sub-1 MiB compressed startup,
  bounded cold/warm search, facet layout, coloured graph relationships,
  keyboard operation and release-blocking axe results.
- Bounded histogram segment counts by the provider presentation contract so
  24-pixel keyboard targets no longer overflow the navigation panel, and
  normalised source-native `derived-non-official` authority to the distinct
  derived graph style without losing its provenance label.
- Added the additive `okf-explorer-federation.v1` control plane and
  `okf-relationship-assertion.v2` contract. Federations load only their
  overview first; child descriptors and data shards remain untouched until a
  user selects a child.
- Added fail-closed child coverage, authority, freshness, discovery-route and
  relationship-summary validation. Official, deterministic-derived,
  model-assisted and unclassified relationships now have distinct labels,
  detail evidence and graph styling.
- Added declared descriptor fallback routes so Pages, raw-content and mirrored
  descriptors can recover in a fixed order without probing guessed repository
  paths. Repository, documentation and archive links remain visible recovery
  destinations but are never parsed as descriptors.

---

[Return to the index](../../../../CHANGELOG.md)
