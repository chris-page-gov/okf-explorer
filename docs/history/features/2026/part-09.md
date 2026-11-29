# Feature review archive, part 9

[feature-status index](../../../feature-status.md) · [Previous part](part-08.md) · [Next part](part-10.md)

---

## Reviewed plan register

This table accounts for every tracked Markdown filename matching plan, roadmap, backlog, specification, design or implementation at this review. Filename matches that describe subject matter are separated from delivery plans. Imported/source recommendations are content, not instructions to execute.

| Plan or design record | Current disposition | Remaining boundary |
| --- | --- | --- |
| [Architecture and implementation plan](../../../architecture-and-implementation-plan.md) | Maintained coordinator. A's historical source-review baseline is complete; B–F remain individually assessed acceptance programmes. | Domain pilot, client-visible completeness, representative-user/human accessibility evidence, second-domain scale and comparative rendering remain open as listed above. |
| [P0 implementation review](../../../p0-implementation-review-2026-10-23.md) | Completed historical source review and recorded corrections. | Later changes need impact review; no blanket current security, domain or deployment certification. |
| [YAML-LD default semantic-layer plan](../../../yaml-ld-default-semantic-layer-implementation-plan.md) | Reports local implementation across nine reviewed repositories on 9 August 2026. The current Reader/build contracts retain the implemented semantic-to-runtime boundary. | Historical completion does not verify today's whole estate, release/deployment or public adoption. The estate registry still has separately recorded backlog entries. |
| [Interaction implementation](../../../explorer-interaction-implementation.md) | Implemented state, navigation, loading and presentation modules with scoped test evidence. | General usability and human assistive-technology acceptance remain separate; the earlier help PageDown failure has no established cause. |
| [Learner-hub specification](../../../learner-hub-specification-2026-08-17.md) | Hub, `/explore/`, curriculum and bundle-bearing root redirects exist. | The spec's broader promise for standalone view/query/filter/fragment legacy links needs an explicit compatibility decision and acceptance evidence; the inspected root code redirects on `bundle`. Participant outcomes are not established by page tests. |
| [Static search/filtering design](../../../search-filtering-design.md) | Static deterministic lexical search, inspectable filters/facets and bounded evidence selection are implemented. | Hosted/vector retrieval and model planning passages are research background, not a missing promised Vespa/LLM implementation. Benchmark/source coverage and human task acceptance retain their own scopes. |
| [BEP implementation status](../../../bep-implementation-status.md) | Production context assembly/delivery exists; reconstructed schema and storage research remain separate. | No accepted `context_id` to research `package_id` migration, cross-runtime canonicalisation, PostgreSQL/DBOS replacement, restricted-data assurance or general domain-answer acceptance. Jev-Mem remains deferred. |
| [Recommendations and roadmap](../../../../document/themes/recommendations-roadmap.md) | Authored conceptual recommendations, not an Explorer product delivery commitment. | Execution/control planes, OPA/workload-identity deployment and institutional capability must not be inferred from glossary pages or the read-only Reader. |
| [Control plane](../../../../stack/control-plane.md) and [land, housing and planning](../../../../legislation/topics/land-housing-and-planning.md) | Subject-matter notes matched by their filenames, not implementation plans. | Their descriptions do not create an autonomous delivery task or operational authority. |

The profile rollout, provider-datapack, map/persona, Project Studio, consumer/Voice, controlled-language and domain postmortem records are also represented in the feature rows above even where their filenames do not contain these terms. Their remaining acceptance criteria are retained, rather than silently treated as complete.

The historical candidate integration at `5460ef56` passed 946 app and 595 Python tests, the deterministic 53-material app build, SBOM and the full registered Chrome/WebKit terminal browser run (370 UI passes, ten external-corpus skips; 52 Foundry passes). The standalone source-bound producer `.mjs` integration needs `DWP_PASSAGE_REVIEW_DIR` and is not selected by that registered runner: its two additional missing-input skips are explicit. The site validated 417 pages and 10,391 links. Earlier baseline records remain historical; exact-head CI and independent acceptance remain separate.

The [WebKit facet retry record](../../../validation/facet-touch-retry-2026-11-14.json) retains another observed intermittent case: the superseded 2a8fdc8 CI expected ten expanded values and initially saw zero, then passed on retry. Twenty isolated repetitions passed on unchanged facet code; cause unresolved. No original browser trace artifact was listed. The old run was cancelled and is not an all-engine CI pass. This is separate from the earlier help-scroll issue.


---

[Return to the index](../../../feature-status.md)
