# Product and implementation baseline — archived record

[Return to the index](../../../architecture-and-implementation-plan.md) · [Next part](part-02.md)

---

<a name="entry-01"></a>

# OKF Explorer architecture and implementation plan

Historical plan baseline: 23 October 2026. Implementation baseline:
`460f7245352e5d1e407d37e9d40a9b2b6b55ee0a`.

Current review: the [14 November feature and plan inventory](../../../feature-status.md) records GitHub main `5755359efd54b14a356dbff67d6082db1b195a91`, including later retrieval and data-profile work. Its implementation inventory supersedes the dated capability snapshot below. B–F retain their explicit acceptance criteria.

Status: maintained architecture and prioritised delivery plan. The capability
inventory below records the implementation at that baseline. Planned acceptance
criteria are future gates, not results already obtained. Update the baseline,
evidence and decisions together when capabilities change.

Explorer has a working foundation for governed knowledge, evidence assembly
and human inspection. The next milestone is a dependable journey from a
question to inspected evidence and a separately assessed explanation. Prioritise
that journey before expanding the feature set.

This plan coordinates current priorities. The [semantic contract](../../../../okf.semantic.json),
[publication contract](../../../../okf.publication.json) and versioned profiles remain
the implementation contracts. Dated architecture documents and experiment
receipts retain their original scope; this plan does not revise their results.

<a name="entry-02"></a>

## Product purpose and architecture

Help a person and their AI find, inspect and reuse knowledge while retaining
source identity, meaning, authority, rights, dates and visible gaps. An OKF
bundle can support discovery and explanation within its declared scope.
Professional decisions and operational actions require their own authority.

Keep the small OKF 0.2 core separate from the additive Bundle Wiki and domain
profiles. In this plan, OKF+ refers to the richer experimental knowledge and
evidence practices around those profiles; it does not introduce a new universal
OKF core requirement.

| Layer | Responsibility | Implementation boundary |
| --- | --- | --- |
| Sources and domain authoring | Select sources, retain originals, declare coverage, rights, date roles, concepts, assertions and dependencies | Producer-owned Markdown, YAML-LD and governed source artefacts; domain review remains explicit |
| Build and federation | Validate authored meaning and generate descriptors, JSON/JSON-LD, shards, search indexes and registries | Deterministic projections; independently versioned publication units |
| Evidence assembly | Resolve declared concepts, follow directed assertions and retain whole evidence within explicit budgets | Shared transport-independent context engine; source and engine versions bind each package |
| Human inspection | Search, filter, navigate, read sources, inspect provenance and gaps, and propose corrections | Explorer Reader, reading help and Evidence workbench; a proposal requires separate producer adoption |
| Tool delivery | Expose bounded operations and exact evidence reads | Optional page tools and remote MCP; each has its own source admission, deployment and client observations |
| AI-assisted work | Help author, explain, review and create outputs from admitted evidence | Codex, ChatGPT or another compatible client; model responses remain interpretations with their own assessment |

Assurance spans all layers: source constraints, semantic validation, A–H context
evaluation, failure controls, browser journeys and exact-candidate publication.
Search ranking, graph layout and model confidence must not upgrade authority or
turn missing evidence into a negative fact. Preserve asserted, normalised,
inferred, model-derived, synthetic and historical material as distinct planes.

The [federated architecture](../../../okf-bundle-wiki-architecture-2026-07-11.md),
[context decision](../../../adr-ask-okf-context-assembly.md) and
[Evidence workbench](../../../evidence-workbench.md) describe these existing seams.
The [ontology design](../../../ontology-and-semantic-graph-architecture-2026-07-24.md)
also contains future inference and validation proposals; its presence is not
evidence that every proposed standards capability is implemented.


---

[Return to the index](../../../architecture-and-implementation-plan.md)
