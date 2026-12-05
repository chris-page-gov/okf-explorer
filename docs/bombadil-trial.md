# Local Bombadil trials

The first optional 60-second Chrome trial uses the same synthetic ONS fixture as
the facet Playwright journeys. It varies geography selections, **Keep
unhighlighted**, **Undo keep**, Graph and Reader navigation, reload and Back.
It checks selected record titles against the URL. When a selection or
reduction is active, it compares the displayed counts with the counts
calculated from the fixture rows and the URL's exploration state.

The second optional 60-second trial starts in Graph with the synthetic OKF 0.2
comparison fixture used by the Links Playwright test. It contains three
concepts and four declared relationships. The graph includes two source
assertions, one inference and one normalised cross-reference. The trial
checks edge directions, relationship types and assertion statuses against
the fixture, then checks the details of relationships opened during the run.

Install Bombadil 0.8.0 and use an installed Chrome or Chromium. Put the
Bombadil executable on `PATH` or set `BOMBADIL_BIN` to its absolute path.
[Bombadil 0.8.0 release downloads](https://github.com/antithesishq/bombadil/releases/tag/v0.8.0)

```sh
cd apps/okf-explorer
pnpm install --frozen-lockfile
node tests/bombadil/run.mjs
node tests/bombadil/run.mjs --negative-control
node tests/bombadil/run.mjs --relationships
```

The runner starts the fixture server on `127.0.0.1:4174` and stops it when
the run finishes. The negative control adds one to the expected scope count
after a facet selection. It should exit with a `countsMatchFixture`
violation. To inspect a run, pass the printed trace path to
`bombadil browser inspect`. Traces are stored in the ignored
`apps/okf-explorer/test-results/bombadil/` directory.

Use the trials for exploratory testing alongside the existing browser and
publication checks.

## Graph history regression

After browser Back, the restored history entry can lack saved scroll
information. Explorer’s pinned SvelteKit 3.4.0 patch lets the router record
scroll for that entry so selecting another relationship updates the URL and
Details together. The Playwright regression removes the saved scroll cache
on reload, then uses browser Back and selects another Graph edge.
