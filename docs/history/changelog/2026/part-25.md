# Changelog archive, part 25

[CHANGELOG index](../../../../CHANGELOG.md) · [Previous part](part-24.md) · [Next part](part-26.md)

---

- Added bounded YAML-LD loading for `.yamlld`, `.yaml` and `.yml` documents,
  including safe JSON content sniffing when static hosts use
  `application/octet-stream`. YAML uses the 1.2 core schema, unique keys, no
  merge keys, no aliases and no custom/executable tags.
- Registered the future UK Whole-Law OKF descriptor and its declared raw
  fallback, repository, documentation, release archive and repository
  subpath.
- Made single-child federation landings useful above the fold and added a
  separate compact inventory for researched source families, so planned legal
  source coverage is visible without misrepresenting it as implemented child
  bundles.
- Prevented complete facet indexes from falling through to whole-corpus record
  hydration while a search worker is starting or lacks filter postings.
  Low-cardinality searchable facets retain coloured distributions, facet
  inventory counts are explicit, stale federation routes are cleared when a
  child opens, and a 50,000-record safety gate rejects unsafe full-index loads
  with a recoverable explanation.
- Added `okf-record-locator-sharded.v1` support so a selected result hydrates
  one integrity-aware record shard by route or search ordinal. Corpus-wide
  relationship hydration is likewise bounded at 100,000 advertised rows;
  larger bundles continue through summaries and route-scoped adjacency.
- Replaced the intermediate-width stacked workspace with a two-column
  navigation/stage layout and a collapsible detail row, preserving the
  overview-first Explorer experience in the in-app browser.

- Made OKF Explorer a dual-version OKF v0.2 exemplar. Structured
  `generated`, `sources`, `verified`, lifecycle, freshness and Attested
  Computation fields now have first-class passive presentation; v0.1
  `timestamp` and body `# Citations` remain labelled fallbacks, with v0.2
  fields taking precedence. Loading a bundle never executes its computation,
  executor or attester.
- Migrated the canonical AI infrastructure Markdown to v0.2, including
  spec-shaped reserved indexes/log, actor-bearing generation and verification,
  lifecycle status and structured provenance. Generators for the small bundle,
  UK Government APIs and UK Legislation now emit v0.2 Markdown while retaining
  the existing YAML-LD, federation, static-search, facet, datapack, integrity
  and presentation extensions. The migration uses the corpus's Git authoring
  commit for generation time instead of treating source publication dates as
  provenance events. Actor-free legacy `verified: yes` flags remain
  unverified rather than being upgraded into invented human review events.
- Split documentation and checks between permissive OKF v0.2 core conformance
  and the stricter Explorer authoring profile. Structured and unknown
  frontmatter fields/types survive generated bundle projection.
- Accepted the dual reader against a locally rebuilt pre-migration `okf-ons`
  publication and its v0.2 successor: both load all 5,097 records, 12 facet
  bars and the exact 382-record region reduction, while only the v0.2
  descriptor advertises its core Markdown layer.
- Changed large-corpus Timeline to distinguish the period represented by a
  release from the date its catalogue metadata was harvested. Repeating
  datasets are grouped into series and compact year/month release links;
  catalogue timestamps are used only as an explicitly labelled fallback.
- Added structured record comparison. Explorer separates other releases in
  the same series from genuine alternative datasets, links each item to its
  own durable route, displays declared field differences, and suppresses
  legacy `Compare before selecting:` prose when the structured alternative
  records are present. Title-derived series are explicitly labelled as a
  presentation aid rather than asserted semantic identity.
- Changed Map to use a bounded viewport with an internally scrolling result
  list and compact horizontally scrollable reduction controls. A labelled
  OpenStreetMap reference layer supplies geographic context while the
  metadata, coverage outline and result list remain usable if map tiles fail.
- Fixed single-predicate facet graphs to use the same stable relationship
  region layout as other metadata fan-outs, retain an accessible Layout
  control, and avoid the inconsistent diagonal stack previously shown for
  values such as `every 12 weeks`.
- Added hierarchy-aware, diverse high-cardinality facet previews. Declared
  bundle hierarchies take precedence; legacy facets receive bounded Year,
  Format, Region and Other summaries instead of a count-only sample. Documented
  SKOS hierarchy authoring in YAML-LD and added SKOS/RDFS/OWL prefixes to the
  pinned bundle-wiki context.
- Changed committed view, graph-key, label, node-type, relationship-highlight
  and graph-layout choices to create addressable browser history entries.
  Re-selecting or Ctrl/Cmd-clicking a highlighted graph node or relationship
  now clears it. The compact graph toolbar again exposes Auto versus
  relationship-region layout.
- Locked the focused node's type in the visible node key so a stale or newly
  selected hide-type control cannot imply that the graph focus can disappear.
- Added a maintained viewer capability inventory, feature matrix, conflict
  register and regression contract across the classic OKF canvas, modern
  LLM-Wiki, CFTE, OKFR, original CKAN and canonical Svelte lineages.
- Added safe small-bundle Markdown tables and Mermaid-lite flowcharts, plus
  exchange-aware Narrative and Timeline presentations that preserve user
  prompts, final answers and chronological commentary.
- Changed small- and large-corpus graphs to use complete non-overlapping
  node-and-relationship label layers on a two-second cycle, with persistent
  selected context, Pause/Resume and reduced-motion handling. Reciprocal
  directed relationships now use distinct curves, collapse identical labels
  and place different labels nearer their sources.

---

[Return to the index](../../../../CHANGELOG.md)
