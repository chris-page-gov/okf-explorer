# Changelog archive, part 3

[CHANGELOG index](../../../../CHANGELOG.md) · [Previous part](part-02.md) · [Next part](part-04.md)

---

## Unreleased — preserve optional resource counts

- Keep an absent source `resource_count` distinct from zero throughout large
  bundle search, summary and detail views. Show **Not recorded** when the source
  does not report a total, retain explicit zero and empty-result zero, and mark
  loaded subsets without treating them as complete totals.
- Add browser coverage for selecting a valid record with no advertised count
  and for an aggregate with no reported counts, empty results and an explicit
  zero record.
## Unreleased — protected source failure diagnostics

- Retain the final page title, visible text excerpt, URL and document HTTP
  statuses when a genuine Chrome source-page observation fails. Write a
  separate failed diagnostic file and continue to reject the observation;
  success receipts and promotion requirements remain unchanged.

## Unreleased — source-backed publisher labels

- Show a large-corpus publisher's title from the full publisher index when it
  is available. When that index is not loaded, use `publisher_title` only from
  a loaded record whose `publisher` identifier exactly matches the selected
  publisher route, and only after the governed endpoint-label index has had
  priority. Keep advertised missing labels and opaque-identifier safeguards;
  do not infer an organisation name from a slug or fetch more records just to
  label the route.
- Cover exact-identity fallback, governed-label priority and missing-label
  preservation with focused negative controls and real graph-node checks.

## Unreleased — three Heritage 0.3 walkthroughs

- Declare core 0.3 for the full, tiny and synthetic Heritage bundles while
  preserving their distinct frozen source populations and scopes. Keep plain
  logs and reserved indexes outside the concept graph; distinguish the typed
  methodology from complete structured metadata coverage.
- Add a different source-linked question, complete selected evidence, checked
  negative controls, diagram, AI hand-off and Reader manifest for each bundle.
  Preserve designation identity, risk-year precision and synthetic confidence;
  reject source/relationship drift instead of updating the worked answer.
- Pin Explorer 0.9.0 while retaining the 0.5.7 compatibility check and its
  replayable panel selectors. Retain every source and runtime relationship;
  publish the previously restored semantic labels with new graph digests.
- Carry the locked Python toolchain in the publication unit and update its
  workflow templates to use governed uv/Python and pinned Node/pnpm versions.
  Initialise the temporary environment on the runner and persist it through
  `GITHUB_ENV`; runner context is unavailable in a workflow's job environment.
- Give exported reading pages an explicit icon and `en-GB` locale. This fixes
  the observed owner-root favicon 404 without changing data or graph inputs.
- Export the unchanged Python version pin under a visible filename so Pages
  serves every material listed in the publication manifest. Pass the exact
  Python version to every workflow environment synchronisation.
- Keep observations outside immutable candidates and retain the independent
  Heritage repository's attested candidate/promotion release gates. Publication
  and formal release acceptance remain separate from local source compilation.

## Unreleased — study-club 0.3 walkthrough

- Migrate the current six-record fictional teaching bundle to core OKF 0.3.
  Retain all authored record bytes, complete frontmatter and directed reference
  relationships. Preserve unknown nested metadata in Explorer and AI hand-offs.
- Add this bundle's own source-linked visual question, qualified worked answer,
  all five graph references, complete source hashes and absent-path controls.
  Reject stale source quotations and invalid negative controls. Package
  record and reference Reader journeys alongside the portable teaching files.
- Preserve source-relative and root-relative Markdown link maps and reference
  definitions so a room link opens the intended record within Reader. Add the
  actual activity-to-room click as a browser regression after it exposed a
  missing map in the original teaching projection.
- Update the first-bundle exercise and current authoring guidance with the
  new standard and the requirement to keep its worked evidence in lockstep.
  Frozen packages and historical release tags remain unchanged.

## Unreleased — preserve reviewed repository layouts

- Add an explicit adoption foundation check for customised repositories while
  retaining strict starter-template and disabled-CI checks for new scaffolds.
  Preserve existing contract layouts, authored files and reviewed workflows;
  do not create redundant source/generated placeholders beside them.
- Refuse unsafe control paths, duplicate or malformed contract JSON and empty
  foundation files. Report custom schemas and unrun core, semantic, consumer
  and release gates explicitly. Keep command declarations as data and update
  the authoring prompt kit and repository conventions together.

## Unreleased — patched uv certificate trust

- Require uv 0.13.4 in the project, CI bootstrap and isolated command launcher.
  This removes the compromised emSign root from uv's bundled certificate
  store ([GHSA-hq85-5cpj-mr62](https://github.com/astral-sh/uv/security/advisories/GHSA-hq85-5cpj-mr62)).
  Keep CPython 3.12.11, resolved Python dependencies, frozen compatibility
  receipts and existing release tags unchanged. Update current development
  and publication guidance with the reviewed version.


---

[Return to the index](../../../../CHANGELOG.md)
