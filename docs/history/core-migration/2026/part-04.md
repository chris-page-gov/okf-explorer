# Discovery and checkout changes — archived record

[Return to the index](../../../okf-0.3-migration.md) · [Previous part](part-03.md)

---

<a name="entry-05"></a>

## Find bundles under a GitHub owner

Run the read-only inventory with an authenticated GitHub CLI session. It pages through every public repository owned by the named account, irrespective of its name, including forks and archives. It records the commit, tree, nested candidate roots and blob identities. The optional index scan also detects bundles that declare their version in Markdown alone.

```sh
uv run --locked python scripts/discover_okf_repositories.py chris-page-gov --inspect-indexes --require-complete --candidates-only > /tmp/okf-candidates.json
jq '.repositories[] | select(.roots | length > 0) | {repository, commit, roots}' /tmp/okf-candidates.json
```

Discovery can find fixtures, configurations, mirrors and multiple roots in one repository. Review their identity, access and publication role before adding a public graph to the [access directory](../../../public-bundle-access.md). The inventory records inaccessible trees and uninspected indexes. Release-only bundles and Markdown bundles without declarations still require separate inspection.

On 23 November 2026 the public scan covered **218 repositories**, including the repository whose first recursive tree response was truncated. The scanner followed its subtrees and inspected eligible Markdown indexes. It found **67 candidate roots in 20 repositories**. Thirteen repositories contained a named graph projection. Twenty-five root indexes declared a version, six at 0.1 and nineteen at 0.2. One repository appeared only through its declared indexes. No eligible indexes remained unchecked. Inspect each root's evidence to distinguish a publication from an example or a contract. [Machine-readable public candidate catalogue](../../../evidence/okf-public-owner-candidates-2026-11-23.json)

A later snapshot, observed at **15:01 UTC on 23 November 2026**, covered
**219 public repositories** and found **69 candidate roots in 21 repositories**.
It recovered four truncated trees and reported no enumeration errors or pending
indexes. The additional public repository was created during the work. The
earlier snapshot above is retained as historical evidence; the two counts
describe different observations. [Later public candidate catalogue](../../../evidence/okf-public-owner-candidates-2026-11-23-1501.json)

Both inventories cover default branches, declared markers and eligible Markdown
indexes. Hidden path components, symlink blobs and undeclared Markdown-only or
release-only sources are outside that discovery scope. Candidate counts are
not conformance or publication-acceptance counts. Authenticated inventories
containing private repository identities remain outside public Git outputs.

<a name="entry-06"></a>

## Impact on the Explorer checkout

Run `uv run --locked python scripts/assess_okf_03_impact.py` to repeat the scan. The baseline held **3,937 tracked Markdown files**. The scan assigned non-hidden paths to the nearest bundle descriptor or version-declaring root and parsed their front matter. Its 12 roots include fixtures and descriptor-only examples. Counts measure source files. Navigation and runtime nodes have their own identities.

| Source group | Typed non-reserved Markdown | Typed reserved files | Migration work |
| --- | ---: | ---: | --- |
| Repository root and unassigned project material | 177 | 1 | Limit the published graph to the producer's configured sources. The earlier scan of its content sections counted 150 typed non-reserved files. Verify identities and all 588 assertions before publishing a new projection. |
| Embedded UK legislation | 72 | 7 | Preserve work and edition identifiers and citation routes when moving substantive index content. |
| Embedded UK Government APIs | 3,412 | 2 | Update the generator and check operation and resource identities across the generated output. |
| Heritage, tiny and synthetic roots | 3 | 3 | Each root has a typed wrapper index. Check wrapper navigation separately from its referenced data. |
| Introductory bundle | 6 | 0 | Exercise authoring and local import with the original Markdown. |
| Five descriptor-only fixture or profile roots | 0 | 0 | Assess their declared data, shards and semantic exports through their own contracts. |

The scan found no parse errors, historical verification events or populated path fields relying solely on the earlier bundle-root fallback in these tracked sources. Independent GitHub producers and their released shards require separate checks. Before a producer declares 0.3, compare its identifiers and evidence digests, regenerate projections from the authored source, and test its deployed Reader and graph links.

The complete authenticated rescan on 23 November 2026 inspected **429 populated repositories** among **463 accessible repositories**. It recovered four truncated tree responses, inspected all eligible indexes and identified **80 candidate roots in 27 repositories**. The other 34 repositories were confirmed empty, with no commits. Every populated repository had a default branch. The owner authorised general foundations for those reservations. All 34 now have verified initial commits and default branches. The final rescan covered all **463 populated repositories**, with zero errors or pending indexes. Their commit and tree identities are recorded in the private recovery evidence. Follow the [repository creation and discovery conventions](../../../repository-conventions.md) for future repositories. Discovery coverage and producer conformance have their own checks.

---

[Return to the index](../../../okf-0.3-migration.md)
