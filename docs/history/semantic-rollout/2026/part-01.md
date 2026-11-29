# Scope and implementation baseline — archived record

[Return to the index](../../../yaml-ld-default-semantic-layer-implementation-plan.md) · [Next part](part-02.md)

---

<a name="entry-01"></a>

# YAML-LD Default Semantic Layer Implementation Plan

Status: local implementation complete across the nine reviewed `okf-*`
repositories on 9 August 2026; commit, release, deployment and public adoption
remain separately governed.

This document stages the move to a YAML-LD semantic layer as the default
authoring and normalization path while preserving the current Explorer JSON
runtime contracts during migration.

The current architecture already states that Markdown YAML-LD frontmatter and
`okf-bundle.yamlld` are the semantic authoring layer, while the Explorer still
consumes JSON during the migration. This plan makes that intent operational
without introducing a flag day or breaking existing bundle URLs.

<a name="entry-02"></a>

## Goal

Make the canonical semantic layer the source of truth for bundle identity,
assertions, provenance and governed vocabularies, while continuing to publish
the current Explorer runtime descriptors, manifests and adjacency projections.

<a name="entry-03"></a>

## Non-Goals

This plan does not attempt to:

- replace chunked JSON adjacency with one monolithic RDF artifact;
- enable arbitrary remote context retrieval in the browser;
- require OWL reasoning in the static client;
- silently merge stale semantic and runtime releases;
- upgrade model-assisted assertions into official classifications.

<a name="entry-04"></a>

## Current State

1. The semantic authoring layer already exists in Markdown YAML-LD frontmatter
   and `okf-bundle.yamlld`.
2. The runtime Explorer still primarily consumes JSON descriptors and runtime
   relationship rows.
3. The fetch layer already accepts JSON, JSON-LD and YAML-LD with bounded,
   non-executable parsing rules.
4. Semantic resources are currently exposed mainly as governed alternates,
   not as the primary runtime loading path.

<a name="entry-05"></a>

## Implemented foundation (9 August 2026)

- `okf.semantic.json` and its repository-contract schema now make the semantic
  input, generated outputs, migration state, build/check commands and Reader
  delivery plane explicit in every `okf-*` repository.
- `scripts/reconcile_okf_repositories.py` installs the bounded contract/guidance
  block and audits OKF 0.2 roots, declared semantic surfaces and sampled rich
  relationship rows across the repository family.
- The small-bundle Reader normalizer now accepts a bounded YAML-LD/JSON-LD
  `@graph` of explicit route-bearing entities and reified relationship
  assertions without remote context expansion. It fails closed on missing,
  duplicate, unsafe or inconsistent routes and incomplete governed assertions;
  it never substitutes an absolute IRI for a local route.
- The Explorer's bundled AI-infrastructure corpus now publishes synchronized
  root YAML-LD and JSON-LD graphs. All 579 Markdown links are normalized as
  derived `dcterms:references` assertions with direct triples, reification,
  evidence and rights; no domain predicate is inferred from document layout.
- Existing small- and large-bundle relationship cards already preserve and
  expose direction, semantic identity, predicate, inverse label, authority,
  derivation, evidence, rights and freshness.
- Large corpora can now advertise a SHA-256-bound rich relationship runtime.
  The Reader validates active/default versus historical/rejected lifecycle
  planes, bounded gzip shards, safe route/IRI pairs and per-route, per-plane
  assertion-ID commitments before it presents directed edges.
- Targeted relationship locators operate independently of record locators and
  are selected before whole-plane fallbacks. Rich shards decode sequentially,
  retain only governed fields and enforce aggregate compressed-byte and
  retained-text limits as well as row/chunk ceilings.
- The pinned shared Draft 2020-12 assertion schema itself requires both human
  labels and canonical credential-free HTTP(S) provenance/rights sources; each
  producer validates its complete generated semantic and runtime population
  before writing a conformant receipt.
- All nine reviewed repositories now have locally implemented semantic
  contracts, producers or fixtures and pass their applicable local semantic
  migration checks. The separate release ledger is maintained in
  [OKF 0.2 and YAML-LD semantic authoring](../../../okf-0.2-yaml-ld-semantic-authoring.md#local-implementation-and-release-ledger).

The phases below are retained as the implementation record and maintenance
contract. They do not authorize publication: changed bytes still need each
repository's candidate freeze, review, release, deployment and exact public
journey gates. Descriptor-only YAML-LD and legacy local predicate names remain
non-conformant if they are reintroduced.


---

[Return to the index](../../../yaml-ld-default-semantic-layer-implementation-plan.md)
