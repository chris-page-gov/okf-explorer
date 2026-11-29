# Quality, inference and navigation — archived record

[Return to the index](../../../semantic-roadmap-review-2026-11-18.md) · [Previous part](part-02.md) · [Next part](part-04.md)

---

<a name="entry-08"></a>

## Candidate quality export

The DQV export reads the same SHACL Core N-Triples. It writes four
measurements for conformance and the occurrence counts for violations,
warnings and information. Each grouped finding produces an annotation with
its named focus, shape, predicate and severity. It binds every measurement
and annotation to the exact report digest and the projection activity. The
projection records the supplied SHACL outcome and leaves assessment of source
accuracy and fitness for use to the reader. [W3C DQV Note](https://www.w3.org/TR/2016/NOTE-vocab-dqv-20161215/)

```sh
uv run --locked python -m scripts.export_shacl_dqv \
  --report report.nt --bundle urn:example:bundle --output /tmp/quality.nt
```

Supply `--report-url` when publishing the same report beside its export.
The two vocabulary examples use Explorer’s **Related material** links to
open both artefacts. The quality graph binds the source by digest and
records the report’s published location. Its annotations identify the
affected concepts by their original IRIs.

<a name="entry-09"></a>

## Candidate subclass inference

`scripts/materialise_subclass_candidate.py` supplies the first bounded
inference rule. Set `--enable-subclass-transitivity` explicitly to apply
`urn:okf:rule:subclass-transitive:v1`. The rule uses asserted subclass links
from one reviewed scope with the governed `official` assertion status. It
retains the source assertions, emits new non-reflexive edges and records the
rule, activity and each supporting assertion with `inferred` status. Its
machine-readable rule manifest records the limits of 2,048 input assertions,
20,000 edge visits and 50,000 support references. The PROV-O graph binds the
activity to the admitted input digest and the exact support for each output.
In Links, users can compare and filter assertion statuses within the visible
selection or current relationship page. Source records retain their existing
assertion status. Rule approval and integration with producer validation and
publication remain open. [OWL 2 Profiles Recommendation](https://www.w3.org/TR/owl2-profiles/)

The worked example takes two subclass statements from W3C PROV-O. The
comparison adds one transitive subclass statement from Revision to Entity
Influence. Select its supporting assertions to see the W3C source for
each direct link. The derivation export includes the rule manifest and
activity for the same inferred statement. [Source-only bundle](../../../../profiles/bounded-inference/v1/asserted.json),
[comparison bundle](../../../../profiles/bounded-inference/v1/comparison.json),
[derivation export](../../../../profiles/bounded-inference/v1/derivation.json)

Reproduce and check the example with
`uv run --locked python -m scripts.build_subclass_inference_example --check`.

For an observed enrichment run, add `--record-execution` to the
materialisation command alongside `--enable-subclass-transitivity`.
The additional PROV graph records real start and end times, the versioned
software agent and its rule plan, and the exact input and deterministic
result digests. The result digest covers the canonical output before the
execution graph is attached. Use the default command for byte-for-byte
reproduction of the logical derivation.

<a name="entry-10"></a>

## Candidate ontology navigation index

`scripts/build_ontology_navigation_index.py` projects explicitly declared
class and property hierarchies, SKOS schemes, terms and mappings from a
bounded N-Triples graph. It binds the publication identifier and graph digest.
Each mapping retains its exact, close, broader, narrower or related predicate.
Declare the index under `entrypoints.ontology_navigation` with a relative
JSON path, exact byte length and SHA-256. The Explorer checks that binding
and the index's source IRI against the descriptor's `@id`. Use the Ontology
view to search labels, choose a term kind, follow declared parents and
children, and filter results to direct children. Select **Include nested
children** to follow the declared subclass, subproperty or narrower-concept
paths within that hierarchy. The scope remains visible while searching.
Mapping filters
preserve the recorded predicate and strength. The view records its search,
filters and selection in the URL and links to the bundle's validation and
assertion-status views. The governed vocabulary example links the exact Reader
record and ontology term in both directions. The published task walkthrough
verified the scoped hierarchy and source journeys. Producer adoption uses
each producer's own reviewed contract and release.

Use the [class and property example](../../../../profiles/bounded-inference/v1/ontology/okf-explorer.json)
to trace six PROV-O terms and four direct hierarchy statements back to
the dated W3C Recommendation. For a class task, open EntityInfluence,
filter to direct children and then include nested children. Revision appears
under Derivation. Its own record retains Derivation as the declared
superclass and links to the source statement. For a property task, trace
wasRevisionOf through wasDerivedFrom to wasInfluencedBy. The view retains
the exact predicate direction and returns from the term record to Ontology.
The published example contains the selected declarations and their source
links. [W3C encoding](https://www.w3.org/ns/prov-o)

The shared browser assurance suite checks that a rerender cannot mix ranking
epochs in one observed result set. Its fixture schedules mutations only when
the ranked rows are read and reports the stage if the run fails.


---

[Return to the index](../../../semantic-roadmap-review-2026-11-18.md)
