# Tracking and handover for an OKF producer

Give each workstream one short place to resume. Put its next action, owner,
closure condition and evidence revision there. Give open items stable IDs and
retain them when they close. Use the changelog for release decisions. Keep
earlier observations dated and link to the underlying evidence.

## Start or adopt

A new OKF bootstrap includes `docs/resume-work.md`, a tracking manifest and a
portable checker with its dependency lock. Link the handover from the README.
The general repository scaffold has its own conventions.

For an existing producer, run these commands from a reviewed Explorer checkout.
Read the plan before applying it.

```sh
uv run --locked python scripts/okf_repository_bootstrap.py /path/to/producer --adopt-existing --with-tracking
uv run --locked python scripts/okf_repository_bootstrap.py /path/to/producer --adopt-existing --with-tracking --apply
uv run --locked python scripts/okf_repository_bootstrap.py /path/to/producer --adopt-existing --with-tracking --check-adoption
```

The bootstrap creates missing files only. Point `handover` and `indexes` in
`docs/tracking-context.json` at the producer's chosen Markdown paths. Link from
the handover to each index. A long existing page may need migration before the
adoption check passes. Keep authored registers, generated directories and
receipt markers under their existing owners.

## Move an existing record

1. At the reviewed base revision, inventory the original file before editing it.
   Keep its SHA-256 and bookmark list with the migration review.

   ```sh
   uv run --locked --script scripts/check_producer_tracking.py --inventory CHANGELOG.md
   ```

2. Copy the original bytes into dated Markdown parts, in order. Split between
   complete Markdown blocks and keep reference definitions with their uses.
   Sibling parts retain relative paths. For a nested archive, record each
   changed link spelling in `rebased`, from archive spelling to original.
   Keep the original line endings and final newline.
3. Keep the original index URL. Link every part. At every former heading and
   named bookmark, put the link to its exact archived heading first. For example,
   `<a name="review"></a>[Review](CHANGELOG.2026-11.md#review)` preserves
   `CHANGELOG.md#review`. Duplicate headings can have different suffixes after
   splitting. If GitHub and Pages use different fragments, retain both old
   identifiers and point them at a common archive marker. List the added
   marker in `markers`. Put `<a name="entry-03"></a>` on its own line, then a blank
   line and the historical heading. The checker removes only those added markers
   and reverses declared link changes to reconstruct the original bytes.
4. Add the ordered parts and the original digest to `history`. For example,
   replace the digest below with the inventory result.

   ```json
   {
     "index": "CHANGELOG.md",
     "sha256": "<original SHA-256>",
     "parts": [
       "CHANGELOG.2026-11.md",
       {"path": "history/2026/changes.md", "markers": ["entry-03"], "rebased": {"../../source.md": "source.md"}}
     ]
   }
   ```

Keep evidence-pinned handovers in place. Add their `path` and `sha256` to
`pinned` and link to the heading needed for the next decision. Add subsequent
decisions to fresh detail pages. Keep generated walkthrough IDs and links
stable through the producer's own generator and regeneration check.

## Verify and maintain

Run this command at the producer root and add it to the producer's reviewed
pull-request checks. The new scaffold includes a disabled workflow example.
Existing producers keep their CI and register the command in their own
publication contract.

```sh
uv run --locked --script scripts/check_producer_tracking.py
```

In pull requests, fetch the target commit and pass its full ID with
`--base`. This checks each new archive against the pre-change file, protects
accepted history and pins, and detects lost bookmarks on existing indexes.
The disabled example passes GitHub's pull-request base SHA.

Each starting page has a limit of 600 reading words and 24 KiB. A route from
the handover through an index to its detail has a total limit of 1,500 words
and 48 KiB. For a pinned heading the checker counts the section and its
subsections. It checks local Markdown targets, bookmarks, archive destinations
and digests offline once dependencies are installed. Check representative
old bookmarks and task routes in the producer's actual published renderer.
