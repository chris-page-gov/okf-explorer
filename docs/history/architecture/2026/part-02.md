# Capabilities and lessons — archived record

[Return to the index](../../../architecture-and-implementation-plan.md) · [Previous part](part-01.md) · [Next part](part-03.md)

---

<a name="entry-03"></a>

## Capability inventory

These labels describe implementation maturity, separately from a bundle's
semantic `status`, publication authority or live service health:

- **Implemented:** code and contracts exist for the stated scope. Acceptance
  evidence and deployment claims remain limited to their recorded revisions.
- **Experimental:** an isolated prototype or bounded integration has evidence,
  with adoption or compatibility questions still open.
- **Proposed:** delivery or an acceptance programme remains to be completed.

An implemented transport can have experimental client compatibility. Record
those separately instead of assigning one readiness label to the whole system.

| Capability | State | Evidence and remaining boundary |
| --- | --- | --- |
| OKF 0.2, additive semantic profiles and deterministic projections | Implemented | [Semantic contract](../../../../okf.semantic.json); producer conformance does not establish source truth or completeness |
| Independent bundles, registries and bounded rich-graph loading | Implemented | [Federated architecture](../../../okf-bundle-wiki-architecture-2026-07-11.md); individual source populations and editions require their own coverage evidence |
| Reader search, facets, relationship inspection and shared interaction state | Implemented | [Interaction implementation](../../../explorer-interaction-implementation.md); general learnability and assistive-technology acceptance remain separate |
| Source-bound reading help and passage review | Implemented | [Reading help](../../../reading-help.md), [workbench](../../../evidence-workbench.md); explanations retain review status and unresolved references |
| Foundry authoring profiles, facet validation and evaluation fixtures | Implemented | [Facet policy and gates](../../../foundry-facets.md), [evaluation harness](../../../okf-explorer-evaluation.md); a valid profile does not prove a producer's actual output or Reader passed |
| Project Studio learning pathway | Implemented documentation | [Eight-stage pathway](../../../project-studio/index.md); an integrated guided authoring application is proposed |
| Bounded context assembly and independent A–H controls | Implemented | [Engine](../../../../apps/okf-explorer/src/lib/context/index.ts), [evaluation](../../../context-assembly-evaluation.md); sufficiency is limited to adequately declared requirements and scope |
| Compact remote MCP delivery, versioned replay and exact reads | Implemented transport | [Service](../../../../services/ask-okf-mcp/README.md); recorded hosting, delivery, model-visible context and Voice compatibility have separate evidence |
| Page tools and host-assisted evidence exploration | Implemented tools; experimental client compatibility | [Context interface boundary](../../../context-assembly.md#interface-and-host-boundary), [workbench routes](../../../workbench-page-tools.md); registration alone does not prove invocation |
| Portable repository-authoring agent package | Implemented package | [Repository guidance review](../../../okf-agent-guidance-review-2026-08-09.md), [manifest](../../../../plugins/okf-repositories/plugin.json); this is distinct from a validated consumer evidence workflow |
| Controlled-language rendering | Experimental, isolated research prototype | [Findings](../../../controlled-language-experiment.md); three offline illustrative fixtures, no independent model trial or human comprehension study |
| Consumer workflow packaging and current cross-client acceptance matrix | Proposed | P1-C below; retain existing package contracts and reuse the repository package where applicable |
| Independently accepted domain answers and broadly usable authoring workflow | Proposed acceptance work | P1-B and P2 below; current technical checks do not discharge these gates |
| Research BEP schema migration, alternative storage and restricted-data service assurance | Proposed, conditional | [BEP status](../../../bep-implementation-status.md); require a separate decision and evidence before adoption |

The October baseline includes the merged latest-Ubuntu/CPython 3.12.11 repair,
dependency updates, reading-help changes and isolated rendering prototype.
An Explorer merge does not update a separately hosted MCP service. Use its
[publication record](../../../remote-mcp-publication.md) for dated deployment evidence.

<a name="entry-04"></a>

## Lessons carried into acceptance

1. **Retrieve dependencies as well as relevant passages.** The retained DWP
   scenario omitted a controlling provision in its earlier retrieval. The
   source-guided rendering fixture does not repair that retrieval result.
   Evaluate source, semantics, retrieval, traversal, assembly, provenance,
   boundaries and answerability separately using the [A–H method](../../../context-assembly-evaluation.md).
2. **Declare the denominator and relationship meaning.** GIS and other OKF+
   experiments motivate explicit population, jurisdiction, edition, direction,
   method and cardinality checks. A count of records or links is not coverage;
   an association does not establish access rights, routing or operational
   permission. This plan makes no new GIS coverage or entitlement claim.
3. **Preserve qualifications through explanation.** The controlled negative
   fixture retained citations and had zero language-checker findings while
   losing conditions. Semantic fidelity and human comprehension need separate
   assessors. Keep original wording available beside any explanation.
4. **Observe every delivery boundary.** Assembly, response paging, complete
   reconstruction, model-visible content and actual client use are different
   checks. SDK success cannot stand in for an observed browser or Voice journey.
5. **Design for the reader's task.** Meaningful facets, exact source help and
   progressive disclosure require actual-consumer checks and formative user
   testing. Generic metadata and large graph views cannot establish usefulness.


---

[Return to the index](../../../architecture-and-implementation-plan.md)
