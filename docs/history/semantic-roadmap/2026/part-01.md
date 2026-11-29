# Foundations and release acceptance — archived record

[Return to the index](../../../semantic-roadmap-review-2026-11-18.md) · [Next part](part-02.md)

---

<a name="entry-01"></a>

# Explorer semantic roadmap review

The [OKF 0.2 relationship contract](https://github.com/chris-page-gov/okf-explorer/pull/75)
merged at `596deb28ba25804bcea983f7be42acb89631e2e8`.
[Explorer v0.6.0](https://github.com/chris-page-gov/okf-explorer/releases/tag/v0.6.0)
released that foundation at `4bb7b92a64b7ba69bde9b1e86786217338cd166d`.
Its [vendored profile lock](../../../../profiles/bundle-wiki/v1.vendor-lock.json)
records the immutable profile identity
`854d1853b71ec8bda3424924f0f0985fe24aa7bca4c180d15f359fe259ef4c7e`.
The review uses that baseline and the semantic release
`9305d8875386156a123188c6168759ff41455865` on 18 November 2026.
Five implementation issues closed after the published checks.
[Release PR](https://github.com/chris-page-gov/okf-explorer/pull/232)
[Pages verification](https://github.com/chris-page-gov/okf-explorer/actions/runs/44393063609)
[Roadmap review issue](https://github.com/chris-page-gov/okf-explorer/issues/77)

<a name="entry-02"></a>

## Released foundations

The Explorer can show a predicate-aware focus graph from governed assertions.
Label-only bundles continue to work. The file-based contract can bind
predicate and identity registries, assertion status, scope, authority,
derivation, evidence and rights. The newer
[predicate registry v2](../../../../profiles/predicate-registry/v2/index.md) binds
registry bytes independently. A rendered bundle can contain governed
assertions while its classification as an ontology remains unestablished.
The browser presents supplied relationships and performs no general OWL
inference. See the [consumer and authoring contract](../../../okf-0.2-yaml-ld-semantic-authoring.md).

<a name="entry-03"></a>

## Delivery and acceptance

| Issue | Foundation in the repository before the semantic release | Acceptance work for the semantic release |
| --- | --- | --- |
| [#49 Governed vocabulary](https://github.com/chris-page-gov/okf-explorer/issues/49) | The semantic and assertion schemas, predicate registries and stable IRI rules cover directed relationships. Existing small graph generation projects its relationships into a registry. | Publish governed SKOS schemes with topic, format and licence identities, explicit mappings and integrity bindings. Check versioned exemplar consumption, resolution in the published site, authoring guidance and unchanged label-only fixtures. |
| [#50 Validation and remediation](https://github.com/chris-page-gov/okf-explorer/issues/50) | Builder and profile checks can validate structure and policy. Producers may run versioned SHACL conformance separately. | Define stable findings and publish deterministic reports from pinned shapes. Add a validation view with severity, focus node, path, source and remediation. Test a round trip between findings and records, including multi-bundle findings. Retain SHACL 1.2 experiments as their own work. |
| [#51 Bounded inference](https://github.com/chris-page-gov/okf-explorer/issues/51) | Assertion records have a status and derivation fields. Existing views preserve and display selected assertion evidence. | Implement an explicit allowlist of bounded rules with deterministic positive, negative, cycle and budget checks. Materialise results in the builder with supporting assertion IDs and a derivation activity. Add status filters, counts and a keyboard-accessible comparison in Explorer. |
| [#52 Ontology navigation](https://github.com/chris-page-gov/okf-explorer/issues/52) | The Graph supports a predicate-aware neighbourhood, grouping and inspection for authored input. Existing faceting and grouping help users navigate records. | Add coordinated class, property and SKOS views with stable URLs, qualified hierarchy-aware search and reversible source navigation. Preserve mapping strength and consume the report, inference and provenance contracts. Evaluate supported discovery and ontology-engineering tasks, including keyboard and list alternatives. |
| [#54 Standards and activity exports](https://github.com/chris-page-gov/okf-explorer/issues/54) | The standards crosswalk supplies mappings and limitations. Existing build receipts bind important inputs and outputs. | Each exporter needs a versioned mapping, deterministic fixtures, conformance checks and source navigation. OpenAPI retains parsed locations. PROV binds reviewed inputs and activities. |

<a name="entry-04"></a>

### Published acceptance and follow-up

| Issue | Published implementation | Verified evidence | Deferred scope |
| --- | --- | --- | --- |
| [#49](https://github.com/chris-page-gov/okf-explorer/issues/49) | Three SKOS schemes, explicit mappings, registry and Reader example | Six published anchors resolved. The Turtle digest matched the registry and the Reader round trip passed. The hosted matrix covered label-only readers. | Further terms follow reviewed revisions. |
| [#50](https://github.com/chris-page-gov/okf-explorer/issues/50) | Pinned SHACL Core, stable findings, filters, remediation and source links | Zero findings in the conforming example and one missing-label finding in the exercise. Both source routes returned to the exact finding and filter. | SHACL 1.2 experiments and ontology consistency have separate scope. |
| [#51](https://github.com/chris-page-gov/okf-explorer/issues/51) | Bounded subclass materialisation, supporting assertions, derivation activities and status counts | The published comparison kept two W3C source assertions and one inferred relationship. The rule and both supporting sources remained inspectable. | Additional rules need their own bounded evaluation. |
| [#52](https://github.com/chris-page-gov/okf-explorer/issues/52) | Class, property and SKOS navigation, scoped hierarchy search, filters and explicit record links | The published task walkthrough checked direct and nested scope, predicate direction, mapping strength, shared state and the return to Reader. | Collection grouping, alternative-label search and hierarchy expansion of bundle record search need separate design and evidence. |
| [#54](https://github.com/chris-page-gov/okf-explorer/issues/54) | DCAT-AP, OpenAPI and DQV exporters and PROV for Site validation, assembly, deployment, verification and bounded enrichment | The actual ONS and DfE selections passed their profile checks. The published DQV links and report digests matched. The Site provenance export recorded 52 RDF statements. | Publisher adoption, independent review activities and further standards profiles have their own release evidence. |

The review kept #54 as one integration issue because the four exporters share source
identity, validation and provenance evidence in the same release. Production
producer adapters can be verified independently as their input contracts are
ready.

Begin with **#49 → #50 → #51 → #52**. Build and review the PROV part of
**#54** alongside the validation finding contract. Agree activity identifiers
before materialising inference. The DCAT-AP, OpenAPI and DQV parts can proceed
when their inputs and mappings are ready. Incremental facet accessibility may
ship independently. Any hierarchy-driven narrowing needs #49 and its tests.

The [beginner guide's status](../../../beginners/09-explorer-views-and-presentation.md#current-behaviour-versus-roadmap)
links to this evidence. The Explorer uses the relevant published index or
report where the producer has supplied one. Record the implementing pull
request, checks and exact published journey when extending these views.


---

[Return to the index](../../../semantic-roadmap-review-2026-11-18.md)
