# Changelog archive, part 19

[CHANGELOG index](../../../../CHANGELOG.md) · [Previous part](part-18.md) · [Next part](part-20.md)

---

<a name="release-v0-7-0"></a>

## v0.7.0 - 2026-08-12 - Explore OKF authoring and review

- Reviewed the reusable OKF authoring methodology against the completed Land
  Registry retrospective and public graph evidence without reopening that
  producer. Added versioned Authoring Profile v1 controls for readable labels,
  compact graph endpoint indexes, denominator-based useful semantic linking
  and an explicitly non-release Explore OKF feedback stage.
- Made semantic-link coverage identity-bound and fail-closed: declared
  candidate inventories reconcile exactly across outcomes, assertions and
  dereference receipts; mapping strength agrees with its predicate; targets
  remain inside governed URI namespaces without encoded-delimiter bypasses;
  duplicate assertions cannot inflate coverage; and approved observations
  require one approval-grade receipt carrying the canonical complete-result
  digest and exact observation time. The guidance explicitly separates this
  mechanical guarantee from
  the domain review needed to judge whether an eligibility rule omitted an
  entity.
- Added the strict, versioned Explore OKF producer contract, JSON Schemas,
  examples and Python build/validation tooling for snapshot-bound endpoint
  labels and exploratory-publication metadata.
- Added Explorer consumption of integrity-bound endpoint labels across
  route-based views. Opaque generated identifiers now appear as a visible
  **Missing label** quality defect while the route, IRI, type and label
  authority remain inspectable. Source-native record routes and selected
  relationships now survive copied links, reload and browser history.
- Added a persistent exploratory-publication banner, route- and filter-
  preserving feedback links, explicit invalid-contract warnings and fail-safe
  `noindex` behaviour across all Explorer views.
- Fixed the beginner learning-path panel so its final chapter remains reachable
  by scrolling the panel independently of the article. After chapter
  selection, the panel can collapse to a narrow current-chapter rail, expands
  on hover or keyboard focus, and provides an accessible persistent pin. Deep
  section fragments now restore the exact article position after reload in
  Chrome, Firefox and WebKit.
- Updated both copy-ready Foundry prompts, the bundle-authoring guide and the
  beginner explanation, and researched a bounded Coventry everyday-services
  open-data pilot to test the method before reviewing `okf-uk-living`.
- Replaced host-dependent Python and repeated unpinned `pip` installation with
  a committed `uv.lock`, CPython 3.12.11 pin and `uv` 0.12.2 requirement.
  Local guidance and all root workflows now use one locked invocation path,
  with a reusable commit-pinned CI setup action and regression enforcement.
- Kept `requirements-okf.txt` only as the byte-preserved legacy compatibility
  requirements manifest required by the current digest-bound Heritage
  publication-unit contract; its separately versioned host-Python workflow
  does not lock transitive dependencies, while Explorer development and CI no
  longer install from it. Preserved the exact released Heritage
  evaluation-profile bytes while preventing current root workflows and the
  Foundry browser server from using a host interpreter.
- Preserved hidden publication files in the unchanged GitHub Pages artefact,
  including `.nojekyll`, and added a workflow regression assertion. This keeps
  the downloaded release artefact's complete Site tree identical to its
  candidate receipt rather than silently omitting one governed file.
- Separated the editable bundle-URL draft from the committed loaded-source URL
  so an initial asynchronous load cannot overwrite a person's newly typed URL
  or leak unsubmitted text into copied routes and feedback links. Delayed
  registry start-up and slow local-file reads also cannot supersede a later
  explicit load or clear its loading state. Accepted remote and local
  descriptor identities are bound before a later validation or subordinate-
  hydration failure can expose feedback, so that feedback names the descriptor
  actually under review. Added deterministic delayed-registry, delayed-bundle
  and delayed-file browser regressions with exact failure-identity assertions.
  Refreshed the exact-app Heritage consumer evidence and corrected its receipt
  generator to use British-English publication wording.

<a name="release-v0-6-3"></a>

## v0.6.3 - 2026-08-12 - Accurate large-corpus overview counts

- Corrected the unloaded large-corpus overview metric to prefer the declared
  record count over the dataset-grouping count. This prevents 14 Land Registry
  dataset groupings from being labelled as 14 discovery records when the
  bundle declares 2,203 records.
- Preserved compatibility with older bundles that publish only a dataset count
  and added cross-browser regression coverage for bundles whose record and
  dataset-grouping counts differ.

<a name="release-v0-6-2"></a>

## v0.6.2 - 2026-08-11 - Bounded producer search policy

- Added an exact, opt-in `okf-static-search.v2` query policy so a producer can
  declare its component tokeniser, bounded stopwords and integer-rational
  minimum-should-match rule. Manifests without the extension keep strict AND;
  declared policies count unresolved tokens as unmatched, require the stated
  number of distinct token groups and expose the deterministic decision in the
  worker response.
- Added `wait_for_ranked_result` and `ranked_result` to external bundle
  journeys. Both bind a result by its credential-free canonical URL, wait for
  the exact URL query to reach Explorer's settled marker and fail immediately
  when the settled result is absent, while genuine loading retains the bounded
  90-second journey ceiling.
- Covered policy compatibility across strict-AND producers, entity aliases,
  embedded entity prose, typo tolerance, capped query bounds and malformed
  contracts. Added real-browser acceptance tests for delayed settlement and
  prompt settled-empty failure.


---

[Return to the index](../../../../CHANGELOG.md)
