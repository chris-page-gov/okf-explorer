# Decisions on discovery and adoption — archived record

[Return to the index](../../../okf-estate-standardisation-tracker.md) · [Previous part](part-02.md) · [Next part](part-04.md)

---

<a name="entry-06"></a>

## Decisions and conflict log

- The tracker is authored documentation and is not a semantic-graph authority.
- Repository-specific commands remain authoritative. Shared tooling may inspect
  and report them but must not replace them with Explorer commands.
- Existing dirty worktrees, branches and untracked files are preserved. An
  adoption workstream must stop only for the affected repository; independent
  repositories continue.
- Parallel agents do not edit the same repository concurrently unless they have
  disjoint files and an explicit hand-off. Any unexpected overlap is recorded
  here before work resumes.
- Live GitHub discovery is a separate input from the reconciliation presets.
  Four additional `okf-*` repositories and one external registered-bundle host
  were found; no preset list is treated as complete until registry discovery
  and classification reconcile.
- Initial timing evidence found duplicate branch `push` and pull-request CI in
  AI Infrastructure, GOV.UK Content, UK Legislation and UK Government APIs.
  ONS also builds the same bundle twice in one validation path, while building
  before `--check` can mask tracked-output drift. Repository-specific changes
  will preserve required main/tag assurance and check clean state before build.
- Repeated hand-off scans found ignored `.DS_Store` files appearing across
  source, cache and Git-internal directories while command-line work continued.
  Finder involvement is an unproven inference, and repeatedly deleting ignored
  local cache metadata did not provide a stable control. The enforceable
  publication boundary is therefore fail-closed: no such file may be tracked,
  staged, copied into a Site component or present in the assembled Site. Each
  repository hand-off checks those four boundaries without treating unrelated
  ignored local state as a reason to stop other work.
- The semantic Bundle Wiki registry remains a discovery surface for publishable
  bundles. A separate estate registry records every reviewed repository,
  including fixtures, embedded producers, immutable publication units,
  compatibility routes and upstream dependencies. Lifecycle publication scope
  must not be overloaded into a bundle's semantic `status`.
- Adoption is transactionally isolated per repository. The reconciler retains
  its safe all-target preflight default, while estate orchestration invokes one
  repository at a time so a blocked or dirty target does not stop independent
  work.
- Five active producer worktrees already contain substantial, unrelated
  semantic migrations. Their standardisation changes will be prepared in clean
  isolated clones and reviewed as repository-specific commits rather than
  overwriting shared working state.
- The ONS producer supplies the existing workbook-folder precedent: governed
  Excel sources are transformed through an allowlisted, deterministic snapshot.
  This is an input adapter and provenance boundary, not automatic semantic
  authority for cells, formulas or presentation structure.

---

[Return to the index](../../../okf-estate-standardisation-tracker.md)
