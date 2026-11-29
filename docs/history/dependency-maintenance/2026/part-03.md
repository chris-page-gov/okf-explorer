# Integration and security controls — archived record

[Return to the index](../../../dependency-maintenance.md) · [Previous part](part-02.md) · [Next part](part-04.md)

---

<a name="entry-08"></a>

## Reviewed integration on 23 October 2026

The reading-help candidate combines the overlapping Explorer updates from
PRs #160, #165, #168, #169, #170, #171 and #173. The reviewed versions are
Svelte 5.57.1, the Svelte Vite plugin 7.3.1, Vite 8.3.3, PDF.js 6.4.299,
Playwright 1.64.1, axe 4.14.0, devalue 5.9.4 and source-map-js 1.2.2.
Vitest and its matching coverage package move together to 4.1.12, which
addresses the follow-up [manual mock registration](https://github.com/vitest-dev/vitest/security/advisories/GHSA-qxg6-89mg-rqv8)
and [Windows path validation](https://github.com/vitest-dev/vitest/security/advisories/GHSA-xp26-3454-mjgp)
advisories. The dependency guard rejects the earlier 4.1.11 floor.
The newer axe check also exposed label/name mismatches in the learning-hub
link, graph zoom, authority counts and relationship drawer. Their accessible
names now include the visible wording and counts. Graph stack counts already
included in the complete node name are decorative duplicates.
The changed direct dependencies are pinned to those versions. Keep pnpm 10,
the cookie and nanoid controls and the reviewed Rolldown pin. The conditional
devalue override now selects 5.9.4 for older copies.

The bot lockfiles lost the override declarations and omitted the regenerated
SBOM and required documentation. Regenerate their combined lockfile with pnpm,
check the full resolved inventory and rebuild the SBOM. Preserve the preceding
main and reading-help browser receipts under
`validation/dependency-updates/2026-10-23/` before refreshing the current
100-question suite and three local journeys. Browser results remain bound to
their exact application; GitHub CI and deployed identity are separate gates.

A dependency is a library or tool that Explorer uses. `package.json` declares
which versions are permitted; `pnpm-lock.yaml` records the exact versions and
package integrity values selected for a build. Both files matter when reviewing
an automated Dependabot pull request.

<a name="entry-09"></a>

## Preserve the security controls

The [stable component review](../../../stable-component-review-2026-10-23.md) records
the final P0 selections, including Kit 3.1.0, Svelte 5.57.2, Vite 8.3.5 and
svelte-check 4.7.7. Use pnpm 10.34.7, as declared by `packageManager` and
the workflows. CI keeps its existing Node 24 LTS and Node 26 Current lines,
pinned to security releases 24.22.1 and 26.12.1 respectively. The comparison
also states why larger or explicitly governed changes remain proposed.

Use the repository's pnpm 10 toolchain. Run `pnpm install --frozen-lockfile` for
validation: it fails when the manifest and lockfile disagree. During an
authorised update, regenerate the lockfile with pnpm, review every changed
package, then return to frozen installation. Never hand-edit integrity values
or remove a security override to bypass a failing install.

The conditional `cookie@<0.7.2: 0.7.2` override preserves the reviewed fix for
[GHSA-pxg6-pf52-xh8x](https://github.com/advisories/GHSA-pxg6-pf52-xh8x).
Some older bot updates removed this override from the lockfile and selected
`cookie` 0.6.0. `@types/cookie` is a separate type-definition package and must
not be confused with the affected runtime package.
The P0 follow-up replaces the earlier broad override: Kit 3 requires cookie
2.0.1, which must never be downgraded to 0.7.2. The dependency guard checks both
the shared security floor and the framework's required API version.

Vitest and its coverage package must resolve to the same version. The September
baseline used 4.1.11, including the transitive `@vitest/mocker` fix for
[GHSA-82fw-gwwq-j7x9](https://github.com/advisories/GHSA-82fw-gwwq-j7x9).
That advisory concerns development-server file access; a dependency alert is
not evidence that the static Pages site has been exploited. Keep development
servers local and review any change that exposes them to a network.

The September audit also found older transitive copies of `devalue` and `nanoid`.
It introduced conditional overrides selecting devalue 5.9.2 for
[GHSA-9rgm-9g3h-6x36](https://github.com/sveltejs/devalue/security/advisories/GHSA-9rgm-9g3h-6x36)
and nanoid 3.3.18 for
[GHSA-2v37-7h3g-55p8](https://github.com/advisories/GHSA-2v37-7h3g-55p8).
These address denial-of-service conditions involving malformed input or a
zero-sized custom ID request; the audit does not demonstrate an exploitable
Explorer path. The guard checks resolved versions, allowing the temporary
overrides to be removed when reviewed upstream dependencies select safe copies.

`pnpm deps:check` enforces these recorded dependency invariants against the
manifest, package inventory and resolved snapshots. Its regression tests retain
examples of lost overrides, vulnerable duplicate packages and mismatched
coverage. It is a targeted guard, not a replacement for vulnerability alerts or
reviewing upstream changes. Pre-release replacements need an explicit policy
review rather than silently passing the stable-version checks.


---

[Return to the index](../../../dependency-maintenance.md)
