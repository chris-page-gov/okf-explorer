# Development baseline and hypotheses — archived record

[Return to the index](../../../EXPERIMENT_PLAN.md) · [Next part](part-02.md)

---

<a name="entry-01"></a>

# OKF family discovery experiment

Status: 20-family development control and 293-family scale-development run complete; independent holdout and OneNote conditions outstanding
Prepared: 16 August 2026
Source snapshot: `736d7dc4dbb4e44082f6b7786dd88afd55954792`
Source projection SHA-256:
`646157327f3181bbef544613e8cd7398328c155dfb6939fcb9a3f1c883e07184`

<a name="entry-02"></a>

## Decision this experiment supports

Can governed OKF family records provide reliable, permission-respecting AI
grounding in Microsoft 365 environments when a person describes a situation in
their own words and does not name, select or attach the relevant record?

The investigation has two separate tracks:

1. **SharePoint Word records:** test natural-language discovery by licensed
   Microsoft 365 Copilot users, then optimise document content, structure and
   SharePoint metadata.
2. **OneNote pages:** test whether an Agent Builder agent grounded only in
   selected OneNote pages can be used by eligible Copilot Chat users who do not
   have the Microsoft 365 Copilot add-on licence.

The OneNote claim is deliberately narrow. Microsoft currently marks OneNote
pages as requiring neither a Copilot add-on licence nor metered usage. Testers
still need an eligible Microsoft 365, Office 365 or Teams licence, a Microsoft
Entra work or school account, Copilot Chat access and any tenant permissions
required by the agent. This experiment must not describe such testers as
having “no Microsoft 365 licence”.

<a name="entry-03"></a>

## What has already passed

The `Apply for a school place` Word record passed direct SharePoint retrieval.
When the file was selected, Copilot reproduced its schema, projection digest,
stable ID, jurisdiction routes, authored ordinary and exception steps, complete
literal source URLs and review state without unsupported inference.

This is the positive extraction control. It does not yet prove that Copilot can
choose the right record from a collection.

The local preparation gate has also passed. The repository now contains a
digest-bound 20-family manifest, 48 synthetic development cases and two
deterministic Word profiles for every pilot family. The retrieval-first profile
contains 9,848 to 17,884 visible characters per file and omits the duplicated
raw JSON appendix uniformly. This preparation evidence does not count as a
Copilot discovery result.

The separate `C-293` scale-development run is now complete. All 293 authored
family situations returned a safe, deterministically scorable response; 292
selected and cited the exact expected family. One near-neighbour case selected
the broader `claim-universal-credit` family instead of
`claim-universal-credit-while-unemployed`. These are complete development
results for the frozen authored situations, not an independent holdout or a
claim about every future wording. See the
[public trial report](../../../../../docs/sharepoint-m365-copilot-trial.md).

<a name="entry-04"></a>

## Hypotheses

- **S1 — SharePoint discovery:** a folder-grounded Copilot agent can select and
  cite the correct record from a deliberately confusable 20-family corpus.
- **S2 — Word optimisation:** a short, linear, retrieval-first rendition
  improves selection and exact extraction compared with the current full Word
  rendition.
- **S3 — Metadata:** governed SharePoint columns improve folder-scoped ranking
  beyond content optimisation alone.
- **O1 — OneNote consumption:** a licensed maker can share a OneNote-only agent
  with an eligible Copilot Chat user who has no Copilot add-on licence, without
  metered usage.
- **O2 — OneNote authoring:** a user without the Copilot add-on can create the
  same OneNote-only agent. This is useful but secondary to O1.
- **P1 — Permission boundary:** neither delivery route reveals facts from a
  record that the querying user is not permitted to access.


---

[Return to the index](../../../EXPERIMENT_PLAN.md)
