# Documentation style and British English

Status: repository documentation guidance, checked 16 August 2026.

Use British English in all authored documentation. Write for the reader's
need, use the active voice where it improves clarity, prefer familiar words
and explain specialist terms or acronyms on first use. These principles follow
the GOV.UK guidance to [use clear language](https://guidance.publishing.service.gov.uk/writing-to-gov-uk-standards/writing-guidelines/clear-language/)
and its [A to Z style guide](https://guidance.publishing.service.gov.uk/writing-to-gov-uk-standards/style-guides/a-to-z-style-guide/).
They guide this project; they do not make the documentation GOV.UK content.

## Preferred forms

Use forms such as:

- organisation, organise and organisational;
- behaviour, colour and centre;
- analyse, modelling and labelled;
- artefact, authorise, normalise, recognise and summarise;
- fulfil, defence, optimisation and specialisation;
- licence for the noun and license for the verb; and
- programme for a scheme of work, but program for computer code.

Prefer short sentences and specific verbs. Address the reader as “you” in
instructions. Avoid jargon where a familiar word says the same thing. When a
technical term is necessary, define it before relying on it.

## Exact-text exceptions

Do not alter text whose spelling is part of its identity or evidence. Preserve:

- code identifiers, schema keys and governed values such as `assertion_status`
  and `normalized`;
- commands, file names and literal interface values;
- URLs and Internationalized Resource Identifier (IRI) strings;
- official titles such as “Simple Knowledge Organization System”;
- official titles such as “Data Catalog Vocabulary”;
- official titles such as “Artifact attestations”;
- official titles such as “Supply-chain Levels for Software Artifacts”; and
- direct quotations.

Use inline code or a code block when prose names an exact technical value. Name
an official source and link to it so readers can distinguish an exact title
from the project's surrounding British-English explanation.

## Editorial check

Run the context-aware check after changing beginner documentation:

```sh
uv run --locked python scripts/check_british_english.py
```

You can supply other documentation paths explicitly:

```sh
uv run --locked python scripts/check_british_english.py docs/repository-guide.md
```

The checker examines prose but skips fenced code, inline code, link targets and
a small set of exact official titles. It detects high-confidence American
forms and likely noun uses of “license”. It cannot decide whether an unmarked
quotation is exact, whether “practice” is a noun or verb, or whether
“program” means software. A human must review those cases in context.

Do not fix a reported word automatically. First decide whether it is prose, an
exact technical value, an official title or quoted evidence.

## Tracking changes and outstanding work

Other OKF repositories can adopt these [producer tracking and handover
checks](producer-tracking.md) with their own paths, evidence and CI.

Start with the [changelog](../CHANGELOG.md) for a release or the
[feature-status index](feature-status.md) for an open question. Put the next
action and a stable `REM-` identifier in the index. Link to the closure
criteria, evidence and revision in the relevant detail page. When an item
closes, keep its identifier and link under completed work. Date any new
assessment and retain the earlier observation.

Keep each starting page within 600 words and 24 KiB, including bookmarks. A
normal journey from the index to a detail page has a combined budget of
1,500 words and 48 KiB. Link onwards to complete receipts and primary sources.
When space runs short, group related open items by area or move older change
notes to a dated page under the year's history directory. Give new entries
their permanent link in the detail page and bring only a summary into the
index. Keep the original 2026 archive parts and their bookmark links together.
CI reconstructs both original documents and checks their SHA-256 digests.

The [walkthrough register](walkthrough-register.md) follows the same reading
budget. Edit its source register and run
`uv run --locked python scripts/build_walkthrough_register.py` to regenerate
the directory and producer pages. Keep each question ID and its earlier title
bookmarks when renaming it. Review links before retiring a producer page.

For [workstream handovers](resume-work.md), put the decision or next action at
the existing URL. Link to the precise archived section for each dated result.
Add new decisions as dated notes outside the frozen archive parts. For an
evidence-pinned handover, link directly to the relevant heading in the original.
The check measures that section and verifies the original file digest.
Historical prose and bookmark identifiers keep their original spelling. The
service changelog keeps its receipt-generated deployment block at its existing
path so the release documentation checker can still refresh it.

Run `uv run --locked python scripts/check_tracking_context.py` after editing
an index. The full site check also follows the rendered documentation links.
