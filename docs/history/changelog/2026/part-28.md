# Changelog archive, part 28

[CHANGELOG index](../../../../CHANGELOG.md) · [Previous part](part-27.md) · [Next part](part-29.md)

---

- Fixed large-corpus browser searches by copying reactive retrieval state into
  structured-clone-safe data before posting requests to the search worker.
- Standardised absent and legacy `None`/`null` metadata as `Not specified
  (metadata gap)` in record details and illustrated the wording in the new
  manual.
- Replaced the ambiguous large-corpus `tokens` label with `distinct indexed
  terms` and an explicit explanation that the count is local search-index
  vocabulary, not AI or billable model usage.
- Added deterministic organisation-aware retrieval for exact publisher names
  and unambiguous abbreviations. Existing CKAN v1 bundles reuse their compact
  delta-encoded publisher postings, while new v2 bundles can publish explicit
  entity aliases through `data/search/entities.json`; recognition remains
  visible in suggestions and match explanations.
- Fixed the graph relationship drawer so its larger drag target changes a real
  row height, retains pointer capture and also supports keyboard resizing.
- Kept an inspected relationship visibly selected in both the drawer and graph
  instead of clearing edge-only highlight state during selection reconciliation.
- Added an early record-date summary plus a contextual Dates and related records
  block. It distinguishes source update dates from resource/coverage years,
  follows explicit series metadata, and says when the bundle contains no other
  record in that series rather than guessing from title similarity.
- Moved the lightweight search card's Load full record action beside the title
  and changed secondary detail-card sections to folded disclosures, leaving the
  first Overview section open by default.

<a name="release-v0-3-0"></a>

## v0.3.0 - 2026-07-09 - Standards-Aligned API Demonstrator

- Added `docs/okf-standards-crosswalk.md`, a field-by-field crosswalk between
  the OKF record contract and DCAT/DCAT-AP (`dcat:DataService`) and OpenAPI,
  including a record-type crosswalk, an access-model to
  `securitySchemes.type` mapping, and a worked example built from the
  Ordnance Survey `search/places/v1/postcode` record. Cross-linked from
  `docs/index.md`, `docs/repository-guide.md`, `docs/okf-bundle-authoring.md`
  and `docs/ai-okf-usage.md`.
- Added local standards concept pages for [DCAT](../../../../standards/dcat.md),
  [DCAT-AP](../../../../standards/dcat-ap.md) and [DQV](../../../../standards/dqv.md), and refreshed
  [OpenAPI](../../../../standards/openapi.md) so API-related OKF bundles can link to local
  standard metadata as well as official sources.
- Extended the UK Government APIs builder so every generated API/data record
  carries compact standards-alignment metadata: `dcat_type`, `openapi_type`,
  DCAT/OpenAPI export status, OpenAPI security-scheme mapping and missing
  standards requirements for future DCAT/OpenAPI exporters.
- Updated the Explorer detail card to render DCAT/OpenAPI terms in monospace
  with explanatory info bubbles and a Standards Alignment section.
- Expanded the crosswalk, API source specification, bundle-authoring guide, AI
  usage guide and pack-parity notes with a standards gap analysis and cautious
  export-readiness policy.
- Changed the Pages build so the root URL redirects to the canonical Svelte
  Explorer under `next/`, while the old dependency-free Explorer is published
  explicitly under `legacy/` and the single-file legacy viewer remains available
  through `viewer.html` / `view.html`.
- Added a legacy Explorer handoff for large-corpus descriptors and clarified
  facet-detail totals so matched record counts are not confused with capped
  preview rows.
- Softened selected facet and record highlighting in the Explorer so active
  records remain readable without the heavy saturated-blue card treatment.
- Fixed graph stack double-click handling so synthetic stack nodes are
  highlighted or expanded in place instead of becoming unreadable graph-centre
  routes.

<a name="release-v0-2-0"></a>

## v0.2.0 - 2026-07-08

### Added

- Added `docs/index.md` as the documentation landing page for repository
  navigation, Explorer use, AI usage, bundle authoring, evaluation and dated
  review records.
- Added `docs/repository-guide.md` so contributors can find the publication
  pipeline, stable public URLs, validation commands and source-of-truth
  boundaries.
- Added `docs/ai-okf-usage.md` with prompts and access rules for pointing an AI
  at small OKF bundles or large-corpus descriptors without losing provenance.
- Added `docs/okf-bundle-authoring.md` with the minimum record contract,
  Explorer feature contract, facet/relationship guidance, metadata-repair
  rules and acceptance checklist for new OKF bundles.
- Added `docs/okf-explorer-persona-manual.md`, a screenshot-led manual that
  documents Explorer UI behaviour through personas and user stories.
- Added `docs/demo-script-2026-07-09.md`, a 20 minute demonstration script for
  the UK Government APIs OKF exemplar and Explorer workflow.
- Added current Explorer screenshots under `docs/assets/okf-explorer-manual/`
  covering overview, Provider facet, search, record card, graph, timeline,
  type, resources and Rugby search states.
- Added `scripts/check_documentation_lockstep.py` and wired it into
  `okf-explorer-ci` so human PRs that change publication-critical source,
  generated corpus, tests, workflows, or Explorer source must also update
  documentation and this changelog.
- Added a 100-question OKF Explorer evaluation suite, additive 100-point
  scoring rubric, visual-regression manifest, and browser harness at
  `scripts/evaluate_okf_explorer.mjs`.
- Added graph-overlap screenshot evidence so relationship-label layering,
  overlapping white boxes, and arrow-to-icon placement remain testable review
  concerns.
- Added a separate 100-question GOV.UK CKAN evaluation suite with the same
  additive rubric and pack-aware `target_bundle` support in the harness.
- Added `docs/okf-pack-parity.md` to define parity expectations between the UK
  Government APIs OKF exemplar and the GOV.UK CKAN large-corpus pack.
- Added OS Data Hub visual-regression evidence for search-context loss,
  unreadable dense graph clusters and misleading record-type breakdowns.

### Changed

- Marked the 2026-07-07 code review as a historical record superseded by the
  2026-07-08 follow-up and later `main` merges.
- Updated the 2026-07-08 code-review follow-up with a current-state checkpoint
  and final status table after remediation and later Explorer fixes were merged.
- The UK Government APIs OKF builder now canonicalises OGL licence variants to
  `open-government-licence-v3` and records explicit licence basis/confidence on
  each API/data record.
- ONS records with no source-declared licence now infer Open Government Licence
  v3.0 from ONS terms and mark the record as
  `provider-terms-inferred`, preserving lower confidence than directly declared
  licence metadata.
- Ordnance Survey provider-native API records now infer
  `ordnance-survey-licence-required` from OS licensing guidance instead of
  remaining `not-specified` or being incorrectly treated as OGL.

---

[Return to the index](../../../../CHANGELOG.md)
