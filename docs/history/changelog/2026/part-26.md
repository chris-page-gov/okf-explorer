# Changelog archive, part 26

[CHANGELOG index](../../../../CHANGELOG.md) · [Previous part](part-25.md) · [Next part](part-27.md)

---

- Added predicate-and-direction relationship controls for large focus graphs:
  Auto or explicit semantic regions, group/member visibility, drag and button
  ordering, reset and durable `graph.*` URL state. The node key now lists only
  types in the displayed graph, and left-list labels remain visible in an
  above-left placement that keeps them out of centre-facing relationships.
  Controlled list and staircase regions keep every node label visible without
  cycling, paint labels above node symbols, compact vertical lists, spread
  staircases across the available width and separate same-side relationship
  lanes. The logical canvas now follows the centre panel aspect ratio, and the
  lower-right staircase exit is reserved before right-list placement. Repeated
  edge predicates are consolidated to one label per group; only conflicting
  edge labels cycle.
- Made graph and relationship controls compact and sticky within the centre
  panel. Plain wheel input now scrolls the panel, while the slower graph zoom
  requires Ctrl/Command+wheel or the explicit buttons.
- Replaced the wrapping graph key and layout panels with a two-line control
  surface. The first line keeps zoom, label-set cycling, node types,
  and relationship types available; the second line switches between
  only the node and predicate types present in the current graph. Node types
  can be hidden without losing their restore control, while selecting a
  relationship type highlights its source nodes, target nodes and directed
  edges. Relationship inspection now separates Source, Relationship and Target
  evidence into three tabs, and SVG keyboard focus follows the edge instead of
  drawing a rectangular outline across unrelated nodes. The Nodes and
  Relationships mode buttons show their current visible counts. Redundant
  on/off wording and the exposed Layout panel were removed; pressed styling
  identifies the active key while the automatic relationship-region layout is
  retained. Focus graphs now repeat the focused node name as an SVG title and
  anchor publisher and licence nodes at the lower left and lower right, giving
  exported screenshots a document-like final line.
- Fixed the dual-collapsed workspace grid so both context rails remain 44px,
  and fixed wrapped relationship-drawer rows so their text cannot overlap.
- Added edge width for an explicit varying numeric relationship metric while
  keeping constant or undocumented scores neutral and arrowheads fixed-size.
  Persistent label placement now looks ahead so a focus label cannot consume
  the only viable position for a boundary-node label.
- Added a layered ontology and semantic graph architecture covering RDF/JSON-LD
  instances, RDFS/SKOS vocabularies, bounded OWL 2 RL-style inference, SHACL
  validation, DCAT/PROV evidence, predicate registries and the strict
  separation of semantics from Explorer presentation.
- Fixed graph panning that previously failed when a drag began over a node or
  relationship, suppressed native drag ghosts, retained context in folded side
  rails, and made detail panels reliably touch-scrollable on mobile.
- Fixed invisible node and label interaction rectangles inheriting white SVG
  borders that cut through graph labels.
- Added unit and Playwright regression coverage for label-layer completeness,
  reciprocal edges, the ONS 21-node/20-relationship focus graph, graph panning,
  safe rich Markdown, conversation views, collapsed context and Android-sized
  detail scrolling.
- Added optional `okf-explorer-provider-datapack.v1` loading for large corpora,
  with formal pack/manifest schemas, required governed-snapshot bindings,
  SHA-256 manifest/pack integrity, bundle-base-path validation, non-exhaustive
  reviewed comparison evidence, HTTPS-only provider actions, and visible
  bundle, record/search and inherited resource status. Matching records outside
  the bounded comparison are labelled as not reviewed, while paired examples
  without a recorded difference are labelled as aligned only in reviewed
  fields. Paired rows with changed known fields require exact, unique difference
  evidence and fail closed when it is missing; declared differences must also
  reference paired examples and match their known values. The deterministic ONS
  fixture demonstrates a governed April 2026 Average house price snapshot
  alongside a May 2026 reviewed upstream reference without claiming live
  validation.
- Added an experimental bundle-level Explorer presentation profile and a more
  compact facet workspace: provider labels/order/control defaults, bundle-local
  user pin/hide/reorder preferences, complete-data distribution strips,
  numeric/date histograms, search-first high-cardinality previews, hierarchy
  browsing, and tabbed result/detail panels. Multi-valued facet reduction is
  now bounded and assignment-aware.
- Removed complete single-valued dimensions from Suggested facets because they
  cannot reduce the current result set. They remain available under All and
  remain visible when selected, explicitly shown or pinned.
- Restored small-bundle graph and link compatibility with generator-produced
  `edges`, added Markdown-body search and safe body rendering, exposed
  credential-redacted source/resource links, and made selected Schema.org,
  provenance and complete node JSON available from the detail pane.
- Updated the SvelteKit, Svelte, Vite and `svelte-check` development stack while
  retaining TypeScript 6.0.3 until the Svelte checker supports TypeScript 7's
  changed module shape.
- Added repeatable post-deployment Playwright execution against the public
  GitHub Pages Explorer, hardened the browser evaluator against cold large-index
  startup, and corrected journey validation for canonical default-sort URLs and
  keyboard relationship selection.
- Added a deterministic geospatial Map canvas for both small and large OKF
  bundles. It classifies declared coverage, coordinates, UK places,
  ArcGIS/OGC services and spatial files; persists Map reductions in public
  URLs; keeps representative centroids distinct from boundaries; and limits
  direct GeoJSON/ArcGIS geometry loading to explicit bounded preview actions
  with source-link recovery.
- Added dedicated Map personas and user stories for area-based policy analysis,
  spatial data analysis, provenance-preserving inspection, locator precision,
  bounded previews, progressive recovery, durable URL state, accessibility and
  trustworthy pack authoring, with machine-readable links to focused browser
  assertions.

---

[Return to the index](../../../../CHANGELOG.md)
