# Provenance and validation findings — archived record

[Return to the index](../../../semantic-roadmap-review-2026-11-18.md) · [Previous part](part-01.md) · [Next part](part-03.md)

---

<a name="entry-05"></a>

## First candidate export

`scripts/export_site_provenance.py` projects the Site assembly receipt and
its exact publication identity into deterministic N-Triples. The graph links
the assembly activity to the recorded source commit and publication
configuration, the build script and Explorer manifest, and the generated Site
tree and identity. The graph leaves assembly times unspecified. An optional
`--live-verification` receipt adds the exact browser verification activity,
its verifier, the candidate inputs and the recorded observation time.
An optional `--deployment-job` also consumes the exact GitHub Actions job
JSON from the same verified Pages release. The export records the deployed
Site at its published location, the workflow and software agent, the input
identities, and the start and end of the successful deployment step. The
browser observation must follow that step and match the same Site identity.
Supply the exact successful Pages build job as `--build-job` to record the
conformance check before assembly and attach the observed assembly times.
The jobs must come from the same run and attempt. Independent review
requires its own evidence.
[PROV-O Recommendation](https://www.w3.org/TR/prov-o/)

```sh
uv run --locked python scripts/export_site_provenance.py \
  --receipt .site-components/assembly/site-candidate-receipt.json \
  --identity _site/okf-publication-identity.json \
  --output /tmp/okf-site-provenance.nt
```

<a name="entry-06"></a>

## Candidate SHACL finding identities

`scripts/normalise_shacl_report.py` takes a bound bundle identifier and an
existing SHACL Core validation report in N-Triples. For results with named
focus nodes, shapes and simple paths, it produces deterministic finding IDs
from the bundle, severity, focus, shape, path and constraint. Multiple results
with those same fields share an ID and retain their occurrence count. The
output also records the report's exact SHA-256 and its conformance outcome.
The projection excludes free-text messages and values from the result.

`scripts/run_shacl_core.py` runs the pinned pySHACL version on up to 3,000
N-Triples statements and 256 Turtle shape statements. Supply the data and
shape files and their SHA-256 digests using `--graph`, `--shapes`,
`--graph-sha256` and `--shapes-sha256`. Set the examined bundle IRI with
`--bundle` and write the JSON findings to a fresh `--output` path. The
governed vocabulary provides [named Core shapes](../../../../profiles/governed-vocabulary/v1/shapes.ttl).
The runner uses explicit Core targets and processes the supplied local
graphs. It records the graph and shapes digests, validator and version.
The report SHA-256 binds a deterministic N-Triples projection of named
findings and their occurrences.

Producers still need to bind the exact report to their deployed descriptor.
[SHACL Recommendation](https://www.w3.org/TR/shacl/)

<a name="entry-07"></a>

### Inspect findings in the Explorer

Set the large-corpus descriptor's `@id` to the bundle IRI used in the report.
Declare `entrypoints.shacl_findings` with the projection's descriptor-relative
`path`, exact `bytes` and lowercase SHA-256 in `sha256`. The view checks these
bindings, the bundle identity and each stable finding ID before displaying
the producer's SHACL outcome. It supports up to 2,000 distinct findings in a
2 MiB JSON file. Use the descriptor URL to open the report and share its
`severity`, `finding` and `page` parameters.

Optional `entrypoints.shacl_review` uses the same resource binding. The
review document has schema `okf-shacl-review.v1`, the projection's
`findings_sha256` and a `findings` array. Each row has a known finding
`id`, plain-text `remediation` and one to 16 distinct `sources`. Each
source gives its `bundle` IRI, public `descriptor` URL, `record_route`
and `evidence` URL. Publish every participant in a cross-bundle finding
and use frozen descriptor URLs where available. The view labels the review
as publisher-declared and checks its binding to the findings projection.
The browser Back action restores the selected finding after opening a source
record. A browser retrieval error has its own message. The view displays
recorded outcomes, linking to source assertions for inspection.


---

[Return to the index](../../../semantic-roadmap-review-2026-11-18.md)
