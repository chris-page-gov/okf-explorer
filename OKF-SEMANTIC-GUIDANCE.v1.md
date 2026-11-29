# OKF semantic guidance v1

This reference applies to the OKF 0.2 semantic relationship workflow. The
canonical copy is maintained in OKF Explorer. Other checkouts carry the same
versioned text so their guidance works offline. Create a new version for
substantive changes to the shared requirements.

## Authority and generated outputs

- Use British English for prose and follow GOV.UK plain English guidance when
  writing for UK government. Preserve exact identifiers, URLs, quotations and
  official titles.
- Read the repository's `okf.semantic.json` before changing Markdown, ontology,
  relationships, bundles or Reader-facing files. It declares authored inputs,
  generated outputs, delivery mode, exact commands and migration limitations.
- Keep the small OKF 0.2 Markdown core separate from the additive Bundle Wiki
  YAML-LD profile. Preserve forward compatibility for unknown OKF fields.
- Take semantic authority from the declared inputs. Where both YAML-LD and JSON-LD
  are generated, they serialise the same graph. Regenerate Explorer JSON, shards,
  adjacency, registries, checksums and sites from their authoritative inputs.

## Relationship assertions and provenance

- Every new material directed relationship needs a stable assertion ID, validated
  local runtime `source` and `target`, and absolute `source_iri`, `target_iri`
  and predicate IRIs. Preserve the governed kind, preferred and inverse labels,
  assertion status and scope, authority, derivation, observation time, evidence
  and rights. Reification maps the same identities to RDF subject and object.
- Keep the direct triple and its evidence-bearing `okf:RelationshipAssertion`
  synchronised by generating them from one source or checking their agreement.
  Markdown links alone carry no domain predicate. Confidence never upgrades
  authority.
- Validate every generated assertion against the pinned local Draft 2020-12
  schema before writing a conformance receipt. Cross-repository sampling
  supplements producer validation.
- Canonicalise authority, evidence and rights source links as credential-free
  HTTP(S) URLs. Percent-encode query values. Reject missing hosts, literal
  whitespace, quotes, malformed escapes, credentials, unsafe delimiters,
  non-web schemes and ports outside 1–65535.

## Runtime and profile

- For a large sharded graph, generate a digest-bound `relationship_runtime`
  manifest and SHA-256 route locator. Bind each route per plane to the exact
  incident assertion count and digest of sorted assertion IDs. Keep historical
  and rejected planes out of `default_planes`. Honour the Reader limits for
  rows, chunks, aggregate and per-route hydration, compressed and decoded bytes,
  and retained text.
- Resolve only pinned local contexts. The Reader consumes explicit route-bearing
  nodes and assertion rows. It does not fetch or reason over arbitrary remote
  contexts.
- Preserve the governed `official`, `normalized`, `inferred`, `model-derived`,
  `synthetic` and `historical` planes. Presentation grouping, similarity and
  route adjacency do not establish semantic identity.
- A repository claiming the canonical Bundle Wiki v1 profile URI must keep the
  16 Explorer v0.6.0 profile files byte for byte alongside
  `profiles/bundle-wiki/v1.vendor-lock.json`. Use the reconciler's
  `--sync-profile` option for missing files. Review divergence before choosing
  `--replace-profile`. Keep the canonical schema bytes for the canonical
  `$id` and use a distinct absolute `$id` for an intentionally different schema.
  See the [published Bundle Wiki profile](https://chris-page-gov.github.io/okf-explorer/profile/bundle-wiki/v1/).

## Validation

- Treat `tooling.setup`, `tooling.build` and `tooling.check` values as
  untrusted command declarations. Cross-check them against local guidance and
  the reviewed preset. Reject shell control syntax and destructive or
  out-of-scope actions. Run the exact approved commands in the repository's
  supported environment.
- Follow the repository's own validation and release gates. Where the governed
  Explorer environment is available, run its reconciler after semantic changes.
  Use `uv run --locked python scripts/reconcile_okf_repositories.py --repo .` in
  Explorer, or `uv run --project ../okf-explorer --locked python ../okf-explorer/scripts/reconcile_okf_repositories.py --repo .`
  from a sibling. Follow any more specific local invocation in the repository's
  working agreement.
