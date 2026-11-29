# Producer adoption and work allocation — archived record

[Return to the index](../../../okf-estate-standardisation-tracker.md) · [Previous part](part-01.md) · [Next part](part-03.md)

---

<a name="entry-04"></a>

## Repository adoption

| Repository | Role | Audit | Adoption | Validation | Publication |
| --- | --- | --- | --- | --- | --- |
| `okf-explorer` | Profile, registry and consumer | Complete | Method merged through [PR #109](https://github.com/chris-page-gov/okf-explorer/pull/109) at `f981130c`; audited correction `6060d4a2` prepared | All method gates and focused registry/verifier tests pass; the first live run proved exact bytes and exposed one missing favicon through its clean-console gate | One affected Site build and final exact-main clean-console receipt are mandatory after merge |
| `okf-ai-infrastructure` | Small bundle producer | Complete | Merged through [PR #5](https://github.com/chris-page-gov/okf-ai-infrastructure/pull/5) at `39c82b51` | 64 tests and PR/main contract, semantic and British-English gates passed; no generated-byte drift | Exact-byte Pages and bounded HTTP identity passed; real-browser interaction/console evidence remains backlog |
| `okf-LandRegistry` | Large-corpus producer | Complete | PRs [#7](https://github.com/chris-page-gov/okf-LandRegistry/pull/7) and [#8](https://github.com/chris-page-gov/okf-LandRegistry/pull/8) merged at `4580c9e4` | Exact-main run [32180585401](https://github.com/chris-page-gov/okf-LandRegistry/actions/runs/32180585401) passed impact, all 568 tests, frozen byte comparison and the repaired immutable-maintenance path | No v0.3.0 rebuild, release or deployment |
| `okf-govuk-content` | Large-corpus producer | Complete | Merged through [PR #18](https://github.com/chris-page-gov/okf-govuk-content/pull/18) at `94f5020c` | Full PR assurance passed and the squash tree is byte-identical; GitHub emitted no main-push run, so a recovery hook is backlogged | Manual publication unchanged; latest preview remains at its preceding authorised commit |
| `okf-ons` | Large-corpus producer | Complete | Merged through [PR #11](https://github.com/chris-page-gov/okf-ons/pull/11) at `b0283b0d` | 277 tests, Ruff, one-build bundle validation and assembled OKF gate passed; no tracked generated-byte drift | Main Pages run [32175602027](https://github.com/chris-page-gov/okf-ons/actions/runs/32175602027) passed; immutable-baseline and real-browser limitations remain explicit |
| `okf-uk-government-apis` | Large-corpus producer | Complete | Merged through [PR #4](https://github.com/chris-page-gov/okf-uk-government-apis/pull/4) at `55c7e679` | 39 tests and PR/main contract, checksum and bundle gates passed; no generated-byte drift | Exact-byte Pages and bounded HTTP identity passed; real-browser interaction/console evidence remains backlog |
| `okf-uk-legislation` | Federation producer | Complete | Merged through [PR #12](https://github.com/chris-page-gov/okf-uk-legislation/pull/12) at `93e072f0` | Hosted validation passed all 469 tests; exactly six workflow-bound lifecycle assurance/checksum projections changed, while semantic shards and the frozen release stayed byte-identical | Exact-main Pages run [32179587677](https://github.com/chris-page-gov/okf-uk-legislation/actions/runs/32179587677) and six byte-identical HTTP routes passed; real-browser assurance remains backlogged |
| `okf-uk-living` | Large-corpus producer | Complete | Merged through [PR #35](https://github.com/chris-page-gov/okf-uk-living/pull/35) at `241209d2` | All 240 tests and integrated-tree checks passed; frozen base, corpus, semantic and assurance bytes stayed unchanged | Local-only/manual-owner policy preserved; no deployment, refreeze or exact-head browser receipt claimed |
| `okf-testing` | Conformance fixtures | Complete | Not applicable: local non-Git fixture | Local-only evidence recorded | Not applicable |
| `okf-heritage-coventry-warwickshire` | Immutable derived publication unit | Complete | Future-release template implemented; released bytes excluded | Focused template checks passed | No rebuild of existing releases |
| `okf-els-api` | Public draft bundle producer | Complete | Merged through [PR #6](https://github.com/chris-page-gov/okf-els-api/pull/6) at `811a6881` | 35 tests and deterministic bundle checks passed; no generated-byte drift or build-before-check masking | Exact-main Pages run [32175479631](https://github.com/chris-page-gov/okf-els-api/actions/runs/32175479631) passed; real-browser receipt remains migration-pending |
| `okf-planning` | Public draft bundle producer | Complete | Merged through [PR #2](https://github.com/chris-page-gov/okf-planning/pull/2) at `9941f9e4` | 26 tests, OKF conformance, 280-file integrity and packed candidate passed; one redundant build removed | Exact-main Pages run [32175480025](https://github.com/chris-page-gov/okf-planning/actions/runs/32175480025) passed; real-browser receipt remains migration-pending |
| `OKF-knowledge-catalog` | Upstream specification fork and dependency | Complete | Not applicable | Exact repository identity recorded | Not applicable |
| `ai-engineering-lab-hackathon-london-2026` | Fixture and demonstrator host | Complete | Not applicable as a producer | Exact repository identity recorded | Not applicable as a producer |
| `wcc-domesday-map/okf/warwickshire-public` | Embedded private OKF producer | Complete | Merged through replacement [PR #35](https://github.com/wcc-domesday-map/domesday-map/pull/35) at `ffe92bbc` | 376 tests, 172,257 OKF checks, canonical contract/impact gates and pull-request plus [integrated-main CI](https://github.com/wcc-domesday-map/domesday-map/actions/runs/32176692225) passed; installed Chrome exposed and verified the favicon correction | Private manual publication boundary unchanged; no deployment triggered |
| `ai-infrastructure-wiki-compat` | Legacy compatibility redirect | Complete | Not applicable beyond route preservation | Exact repository identity recorded | Preserve redirect only |
| `govuk-casa/okf` | Experimental embedded Markdown consumer | Complete | Not applicable as a governed producer | Exact repository identity recorded | Not a governed producer |

<a name="entry-05"></a>

## Parallel work allocation

| Workstream | Scope | Dependency | State |
| --- | --- | --- | --- |
| Registry and methodology | Explorer schemas, documentation and generated registry | None | Implementation complete; final generated projection and exact-main gate are this follow-up's remaining publication steps |
| Small-bundle and Land Registry adoption | Repository contracts, CI and repository-specific checks | Explorer profile publication | Complete: AI, APIs, ELS, Planning and Land Registry are merged with their declared main evidence |
| Large-producer adoption | GOV.UK Content, ONS, legislation and living | Explorer profile publication | Complete: all four merged with declared evidence and explicit manual/browser limitations |
| Workbook-source adoption | WCC embedded producer and candidate `.xlsx` family | Explorer profile publication | Replacement PR #35 merged with both hosted gates green; private deployment unchanged |
| Validation and deployment | Repository checks, PRs, merges and live journeys | Applicable adoption changes | Producer evidence complete; Explorer's exact-main Chrome gate determines final public completion |


---

[Return to the index](../../../okf-estate-standardisation-tracker.md)
