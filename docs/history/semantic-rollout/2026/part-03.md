# Bundle loading, federation and presentation — archived record

[Return to the index](../../../yaml-ld-default-semantic-layer-implementation-plan.md) · [Previous part](part-02.md) · [Next part](part-04.md)

---

<a name="entry-09"></a>

## Phase 3: Small Bundle Default Loading

Primary files:

- [`apps/okf-explorer/src/lib/sources/smallBundle.ts`](../../../../apps/okf-explorer/src/lib/sources/smallBundle.ts)
- [`apps/okf-explorer/src/lib/sources/fetch.ts`](../../../../apps/okf-explorer/src/lib/sources/fetch.ts)

Work:

1. Prefer declared semantic descriptors when a small bundle publishes them.
2. Load YAML-LD through the existing safe parser and normalize it into the
   runtime corpus shape.
3. Continue emitting the current JSON bundle projection for compatibility.
4. Fail closed on context mismatches, malformed assertions, or snapshot drift.

Exit condition:

The smallest bundle path can be sourced from YAML-LD without changing the user
facing Reader, Graph, Timeline, Resources or Search contracts.

<a name="entry-10"></a>

## Phase 4: Large-Corpus And Federation Adoption

Primary files:

- [`apps/okf-explorer/src/lib/sources/largeCorpus.ts`](../../../../apps/okf-explorer/src/lib/sources/largeCorpus.ts)
- [`apps/okf-explorer/src/lib/sources/federation.ts`](../../../../apps/okf-explorer/src/lib/sources/federation.ts)
- [`profiles/federation/v1/`](../../../../profiles/federation/v1/)

Work:

1. Keep large-corpus runtime shards, manifests and route-scoped adjacency—or
   the digest-bound rich runtime and SHA-256 locator—as the operational
   delivery plane.
2. Treat the semantic layer as the source for identity, predicate governance,
   evidence-bearing assertions and registry material.
3. For federation control-plane rows, keep `source` and `target` as child IDs
   and bind global semantic identity through `source_iri` and `target_iri`.
4. Keep summary validation exact: predicate, authority and freshness totals
   must still add to the declared total.

Exit condition (met locally):

Federations and large corpora retain bounded startup and chunked loading while
their semantics come from the same governed source as small bundles; route
hydration fails closed when its per-plane assertion commitment differs.

<a name="entry-11"></a>

## Phase 5: Navigation And Presentation

Primary files:

- [`apps/okf-explorer/src/lib/viewer/relationshipPresentation.ts`](../../../../apps/okf-explorer/src/lib/viewer/relationshipPresentation.ts)
- [`apps/okf-explorer/src/lib/viewer/governedTerms.ts`](../../../../apps/okf-explorer/src/lib/viewer/governedTerms.ts)
- IRI-to-route registry and predicate registry material under
  [`profiles/bundle-wiki/v1/`](../../../../profiles/bundle-wiki/v1/)

Work:

1. Resolve internal navigation through a validated IRI-to-route registry.
2. Prefer governed predicate labels and inverse labels when present.
3. Keep official, derived, model-assisted, synthetic and unclassified
   authority states visibly separate.
4. Continue to present semantic descriptors as downloadable governed
   resources even after they become the build-time default.

Exit condition:

The UI consumes semantically governed labels and safe routes without becoming
dependent on live remote ontology resolution.


---

[Return to the index](../../../yaml-ld-default-semantic-layer-implementation-plan.md)
