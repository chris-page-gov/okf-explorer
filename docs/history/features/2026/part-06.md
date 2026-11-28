# Feature review archive, part 6

[feature-status index](../../../feature-status.md) · [Previous part](part-05.md) · [Next part](part-07.md)

---

## Authoring, tabular data and research

| Feature | Status | Evidence and remaining work |
| --- | --- | --- |
| Authoring profile and domain discovery | Implemented | [Authoring profile](../../../../profiles/authoring/v1/index.md); validate real producer populations and facets. |
| Foundry profile/schema/facet/evaluation checks | Implemented | [Evaluation harness](../../../okf-explorer-evaluation.md); structural checks are not independent domain acceptance. |
| Project Studio eight-stage pathway | Implemented documentation | [Pathway](../../../project-studio/index.md). |
| Integrated guided authoring application | Proposed | No complete application/novice acceptance is claimed. |
| New-author checkpoint/resume/failure/correction journey | Acceptance outstanding | Plan D requires actual producer output and a new author's observation. |
| Second independently authored domain pilot | Proposed acceptance programme | Plan E; existing demonstrations do not automatically satisfy its agreed protocol. |
| Resource/scale and storage decision protocol | Proposed acceptance programme | Measure bytes, latency, cancellation and peak memory before architectural replacement. |
| Analytical Data profile | Experimental `1.0.0-rc.1` | [Rollout](../../../analytical-data-profile-rollout.md); optional tabular contract, not a new universal OKF core. |
| CSV checksum, dialect, declared types, keys and missing-value checks | Implemented in candidate validator | `scripts/check_analytical_data.py`; candidate conformance does not establish analytical utility. |
| Native DfE EES CSV/metadata pair inspection | Implemented in upstream main | [EES Reader](../../../dfe-ees-reader.md), `/data/`; exact sidecar joins, raw/numeric views, bounds and hash-bound download. Separate from the optional analytical manifest/profile and `/inspect-data/`; no upload or automatic conversion/adoption. |
| Frozen Warwickshire and NDL trial | Retained evidence; follow-up parked | [Trial](../../../analytical-data-trial-2026-11-11.md); preserve compatibility gaps and original hashes. |
| Frozen Defra API pagination/time/spatial trial | Retained evidence | [Live-trial report](../../../analytical-live-trial-2026-11-11.md); observation is not general API or county-coverage certification. |
| Data curation and Defra learning | Local assessment | [Curation review](../../../analytical-data-curation-review-2026-11-11.md); source obligations need scoped adoption. |
| Typed datetime validation | Experimental v2 candidate | [Implementation](../../../analytical-data-v2-preview.md): exact nanosecond keys and a declared limited timestamp subset; RC.1 unchanged. Independent adoption remains open. |
| Richer spatial validation | Experimental v2 candidate | Explicit supported CRS/axes/units, decimal-string extents, paired coordinates and vertical datum gaps; no reprojection, geometry or coverage certification. |
| In-browser analytical CSV previews | Experimental local feature | `/inspect-data/` checks one local CSV with bounded resources, escaped literals and explicit gaps. Full schema/package conformance and independent analyst/accessibility acceptance remain separate. |
| RC.1 estate migration | Not automatic | No producer or pinned Reader is silently upgraded by a new candidate. |
| Controlled-language renderer | Isolated experiment | [Experiment](../../../controlled-language-experiment.md); measured wording is not semantic fidelity. |
| Independent rendering/comprehension comparison | Proposed | Plan F requires equal evidence, retained model settings/outputs, negative controls and independent assessment. |
| Reconstructed BEP schema migration | Not adopted | [BEP status](../../../bep-implementation-status.md); production `context_id` is not research `package_id`. |
| Cross-runtime canonicalisation standard | Not demonstrated | Current deterministic serialisation is narrower than independent runtime identity equivalence. |
| PostgreSQL/DBOS storage replacement | Conditional proposal | Benchmarks and migration/replay evidence required; not a prerequisite for current file-backed service. |
| Jev-Mem | Deferred | No implementation or adoption is claimed. |
| Paid model comparison | Not authorised | Included allowance and zero paid-credit budget apply; unattended work is not budget permission. |


---

[Return to the index](../../../feature-status.md)
