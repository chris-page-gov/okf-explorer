# Domain journey and consumer workflow — archived record

[Return to the index](../../../architecture-and-implementation-plan.md) · [Previous part](part-03.md) · [Next part](part-05.md)

---

<a name="entry-07"></a>

### B. Close one domain journey

Use the DWP effective-date research question as a candidate pilot because its
failure is retained. The domain owner must approve its scope and assessment
protocol before treating it as an answerable case. A narrower independently
reviewable question is acceptable if the legal dependency closure remains open.

Acceptance criteria:

- Freeze the source snapshot, question scope, date/jurisdiction roles, rights,
  engine and independent assessor requirements before the candidate run.
- Predeclare at least ten held-back cases, including answerable, ambiguous,
  insufficient, conflicting and budget-limited cases. Keep assessor requirements
  out of retrieval hints; report each case and its limitations.
- For cases expected to be answerable, retain every declared mandatory source,
  qualification and directed dependency. Insufficient cases stay insufficient.
  An unresolved controlling source blocks that case's answerability acceptance.
- Bind any observed model response to the exact evidence package, model/version,
  settings and prompt. An independent specialist assesses every pilot response
  for support, contradictions, omissions, temporal applicability and uncertainty.
- Accept no critical unsupported claim, lost controlling qualification or false
  claim of sufficiency. Record all other errors and the rationale for the pilot
  decision. The small pilot does not establish general domain accuracy.

<a name="entry-08"></a>

### C. Package and test the consumer workflow

Current OpenAI documentation supports [plugins combining skills and MCP](https://developers.openai.com/plugins/build/plugins),
[page-scoped Site tools](https://learn.chatgpt.com/docs/webmcp) and
[multi-step Work tasks](https://learn.chatgpt.com/docs/enterprise/chatgpt-work-overview).
These are integration opportunities reviewed on 23 October 2026, not promises
of availability in every account, model, browser or execution environment.

Reuse Explorer's existing logic through small adapters. Extend the existing
repository-authoring package where appropriate; separately define the consumer
workflow for finding evidence, reading it, inspecting gaps and producing a
source-linked output. Keep browser page tools, remote MCP and file-based use
explicitly distinguishable.

Acceptance criteria:

- A capability preflight records the actual client/version, model where
  observable, execution location, admitted source, engine, available tools and
  limits. Unsupported routes receive an explicit result and a usable human path.
- Test the ordinary human browser route, one actual Codex route and one actual
  ChatGPT route. Name the transport for each. Claim automatic Site-tools support
  only after a genuine invocation in that exact supported host.
- Preserve source, engine, budget and context identity through catalogue reads,
  continuations and outputs. Verify complete reconstruction and compare it with
  the reference package. Instrument clipping where possible; otherwise record
  model-visible completeness as unverified and restrict the compatibility claim.
- Fail closed on changed identities, malformed input, incomplete mandatory reads
  and unavailable evidence. Test recovery and cancellation without silent retries
  or substitution of another source/engine.
- Keep evidence operations read-only. Any proposed correction remains a local
  preview/export until separately reviewed and adopted by the producer.
- Record latency, bytes, tool calls, retries and available usage observations.
  Freeze task-specific resource ceilings before testing. Distinguish estimates
  from billed charges; use included allowance and a zero paid-credit budget
  unless the owner explicitly approves a different amount and scope.

Voice gets its own later gate: actual microphone recognition, spoken source and
uncertainty handling, correction, interruption and end-call behaviour. Typed
input with audio output establishes only that tested mode.


---

[Return to the index](../../../architecture-and-implementation-plan.md)
