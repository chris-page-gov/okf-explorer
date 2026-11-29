# OneNote capability and permissions — archived record

[Return to the index](../../../EXPERIMENT_PLAN.md) · [Previous part](part-04.md) · [Next part](part-06.md)

---

<a name="entry-16"></a>

## Track B — OneNote-only Agent Builder solution

Microsoft currently supports individual OneNote pages in Agent Builder. It
does not support selecting a whole notebook or entering a OneNote page URL.
The practical solution is therefore a governed notebook with one family per
page, accompanied by a repeatable page-selection and agent-configuration
procedure — not a promise that a `.onepkg` file can be imported everywhere.

<a name="entry-17"></a>

### B0. Isolate the licensing question

1. Confirm the no-add-on tester has an eligible base Microsoft 365, Office 365
   or Teams licence, an Entra account and Copilot Chat, but **no Microsoft 365
   Copilot add-on licence**.
2. Ask an administrator to confirm whether Copilot Studio pay-as-you-go or
   Copilot Credits are enabled for the tester. Prefer a test group with metering
   disabled; otherwise capture consumption so a metered call cannot be mistaken
   for a no-add-on result.
3. Use an add-on-licensed maker for the primary test. Test no-add-on authoring
   separately.
4. Configure a new agent with selected OneNote pages only. Disable web search
   and do not add SharePoint, OneDrive, embedded files, email, Teams, People or
   connectors.

<a name="entry-18"></a>

### B1. Implement the OneNote content profile

Create a notebook named `Explore OKF — experimental knowledge` containing:

- one short instructions and governance page; and
- one family per page using the same linear `word-retrieval-v2` content order.

Each family page must begin with the provenance gate, unique record digest,
exact title and stable ID, followed by aliases and authored situations. Keep
ordinary and exception steps separate and show source URLs in full. Avoid
tables for required facts.

Select pages through Agent Builder's file picker. Record the exact selected
page set and agent version; a notebook URL is not a valid substitute.

<a name="entry-19"></a>

### B2. Capability ladder

Run the following stages, stopping if a smaller stage fails:

1. one family page — direct retrieval and extraction control;
2. four near-neighbour pages — natural-language selection;
3. the same 20-family pilot used by SharePoint; and
4. 32 pages — early evidence about scale because Microsoft publishes no
   OneNote-page limit for this feature.

At stages 2 to 4, run the same discovery cases without naming or attaching a
page.

<a name="entry-20"></a>

### B3. Licence and permission matrix

Test these personas separately:

| Persona | Copilot add-on | Direct page access | Purpose |
| --- | --- | --- | --- |
| Licensed control | Yes | Yes | Confirm the agent and pages work |
| Target consumer | No | Yes | Test O1 without a Copilot add-on |
| Permission control | No | No | Determine access behaviour and test leakage |
| Optional maker | No | Yes | Test O2 authoring separately |

The persona table is experimental administration, not retrievable OKF content;
the restriction on tables applies to family pages used for grounding.

O1 passes only if the target consumer can open the shared agent, retrieve and
cite the correct OneNote page, pass the provenance gate and complete the
natural-language test without metered consumption. The permission control must
not reveal inaccessible facts. Record the exact error message when either case
fails.

<a name="entry-21"></a>

### B4. Portability finding

Treat notebook packaging as a separate test. Microsoft's supported web
export/import process applies to notebooks stored on personal OneDrive, not
work or school OneDrive or SharePoint. For organisational use, the initial
delivery should therefore be:

- deterministic source material for each OneNote page;
- a governed page naming and content profile;
- a setup checklist for creating or copying the notebook in the target tenant;
- the exact list of pages to select in Agent Builder; and
- a manifest of source snapshot and per-page digests.

Do not label a local `.onepkg` export as the supported deployment route unless
the portability test proves it in the target environment.


---

[Return to the index](../../../EXPERIMENT_PLAN.md)
