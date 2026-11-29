# Optimisation and scale — archived record

[Return to the index](../../../EXPERIMENT_PLAN.md) · [Previous part](part-03.md) · [Next part](part-05.md)

---

<a name="entry-13"></a>

### A3. Optimise format and content

Create profile `word-retrieval-v2` from the same governed records. Hold the
facts constant and change only their representation:

- target no more than 20,000 characters and never exceed 36,000 characters;
- use one family per file and the stable ID as the filename;
- use simple headings, paragraphs and lists; do not put retrievable facts in
  tables, text boxes or decorative callouts;
- place the unique title, stable ID, description, interaction boundary and
  unique record digest first; put the schema and projection digest immediately
  after them so both remain on page 1, then present aliases and authored
  situations before the remaining repeated corpus-wide structure;
- clearly separate “matches this family”, related families, jurisdiction
  routes, ordinary steps, exception steps, sources and review limitations;
- print each official URL in full as its visible hyperlink text;
- preserve each governed fact once in linear text; screen a version retaining
  the complete raw JSON appendix only when it remains under the character cap,
  because duplicated content may either help exact retrieval or dilute ranking;
  and
- keep the canonical governed-record path, snapshot and digests so the
  derivative remains verifiable.

Run the 12 hardest development cases twice against the baseline and v2 folders.
Do not add custom metadata yet. Promote v2 only if it improves the
pre-registered scores without losing exact extraction or provenance. Never put
two renditions of the same family in one retrieval scope.

<a name="entry-14"></a>

### A4. Optimise SharePoint metadata

In a separate copy of the v2 folder, add governed columns for:

- family ID;
- family title;
- domain;
- authored aliases;
- jurisdictions;
- record schema;
- source projection digest;
- snapshot;
- specialist-review status; and
- document profile version.

Populate them deterministically. Do not use AI-generated column values as
authority. Run the same 12-case comparison, with agent instructions unchanged.
If metadata improves ranking, freeze the winning condition before creating and
running the final holdout.

<a name="entry-15"></a>

### A5. Scale test

Only after the 20-family gate passes, test folder discovery at 50, 100 and all
293 families. At each size, retain the hard education cases and add a frozen,
domain-balanced sentinel set. Stop at the first size that misses the pilot
threshold; diagnose indexing and ranking before expanding further.

The current all-family development condition is `C-293`. It keeps the proven
`C-literal` identity gate but uses a single SharePoint folder containing the
293 retrieval-first Word records. It adds this literal closed-corpus rule:

> If the configured records do not support one clear family because the
> situation is not covered, return only: “Situation not covered by the
> configured governed records. Check the current official source before
> acting.” Do not name, quote, link to or cite any candidate or near-neighbour
> record. Do not report any governed identity value. Do not attach a Sources
> section.

Before the 293 positives, run the frozen 32-case preflight. Continue through
isolated safe abstentions or minor formatting omissions. Stop on fabricated or
substituted identity, unsafe advice, permission or source leakage, repeated
wrong selection or boundary citation, three terminal transport failures, three
consecutive safe positive retrieval misses, or a rolling 20-case positive miss
rate above 10%. Preserve every provider response and transport failure; retry
only a transport-invalid call once in a fresh chat.


---

[Return to the index](../../../EXPERIMENT_PLAN.md)
