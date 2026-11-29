# Evidence, boundaries and outstanding gates — archived record

[Return to the index](../../../EXPERIMENT_PLAN.md) · [Previous part](part-05.md)

---

<a name="entry-22"></a>

## Evidence and artefacts

The local generation phase has added:

```text
experiments/sharepoint-copilot/
  EXPERIMENT_PLAN.md
  README.md
  VERIFICATION.md
  build_family_word.py
  build_full_corpus.py
  build_full_evaluation.py
  build_pilot_corpus.py
  corpus-manifest.json
  development-cases.v1.jsonl
  full-corpus-manifest.json
  full-corpus-cases.v1.jsonl
  full-corpus-preflight.v1.jsonl
  full-corpus-schedule.v1.jsonl
  agent-c-literal-293-folder-v1-instructions.md
  profiles/
    word-full-v1/
    word-retrieval-v2/
    word-retrieval-v2-all-293/
```

Later tenant-test stages should add:

```text
experiments/sharepoint-copilot/
  results-template.csv
  profiles/
    onenote-page-v1/
  setup/
    sharepoint-checklist.md
    onenote-agent-builder-checklist.md
```

Keep raw Copilot transcripts, screenshots, user identities, tenant details and
licence evidence in a private ignored results directory. Publish only a
redacted aggregate result and representative prompts. Record failures as well
as successes.

Record the charging basis and service-protection interpretation in the
[public trial report](../../../../../docs/sharepoint-m365-copilot-trial.md). Distinguish
Microsoft 365 Copilot-licensed use, which has no
incremental Copilot Credit charge for this employee-facing Agent Builder use,
from a Copilot Studio pay-as-you-go configuration. Under the published
pay-as-you-go example, tenant-graph grounding and a generative answer consume
12 credits, or $0.12 at $0.01 per credit. Reconcile estimates against the
tenant's billed or non-billed consumption record after the reporting delay.

Do not interpret volume throttling as proof of billing exhaustion. Capture the
exact error, concurrency and call-start rate, then apply the operational stop
rule. Resume in a separately labelled phase at lower concurrency without
overwriting failed attempts.

<a name="entry-23"></a>

## Security and publication boundaries

- Use only already-public OKF discovery records and synthetic situations.
- Do not enter personal, operational, safeguarding or casework information.
- Treat all records as discovery aids, not current or personalised advice.
- Do not infer specialist approval from population completeness.
- Test least-privilege access and an inaccessible-record control before wider
  sharing.
- Do not publish tenant names, user identities, sharing links or raw chat logs.
- This experiment generates derivatives from a frozen published snapshot; it
  does not require rebuilding the OKF bundle or changing the public site.

<a name="entry-24"></a>

## Microsoft documentation used for the design

- [Semantic indexing for Microsoft 365 Copilot](https://learn.microsoft.com/en-us/microsoftsearch/semantic-index-for-copilot)
- [Optimise content retrieval](https://learn.microsoft.com/en-us/microsoft-365/copilot/extensibility/optimize-content-retrieval)
- [Add knowledge sources in Agent Builder](https://learn.microsoft.com/en-us/microsoft-365/copilot/extensibility/agent-builder-add-knowledge)
- [Knowledge sources and licensing](https://learn.microsoft.com/en-us/microsoft-365/copilot/extensibility/knowledge-sources)
- [Agent capability prerequisites and licensing](https://learn.microsoft.com/en-us/microsoft-365/copilot/extensibility/prerequisites)
- [Share and manage agents](https://learn.microsoft.com/en-us/microsoft-365/copilot/extensibility/agent-builder-share-manage-agents)
- [Minimum requirements for Microsoft 365 Copilot Chat](https://learn.microsoft.com/en-us/microsoft-365/copilot/microsoft-365-copilot-chat-requirements)
- [Export and import OneNote notebooks](https://support.microsoft.com/en-us/office/export-and-import-onenote-notebooks-a4b60da5-8f33-464e-b1ba-b95ce540f309)
- [Copilot Studio requirements, messages and management](https://learn.microsoft.com/en-us/microsoft-copilot-studio/requirements-messages-management)
- [Manage usage-based billing and Copilot Credits](https://learn.microsoft.com/en-us/microsoft-365/copilot/usage-based-billing-manage-copilot-credits)
- [Copilot Studio error-code troubleshooting](https://learn.microsoft.com/en-us/microsoft-copilot-studio/agents-experience/troubleshooting-error-codes)
- [Plan agent throughput and rate limits](https://learn.microsoft.com/en-us/microsoft-copilot-studio/guidance/plan-agent-throughput-rate-limits)

<a name="entry-25"></a>

## Remaining implementation gates

The local generation and SharePoint scale-development gates are complete. The
next SharePoint step is a frozen independent holdout, with extra coverage for
overlapping family boundaries and clarification behaviour. It must retain the
exact identity and citation gates rather than treating the observed
near-neighbour substitution as correct.

The OneNote content profile, tenant notebook and no-Copilot-add-on user test
remain separate, unexecuted conditions. Do not infer their licence, permission
or retrieval result from the SharePoint trial.

---

[Return to the index](../../../EXPERIMENT_PLAN.md)
