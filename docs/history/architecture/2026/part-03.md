# Delivery order and implementation review — archived record

[Return to the index](../../../architecture-and-implementation-plan.md) · [Previous part](part-02.md) · [Next part](part-04.md)

---

<a name="entry-05"></a>

## Priorities and delivery order

The [P0 review](../../../p0-implementation-review-2026-10-23.md) has completed its source
review and implemented six initial corrections, followed by three dependency/toolchain
corrections from the post-merge refresh and stable-component check; exact-candidate assurance and
publication use required CI and deployment gates. B–F remain **proposed**.
Owner roles below are responsibilities to assign, not named appointments.
P1 establishes one dependable domain and client journey. P2
tests reuse and authoring usability. P3 retains bounded research options.

| Item | Priority | Accountable role | Depends on | Completion evidence |
| --- | --- | --- | --- | --- |
| A. Integration and code review baseline | P0 | Explorer maintainer and independent reviewer | Current frozen implementation | Review coverage map, findings and disposition, targeted verification |
| B. One domain evidence-to-explanation pilot | P1 | Domain producer and independent domain assessor | A; blocking findings resolved | Frozen held-back cases, A–H results, specialist assessment and retained responses |
| C. Consumer workflow and client acceptance | P1 | Integration maintainer | A; B's frozen pilot packages | Reproducible workflow package and per-client observations |
| D. Reader and authoring usability | P2 | Product owner and accessibility reviewer | A; B/C baseline | Formative task results, actual Reader evidence and adopted corrections |
| E. Second-domain portability and scale | P2 | Second producer and Explorer maintainer | B and C | Independent producer, shared-engine results and resource measurements |
| F. Optional model rendering and research decisions | P3 | Research lead and independent assessor | B/C; approved protocol and resources | Comparative trial, failure analysis and explicit adoption/defer decision |

<a name="entry-06"></a>

### A. Review the whole implementation through its boundaries

**Source review completed:** see the [findings, corrections and limits](../../../p0-implementation-review-2026-10-23.md).
The [stable component review](../../../stable-component-review-2026-10-23.md) records
the selected stable releases and the separately proposed toolchain and
transport maintenance. Those proposals do not extend this P0 implementation.
The following scope and gates govern the baseline review. Review the whole first-party
implementation in bounded workstreams, then test the interfaces between them.
Recent PR reviews and green checks are useful inputs; they do not replace a
current integration review. Keep reported coverage and exclusions visible.

Start with a frozen commit and an inventory covering application routes,
workers and persistence, context assembly, source loaders, workbench and reading
help, page tools, remote MCP, generators, profile validators, evaluation
runners, CI and publication. Review vendored dependencies through provenance,
lockfiles, advisories and exposure; record exclusions explicitly.

| Workstream | Review questions and required controls |
| --- | --- |
| Source and semantic contracts | Trace authored inputs to generated assertions; check identity, direction, scope, date roles, rights, schema enforcement and compatibility |
| Fetching, parsing and rendering | Trace untrusted descriptors, URLs, source text, archives and proposals; check path/origin/redirect policy, bounded decompression, digests, safe rendering and inert source instructions |
| Assembly and delivery | Check dependency closure, ambiguity, conflict, truncation, canonical package identity, exact continuations, cancellation and resource ceilings |
| Human and tool interfaces | Compare UI, page-tool and remote-service semantics; check focus/navigation state, source explanations, proposal/export boundaries and actual client visibility |
| Build and publication | Check generated-file authority, dependency routing, reproducibility, permissions, locked environments and promotion of the exact assured candidate |
| Evaluation quality | Check assessor independence, negative controls, fixture representativeness, stale receipts, skipped coverage and gaps hidden by aggregate scores |

Acceptance criteria:

- Every inventoried first-party component has a reviewer, risk level, reviewed
  revision, linked findings and explicit coverage or exclusion. Include the
  seams between components, not only individual modules.
- Each finding records severity, trigger, affected invariant, reproduction or
  supporting evidence, corrective action and an appropriate regression check.
  Every workstream receives independent review; authors do not solely approve
  their own fixes.
- All critical and high findings are resolved and verified before broadening
  the pilot. Other findings have a recorded disposition, owner and target
  milestone; unresolved scope is visible in the completion report.
- Negative controls cover changed trust boundaries: corrupt or mixed snapshots,
  unsafe URLs, oversized/expanded inputs, missing dependencies, reversed edges,
  incomplete continuations and source text containing instructions.
- Equivalent frozen inputs yield the expected package identities across
  supported surfaces. Compare a remote service only with its declared paired
  engine; a historical pin is not the current Reader engine by implication.
- The review report separates code/security correctness, domain evidence,
  accessibility, hosting and client acceptance. Any specialist security review
  has a stated scope; no blanket certification follows from this review.

Deliver a dated review report and findings register in `docs/`, with bounded
fixes and their affected-plane checks. Use existing assurance tooling before
adding a new framework. Complete this baseline once, then review subsequent
changes through their dependency impact.


---

[Return to the index](../../../architecture-and-implementation-plan.md)
