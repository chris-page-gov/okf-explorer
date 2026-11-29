# Build and publication decisions — archived record

[Return to the index](../../../okf-estate-standardisation-tracker.md) · [Previous part](part-03.md) · [Next part](part-05.md)

---

- Regenerating the Explorer semantic bundle and legacy viewer after adding the
  lifecycle profile produced no tracked byte changes. The standardisation work
  therefore remains a governance, application and Site publication change; it
  does not force a semantic bundle or GitHub Release rebuild.
- The first full application gate found the server-rendered learning registry
  still carried pre-validation bundle statuses and the AI Infrastructure 0.4.0
  version. The canonical registry projections were already correct; the small
  application projection was corrected and its existing drift test now passes.
  This is a dependency the initial parallel work allocation had not identified.
- The first hosted Python-contract gate then correctly rejected the heritage
  local-candidate receipt because it still bound the preceding Explorer app
  tree. The existing Site and corpus bytes were reused: installed Chrome reran
  the 100-question evaluation and the tiny, faithful and synthetic journeys,
  then the receipt alone was rebound to the exact current app identity. The
  first journey invocation omitted its declared publication `bundle-root` and
  failed all three paths independently; the corrected invocation passed 3 of 3.
  Future orchestration must carry an application's route and its corpus mount
  as separate declared inputs when the Pages root is a learner landing page.
- Local browser tests initially failed because the managed sandbox denied macOS
  browser rendezvous and loopback sockets. The unchanged suite passed when run
  with its governed browser and loopback permissions. Treat this error class as
  an execution-environment boundary, not a reason to rebuild application bytes.
- The first WCC runner-Chrome attempt linked `chromium.executablePath()` into
  Playwright's browser cache. Playwright Test headless mode resolves a distinct
  `chromium_headless_shell` path, so the Silver job failed before browser
  interaction. The supported `chrome` channel now selects installed Chrome for
  every affected launcher without a download or cache mutation. Installed
  Chrome then exposed a real missing-favicon console error, corrected with a
  self-contained icon. Future adoptions must use an explicit supported channel
  and retain clean-console checks rather than synthesising cache paths.
- GitHub did not attach the corrected WCC branch head to PR #34 even though both
  Git and the GitHub ref API reported `6aa4910b`. Independent repository work
  continued. The stale PR was closed without deleting its branch and replacement
  PR #35 immediately bound the correct head and started fresh checks. Future
  orchestration must compare the PR head OID with the remote branch OID after
  every corrective push and replace only the affected PR if they diverge.
- GitHub did not emit a `push` run or check suite for the GOV.UK Content squash
  commit even though the workflow is active and declares `main`. The reviewed
  pull-request tree and integrated tree have the same Git tree identity. A
  byte-preserving manual recovery attempt failed closed because the workflow has
  no `workflow_dispatch` entry. Future producer CI should provide a reviewed
  exact-ref recovery hook, and orchestration must record missing event evidence
  rather than inventing an integration gate.
- ONS confirmed the repository-specific limit of a generic clean-first rule:
  its generated `bundle/` is intentionally ignored and absent from a clean Git
  tree. The adopted workflow therefore builds it exactly once and transports
  that workspace to Pages. An immutable baseline is a separate design decision,
  not a reason to perform a second masking build.
- Land Registry's first full-test run found one genuine lockstep dependency:
  the new publication-method document increased the current governed inventory
  from 153 to 154 controls, while a legacy-bound test still expected 153. The
  repair updates the current test, architecture and maintenance documentation
  together, while retaining the immutable v0.3.0 release's historical 153-file
  boundary. Bundle, distribution, validation and frozen release bytes remain
  unchanged.
- Explorer's first exact deployed-commit run proved the identity, contract,
  route bytes and structured registry links, then failed the clean-console gate
  because the generated page did not declare its project favicon. Chrome
  requested origin-root `/favicon.ico`, while Pages correctly publishes
  `/okf-explorer/favicon.svg`. The renderer now emits the relative
  `../../favicon.svg` link and the verifier records console message URL, line
  and column. This is an application/Site correction only; no semantic bundle,
  corpus or release rebuild is required.
- Land Registry's first integrated-main run exposed an interaction between two
  fail-closed flags. The reviewed three-file lifecycle exception cleared
  `manual_review_required`, but the same unknown paths still set
  `stage1_review_required`, making immutable maintenance unreachable. Focused
  PR #8 clears both flags only for those exact paths and adds a historical-main
  replay test. All 568 main tests passed and the bundle, distribution,
  validation, source, semantic and schema bytes have zero diff.


---

[Return to the index](../../../okf-estate-standardisation-tracker.md)
