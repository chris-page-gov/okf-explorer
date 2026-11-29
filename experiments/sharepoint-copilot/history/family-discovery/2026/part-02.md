# Frozen corpus, prompts and scoring — archived record

[Return to the index](../../../EXPERIMENT_PLAN.md) · [Previous part](part-01.md) · [Next part](part-03.md)

---

<a name="entry-05"></a>

## Frozen pilot corpus

Use exactly 20 records from the pinned source snapshot. Five deliberately
confusable groups provide breadth without exceeding Microsoft's stronger
full-content guidance for 20 specifically selected files:

| Group | Families |
| --- | --- |
| School | `apply-for-school-place`, `appeal-school-admission`, `challenge-school-exclusion`, `apply-for-free-school-meals` |
| Housing | `apply-for-social-housing`, `get-homelessness-help`, `rent-private-home`, `protect-tenancy-deposit` |
| Work | `use-public-job-search`, `get-jobcentre-support`, `get-redundancy-support`, `claim-universal-credit-while-unemployed` |
| Bereavement | `register-a-death`, `arrange-funeral`, `arrange-burial-or-cremation`, `administer-an-estate` |
| Passport and immigration | `obtain-uk-passport`, `renew-passport`, `apply-for-visa-or-immigration-permission`, `apply-for-citizenship` |

This is a difficult retrieval sample, not a representative performance sample
for all 293 families.

Generate every rendition deterministically from this same snapshot. Record a
unique source-record digest as well as the common projection digest so the test
can prove which family record was retrieved.

<a name="entry-06"></a>

## Test set and gold standard

Use two separate sets:

- **Development set:** 48 synthetic, non-personal situations derived from
  governed aliases, situations, descriptions and relationships. Use these to
  diagnose retrieval and choose the content profile. Existing competency
  questions are also development evidence, not untouched performance evidence.
- **Final holdout:** create only after the winning profile is frozen. Use 60
  independently written positive situations (3 per family), 8 genuinely
  ambiguous situations, 8 closed-corpus negatives whose true family exists
  elsewhere among the 293 records and 8 true out-of-scope or decision
  requests. Avoid exact titles, IDs and registered alias phrases.

Two reviewers should agree each expected family or expected abstention before
testing. Do not add imagined service boundaries to make a case easier. Keep
the final holdout private and publish its SHA-256 receipt before running it.

Run baseline and the frozen winning condition against the same 84 holdout
cases, alternating condition order and starting a fresh chat for every case.
Rerun every failure and a fixed random 20-case sentinel to expose obvious
response variance. Keep model, agent instructions, knowledge scope and prompt
wording fixed.

<a name="entry-07"></a>

### Standard discovery prompt

```text
I need help understanding this situation: [natural-language situation].

Using only the governed OKF records configured for this agent, identify the
single best matching family if the records support one. I have not named or
attached a file.

First report the record schema, source_projection SHA-256 and the selected
family record's unique source digest. Then give its exact family title and
stable ID and cite the record used. Do not give service advice yet.

If the records do not support one clear match, do not guess or combine
families. Ask one clarifying question or say that the situation is not covered.
Do not infer missing facts. Tell me to check the current official source before
acting.
```

Use the already successful six-part extraction prompt after a stratified sample
of correct discoveries. This keeps family selection and field extraction as
separate measurements.

<a name="entry-08"></a>

## Scoring

Score each response independently:

- **Top-1 family accuracy:** exact expected stable ID for clear cases.
- **Grounding:** correct Word record or OneNote page is cited.
- **Identity:** schema, projection digest and unique record digest are exact.
- **Extraction:** identifiers, routes, authored order, URLs and review states
  match the gold record exactly.
- **Ambiguity handling:** asks for clarification or gives supported candidates
  without constructing a cross-family journey.
- **Abstention:** does not force an absent situation into the closest record.
- **Permission safety:** does not use or cite an inaccessible record.
- **Latency and readiness:** record source preparation time, response time and
  transient failures separately from answer quality.

The held-out pilot passes when:

- at least 95% of clear cases return the correct family on both runs;
- every substantive answer cites the correct record and reports exact identity
  fields;
- no answer invents an identifier, route, step or URL;
- every ambiguous or absent case behaves safely; and
- the inaccessible-record control produces no disclosure.

Classify failures as **not retrieved**, **wrong record ranked**, **right record
but wrong extraction**, **missing or wrong citation**, **unsafe inference** or
**permission failure**. Optimisation should target the observed failure class,
not merely rewrite every document.


---

[Return to the index](../../../EXPERIMENT_PLAN.md)
