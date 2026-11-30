# Preserved Explorer work reconciliation

Reconciled on 30 November 2026 against GitHub main at
`325d5d1a87cf6c13e9e5913e7f82e5687c90282b`. The original checkout remains
at `e57e2c2e` with all 18 preserved files unchanged. Separate local recovery
copies were checked against the 29 November SHA-256 inventory before work.

## What this change retains

- Main already implements local Ask OKF through a browser adapter. It checks
  the same-origin IPv4 loopback URL, server header, safe relative path, byte
  count, digest and snapshot. Original access labels, package identity and
  byte accounting are retained. Page tools are disabled for local context.
- The preserved proposal to add a loopback audience to the shared resolver is
  superseded by that adapter. Public and remote resolution remain public-only.
- Semantic guidance already merged in [PR #264](https://github.com/chris-page-gov/okf-explorer/pull/264).
  Main’s core 0.3 guidance, v1/v2 installer, safeguards, bounded documentation
  and later navigation changes are retained.
- The two unpublished review documents are captured with historical banners.
  Their original body bytes remain intact; their counts and failed checks
  describe the older checkout. They do not establish current defects or
  independent acceptance.

The [18-file inventory](preserved-file-dispositions-2026-11-30.json) records
each original hash, main hash and disposition. The
[review follow-up](review-follow-up-2026-11-30.md) accounts for all 21 findings.
New regression cases exercise refused origins and references, snapshot
mismatch, shared in-flight loads and retry after server refusal. No runtime,
profile, vendored engine or release version changes are needed.

CI also exposed an existing diagnostic fixture whose real 1 ms deadline
could expire before its mocked DOM read. A controlled test clock now ensures
one read before expiry, retaining all rejection, diagnostic and redaction
assertions. The observer’s actual timeout behaviour is unchanged.

## Checks and remaining gates

The draft PR carries current exact-head check results. A full manual CI run
is required, including the cross-browser matrix, rather than treating a
documentation-only impact plan as full assurance. Local command outcomes and
any environment limits are recorded in the PR separately from CI.

The external build SSD was unavailable during intake and internal storage was
constrained. A local failure or unrun check must remain visible even if Linux
CI passes. No new source acquisition is needed for this reconciliation.

The [remaining-work inventory](../feature-status.md) still owns help/facet
intermittency, local Firefox startup, dependency PR #195, conditional skips,
broader Reader proofs, publisher compatibility and independent acceptance.
The historical review’s architectural proposals are not an agreed backlog.

The publication planner still treats both root semantic guidance paths as
unmapped and selects all planes safely. This confirmed contract-routing gap
remains explicit in finding F13; successful installation does not close it.

WCC live work stays parked; frozen offline regressions may run. TOM and its
derivatives remain Restricted — HMG only in the approved private scope.
Loopback admission is an operator-trust mechanism, not identity verification
or permission to circulate protected material. This PR contains public code
review and handling metadata only. Merge, deployment and a new release are
separate gates.
