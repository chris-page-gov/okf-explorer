# Changelog archive, part 21

[CHANGELOG index](../../../../CHANGELOG.md) · [Previous part](part-20.md) · [Next part](part-22.md)

---

- Completed the Explorer repository's own OKF 0.2 semantic migration. The
  Markdown graph now deterministically emits `okf-bundle.yamlld`,
  `okf-bundle.jsonld` and a compatibility runtime bundle from one normalised
  source. Its 579 directed Markdown links are represented conservatively as
  evidence-bearing `dcterms:references` assertions with absolute identities,
  suffix-free semantic routes, direct triples, reified assertion nodes,
  provenance and rights; section placement is not promoted into an invented
  domain predicate. Site assembly verifies and publishes both semantic
  representations alongside the runtime projection.
- Added an additive large-record contract for repository-authored Narrative
  Markdown, enclosing-process context, previous/next steps, variants and
  related routes. A selected record now uses this content instead of the
  generic reduced-corpus narrative when the producer supplies it.
- Added typed resource source access with `link`, `json`, `xml` and `text`
  display modes. Explorer fetches only explicitly browser-readable JSON, XML
  and text, renders XML/text as inert escaped content, retains
  `source_api_url` as JSON-only compatibility behaviour and always preserves a
  direct official-source link. No response is persisted or redistributed.
- Standardised authored release pages, semantic profiles, CI labels, plugin
  guidance and visible Explorer copy on British English and GOV.UK plain
  English conventions. Repository and generated producer-agent guidance now
  preserves exact schema values, identifiers, official titles and upstream
  product terminology where localisation would be incorrect or incompatible.
- Made focused-graph navigation explicit and reversible: Graph actions now
  recentre the inspected record, preserve the prior focus in the URL, reset
  the viewport and let browser Back restore the previous focus and inspector.
  Bounded focus graphs enter the established ordered relationship regions at
  four relationships rather than falling back to an unstructured radial view.
- Clarified the large-corpus facet controls as `Clear filters` and `Reset facet
  layout`, grouped them together with Guidance, and kept the compact bundle
  loader beside the Explorer title at tablet widths.
- Tightened graph pointer targets so an icon no longer owns the empty span to
  its label or overlaps another node. List labels now sit inline on their
  outside edge, staircase labels prefer the available left/right width, and
  each visible label retains its own exact clickable target.
- Labelled single record-type stacks as `All matching …`, distinguishing a
  bounded loaded subset from the full match count. Opening a large stack now
  always produces semantic subgroups, with deterministic title bands/ranges as
  the fallback, instead of fanning out as many as 72 individual records. Each
  subgroup can be opened again, and every open/close step is URL-backed so
  browser Back restores the preceding stack depth.
- Split a single dense relationship family into paired left/right columns,
  placing two icons per row and keeping both label columns outside the focus.
  Smaller lists retain the established single-column relationship region.
- Added an explicit open-stack hierarchy above the graph canvas. Every opened
  level keeps its sibling choices together across the row, marks the active
  branch as `Open below`, names the level shown in the graph, and moves inactive
  siblings out of the child canvas. Switching branches or using browser Back
  therefore produces a visible structural change as well as different counts;
  relationship rows use those groups' human labels rather than encoded routes.
- Compressed the graph chrome without flattening its visual hierarchy: node or
  relationship keys now share one horizontally scrollable rail with authority,
  hierarchy levels use slimmer breadcrumb-like rows, and facet cards use tighter
  headers, value rows and three-value summary samples so more of the corpus and
  graph remain visible at laptop and tablet heights.
- Added an evidence-backed Heritage Evaluation Foundry engineering postmortem,
  complete public-safe prompt-response trace, machine-readable process
  registers and a modular content-addressed report builder. The analysis
  reconstructs all three pull requests and six green workflows, identifies
  late-discovery amplification, and specifies an Evaluation Profile v2 impact
  planner and selective-rerun architecture. Rendered reading pages now declare
  the project-relative SVG favicon so direct documentation journeys do not
  create a spurious `/favicon.ico` browser error.
- Implemented every postmortem recommendation: Evaluation Profile v2 and its
  consumer lock; a fail-closed, explainable impact planner; promotion evidence
  outside candidate roots; `normalized-core` and per-plane emitters with
  manifest-owned changed-only writes; 13 adversarial late-finding
  microfixtures; conditional parallel CI plus nightly three-engine shadow
  assurance; content-addressed Site components; hash-sharded semantic and link
  intents; an independently rooted heritage publication unit; and an annotated,
  attested, immutable-release policy. The faithful, tiny and synthetic
  candidates now share one explicit external URL family while remaining
  identity- and count-isolated.
- Made the public verification harness resolve GitHub Pages project-root
  bundle paths, wait for client-rendered identity, select a single terminal
  journey and return a failing exit status when any browser journey fails.
- Made every rendered reading-page return link target the project directory
  root rather than the non-route `/index.html`, and replaced the generated SPA
  fallback with a standalone, accessible 404 whose assets and return link stay
  inside the `/okf-explorer/` GitHub Pages project root.
- Replaced the retired HAR `/list-entry/{NHLE}` inference with the live
  Historic England register search bound by an exact `q=ListEntry` parameter;
  direct NHLE rich pages remain unchanged. YAML-LD record links now prefer the
  Pages project root so SvelteKit hydrates the governed deep route rather than
  treating `/index.html` as an application route.
- Made the external tiny-bundle acceptance fixture wait for the expected
  selected-record heading, so browser success proves hydration completed
  instead of merely observing the pre-hydration panel shell.

---

[Return to the index](../../../../CHANGELOG.md)
