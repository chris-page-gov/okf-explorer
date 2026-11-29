# Optimisation backlog — archived record

[Return to the index](../../../okf-estate-standardisation-tracker.md) · [Previous part](part-04.md)

---

<a name="entry-07"></a>

## Optimisation backlog

- Decide whether common lockstep tooling should be vendored, packaged or invoked
  from a pinned Explorer revision; avoid an unpinned cross-repository dependency.
- Add cache and timing evidence so impact routing can be evaluated against actual
  CI duration rather than assumed savings.
- Add workbook-folder conformance fixtures and content-free inventories for
  `.xlsx`, `.xlsm`, `.ods` and CSV companions, covering formula, macro,
  hidden-sheet, external-link, provenance, rights and personal-data boundaries.
- Decide and document the lifecycle of candidate or legacy repositories found
  by discovery but absent from the reviewed reconciliation presets.
- Add a shared, commit-pinned post-deployment verifier which uses runner-installed
  Chrome, consumes repository-declared identity and journey checks, and does not
  rebuild candidate bytes.
- Profile the 21-minute UK Legislation validator and the 9-minute ONS test suite
  before sharding; route documentation-only changes only after fail-closed
  dependency classification has evidence.
- Add a reviewed `workflow_dispatch` recovery path with exact-ref reporting to
  GOV.UK Content CI, and investigate why GitHub omitted its integrated-main
  `push` event.
- Triage the four pre-existing GOV.UK Content Dependabot alerts (one high and
  three moderate) independently of this byte-preserving methodology adoption.
- Decide whether ONS should publish an immutable generated-bundle baseline;
  until then, retain one build and never claim a clean pre-build byte comparison.
- Add the Planning Pages shell and `.nojekyll` to a governed checksum catalogue
  without forcing a semantic bundle rebuild.
- Enforce pull-request head identity against the remote branch after corrective
  pushes so stale GitHub bindings cannot hide the reviewed commit.
- Keep the application route and corpus mount as separate declared browser
  inputs; a learner landing page must not be inferred to be the bundle root.
- Harden the estate-registry builder with fail-closed checks for unique backlog
  IDs, valid repository references, single bundle ownership and coherent
  adoption/audit/contract state tuples.
- Refresh immutable GitHub Action pins which still declare the deprecated
  Node.js 20 runtime; legislation's exact-main run showed GitHub forcing those
  actions onto Node.js 24. Review the equivalent estate pins without replacing
  immutable SHAs with moving tags.

---

[Return to the index](../../../okf-estate-standardisation-tracker.md)
