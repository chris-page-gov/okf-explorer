# Follow-up to the historical design review

This is a local assessment against main `325d5d1a` on 30 November 2026.
It reconciles the [original review](design-and-code-review-2026-11-28.md)
without upgrading its severity labels or suggested remedies into accepted
requirements. The original review examined a stale core 0.2 checkout;
current Explorer declares core 0.3 and Bundle Wiki v2. Current main uses
uv 0.13.4 and a browser-only loopback adapter.

## Disposition of every finding

| Finding | Current disposition and next step |
| --- | --- |
| F1 — identity helpers | Open proposal. Compare named algorithms and cross-language vectors before consolidating; different serialisations may be intentional. |
| F2 — route size | Open refactoring proposal. Agree a bounded extraction and preserve navigation/state behaviour. |
| F3 — large validators | Open proposal. Reproduce a concrete maintenance problem and protect rejection boundaries before splitting rules. |
| F4 — Python static checks | Open proposal. No lint/type gate is introduced by this PR; scope and baseline need agreement. |
| F5 — graph parsing and corpora | Open proposal. Verify current build configuration and intended single-corpus contract before changing dependencies. |
| F6 — coupled analytical receipts | The guidance-specific mismatch was addressed in #264, retaining historical receipts and renewed validator identities. The helper-extraction proposal remains open. No live data is reacquired. |
| F7 — old latest results | Open evidence hygiene proposal. Retain historic results and links; do not imply a new evaluation occurred. |
| F8 — editorial scope | Open proposal. Historical wording is preserved here deliberately; new explanation uses British English. Default checker coverage is not estate-wide editorial acceptance. |
| F9 — repository split | Open architectural proposal. Requires ownership, compatibility and migration decisions for each publication unit. |
| F10 — permissive types | Open proposal. Define the input/normalised boundary before tightening types. |
| F11 — main CI trigger | Main assurance remains separate from PR assurance; this PR requests a full manual run. No workflow or branch-protection change is made. |
| F12 — typed sample assertions | Open content proposal. Requires authored evidence and semantic review; inferred predicates must not replace reference links. |
| F13 — contract gaps | Open and confirmed for guidance routing: the installer references v1/v2, but both root guidance paths remain unmapped in the publication planner and correctly select all planes. Workflow inventory and structured command proposals need a separate current review. |
| F14 — Python package naming | Open compatibility proposal; no rename or SDK migration. |
| F15 — Node versions | Open toolchain proposal. Do not treat different pinned workflow versions as a demonstrated runtime defect. |
| F16 — duplicate edge forms | Open versioned-contract proposal; no schema field is removed. |
| F17 — rendering parity | Open testing proposal. Any shared fixtures must distinguish intended dialect differences from unsafe output. |
| F18 — dated status and changelog | Main already has bounded history and navigation. Keep these rather than restoring duplicate Unreleased sections. Wider editorial cleanup remains separate. |
| F19 — loopback trust | Addressed in this PR’s context documentation and reconciliation note. The header is operator-controlled; it establishes no HMG identity or circulation authority. |
| F20 — macOS temporary paths | Historical failure report retained; not a claim that 37 failures persist on current main. Preserve symlink rejection protections; resolve any reproducible portability defect separately. |
| F21 — build prerequisites | Full local Python checks must follow the app build where required. Any remaining missing-manifest failure is an environment/prerequisite result, not a passing check. |

## Evidence boundaries

The [original tracker](design-and-code-review-tracker-2026-11-28.md) records
review coverage, not line-by-line inspection or independent acceptance of
every file. Its test counts, metrics, core declarations and evaluation
headlines are historical. The claim that a scenario had no sufficient
contexts applies to its frozen experiment, not every present-day Ask OKF
question or corpus. A green new CI run does not independently validate each
historical architectural finding.

See the [reconciliation](preserved-work-reconciliation-2026-11-30.md) for
current preservation, check and handling gates. No priority or adoption
decision for the remaining proposals is implied.
