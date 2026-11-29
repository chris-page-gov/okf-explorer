# Canonical build and runtime mapping — archived record

[Return to the index](../../../yaml-ld-default-semantic-layer-implementation-plan.md) · [Previous part](part-01.md) · [Next part](part-03.md)

---

<a name="entry-06"></a>

## Target State

1. One canonical semantic graph per published snapshot.
2. Generated JSON-LD as an interchange projection of that graph.
3. Generated Explorer runtime JSON as a navigation, search and bounded loading
   projection of that same graph.
4. One documented normalization boundary from semantic assertions into runtime
   relationship rows.
5. Safe internal navigation through a validated IRI-to-route registry rather
   than guessed route derivation.

<a name="entry-07"></a>

## Phase 1: Canonical Semantic Build Boundary

Primary files:

- [`scripts/okf_semantic.py`](../../../../scripts/okf_semantic.py)
- bundle builders under
  [`scripts/`](https://github.com/chris-page-gov/okf-explorer/tree/main/scripts)
- semantic profile material under [`profiles/bundle-wiki/v1/`](../../../../profiles/bundle-wiki/v1/)

Work:

1. Treat Markdown YAML-LD frontmatter and `okf-bundle.yamlld` as the primary
   semantic source for authored bundles.
2. Normalize the semantic graph once per snapshot against pinned local
   contexts.
3. Generate `okf-bundle.jsonld` and the runtime JSON descriptors from that
   normalized graph rather than maintaining them as parallel hand-authored
   materials.
4. Record release identity so a runtime descriptor and semantic projection can
   be checked for snapshot and version alignment.

Exit condition:

Every published runtime descriptor is provably a projection of one semantic
source snapshot.

<a name="entry-08"></a>

## Phase 2: Shared Semantic-To-Runtime Normalization

Primary files:

- [`apps/okf-explorer/src/lib/types.ts`](../../../../apps/okf-explorer/src/lib/types.ts)
- [`apps/okf-explorer/src/lib/sources/`](https://github.com/chris-page-gov/okf-explorer/tree/main/apps/okf-explorer/src/lib/sources)
- [`docs/yaml-ld-relationship-assertion-mapping.md`](../../../yaml-ld-relationship-assertion-mapping.md)

Work:

1. Introduce one normalization path that converts governed semantic assertions
   into the current runtime relationship shape.
2. Preserve both global semantic identity and local navigation identity by
   carrying route IDs alongside `source_iri` and `target_iri`.
3. Preserve `@id` and `@type` for semantic consumers even where the current UI
   has no dedicated fields for them.
4. Keep authority, derivation, evidence, rights and review fields intact.

Exit condition:

Small bundles, large-corpus relationship rows and federation inline
relationships all derive from one consistent mapping rule set.


---

[Return to the index](../../../yaml-ld-default-semantic-layer-implementation-plan.md)
