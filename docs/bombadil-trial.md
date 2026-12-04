# Local Bombadil trial

This optional 60-second Chrome trial uses the same synthetic ONS fixture as
the facet Playwright journeys. It varies geography selections, **Keep
unhighlighted**, **Undo keep**, Graph and Reader navigation, reload and Back.
It checks selected record titles against the URL. When a selection or
reduction is active, it compares the displayed counts with the counts
calculated from the fixture rows and the URL's exploration state.

Install Bombadil 0.8.0 and use an installed Chrome or Chromium. Put the
Bombadil executable on `PATH` or set `BOMBADIL_BIN` to its absolute path.
[Bombadil 0.8.0 release downloads](https://github.com/antithesishq/bombadil/releases/tag/v0.8.0)

```sh
cd apps/okf-explorer
pnpm install --frozen-lockfile
node tests/bombadil/run.mjs
node tests/bombadil/run.mjs --negative-control
```

The runner starts the fixture server on `127.0.0.1:4174` and stops it when
the run finishes. The negative control adds one to the expected scope count
after a facet selection. It should exit with a `countsMatchFixture`
violation. To inspect either run, pass the printed trace path to
`bombadil browser inspect`. Traces are stored in the ignored
`apps/okf-explorer/test-results/bombadil/` directory.

Use the trial for exploratory testing alongside the existing browser and
publication checks.
