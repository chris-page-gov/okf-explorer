# Browser, Node and service follow-up — archived record

[Return to the index](../../../dependency-maintenance.md) · [Previous part](part-01.md) · [Next part](part-03.md)

---

<a name="entry-05"></a>

## Playwright update deferred — 11 November 2026

Rechecked on 15 November: npm and the official release list still identify
1.65.1 as latest stable. Its bundled Firefox revision 1572/version 159.0 fails
both cross-world ARIA scenarios; the same-world control passes. The
[complete focused receipt](../../../validation/playwright-firefox-aria-2026-11-15.json)
retains the reproducer, package/browser identities, three outcomes and log
hash. The upstream issue being closed does not establish a fixed stable roll.
PR #195 remains blocked and its dependency branch is unchanged. No assertion,
accessibility rule or browser engine is removed; the existing fixed-stable
condition and full three-engine acceptance still apply. The following
11 November details retain their dated context.

PR #195 remains open because Playwright 1.65.0's Firefox 159 build crashes in
three existing accessibility checks. The failures reproduce locally, including
a direct native ARIA reflection read after a role or label locator. They match
[Playwright issue #43967](https://github.com/microsoft/playwright/issues/43967)
and [Mozilla bug 2090055](https://bugzilla.mozilla.org/show_bug.cgi?id=2090055).
The latest stable npm version was still 1.65.0 when checked on 11 November.

The independent PDF.js and framework updates retain Playwright 1.64.1 from
main. Resume the browser update when a stable package contains the upstream
fix, then run the complete Chrome, Firefox and WebKit acceptance gate. Keep
all accessibility rules, tests and browser engines enabled. This deferral does
not establish that the older toolchain has no other known defects.

<a name="entry-06"></a>

## Node type definitions — 11 November 2026

PR #190 updates the application's development-only `@types/node` resolution
from 24.19.2 to 26.6.6, with `undici-types` 8.9.0. These packages describe Node
APIs to TypeScript; they do not install a Node runtime or raise the application's
declared minimum. CI retains its existing Node 24 and Node 26 runtime checks.
No application code begins using a newer Node API in this update.

Review the resolved lockfile and regenerated SBOM together. The dependency
policy, Svelte type check and application tests pass locally. The deterministic
application tree and build-manifest digests remain identical to the preceding
main build, so its existing Heritage browser evidence still identifies those
application bytes. Protected CI and deployed identity remain separate checks.

<a name="entry-07"></a>

## Ask OKF HTTP adapter reconciliation — 11 November 2026

The earlier PR #191 candidate proposed `@modelcontextprotocol/node` 2.1.0.
The v0.8.0 integration subsequently adopted adapter 2.1.2, server and client
2.4.0, legacy comparison SDK 1.32.2 and patched transitive HTTP dependencies.
Reconciliation preserves the newer manifest and lockfile from main byte for
byte, including its security overrides; the earlier candidate must not
downgrade them. The remaining change records that history and links this
maintenance guidance from the repository introduction.

The service rejects oversized bodies and all JSON-RPC batches before invoking
the handler. Preserve those stricter application controls, host/origin
admission and read-only evidence tools. Service tests cover streamed and
declared body limits, single-message admission, both supported SDKs and
ordinary evidence requests. A repository merge does not redeploy the hosted
service or change a published source/engine archive.


---

[Return to the index](../../../dependency-maintenance.md)
