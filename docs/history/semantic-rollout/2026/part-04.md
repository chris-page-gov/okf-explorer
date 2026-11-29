# Validation, rollout and decisions — archived record

[Return to the index](../../../yaml-ld-default-semantic-layer-implementation-plan.md) · [Previous part](part-03.md)

---

<a name="entry-12"></a>

## Phase 6: Validation And Test Coverage

Primary files:

- tests under [`apps/okf-explorer/src/lib/sources/`](https://github.com/chris-page-gov/okf-explorer/tree/main/apps/okf-explorer/src/lib/sources)
- UI coverage under [`apps/okf-explorer/tests/ui/`](https://github.com/chris-page-gov/okf-explorer/tree/main/apps/okf-explorer/tests/ui)
- semantic schemas under [`profiles/bundle-wiki/v1/`](../../../../profiles/bundle-wiki/v1/)

Work:

1. Validate semantic assertions against the bundle-wiki semantic assertion
   schema and runtime rows against `okf-relationship-assertion.v2`.
2. Add fixtures that prove identical runtime behavior for equivalent YAML-LD
   and JSON sources.
3. Test federation child-ID validation separately from semantic IRI
   preservation.
4. Test failure modes for context drift, malformed evidence, stale semantic
   alternates and snapshot mismatches.

Exit condition:

The migration has bundle-level, loader-level and UI-level evidence rather than
only architectural intent.

<a name="entry-13"></a>

## Recommended Rollout Order

1. Make YAML-LD authoritative at build time first.
2. Centralize the semantic-to-runtime mapping second.
3. Turn on small-bundle semantic loading third.
4. Keep large-corpus JSON shards as the delivery plane while switching their
   identity and governed assertions to semantic source material.
5. Move federation and registry generation to the same semantic default last.

<a name="entry-14"></a>

## Decision Log To Keep Explicit

As implementation starts, keep these choices visible:

1. Whether runtime `predicate` becomes mandatory as a canonical IRI for all new
   bundles.
2. Whether `confidence_score` is ever mirrored into `confidence` for legacy
   display compatibility.
3. Whether assertion `@type` is preserved as a first-class runtime property or
   retained only for semantic consumers.
4. How snapshot drift between semantic and runtime projections is surfaced in
   the UI and validation tooling.

---

[Return to the index](../../../yaml-ld-default-semantic-layer-implementation-plan.md)
