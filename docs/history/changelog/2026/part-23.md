# Changelog archive, part 23

[CHANGELOG index](../../../../CHANGELOG.md) · [Previous part](part-22.md) · [Next part](part-24.md)

---

<a name="release-v0-5-5"></a>

## v0.5.5 - 2026-07-29 - Bounded relationship navigation and OKF Foundry

- Replaced the misleading whole-relationship loader on large-corpus facet
  cards with bounded related-record previews, exact match totals and
  index-derived Graph/Links projections. Worker-backed facets no longer
  attempt full record or relationship hydration when their bounded postings
  already provide the required context.
- Made search-result selection load the chosen record's route-scoped adjacency
  immediately, while preserving the whole-corpus memory guard.
- Documented the distinction between the small semantic representations,
  chunked JSON assertion plane and facet membership; added a copy-ready UK
  Legislation AI traversal and declared the current absence of a
  source-and-target route index for the official-effects datapack.
- Published the complete documentation dependency graph as responsive HTML,
  including links embedded in tables and links from documentation into the
  sample knowledge corpus. Internal Markdown navigation now rewrites to
  deterministic HTML routes with stable heading anchors; a post-build crawl
  fails publication for raw same-site Markdown links, missing targets or
  missing fragments, duplicate identifiers, and missing scripts, stylesheets
  or images. Raw source remains machine-discoverable as an exact-build
  alternate, while the visible source link uses GitHub's rendered HTML view.
- Published the Foundry prompt kit, both copy-ready prompts, worked examples
  and authoring profile as safe, responsive HTML. The prompt pages provide
  accessible one-click exact-copy controls, plain-text downloads and an
  AI-neutral procedure and completion checklist while retaining canonical
  Markdown and schema URLs.
- Made the rendered beginner guide's desktop chapter panel independently
  scrollable without moving the article, while retaining normal mobile flow.
- Added deterministic, browser-rendered HTML publication for the complete
  beginner learning path, with accessible chapter navigation, responsive
  tables, safe Markdown handling and links back to the source files.
- Updated Playwright to 1.62.0 and `svelte-check` to 4.7.4 in one
  release-assured maintenance change, including the synchronised lockfile and
  CycloneDX dependency inventory.
- Updated Playwright to 1.62.1, synchronised the CycloneDX inventory, and
  verified the patch with the affected Chrome journeys before the full
  Chrome, Firefox and WebKit assurance matrix.
- Updated SvelteKit to 2.70.1, Svelte to 5.56.8 and Vite to 8.1.5 while
  retaining the compatible TypeScript 6 toolchain, and limited the Dependabot
  Explorer stack group to minor and patch releases so future major migrations
  receive isolated pull requests and validation.
- Updated SvelteKit to 2.70.2 and Vite to 8.2.0, refreshed and checked the
  CycloneDX dependency inventory, and verified the resolved dependency set
  with a clean moderate-or-higher registry audit. The update resolves the
  repository's transitive PostCSS advisory with PostCSS 8.5.25.
- Added a 20-chapter, zero-background learning path covering the complete OKF
  Explorer foundation: browser and static-app concepts, Markdown and bundle
  publication, large-corpus loading, deterministic retrieval, graph and
  semantic-web modelling, validation and provenance, coordinated views,
  geospatial and legislation data, AI infrastructure and federated AI,
  OKF v0.2 trust and lifecycle, bundle federation, Foundry authoring, governed
  enrichment and release assurance, security and accessibility, publication
  checks and contributor workflows.
  The documentation landing page, repository guide, README and advanced
  ontology architecture now route unfamiliar readers into the relevant
  beginner chapters.
- Added a general two-stage OKF authoring protocol: a read-only domain and
  standards warm-up followed by a deterministic build, assurance and
  publication controller.
- Added the versioned `okf-domain-profile.v1` JSON Schema and a complete YAML
  template so research decisions pass between tasks as a bounded,
  hash-lockable contract instead of an unbounded transcript.
- Added a profile validator for JSON Schema, evidence/task/rights/decision
  cross-references and byte-independent JSON/YAML data equivalence.
- Made the handoff carry an explicit collection profile, material claim
  register, calibrated-confidence rules, source format/identity/version
  behaviour, identifier schemes, task risks and standards conflicts so the
  machine contract can represent every fact required by the warm-up prompt.
- Encoded source-native identity, orthogonal authority/evidence axes,
  standards applicability, tiny-fixture preflight, immutable acquisition,
  content-addressed reuse, optional governed model enrichment, frozen-candidate
  security and byte-identical RC promotion.
- Grounded the protocol with cross-domain checks for UK legislation, ONS data
  discovery and GOV.UK content while retaining the strict boundary between OKF
  0.2 core conformance and the additive Foundry production profile.

<a name="release-v0-5-4"></a>

## v0.5.4 - 2026-07-27 - Pages artefact closure

- Preserved the deterministic Svelte fallback during final Pages assembly
  instead of replacing its manifest-bound `404.html` with a second file.
- Added a fail-closed post-assembly check that rehashes every application
  material declared by the canonical build manifest before Pages upload.
- Retained the independently observed v0.5.3 mismatch as evidence for the
  corrective release rather than weakening the immutable-artefact gate.

<a name="release-v0-5-3"></a>

## v0.5.3 - 2026-07-27 - Reproducible production builds

- Bound SvelteKit's application-version seed to the synchronised package
  version, removing its timestamp default from application-version metadata
  and client chunk generation.
- Added a fail-closed two-build regression that cleans generated state before
  each production build and compares every generated path and file digest,
  including the exact `index.html` bytes.
- Made both pull-request CI and the Pages publication workflow run the
  deterministic two-build proof before site assembly.
- Published the canonical per-file build manifest with the Pages app and made
  the release-bound runtime stage its exact bytes plus every described build
  file, closing the prior self-attested whole-tree digest boundary.
- Added fail-closed validation for missing, extra, duplicate, unsafe, linked
  and tampered build materials while retaining in-memory manifest derivation
  for mutable local v1 acceptance runs.


---

[Return to the index](../../../../CHANGELOG.md)
