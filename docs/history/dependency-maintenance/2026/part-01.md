# Framework and dependency repairs — archived record

[Return to the index](../../../dependency-maintenance.md) · [Next part](part-02.md)

---

<a name="entry-01"></a>

# Maintaining Explorer dependencies

<a name="entry-02"></a>

## Framework maintenance — 23 November 2026

PR #236 updates SvelteKit 3.1.1 to 3.4.0, Svelte 5.57.3 to 5.58.0 and Vite
8.3.6 to 8.3.8. The reviewed plugin patch and security overrides remain in
place. The upstream releases describe changes to routing, compiler output,
hydration and asset handling. Review the [SvelteKit release](https://github.com/sveltejs/kit/releases/tag/%40sveltejs%2Fkit%403.4.0),
[Svelte release](https://github.com/sveltejs/svelte/releases/tag/svelte%405.58.0)
and [Vite release](https://github.com/vitejs/vite/releases/tag/v8.3.8) alongside
the exact lockfile and regenerated SBOM.

The resulting application bytes require fresh deterministic build and Heritage
evidence, plus the full Chrome, Firefox and WebKit acceptance gate. Protected
CI and exact-commit Pages verification remain separate from local checks.

<a name="entry-03"></a>

## Hono dependency repair — 15 November 2026

PR #203 updates the remote service's transitive Hono lock resolution from
4.13.13 to 4.13.18, through `@modelcontextprotocol/node` and the development
SDK. The existing `@hono/node-server` 2.1.6 override is retained. The upstream
[4.13.18 release](https://github.com/honojs/hono/releases/tag/v4.13.18) fixes
validator media-type handling, bounded body buffering, custom mount paths and
static-path decoding. This is an upstream change summary, not a finding that
all four middleware paths are used or exploitable in this service.

The original impact gate correctly rejected a lockfile-only change without
contract-declared documentation or a changelog entry. This candidate adds both
and preserves the gate. Frozen installation, service type/build checks and the
complete pinned-source service suite must pass before merge. Deployment of the
remote Worker remains a separate release boundary: updating this repository
neither replaces its recorded 0.8.0 source/engine pairs nor deploys a Worker.
WCC live checks remain parked; no lending or source-data action is added.

<a name="entry-04"></a>

## Deepmerge removal — 11 November 2026

Alert #92 ([GHSA-gcqx-w48m-w2h4](https://github.com/advisories/GHSA-gcqx-w48m-w2h4))
concerns prototype poisoning in `deepmerge` 4.3.1. Its only consumer here was
the development-only Svelte Vite plugin, which merges repository configuration;
this does not establish a remotely exploitable path in the static Site. Neither
package has a released upstream fix.

The pinned plugin 7.3.1 carries a pnpm patch backported from
[upstream PR #1415](https://github.com/sveltejs/vite-plugin-svelte/pull/1415),
revision `3fb6096650ede5b0d7f8ea9a82edd8849e3e4b76`. It replaces both
configuration merge calls with the proposed internal merge. A scoped dependency
override removes the unused `deepmerge` edge. This is a maintained local
backport, not a claim that the upstream proposal has been released.

Patch context retains upstream whitespace through a scoped Git attribute.
The lockfile binds the patch hash; the SBOM records its path and SHA-256
alongside the original registry package integrity. Tests exercise poisoned
nested and null-prototype inputs, constructor keys, configuration precedence,
array replacement, source isolation and preprocessor behaviour against the
installed patched plugin. The dependency policy rejects any returning copy or
reference to `deepmerge`. Arrays and non-plain values retain their references,
as in the upstream proposal; plain objects are copied recursively.

Run frozen installation from `apps/okf-explorer` so relative patch paths resolve
consistently, as CI does. Replace this backport with a compatible upstream
release only after checking that the dependency is absent and these tests pass.


---

[Return to the index](../../../dependency-maintenance.md)
