# Usability, portability and release gates — archived record

[Return to the index](../../../architecture-and-implementation-plan.md) · [Previous part](part-04.md)

---

<a name="entry-09"></a>

### D. Make the journey usable and authorable

Acceptance criteria:

- Test a source-to-bundle-to-Reader workflow on actual producer output. Required
  facets have useful distinctions, explicit missing values and exact single,
  OR, AND and empty-result membership; validate both emitted data and the Reader.
- A new author can follow the documented pathway, resume a saved checkpoint,
  inspect a failure and export a correction without editing generated files.
- Run a formative study with at least five representative participants. At
  least four complete each core discovery/inspection task without intervention;
  all can locate the source and the stated evidence limitation. Record failures
  and retest material corrections. This is a formative gate, not population proof.
- Verify keyboard navigation, visible focus, Escape/focus return, zoom and narrow
  layouts on the affected journey, plus a human assistive-technology review.
  Report automated accessibility results separately.

<a name="entry-10"></a>

### E. Demonstrate portability and bounded scale

Acceptance criteria:

- Add one independently authored second-domain pilot, such as an authorised GIS
  identifier journey. Declare its population, edition, jurisdiction, rights and
  unresolved coverage before interpreting results.
- Run the shared engine without domain-specific branching. Retain relationship
  direction, method, cardinality and date roles; do not infer identity, legal
  access or routing from association alone.
- Exercise small and sharded/indexed inputs, mixed snapshots, absent shards and
  minimum/maximum supported budgets. Record cancellation, peak memory where
  observable, bytes and latency against predeclared ceilings.
- Require measured evidence before choosing a storage replacement, new schema
  or architectural extraction. Prove migration/round-trip preservation and
  historical replay before changing any accepted identity contract.

<a name="entry-11"></a>

### F. Retain optional rendering as research

Acceptance criteria:

- Keep the current controlled-language prototype isolated and retain its original
  evidence. Freeze an independent corpus and questions before any new comparison.
- Give each rendering condition the same complete evidence. Record actual
  generation, exact inputs/outputs, model/settings and any bounded feedback.
- Independently assess source fidelity and human comprehension. Retain negative
  controls that lose meaning despite passing language measurements or retaining
  citation labels. Report insufficient evidence independently of wording quality.
- Adopt a rendering policy only after a documented comparison and review.
  Formal STE compliance, pre-extraction rewriting, restricted-data processing
  and BEP schema/storage changes require their own decisions and evidence.

<a name="entry-12"></a>

## Delivery and maintenance gates

Keep one traceable record for every item: accountable owner, state, dependencies,
candidate/source/engine identities, acceptance results, findings, unrun checks
and next action. Update this inventory and `CHANGELOG.md` when a capability moves
state. A historical pass cannot approve changed bytes or a new client version.

For each implementation change, use the publication dependency graph to select
affected authored sources, generated projections, documentation, tests, browser
journeys and release gates. Preserve historical receipts. Promote only the exact
candidate that passed required checks; verify deployed identity and the intended
journey in a real browser before describing a public experience as verified.

The plan itself is a documentation change: update its entry points and changelog,
check generated projections for drift, run documentation/language and Site link
checks, and inspect the rendered page. It does not authorise model trials,
provider acquisition, private-data transmission or service deployment. Those
activities need the item-specific scope, resources and acceptance protocol first.

---

[Return to the index](../../../architecture-and-implementation-plan.md)
