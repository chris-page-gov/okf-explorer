# Feature review archive, part 3

[feature-status index](../../../feature-status.md) · [Previous part](part-02.md) · [Next part](part-04.md)

---

## Historical baselines and interpretation

Pre-existing implementation baseline: `5755359efd54b14a356dbff67d6082db1b195a91`, fetched from GitHub main on 14 November 2026. App release `0.8.1` and Analytical Data `1.0.0-rc.1` are independent versions. This inventory records code/contract maturity separately from domain acceptance, host compatibility, deployment and source completeness. The historical baseline checks are in the [check record](../../../feature-review-2026-11-14.json). The then-unmerged v2 extension is separately bound by the [targeted receipt](../../../analytical-data-v2-targeted-validation-2026-11-14.json) and its final candidate CI; it is not attributed to the older baseline.

Main advanced during this review. Local main was subsequently fast-forwarded to `3f211964` (PRs #206, #207 and #210), and that revision was merged into the inventory/candidate work. The historical baseline check record remains tied to `5755359e`; it does not automatically validate these additions. The later implementation and main assurance above supersede that candidate state.

Implemented means the stated code and local contract exist. Experimental means a bounded candidate exists with unresolved adoption/compatibility. Proposed and deferred mean no accepted implementation is claimed. An acceptance gap can remain against implemented code. Historical documents retain their dated baseline; a title containing “plan” is not a promise that every historical idea is still scheduled.


---

[Return to the index](../../../feature-status.md)
