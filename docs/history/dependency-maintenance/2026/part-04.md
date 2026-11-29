# Candidate validation and deployment — archived record

[Return to the index](../../../dependency-maintenance.md) · [Previous part](part-03.md) · [Next part](part-05.md)

---

<a name="entry-10"></a>

## Framework and bundler baseline

The September framework baseline used SvelteKit 2.70.3, the Svelte Vite plugin
7.3.0, Svelte 5.57.0, svelte-check 4.7.6 and Vite 8.3.0. The reviewed October
versions are listed above. The P0 advisory follow-up adopts SvelteKit 3.1.0 and
static adapter 4.0.0, moves framework settings into Vite and extends the Kit 3
type configuration. Existing `$lib` imports use explicit Vite and TypeScript
aliases. Deployment polling remains disabled; routes, prerender exceptions and
deterministic versioning are preserved. Node 24 and the existing Svelte, Vite
and TypeScript versions satisfy the new framework's requirements.

Vite uses Rolldown to produce
the static application. The `rolldown: 1.2.9` override keeps its native bindings
on the reviewed version while Vite's permitted range also admits later releases.
Remove or change that pin only after reviewing the new Rolldown release and
testing the resulting build. The conditional nanoid override remains in place;
the current lockfile selects the newer safe copy, 3.3.19.

Framework updates can change generated HTML, CSS and JavaScript even when no
application source changes. Review the exact lockfile and regenerated SBOM,
then run the deterministic build, Site checks and the full Chrome, Firefox and
WebKit browser contract before accepting a candidate. Local checks do not
establish the identity of a later Pages deployment.

For the 25 September update, the 100-question Heritage suite and three local journeys were
run against the rebuilt application. The preceding receipt and results are
retained under `validation/dependency-updates/2026-09-25/pre-framework/`.
The final receipt also binds those browser results to the assembled Site after
the security documentation commit was included; that documentation change did
not change the application or Heritage corpus evaluated in the browser.

<a name="entry-11"></a>

## Review and validate a candidate

1. Start from current `main` on a feature branch. Inspect the complete diff,
   upstream release notes, security advisories and changes in indirectly used
   packages. Do not infer safety from the bot's authorship or a patch-version
   label.
2. Update only the reviewed versions. Keep coupled packages together: Vitest
   with coverage, and Playwright with its core/browser versions. Recheck the
   combined lockfile after integrating overlapping updates.
3. Run the checks below. The software bill of materials (SBOM) is the generated
   inventory of exact package versions and integrity values. Regenerate it
   only after reviewing the lockfile; preserve historical release receipts.
4. Update this documentation and `CHANGELOG.md` when behaviour or the supported
   toolchain changes. Required checks do not exempt dependency updates.
5. Review the exact candidate, pass protected-branch CI, then verify the exact
   merged Pages deployment. Earlier release receipts do not attest to a new
   manifest, lockfile or application build.

```sh
cd apps/okf-explorer
pnpm install --frozen-lockfile
pnpm deps:check
pnpm audit --audit-level=moderate
pnpm sbom
pnpm sbom:check
pnpm check
pnpm test
pnpm test:coverage
```

Run the affected browser journeys too. Changes to Playwright or the application
compiler require the supported Chrome, Firefox and WebKit checks. A failed
inventory check is different from a functional test failure; a skipped browser
check is still missing validation.

Local browser checks own their server and fail if its port is already occupied.
This prevents a different worktree's older application from satisfying the
tests. For parallel work, choose a free port explicitly, for example
`PLAYWRIGHT_PORT=4183 pnpm test:e2e`. Do not stop another task's server or use
its results as evidence for this candidate. The full browser command uses that
port for the application and then the generated Site in sequence. Set
`PLAYWRIGHT_FOUNDRY_PORT` if the Site needs a different free port.

An application rebuild also invalidates the current Heritage browser receipt's
application identity. Follow the [receipt refresh procedure](../../../okf-explorer-evaluation.md)
to run its 100 questions and three local journeys, then materialise a new
receipt from those results. Preserve the previous receipt and result files;
do not change identity hashes by hand or weaken the receipt tests. The
25 September security repair retains its preceding evidence under
`validation/dependency-updates/2026-09-25/pre-security/`.

<a name="entry-12"></a>

## Build and deployment actions

GitHub Actions updates can affect code running during builds or deployment.
Keep actions pinned to complete commit hashes and verify those hashes against
the upstream release. Preserve the existing workflow triggers, pnpm 10 setting
and separate Pages deployment permissions. The reviewed maintenance update
uses `pnpm/action-setup` 6.1.1 and `actions/deploy-pages` 5.0.1; it does not grant
additional permissions. On 11 November 2026, the upstream annotated `v6.1.1`
tag was checked against the pinned commit
`73e46992e05b19abd31f2f3c20e0e7370d762115`. The update changes the setup action
in CI, shadow evaluation and Pages while preserving pnpm 10.34.7 and existing
triggers and permissions. The action's upstream changes concern bootstrap and
cache handling; protected CI and the exact Pages deployment verify its use in
this repository.


---

[Return to the index](../../../dependency-maintenance.md)
