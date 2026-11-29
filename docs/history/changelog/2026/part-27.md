# Changelog archive, part 27

[CHANGELOG index](../../../../CHANGELOG.md) · [Previous part](part-26.md) · [Next part](part-28.md)

---

- Added an 18-scenario Playwright Map suite covering deterministic small and
  large bundle paths, every reduction and selection control, exact versus
  representative locator states, GeoJSON/OGC/ArcGIS success and cap handling,
  linked-only and failed-resource recovery, durable URL history, keyboard and
  responsive behaviour, empty/loading states and the bounded record list. CI
  now runs the suite, and documentation lockstep treats its tests, config and
  journey traceability as controlled publication surfaces. Journey validation
  also fails on missing or untraced `GEO-E2E-*` identifiers.
- Fixed the UK place vocabulary to recognise canonical display labels such as
  `London` and `North East`, preventing recognised areas from also appearing
  under Other declared coverage.
- Hardened deterministic large-corpus retrieval against stale bundle responses,
  silent or crashed workers, malformed facet values, metadata-gap filters and
  approximate capped-posting totals. Dynamic facets and result summaries now
  remain explicit about fallback and truncation semantics, and legacy small
  bundles normalise scalar alias/tag fields before client-side searching.
- Added persona, user-story and question traceability for every hosted README
  exemplar, plus opt-in browser journeys for retrieval URL state, facets,
  sorting, graph relationships, drawer resizing, folded full-record sections
  and source inspection without replacing the Explorer window.
- Kept the graph relationship drawer above the sticky pins bar so its resize
  grip receives real pointer drags as well as keyboard input.
- Changed broad large-corpus searches that span more than the safe result-chunk
  budget to return the highest-ranked bounded subset instead of failing. The
  result summary retains the full match count and explains the browser-memory
  safeguard without implying AI token usage.
- Added backward-compatible large-corpus delivery through integrity-bound,
  same-origin byte-range packs. Descriptor, search-worker, record-chunk and
  route-adjacency fetches preserve their logical paths while enforcing the v1
  pack index, 64 MiB bounds, exact HTTP 206 ranges, dual SHA-256 checks and
  gzip decoding limits; existing direct static bundles continue unchanged.
- Added optional `okf-operational-metadata.v1` sidecar loading for large
  corpora, allowing source-backed operational enrichment to be refreshed
  without rewriting dataset or search chunks.

### Added

- Added an in-Explorer Source Inspector for machine-readable record links, with
  a human summary, searchable collapsible JSON tree, raw view, copy controls,
  response provenance and a bounded 10 MB client-side fetch. Known legacy
  data.gov.uk action URLs resolve through the canonical browser-readable GOV.UK
  CKAN action endpoint.
- Added an optional, provenance-bearing `operational_metadata` contract for
  canonical source, authoritative publisher, update frequency, current release,
  full/delta distributions, API access, technical specification and licence.
- Added a complete work-level UK legislation OKF pack generated from every year facet in the official legislation.gov.uk Atom catalogue, including primary, secondary, draft, devolved, retained-EU and historical document types.
- Added ELI 1.5 / ELI-I, Schema.org `Legislation`, legislation.gov.uk FRBR/CLML and Akoma Ntoso crosswalks, normalised legal categories and title-derived topic navigation with explicit non-authoritative classification warnings.
- Added progressive official CLML discovery in the Svelte Explorer. A selected work can resolve every Part, Chapter, section, article, regulation, rule, schedule, paragraph and nested P1-P7 structure with official passage links and copyable provenance citations.
- Added combined static-title and official remote full-text search, legislation-specific facets, complete access-method documentation and disclosure of the currently authenticated research bulk/SPARQL surfaces.
- Added a 100-question barrister-oriented AI-answer evaluation suite, 100-point legal/provenance rubric, answer JSON Schema and deterministic evaluator with a hard cap for missing official or proposition-level provenance.
- Added corpus completeness validation, fixture generation in CI, Pages publication wiring and a registry entry for the shareable hosted legislation viewer.
- Added deterministic gzip support for large dataset/search chunks in the Explorer and generator, preserving the complete corpus within practical repository and Pages sizes.
- Added a maintained UK Legislation documentation spine covering getting started, personas and user journeys, an illustrated legislation-specific manual, agent research, evaluation and publication maintenance.
- Added four hosted-Explorer illustrations with a machine-readable capture manifest so corpus overview, exact-title search, work provenance and live CLML passage discovery can be refreshed reproducibly.
- Promoted UK Legislation to a first-class hosted example in the README opening and cross-linked the documentation spine from repository, publication and architecture guides.

### Changed

- Made **View source data** the primary source-record action and relabelled the
  direct endpoint as **Open raw JSON ↗**. Raw external responses always open in
  a separate tab, so they cannot replace the current Explorer state.
- Relabelled harvested CKAN dates as catalogue metadata and added a current
  source/maintenance disclosure. Resource hosts remain discovery leads until a
  bundle supplies canonical-source evidence and provenance.
- Kept Explorer search fully static and deterministic while adding durable
  query, repeated facet-filter and sort state to public URLs, including
  Back/Forward restoration and compatible small-bundle type filtering.
- Added backward-compatible `okf-static-search.v2` filter postings, missing
  metadata buckets, filter-before-limit execution, dynamic facet counts,
  structured match explanations and deterministic relevance/newest/title/
  metadata-quality sorting, with the existing v1 full-index path retained as a
  correctness fallback.
- Split the retrieval panel into Search, Filter results and Sort controls, added
  removable active-filter chips and meaningful candidate totals, and replaced
  raw scores with plain-language "Why this matched" evidence.
- Added a reproducible 30-query ranking benchmark for weighted, field-weighted
  IDF and IDF-plus-exact-boost strategies. The benchmark gate retains the
  current weighted default because neither candidate reaches the required 3%
  macro nDCG@10 improvement.
- Added an illustrated static search and filtering manual captured against the
  58,461-record GOV.UK CKAN corpus, covering deterministic match explanations,
  repeated facet filters, sorting, result totals, v1 fallback and v2 indexed
  execution.

---

[Return to the index](../../../../CHANGELOG.md)
