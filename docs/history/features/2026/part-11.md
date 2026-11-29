# Feature review archive, part 11

[feature-status index](../../../feature-status.md) · [Previous part](part-10.md)

---

## Dependency follow-up — 15 November 2026

Hono 4.13.18 updates the remote service lock resolution in PR #203; the prior
lockstep failure is corrected by accompanying service/top-level docs and the
changelog. Source-bound service tests can run against the existing immutable
DWP Git objects without network acquisition. Worker deployment and frozen
source/engine pairs remain separate. Exact-head PR and final-main CI outcomes
remain in GitHub rather than being inferred from a lockfile edit.

PR #195 still awaits a fixed stable Playwright browser: the latest 1.65.1
Firefox 1572 crashes in both cross-world ARIA cases on the fresh focused probe.
See the [dependency review](../../../dependency-maintenance.md) and its complete receipt.
This upstream blocker is separate from main's local Firefox startup problem,
help/facet intermittency, external-input skips and independent acceptance.
WCC live work remains parked.

---

[Return to the index](../../../feature-status.md)
