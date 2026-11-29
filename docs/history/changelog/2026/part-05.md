# Changelog archive, part 5

[CHANGELOG index](../../../../CHANGELOG.md) · [Previous part](part-04.md) · [Next part](part-06.md)

---

## Unreleased — guarded OKF skills

- Version the two manually invoked OKF+ skills and their pinned upstream files.
- Add a locked-runtime launcher that checks package digests and inspects a
  bounded Markdown snapshot in a read-only, network-isolated process.
- Refuse symlinks, special files, excessive inputs and arbitrary executors.
  Keep independently declared nested bundles separate and inspect asset
  existence without reading asset contents.
- Add a required CI job with live sandbox and deliberate bypass tests. Block
  the existing required check if this job fails, is absent or is skipped.
- Preserve replaced personal skill installations and detect installed drift.
- Document the enforcement boundary and the separate OKF+ semantic and release
  gates in the [guarded skills guide](../../../../docs/okf-skill-enforcement.md).

## Unreleased — Python dependency security

- Require Soup Sieve 4.0.0 or later in the governed Python lock to resolve four
  open Dependabot advisories affecting the `yaml-ld` to Beautiful Soup
  dependency chain. Soup Sieve 4 applies stricter `:has()` parsing, so complex
  selectors may now be rejected. Keep the earlier dated analytical-trial
  receipts bound to the lockfile digest observed when those trials ran.

## Unreleased — application framework maintenance

- Update SvelteKit to 3.4.0, Svelte to 5.58.0 and Vite to 8.3.8. Regenerate
  the dependency inventory and validate the resulting static application,
  retaining the reviewed plugin patch, security overrides and browser gates.

## Unreleased — Hansard public discovery

- Listed the public Hansard OKF 0.3 demonstration in the access directory, with its verified Pages descriptor, digest-matched GitHub fallback and producer discovery routes.

## Unreleased — repository conventions and complete discovery

- Record reviewed producer sources such as Hansard when generated releases are stored outside Git, with a pinned source reference and a public-visibility check.
- Add general repository foundations and explicit locale guidance to the safe bootstrap.
- Recover truncated trees, inspect authenticated owner inventories and fail complete-discovery checks when indexes remain pending.
- Accept declared directory outputs in the semantic reconciler while retaining bounded containment checks.
- Correct the Reader's handling of explicitly declared root routes in released semantic graphs.
- Centralise current and historical specification references and the public bundle catalogues. Record the official 0.3 announcement date of 18 November 2026.
- Document the [repository conventions](../../../../docs/repository-conventions.md) and refresh the public candidate catalogue from explicitly public rows.

## Unreleased — OKF 0.3 Reader support

- Allow an explicitly declared root index route when opening the released OKF+ semantic graph.
- Import standard Markdown directories and resolve their core graph under the 0.3 path rules.
- Use the last meaningful change when calculating trust, preserve verification history and evaluate freshness at the declared instant.
- Add a pinned JSON-LD graph link, a repeatable Chrome evidence check, GitHub owner discovery and a [bundle migration assessment](../../../../docs/okf-0.3-migration.md).

## Unreleased — Pages archive integrity

- Exclude Git repository and GitHub workflow metadata from the Site before
  computing the candidate receipt. GitHub Pages omits these paths when it
  archives the Site. Keep public hidden paths such as `.well-known` available.

## Unreleased — Graph workspace

- Expand Graph to fill the browser viewport, fit the current drawing and
  keep its controls available. Exit to restore the previous layout and
  keyboard focus, or open the focused graph of a hosted bundle in a new tab.

## Unreleased — semantic guidance

- Explain the published Ontology, Validation and Links capabilities in the
  beginner guide. Link the exact release evidence and record the features
  that need further review.

## Unreleased — governed vocabulary examples

- Stage a vocabulary Reader example and a separate missing-label exercise
  with reproducible Ontology, SHACL and Data Quality Vocabulary exports.
- Record the staged semantic work and its remaining release acceptance.
- Add exact successful Pages jobs and live browser verification receipts to
  the Site provenance export.
- Demonstrate bounded subclass inference with two W3C PROV-O source
  assertions, one inferred relationship and an export of its derivation.
- Scope ontology searches to the direct children of a selected term, with
  an explicit option to include terms further down its declared hierarchy.
- Regenerate the analytical trial receipts against the locked SHACL toolchain.
- Declare explicit DCAT-AP landing pages as documents so the export passes
  the official range check.
- Run the DCAT-AP and OpenAPI exporters through their documented module
  commands. Record the exact Pages conformance step and assembly timing
  when the matching build and deployment jobs are supplied.
- Link the vocabulary examples to their exported quality measurements
  and exact source SHACL reports from the Explorer.
- Add a PROV-O class and property navigation example with the source
  declarations, scoped filters and reversible Reader links.
- Record optional timed PROV evidence for a real bounded enrichment run.
  Preserve the deterministic result for users who reproduce the derivation.
- Keep the rank snapshot replay bounded and isolate fixture mutations to
  the rendered result rows.
- Explain typed point-in-time legislation representations in the beginner
  guide. Label a dated record link as the official version and keep the
  official identifier and XML link available.


---

[Return to the index](../../../../CHANGELOG.md)
