# Feature review archive, part 4

[feature-status index](../../../feature-status.md) · [Previous part](part-03.md) · [Next part](part-05.md)

---

## Reader and governed knowledge

| Feature | Status | Evidence and remaining work |
| --- | --- | --- |
| Small OKF 0.2 Markdown core | Implemented | [Conformance](../../../okf-conformance.md); richer profiles remain additive. |
| Bundle Wiki v1 YAML-LD/JSON-LD semantics | Implemented | [Semantic authoring](../../../okf-0.2-yaml-ld-semantic-authoring.md); only pinned contexts resolve. |
| Evidence-bearing directed relationship assertions | Implemented | [Assertion mapping](../../../yaml-ld-relationship-assertion-mapping.md); validate every assertion, preserve authority/status planes. |
| Deterministic bundle, registry, viewer and site generation | Implemented | [Publication contract](../../../../okf.publication.json); exact candidate assurance remains revision-specific. |
| Canonical profile vendoring and estate reconciliation | Implemented | [Estate tracker](../../../okf-estate-standardisation-tracker.md); each producer's current adoption requires its own check. |
| Independent bundle registry and federation | Implemented | [Federation](../../../federated-bundles.md); admission and source coverage are producer responsibilities. |
| Public bundle access directory and discovery routes | Implemented in upstream main | [Access directory](../../../public-bundle-access.md), `okf-public-access.json`, `/.well-known/okf.json` and `llms.txt`; retained HTTP observations do not establish browser, Voice, rights or answer acceptance. Nested discovery links retain their Pages path prefix. |
| Small bundle loading and bounded YAML-LD parsing | Implemented | `src/lib/sources/smallBundle.ts`; arbitrary remote contexts are not executed. |
| Large sharded corpus loading | Implemented | `src/lib/sources/largeCorpus.ts`; resource limits and missing shards remain visible. |
| Digest-bound relationship runtime and route loading | Implemented | [Rich graph architecture](../../../okf-bundle-wiki-architecture-2026-07-11.md); historical/rejected planes remain separate. |
| Resource URL, origin, redirect and integrity controls | Implemented | [Source constraints](../../../source-constraint-ledger.md); access permission is not inferred from availability. |
| Search and static search indexes | Implemented | [Search/filter manual](../../../static-search-filtering-manual.md); source coverage bounds results. |
| Facets, explicit missing values and selection state | Implemented | [Facet gates](../../../foundry-facets.md); producer-specific distinctions need actual output/Reader evidence. |
| Record cards, detail, graph and relationship inspection | Implemented | [Interaction implementation](../../../explorer-interaction-implementation.md); presentation grouping is not identity. |
| Timeline and date-role presentation | Implemented | `src/lib/viewer/smallTimeline.ts`, `largeTimeline.ts`; presentation alone does not supply tabular typing. Optional v2 validates its declared datetime subset separately. |
| Bookmarks and workspace navigation | Implemented | `src/lib/viewer/bookmarks.ts`, `workspaceNavigation.ts`; browser state is not an audit repository. |
| Source inspector and local source exploration | Implemented | `src/lib/viewer/SourceInspector.svelte`; visible source gaps remain explicit. |
| Governed terms and concept navigation | Implemented | [Conceptual navigation](../../../conceptual-navigation.md); similarity does not establish semantic identity. |
| Large-record narratives and endpoint labels | Implemented | [Narrative contract](../../../large-record-narrative-source-contract.md); producer declarations must be retained. |
| Geospatial map and bounded preview | Implemented, scoped | [Map manual](../../../geospatial-map-manual.md); no general reprojection or county completeness inference. |
| Legislation structure/detail and effects | Implemented, scoped | [Legislation acceptance](../../../legislation-runtime-acceptance.md); legal sufficiency remains independent. |
| Learning catalogue, pathways and learner hub | Implemented | [Learning presentation](../../../learning-presentation.md); external curriculum fixtures have conditional tests. |
| Provider datapack presentation | Experimental contract | [Provider datapacks](../../../provider-datapacks.md); individual producer/adoption evidence remains separate. |
| Model enrichment presentation | Experimental, labelled | Keep model-derived evidence distinct from official/normalised source planes. |
| Legacy single-file viewer and browser-compatible docs | Implemented compatibility | [Repository guide](../../../repository-guide.md); main interactive app remains the Reader. |
| Reading help and source-bound explanations | Implemented, scoped | [Reading help](../../../reading-help.md); broader producer passage annotation/review remains open. |
| Reading-help corpus review | Implemented tooling | [Corpus review](../../../reading-help-corpus.md); displaying an explanation does not independently accept it. |
| Evidence workbench | Implemented | [Workbench](../../../evidence-workbench.md); review/export is separate from producer adoption. |
| Passage boundaries and local reference review | Implemented | [Passage contract](../../../evidence-workbench-passage-boundaries-v1.md); producer integration tests need declared local inputs. |
| Local correction/proposal export | Implemented preview boundary | No automatic writeback or official approval is inferred. |
| General user learnability | Acceptance outstanding | Architecture plan D requires five representative participants and retained failures/retests. |
| Human assistive-technology acceptance | Acceptance outstanding | Automated keyboard/layout/axe checks do not discharge a human review. |


---

[Return to the index](../../../feature-status.md)
