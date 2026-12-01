> Historical local assessment, retained on 30 November 2026. This describes the stale checkout at `e57e2c2e` and its uncommitted files, not current main. Counts, results, severity labels and proposed fixes below are the original reviewer’s observations, not independently accepted findings. See the [current reconciliation](preserved-work-reconciliation-2026-11-30.md) before acting on them. Original wording, including exact identifiers and historical spelling, is retained.

# OKF Explorer — design and code review

Read-only review of `chris-page-gov/okf-explorer`, branch `main` at
`e57e2c2e`, plus the uncommitted working tree present on 28 November 2026.
No repository file was changed. Only checkers that write nothing were run;
results are in §11.4.

Severity labels used in §15: **High** (a correctness, integrity or
maintainability risk worth scheduling), **Medium** (a structural cost that
grows over time), **Low** (consistency or hygiene).

---

## 1. Aims and objectives

### 1.1 Product purpose

The repository's stated purpose (README, `docs/architecture-and-implementation-plan.md`):

> Help a person and their AI find, inspect and reuse knowledge while retaining
> source identity, meaning, authority, rights, dates and visible gaps.

It has two jobs:

1. **Reference consumer (Reader).** A static SvelteKit PWA, *OKF Explorer*,
   that loads Open Knowledge Format (OKF) bundles of any size and supports
   search, facets, graph and relationship inspection, timelines, maps,
   reading help, an Evidence workbench and governed context assembly
   ("Ask OKF").
2. **Profile owner and estate co-ordinator.** It publishes the canonical
   *Bundle Wiki v1* semantic profile and further versioned profiles
   (`profiles/*`), an estate registry of sibling OKF repositories, a public
   bundle access directory and a reconciler that keeps sibling repositories
   in line with the canonical profile.

It also holds sample and evaluation corpora: the AI infrastructure wiki (the
default bundle), UK legislation, UK Government APIs, and Heritage evaluation
fixtures.

### 1.2 Explicit non-goals

The documentation repeatedly states that the following are out of scope, and
the code keeps to this:

- Explorer does **not** run an AI model. Ask OKF assembles evidence; any
  answer is produced by a separate client.
- A passing build or check does **not** establish truth, completeness, legal
  sufficiency or entitlement.
- Search ranking, graph layout and model confidence must never upgrade
  authority, and missing evidence must never become a negative fact.
- Asserted, normalised, inferred, model-derived, synthetic and historical
  material stay on separate planes.

### 1.3 Delivery objectives and maturity

`docs/feature-status.md` (15 November 2026) is the current inventory. It
uses three maturity labels (Implemented, Experimental, Proposed) that are
kept separate from semantic `status`, publication authority and service
health.

| Objective (plan item) | Priority | State |
| --- | --- | --- |
| A. Integration and code review baseline | P0 | Source review done; six corrections plus three toolchain corrections |
| B. One domain evidence-to-explanation pilot | P1 | Proposed |
| C. Consumer workflow and client acceptance | P1 | Proposed |
| D. Reader and authoring usability (five participants) | P2 | Proposed |
| E. Second-domain portability and scale | P2 | Proposed |
| F. Optional model rendering research | P3 | Proposed |

The open work register is REM-01 to REM-11 (help-scroll and WebKit facet
intermittency, local Firefox, Playwright 1.65 regression, restricted TOM
producer proofs, data compatibility, analytical v2 adoption, conditional
skips, independent acceptance, Worker promotion, deferred scope).

**Assessment.** The aims are unusually clear and honest. Claims are tied to
exact commits and scopes, and negative results are kept (for example, the
context-allocation result of **0 sufficient full-corpus contexts**, §12.3).
The main gap between aims and delivery is that every *human* acceptance
objective (B–F) is still outstanding. Engineering assurance is mature;
evidence that the product helps users has not been gathered yet.

---

## 2. Inventory summary

15,623 tracked files; `.git` is 382 MB.

| Area | Files | Size / nature |
| --- | ---: | --- |
| `uk-government-apis/` | 5,819 | Generated OKF corpus |
| `evaluation/` | 4,022 | Heritage fixtures (4,003) and smaller suites |
| `legislation/` | 3,788 | Generated legislation corpus and ontology |
| `experiments/` | 433 | SharePoint Copilot (333 `.docx`), controlled language |
| `apps/okf-explorer/` | 272 | ~36k LOC source, ~15k LOC unit tests, 26 Playwright specs |
| `docs/` | 262 | ~284k words; 150+ guides, 11 ADRs, reviews, postmortems |
| `services/ask-okf-mcp/` | 203 | ~14k LOC including vendored engines and validation candidates |
| `validation/` | 167 | Dated, retained evidence sets |
| `scripts/` | 71 | ~40.7k LOC Python, ~4k LOC Node |
| `tests/` | 71 | ~20.8k LOC Python, 598 test methods |
| `profiles/` | 77 | 11 profile families, versioned |
| `evaluation-foundry/` | 28 | 7 JSON Schemas and fixtures |
| `mcp/` | 4 | Python JSON-RPC retrieval prototype |
| `tools/context-archive/` | 40 | Retained-evidence export and static reader |
| Root | ~30 | Contracts, generated bundles, registries, legacy viewer |

File types: 8,969 JSON · 3,930 Markdown · 1,365 gzip · 335 docx · 284 TS ·
135 Python · 79 MJS · 32 Svelte.

---

## 3. Architecture

### 3.1 Layered model (as designed)

| Layer | Responsibility | Implementation |
| --- | --- | --- |
| Sources and domain authoring | Choose sources; declare coverage, rights, dates, concepts, assertions | Markdown with YAML front matter, YAML-LD, governed source artefacts |
| Build and federation | Validate meaning; generate descriptors, JSON/JSON-LD, shards, indexes, registries | `scripts/*.py`; deterministic projections; independent publication units |
| Evidence assembly | Resolve concepts, follow directed assertions, keep whole evidence within budgets | `apps/okf-explorer/src/lib/context/` (transport-independent engine) |
| Human inspection | Search, filter, navigate, read sources, inspect provenance, propose corrections | SvelteKit Reader, reading help, Evidence workbench |
| Tool delivery | Bounded operations and exact evidence reads | WebMCP page tools; remote MCP service (`services/ask-okf-mcp`) |
| AI-assisted work | Explain, review, create from admitted evidence | External clients only |

### 3.2 Physical architecture

```text
Authored Markdown/YAML-LD ──► scripts/update_viewer.build_graph()
          │                              │
          │                     scripts/build_okf_bundle.py
          │                              ▼
          │          okf-bundle.json | .yamlld | .jsonld  (+ viewer.html)
          ▼                              │
 registry/*.yaml ──► build_okf_registry / build_okf_estate_registry
                                         │
 apps/okf-explorer (SvelteKit static) ──►│ build:determinism + manifest
                                         ▼
                scripts/build_site.py  (data | shell | docs | app components,
                                        content-addressed, cached)
                                         ▼
                        _site/ ──► GitHub Pages (exact candidate only)
                                         ▼
                verify_okf_deployment.mjs (real Chrome journeys)

 External publication units (Heritage) ── okf-explorer-large-corpus.v1 ──► Reader
 services/ask-okf-mcp (Cloudflare Worker / Node) ── vendored, hash-pinned engines
```

### 3.3 Publication lifecycle contract (`okf.publication.json`)

Schema `okf-repository-publication-contract.v1`, validated against
`profiles/publication-method/v1`. It declares:

- **4 source families** with `invalidates` lists.
- **31 authored and 21 generated** path boundaries.
- **8 planes** in a directed acyclic graph:
  `source → semantic → runtime → application → browser → release → deployment`,
  with `documentation` depending on source and semantic.
- **36 command declarations** (`build`, `check`, `test`, `setup`, `verify`),
  treated as *untrusted data* that the planner selects but never runs.
- **Lockstep policy**: 23 controlled paths require a documentation and
  `CHANGELOG.md` change in the same commit. Unknown paths fail closed.
- **CI policy**: impact routing by dependency graph, installed Chrome for
  ordinary runs, Firefox/WebKit only when affected (10-minute install cap).
- **Publication**: `promote-exact-assured-bytes-without-rebuild`.
- **Verification**: real browser, exact commit, identity checks
  (commit, descriptor, SHA-256, route), two journeys, no console errors.

`scripts/okf_publication.py::build_impact_plan` maps changed paths to planes,
takes the downstream closure and, if any path is unknown, selects **every**
plane and command (fail-closed).

**Assessment.** This is the strongest part of the design. It separates
lifecycle (`okf.publication.json`) from meaning (`okf.semantic.json`),
encodes the build graph as data, and makes failure safe by default.
Weaknesses:

- The contract does not cover itself completely. Running the planner on the
  current working tree fails closed because `OKF-SEMANTIC-GUIDANCE.v1.md`
  (new, untracked) matches no declared path. This is correct behaviour, but it
  shows that new root files silently cost a full run until the contract is
  updated.
- `ci.workflow_paths` lists 3 workflows; the repository has 4
  (`link-observation.yml` is missing). If this is deliberate, the contract
  should say why.
- Commands are free-form shell strings, so "untrusted, inspect before
  running" depends on human or agent discipline. An `argv` array form would
  make the rule enforceable by machine.

### 3.4 Semantic contract (`okf.semantic.json`)

- OKF core 0.2 claimed as `conformant`; the Bundle Wiki v1 profile is
  additive.
- `relationship_contract.required_fields` lists 16 fields (id, source/target
  and their IRIs, predicate IRI, kind, labels, assertion status and scope,
  authority, derivation, observed_at, evidence, rights).
- `context_policy: pinned-local-contexts-no-browser-remote-expansion`; the
  build resolves only vendored JSON-LD contexts through
  `okf_semantic.pinned_document_loader`.
- Three generated outputs (`okf-bundle.json`, `.yamlld`, `.jsonld`) must not
  drift from one another; Site assembly rejects drift.

**Observation.** In the default bundle all **588** relationships are
`dcterms:references` with `assertion_status: normalized`, projected from
Markdown links, and all **165** nodes have `trust_tier: unverified`. The rich
assertion machinery (official, inferred and model-derived planes; typed
predicates) is therefore exercised by the Heritage, legislation and DWP
corpora and by tests, not by the repository's own sample. That is honest
(the contract says no domain predicate is inferred from links). But a first
reader of the default bundle sees none of the profile's distinctive value.

---

## 4. Data structures

### 4.1 Authored concept (OKF 0.2 Markdown)

```yaml
---
type: "Glossary term"
title: "API calling"
description: "…"
tags: [glossary]
generated: { by: human:crpage, at: 2026-07-09T09:44:00Z }
aliases: "api calling; api call"
status: stable
---
```

The body is Markdown, and links between concepts are ordinary relative
Markdown links (no wikilinks). `okf_semantic.validate_v02_concept` checks
the core fields, `verified`, `usage_window`, actors and dates. Unknown fields
are kept for forward compatibility.

### 4.2 Runtime bundle (`okf-explorer-bundle.v0`)

```text
{ schema, kind:"okf-bundle", okf_version:"0.2", generated_by, generated_at,
  meta:{ title, default_corpus, corpus_order, profile, semantic_descriptor, … },
  corpora:{ <id>:{ id,label,title,subtitle,root,source_root,markdown_url,
                   sections[], nodes{<path>:Node}, edges[], relationships[],
                   assertion_scope } },
  extensions:{ "okf-semantic-model.v1":{ contexts,id_registry,predicate_registry,schema,status } } }
```

**Node**: `id, route, route_aliases[], semantic_id (absolute IRI), section,
type, title, description, body, status, stale, trust_tier, timestamp,
resource, source, aliases`.

**Relationship assertion (`okf-relationship-assertion.v2`)**: stable `id`
(content-derived IRI), `source/target` with `source_iri/target_iri` and
routes, `predicate` (absolute IRI), `kind`, `label`, `inverse_label`,
`assertion_status ∈ {official, normalized, inferred, model-derived}`,
`assertion_scope ∈ {real-world, synthetic-fixture}`, `authority{class,label,source}`,
`derivation` (rule IRI), `observed_at`, `rights{assertion,source}` and
`evidence[]`. Each evidence item records `source_artifact`, `source_sha256`,
`source_value`, `source_value_sha256`, its canonicalisation rule, `locator`
and `retrieved_at`.

Note: `edges[]` duplicates `relationships[]` one-for-one (588/588) for
compatibility with the legacy viewer. That adds bytes and a second shape to
keep in step.

### 4.3 Large corpus and federation

`src/lib/sources/largeCorpus.ts` consumes sharded descriptors with an
`okf-explorer-large-corpus.v1` runtime contract: snapshots, entry points with
`{path, bytes, sha256, compression}`, a digest-bound `relationship_runtime`
manifest with SHA-256 route buckets, per-plane assertion counts and sorted
assertion-ID digests, and default versus historical/rejected planes. Hard
ceilings are exported constants, for example
`MAX_RELATIONSHIP_ROWS = 300_000`, `MAX_RICH_RELATIONSHIP_CHUNK_BYTES = 8 MiB`,
`MAX_RICH_RELATIONSHIP_EVIDENCE_ITEMS = 16`.

### 4.4 Context assembly (`src/lib/context/types.ts`)

These are strict, closed types: `ContextBudget{max_nodes,max_relationships,max_depth,max_bytes}`,
`ContextRecord{kind: concept|evidence|scope, assertion_status, authority, provenance[], rights, access: public|restricted, evidence_unit?}`,
`EvidenceUnit` (UTF-8 byte-offset spans, each bound to source, extraction
and literal SHA-256), `ContextAssertion`, `ContextRequirement`,
`ContextBinding{index_url,index_sha256}` and `ContextPackage`.

### 4.5 Registries and evidence

- `okf-registry.json` (8 bundles), `okf-estate-registry.json` (17 entries,
  15 backlog items, generated from `registry/okf-estate-registry.yaml`),
  `okf-public-access.json`.
- Receipts: `local-candidate-receipt.json` binds Explorer manifest and tree
  SHA-256, Site tree SHA-256, release roots, determinism comparison, journey
  and question results (gzip plus JSON hashes) and observation time.

### 4.6 Type-strength contrast

`src/lib/types.ts` (`OkfNode`, `OkfRelationship`) is deliberately permissive:
most fields are optional, unions widen to `| string`, and objects carry
`[key: string]: unknown`. The context types are exact. The permissive viewer
types let any input load, but TypeScript then gives the viewer almost no
protection against shape errors. The runtime normalisers in `largeCorpus.ts`
and `smallBundle.ts` carry that burden instead. Consider *parsed* types
(normaliser output) separate from *input* types.

---

## 5. Python build and assurance tooling

### 5.1 Shape

71 scripts in a flat `scripts/` directory. Scripts import one another by
module name (for example `build_okf_bundle` imports `update_viewer` and
`okf_semantic`). There is no package, no `__init__`, and `pyproject.toml`
declares `package = false`. The toolchain is fully locked: CPython 3.12.11,
uv 0.12.2, `uv.lock`, constraint dependencies. Runtime dependencies are
jsonschema, PyLD, rdflib, ruamel.yaml, yaml-ld, markdown-it-py and referencing.

### 5.2 Metrics (AST scan)

| Script | LOC | Functions | Longest function |
| --- | ---: | ---: | --- |
| `reconcile_okf_repositories.py` | 3,872 | 71 | `_validate_rich_relationship_runtime` — **799 lines** |
| `build_heritage_evaluation.py` | 3,603 | 71 | `build_normalized_core` — 283 |
| `build_uk_government_api_okf.py` | 3,505 | 108 | `build_corpus` — 427 |
| `build_heritage_foundry_postmortem.py` | 3,445 | 61 | `render_postmortem` — 435 |
| `build_site.py` | 2,252 | 88 | `render_foundry_page` — 132 |
| `check_evaluation_foundry.py` | 1,787 | 35 | `evaluation_v2_contract_errors` — 357 |
| `check_domain_profile.py` | 1,193 | 21 | `semantic_linking_errors` — **599** |
| `check_promotion_envelope.py` | 1,227 | 13 | `receipt_semantic_errors` — **502** |
| `okf_semantic.py` | 1,561 | 62 | `compile_semantic_relationships` — 112 |

Return-type annotations are close to 100%, except the analytical data
scripts (`check_analytical_data*.py`, `build_analytical_*_trial.py`, 0%).
**No linter, formatter or static type checker** (ruff, mypy, pyright) is
configured, so the annotations are never checked.

### 5.3 Core flow: `build_okf_bundle.py`

1. `update_viewer.build_graph()` parses Markdown, validates OKF 0.2 core and
   resolves links. **The bundle builder depends on the legacy viewer module
   for its graph.** This makes the compatibility artefact upstream of the
   canonical one, which is the reverse of the stated architecture.
2. Normalise nodes (routes, aliases, semantic IRIs) and relationships.
3. Build an IRI-route registry and predicate registry.
4. `build_semantic_document` → YAML-LD and JSON-LD through pinned contexts.
5. `--check` renders in memory and compares bytes, showing a unified diff
   when they differ.

It processes only `config["corpora"][0]`. Further corpora in
`okf.config.json` would be silently ignored.

### 5.4 Cross-script coupling

- `check_analytical_data.py`, `check_analytical_data_v2.py` and
  `build_analytical_live_trial.py` import `reconcile_okf_repositories` (a
  3.9k-line estate tool) for shared helpers.
- `build_heritage_evaluation.py` and `build_legislation_okf.py` import
  `build_uk_government_api_okf`.
- `check_heritage_adversarial.py` imports five sibling scripts, including
  `build_site`.

Shared utilities live inside large leaf scripts. A `scripts/okf_common/`
package (IO, canonical JSON, hashing, URL safety, schema loading) would
remove most of these edges.

### 5.5 Duplicated identity primitives (High)

Content hashes are the system's integrity contracts, but the primitives that
produce them are copied:

- **17** separate canonical-JSON implementations (11 Python, 6 TS/MJS), and
  **29** SHA-256 helpers.
- They are not identical:
  - `heritage_build_io.canonical_json` uses `indent=2, separators=(",", ": ")`
    and returns `str`. `site_component_cache.canonical_json` uses compact
    separators and returns `bytes`. Same name, different bytes.
  - Python variants append `"\n"`; TS variants do not.
  - `context/index.ts::canonicalJson` drops `undefined` keys;
    `sources/releaseDataPlane.ts::canonicalJson` does not, so it would emit
    the invalid JSON text `"k":undefined`.
  - None is RFC 8785 (JCS). Python's `json.dumps(1.0)` gives `1.0` and JS
    gives `1`. Python sorts keys by code point and JS `.sort()` by UTF-16
    code unit. Python-produced and TS-verified digests can therefore differ
    for floats or astral-plane keys.

Each algorithm is named in receipts (for example
`sha256-over-canonical-json-path-bytes-digest-list-v1`), which reduces the
ambiguity. But nothing tests that two implementations claiming the same
algorithm produce the same bytes.

### 5.6 Strengths

- Every generator has a `--check` mode, and CI verifies that generated
  projections are in sync.
- Untrusted-input handling is careful: URL canonicalisation rejects
  credentials, non-web schemes and bad ports; YAML representations are
  validated for cycles; there are bounded reads throughout.
- Errors are collected as lists and reported together rather than stopping
  at the first failure.

---

## 6. Explorer application (`apps/okf-explorer`)

### 6.1 Stack

SvelteKit 3 with `adapter-static`, Svelte 5 (runes), Vite 8, TypeScript 6,
Vitest 4, Playwright 1.64.1 and axe-core. Runtime dependencies are only
`pdfjs-dist` and `yaml`. App version 0.8.1. pnpm 10.34.7 with overrides and
one patched dependency.

### 6.2 Routes

| Route | LOC | Purpose |
| --- | ---: | --- |
| `/` | 262 | Learning home, JSON-LD `LearningResource` |
| `/explore/` | **9,284** | Reader: all view modes, Ask OKF, workbench entry |
| `/evidence/`, `/evidence/passages/` | 598 / 173 | Evidence workbench |
| `/reading-help/`, `/reading-help/corpus/` | 117 / 218 | Reading help |
| `/data/`, `/inspect-data/` | 114 / 101 | Analytical data preview (v1/v2) |

### 6.3 Library modules (`src/lib`)

| Folder | Files | Role |
| --- | ---: | --- |
| `sources/` | 16 | Fetch with byte, timeout, redirect and integrity controls; small bundle; large corpus (3.7k LOC); federation; release data plane; local context (new) |
| `context/` | 20 | Ask OKF engine: index validation, concept resolution, guarded traversal, allocation, delivery, WebMCP |
| `viewer/` | 71 | Presentation helpers and panels: graph, facets, timeline, governed terms, datapacks, endpoint labels |
| `search/` | 14 | Static search, typo tolerance, query policy, worker contract |
| `evidence/` | 19 | Workbench session, passages, reading help, PDF canvas, tool contracts |
| `components/` | 11 | Shared Svelte components |
| `geospatial/`, `legislation/`, `analytical/`, `publication/` | 16 | Domain views |
| `workers/largeSearch.worker.ts` | 1 | Off-main-thread search with typed request/response messages |

### 6.4 The `/explore/` page (High)

`src/routes/explore/+page.svelte` has a 6,560-line `<script>` block with
**411 functions**, **71 `$state`** and **49 `$derived`** declarations,
62 imports and roughly 2,700 lines of markup. It co-ordinates every view mode,
source kind (small, large, legislation, federation), Ask OKF, bookmarks,
routing and hash state, and conversation rendering.

The library extraction is real: many pure helpers live in `viewer/*.ts` with
unit tests. But orchestration and view state remain in one component.
Consequences:

- Every Reader change touches the same file, which drives merge conflicts
  and the impacted-browser-test fan-out.
- Behaviour can only be tested through Playwright; state transitions cannot
  be unit-tested.
- It is hard to see which state belongs to which view mode.

Suggested direction: one Svelte 5 class-based store per concern (source
session, selection and route, search, Ask OKF, view-mode controllers), with
each view mode as its own component receiving the store. The existing
`WorkspaceShell` and `ResultList` components show the pattern.

### 6.5 Security posture

- Markdown is rendered by a custom escape-first renderer
  (`viewer/smallNodePresentation.ts::renderSafeMarkdown`). Links are
  allow-listed to `http:`/`https:` without credentials and get
  `rel="noopener noreferrer"`. All `{@html}` sinks (7) go through it, plus
  one JSON-LD script with `<` escaped. This is sound. It is, however, a
  second Markdown dialect next to Python's markdown-it-py, so rendering
  parity between the Site and the Reader is not guaranteed.
- `sources/fetch.ts`: 64 MiB and 10 MiB byte caps enforced while streaming,
  timeouts, bounded retries, moved-bundle handling.
- Remote YAML-LD contexts are never fetched or expanded in the browser.
- **New (uncommitted) `sources/localContext.ts`** admits *restricted*
  context only when the bundle is same-origin `http://127.0.0.1`, the index
  path is safe and relative, its byte length and SHA-256 match, and the
  response carries `X-OKF-Context-Audience: loopback`. The checks are
  tight. The authorisation is a header that any local server can send, so
  the restricted-data boundary is really "whoever runs a loopback server".
  That matches the documented intent, but the REM-05 handling notes should
  state it. `localhost` and `[::1]` are rejected, which is conservative but
  may surprise users.

### 6.6 Dependency policy

Dev dependencies mix exact pins (`vite 8.3.6`, `svelte 5.57.3`) with ranges
(`@sveltejs/kit ^3.1.1`, `typescript ^6.0.3`, `yaml ^2.9.1`). The lockfile
and `scripts/check_dependency_policy.mjs` govern resolution, but the
manifest's mixed approach makes the policy harder to read. A CycloneDX SBOM
is generated and checked (`release-assurance/explorer.sbom.cdx.json`).

---

## 7. Ask OKF engine and remote MCP service

### 7.1 Context engine (`src/lib/context/index.ts`)

`assembleContext(index, question, budget, binding?, discovery?, audience)`:

1. Preconditions: a question of 1–4,000 characters; the index validated by
   `validateContextIndex`; the budget clamped to maxima; the binding checked
   (HTTP URL and 64-hex digest), otherwise derived from the canonical index
   hash.
2. Resolve concepts within a fixed comparison budget, with truncation
   reported as an omission.
3. Breadth-first traversal over sorted outgoing assertions (deterministic),
   restricted to `CONTEXT_PREDICATES`, with guard decisions per assertion
   (audience, scope, authority). Lazily supplied guard decisions must
   canonically equal recomputed ones.
4. Budget pressure triggers a second *allocation* pass that protects declared
   required paths (`adr-required-evidence-allocation.md`).
5. The result is a `ContextPackage` with retained records and assertions,
   missing requirements, omissions and the binding.

It never generates an answer, so insufficiency stays visible.

### 7.2 Remote service (`services/ask-okf-mcp`, v0.8.0)

- Runs as a Cloudflare Worker (`src/worker.ts`) and on Node (`src/node.ts`),
  using the official MCP server SDK 2.x and zod 4.
- Input and output contracts are JSON Schemas compiled with
  `CfWorkerJsonSchemaValidator` (`contracts.ts`, `deliveryContracts.ts`,
  `graphContracts.ts`).
- Endpoints: legacy three-tool `/okf/mcp`; bounded graph
  `/mcp` and `/graph/mcp` (`plan_okf_evidence`, `read_okf_planned_evidence`).
  Separate handler registries prevent cross-discovery.
- **Frozen engine vendoring**: `vendor/engines/<commit>/` holds exact copies
  of the context engine, each with an `okf-context-engine-manifest.v2`
  recording per-file bytes, SHA-256 and source path. There are three engines
  (b9a3…, c4f2…, d6930…), with a catalogue limit of 3 and a replay limit of 2.
  This allows versioned replay of earlier packages. The app's current
  `index.ts` differs from the newest vendored engine by 49 changed lines
  (partly the uncommitted work), as expected between admissions.
- Validation candidates (`validation/candidates/*`) keep copies of runners
  and loaders as evidence, so the same code appears up to four times. That
  is deliberate, but it inflates search results and review effort.

### 7.3 Python MCP prototype (`mcp/`)

A 341-line newline-delimited JSON-RPC adapter over `okf-bundle.json`
(five `okf.*` operations). The README says it is not MCP-client ready.
**The package is named `mcp`, which shadows the official `mcp` PyPI SDK** if
that is ever installed in the same environment. Rename it (for example
`okf_mcp_prototype`).

---

## 8. Contract-based programming and other patterns

### 8.1 Design-by-contract inventory

| Mechanism | Where | Notes |
| --- | --- | --- |
| Declarative repository contracts | `okf.publication.json`, `okf.semantic.json`, `okf.config.json` | Validated against versioned profile schemas |
| JSON Schema (Draft 2020-12) | `profiles/*/v*/*.schema.json`, `evaluation-foundry/schemas/` | Every generated assertion is validated, not a sample |
| Runtime preconditions | `assert(...)`, `validate*` in `context/`, `largeSearchContract.ts`, `largeCorpus.ts` | Fail fast with messages; frozen limit objects |
| Postconditions and invariants | `--check` byte equality; Site manifest ownership; plane-root validation | Generated equals regenerated |
| Typed protocol contracts | MCP input/output schemas; worker message union | |
| Runtime acceptance contracts | `runtime_acceptance_contract.mjs`, `external_bundle_acceptance_contract.mjs`, with tests | Contracts on browser journeys |
| Evidence contracts | receipts, promotion envelopes, `check_promotion_envelope.py`, `check_release_policy.py` | Bind exact bytes to observations |
| Lockstep contract | `check_documentation_lockstep.py` | Docs and changelog change with controlled code |
| Vendor locks | `profiles/bundle-wiki/v1.vendor-lock.json`, `predicate-registry/v2.lock.json` | Byte-for-byte profile mirrors |

### 8.2 Recurring patterns

- **Content addressing everywhere.** Site components, engine manifests,
  release roots, evidence IDs (`…/markdown-reference/<sha256>`) and context
  IDs (`urn:sha256:…`).
- **Fail closed.** Unknown paths select every plane; unknown audiences are
  treated as public; missing input is never counted as a pass.
- **Planner, not executor.** Impact planners emit command IDs; runners
  separately decide whether to execute them.
- **Exact-candidate promotion.** Build once, assure, promote the same bytes.
  Receipts sit *outside* the candidate to avoid self-reference.
- **Evidence immutability.** Earlier receipts are kept byte for byte under
  `validation/<topic>/<date>/pre-*/` with SHA-256 inventories.
- **Bounded resources.** Exported ceilings for bytes, rows, chunks, depth
  and question length; all reads are streaming-bounded.
- **Planes and provenance.** Assertion status, scope and authority classes
  travel with every datum; presentation may never merge planes.
- **Determinism.** Sorted keys and iteration order; a fixed `generated_at`
  taken from content; determinism builds (`build:determinism`) compared by
  tree hash.
- **Additive profiles.** Small core plus versioned optional profiles, with
  unknown fields preserved.

**Assessment.** The patterns are consistent and well motivated. The risk is
in implementation: the identity primitives that hold them together are
duplicated (§5.5), and much of the contract logic sits in a few very long
validation functions (§5.2), which are the hardest code to review.

---

## 9. Modularisation and code organisation

### 9.1 Repository-level

The repository holds at least six concerns: Reader app, MCP service, Python
tooling, profiles, sample and evaluation corpora (~13.6k generated data
files), and a large documentation and research estate. `PUBLICATION.md`
already moved the Heritage corpus into its own publication unit, which
shows the right direction. Candidates for the same treatment:
`uk-government-apis/` (5,819 files), `legislation/data/` (3,708),
`evaluation/heritage/` (4,003) and `experiments/sharepoint-copilot`
(333 `.docx`). Together these make most of the clone size and slow every
`git ls-files`-based tool, including the impact planner and searches.

### 9.2 Code-level hotspots

| Hotspot | Size | Issue |
| --- | --- | --- |
| `routes/explore/+page.svelte` | 9,284 LOC | Orchestration monolith (§6.4) |
| `sources/largeCorpus.ts` | 3,690 LOC | Loading, validation, normalisation and caching in one module |
| `reconcile_okf_repositories.py` | 3,872 LOC | Estate reconciliation plus shared helpers imported by unrelated scripts |
| `types.ts` | 1,699 LOC | One shared type file for all domains |
| Long validators | 500–800-line functions | Unreviewable as a unit |

### 9.3 Good boundaries

- `context/` is a transport-independent engine shared, by vendoring, with
  the MCP service, with strict types and its own tests.
- Contracts for the search worker are in their own module
  (`largeSearchContract.ts`).
- Profiles are versioned folders with schemas, READMEs and locks.
- Python tooling under `uv` is fully reproducible.

---

## 10. Texts and documentation

### 10.1 Volume and structure

About 284,000 words in `docs/`, 11 ADRs, a documentation map
(`docs/index.md`), a 28-chapter beginner guide (published as HTML with
contents), an onboarding track, persona and user-journey documents, manuals
for legislation, the map and search, 43 postmortem files, and dated reviews.
`CHANGELOG.md` is 139 KB. `llms.txt` and `/.well-known/okf.json` support
machine discovery.

### 10.2 Quality

- The plain-English and GOV.UK alignment is strong in onboarding and
  beginner material. Limitations are stated carefully and consistently.
- The style is evidence-first: almost every claim names its scope, commit
  and what it does *not* establish. This is rigorous, but it makes many
  pages long and repetitive for a newcomer. The README itself now ends with
  two dated status sections (15 November 2026). Those belong in
  `feature-status.md`, with the README linking to them.

### 10.3 British English enforcement (Medium)

`check_british_english.py` checks only `docs/beginners/` and
`docs/documentation-style.md` (27 files) by default, and it passes. Run over
all of `docs/`, `README.md` and `PUBLICATION.md`, it reports **183
findings**. They are concentrated in dated and historical documents
(`postmortems/heritage-foundry-2026/postmortem.md` 24,
`heritage-evaluation-report.md` 21, `viewer-capability-parity-2026-07-24.md`
19, `ontology-and-semantic-graph-architecture-2026-07-24.md` 18). AGENTS.md
asks for British English in *all* human-readable material and review on
every touch. Either widen the default scope with an explicit
historical-exemption list, or record the exemption policy in the style guide.

### 10.4 Consistency nits

- Tool messages mix `synchronized` (`build_okf_bundle.py`) and
  "synchronised" (`update_viewer.py`, estate registry).
- `CHANGELOG.md` now has two "Unreleased" headings (working tree).

---

## 11. Tests

### 11.1 Inventory

| Suite | Runner | Count |
| --- | --- | ---: |
| Python | `unittest` | 598 test methods in 51 files (CI reported 597 on `b3f83ced`) |
| App unit | Vitest | ~726 cases in 77 files (CI: 946 app cases including node tests) |
| App scripts | `node --test` | ~126 cases |
| UI journeys | Playwright (Chrome; Firefox/WebKit when affected) | 26 specs, ~201 cases (CI: 555 including engine matrix) |
| Foundry docs | Playwright foundry config | 2 specs (CI: 78) |
| MCP service | `node --test` | ~98 cases, 17 files |
| Context archive | `node --test` | 1 file |

### 11.2 Character

- Contract-heavy: many tests assert rejection paths (bad digests, symlinks,
  oversize, wrong audience, reversed paths).
- Accessibility runs axe in Playwright. Human assistive-technology testing
  is explicitly outstanding.
- Browser runs are routed by impact (`run_impacted_browser_tests.mjs`), with
  a `--full` terminal mode.
- Fixtures live alongside tests (`src/test/*Fixture.ts`,
  `tests/ui/fixtures`).

### 11.3 Gaps

- No Python coverage measurement. Vitest coverage exists
  (`test:coverage`) but is not gated.
- No property or fuzz tests for the canonicalisation and hashing primitives,
  or for the custom Markdown renderer (the natural place for them).
- REM-08: 15 external-corpus UI cases, one Evidence Connect integration and
  one CDP observer are skipped in full CI because their inputs are absent.

### 11.4 Results observed during this review (read-only commands)

| Command | Result |
| --- | --- |
| `build_okf_bundle.py --check` | Pass — 165 nodes, 588 assertions in sync |
| `build_okf_registry.py --check` | Pass — 8 bundles |
| `build_okf_estate_registry.py --check` | Pass — 17 entries, 15 backlog items |
| `update_viewer.py --check` | Pass — 165 nodes, 588 edges |
| `check_okf.py` | Pass |
| `check_documentation_lockstep.py` | Pass — 11 controlled files, 2 docs, changelog updated |
| `check_british_english.py` (default scope) | Pass — 27 files |
| `check_british_english.py docs README.md PUBLICATION.md` | **Fail — 183 findings** |
| `plan_okf_publication_impact.py` | **Fail-closed** — `OKF-SEMANTIC-GUIDANCE.v1.md` matches no plane |
| `vitest run` | **Pass — 77 files, 950 tests** |
| `svelte-check` | **Pass — 655 files, 0 errors, 0 warnings** |
| Python `unittest discover -s tests` (macOS, working tree) | **Fail — 598 run, 9 failures, 48 errors** (diagnosis below) |

**Python failure diagnosis (57 total, three root causes):**

1. **37 macOS path-portability failures** (`test_reconcile_okf_repositories` 30,
   `test_emit_heritage_candidate_transport` 6, `test_remote_release_docs` 1).
   On macOS, `tempfile` directories live under `/var/folders/…`, and `/var`
   is a symlink to `/private/var`. The code resolves one path
   (`/private/var/…`) and calls `relative_to` on an unresolved base
   (`/var/…`), or rejects the temporary root outright as "contains a
   symlink". CI runs only on Linux, so this is never seen there. The fix is
   to resolve both sides before comparing, and to check for symlinks only
   below a resolved root.
2. **17 failures needing a build artefact** (`test_build_heritage_local_candidate_receipt` 16,
   `test_okf_explorer_evaluation` 1). These need
   `apps/okf-explorer/build/okf-explorer-build-manifest.json`, which exists
   only after `pnpm build:determinism`. Unit tests in the `release` plane
   silently depend on the `application` plane's output. Either use a
   fixture manifest, or skip with an explicit "requires app build" reason.
3. **3 reproducibility failures caused by the uncommitted change**
   (`test_analytical_data_trial` 1, `test_analytical_live_trial` 2). The
   checked-in trial receipts
   (`docs/analytical-data-trial-2026-11-11-verification.json`,
   `docs/analytical-data-candidate-integration-2026-11-11.json`,
   `docs/examples/analytical-live-trial/defra/receipt.json`) bind the SHA-256
   of `scripts/reconcile_okf_repositories.py`, because the analytical
   validator imports its helpers from there. HEAD is `aa3d15a1…`; the working
   tree is `fcf338b4…`. The AGENTS-guidance edit to the reconciler therefore
   invalidates unrelated analytical evidence. This is a concrete cost of
   finding F6.

---

## 12. Evaluation harness and results

### 12.1 Harnesses

| Harness | Entry point | Measures |
| --- | --- | --- |
| Explorer browser evaluation | `scripts/evaluate_okf_explorer.mjs` (2.8k LOC) | 100 deterministic browser questions scored on retrieval (35), display (25), accessibility (20) and plain language/GOV.UK style (20), plus journeys and visual regressions |
| Heritage local candidate receipt | `build_heritage_local_candidate_receipt.py` | Binds question and journey results to exact app, Site and corpus hashes |
| Governed context A–H | `docs/context-assembly-evaluation.md`, `run_context_evaluation.mjs`, `run_context_controls.mjs`, `evaluate_context_package.mjs` | Source, Semantic, Retrieval, Traversal, Assembly, Provenance, Boundaries, Answerability, each with an explicit "does not establish" |
| Required-evidence allocation | `validation/context-allocation/2026-09-21/` | Baseline versus candidate engine replay on frozen DWP commit |
| Legislation answers | `evaluation/legislation/` | 100 questions; 60 automated and 40 expert points; capped below 50 without official citations |
| Evaluation Foundry | `evaluation-foundry/` with 7 schemas | Profile, mapping proposals, impact plan, feature coverage, promotion envelope |
| Remote MCP | `services/ask-okf-mcp/scripts/verify-*.ts/mjs` | Transport, versioned replay, delivery parity |
| Workbench tools, static search | `measure_workbench_tools.mjs`, `benchmark_static_search.mjs` | Tool delivery and search performance |

### 12.2 Heritage results (current receipt, observed 11 November 2026)

- 100/100 questions scored; **average 92.6** (retrieval 31.2/35, display
  24.2/25, accessibility 20.0/20, plain language 17.2/20). All questions
  scored at least 80.
- 3/3 local journeys passed, 0 errors. Determinism: 0 differences across
  3,131 files. Site size gate passed (823 MB against a 1 GB limit).
- Scope: local Playwright Chromium against a loopback Site. This is not
  public deployment and not domain acceptance.

### 12.3 Context allocation results (attempt 03, 20–21 September 2026)

| Measure | 256 KiB baseline → candidate | 512 KiB baseline → candidate |
| --- | ---: | ---: |
| Known case/source matches | 169 → 177 / 177 | 176 → 177 / 177 |
| Retained declared paths | 330 → 377 / 377 | 362 → 377 / 377 |
| Exact baseline packages kept | 23 / 40 | 31 / 40 |
| **Sufficient full-corpus contexts** | **0** | **0** |

The allocation change achieved its narrow goal of protecting declared
paths. The overall answerability finding is negative and is reported as
such. This is the most important evaluation result in the repository and
supports the plan's emphasis on item B.

### 12.4 Issues with the evaluation estate

- **Stale "latest" results (Medium).** `evaluation/okf-explorer/results/latest/results.md`
  (16 July 2026) reports *0 questions run*, and `evaluation/gov-ckan/results/latest/`
  (13 July 2026) reports *100 run, 0 scored*. Both target the retired
  `/next/` route. The name "latest" invites misreading. Rename them to dated
  folders or regenerate them.
- The 100 Heritage questions are deterministic UI checks written by the
  project. They show that the Reader behaves as specified, not that users
  succeed. The documentation says so, but the headline figure 92.6 is easily
  quoted out of context.
- Evaluation code is copied into evidence folders (candidate engines and
  runners per attempt). This preserves reproducibility at the cost of noise.

---

## 13. CI/CD and supply chain

- **Workflows**: `okf-explorer-ci.yml` (652 lines; PR and manual dispatch;
  impact plan, adversarial gate, context assembly, remote MCP, MCP browser,
  Python contracts, app, browser and more), `pages.yml` (push to `main`;
  concurrency group `pages`), `foundry-full-shadow.yml` and
  `link-observation.yml`.
- **Good practice**: actions pinned to full commit SHAs with version
  comments; top-level `permissions: contents: read`; job timeouts; a
  reusable `setup-locked-python` composite action; Dependabot;
  `branch-protection.json` committed; SBOM checked; deterministic build gate.
- **Observations**:
  - CI does not run on `push` to `main`. Main assurance depends on a manual
    `workflow_dispatch --full` run (documented). A merge queue or a push
    trigger would make main assurance automatic.
  - Node versions differ: `26.12.1` in CI and `24.22.1` in
    `foundry-full-shadow.yml`. Both `engines` fields declare `>=22`. Pick one
    supported line or document the matrix intent.
  - `link-observation.yml` is absent from the contract's `ci.workflow_paths`.

---

## 14. Uncommitted working tree (at review time)

Two unrelated changes are mixed:

1. **Local Ask OKF.** New `sources/localContext.ts` and its test; changes to
   `context/index.ts` (49 lines changed in total), `types.ts`, `AskOkf.svelte`, `fetch.ts`,
   `explore/+page.svelte`, `docs/context-assembly.md` and `CHANGELOG.md`.
   Restricted evidence can be assembled for loopback bundles; WebMCP page
   tools are not registered for that context. The design is sound (§6.5).
2. **Semantic guidance move.** `AGENTS.md` replaces ten detailed
   semantic-contract bullets with four, pointing to the new untracked
   `OKF-SEMANTIC-GUIDANCE.v1.md`. `reconcile_okf_repositories.py` and its
   tests install a local copy into sibling repositories.

**Blocker:** the reconciler edit changes the file hash that the checked-in
analytical trial receipts bind, so `test_analytical_data_trial` and
`test_analytical_live_trial` fail (§11.4). Committing it means regenerating
those receipts (which is new evidence, not a byte-preserving change), or
first moving the analytical helpers out of the reconciler.

Also before committing: split into two commits or PRs; add
`OKF-SEMANTIC-GUIDANCE.v1.md` to the publication contract's authored
boundary and an appropriate plane (the planner currently fails closed);
merge the duplicate "Unreleased" changelog headings. Because the context
engine changed, a later Worker release needs a new vendored engine
admission.

---

## 15. Findings and recommendations

| # | Severity | Finding | Recommendation |
| --- | --- | --- | --- |
| F1 | High | 17 canonical-JSON and 29 SHA-256 helpers with divergent behaviour (indent, trailing newline, `undefined` handling, float and key-order semantics) behind integrity contracts | One Python module and one TS module per named algorithm; cross-language golden-vector tests; consider RFC 8785 for new algorithms |
| F2 | High | `/explore/+page.svelte`: 9.3k LOC, 411 functions, 71 state cells | Extract per-concern Svelte 5 stores and per-view components; unit-test state transitions |
| F3 | High | Validation functions of 500–800 lines (`_validate_rich_relationship_runtime`, `semantic_linking_errors`, `receipt_semantic_errors`) | Split into rule functions with a rule table; test each rule |
| F4 | Medium | No Python lint or type checking despite near-complete annotations | Add ruff and mypy/pyright (start non-blocking) as a `check` command and plane gate |
| F5 | Medium | Canonical bundle builder depends on the legacy `update_viewer` module for graph parsing; only `corpora[0]` is built | Move graph parsing into `okf_semantic` or a new `okf_graph` module; have the viewer consume it; fail if extra corpora are declared |
| F6 | **High** | Shared helpers imported from large leaf scripts. Analytical trial receipts pin the reconciler's file hash, so the uncommitted guidance edit breaks 3 reproducibility tests (§11.4) | Move the analytical validator's helpers into a small dedicated module and bind receipts to *that* module's hash; create a `scripts/okf_common` package |
| F20 | **High** | 37 Python tests fail on macOS because temporary paths sit behind the `/var` → `/private/var` symlink. CI is Linux-only | Resolve both sides before `relative_to`; check symlinks only below a resolved root; add a macOS CI job or a symlinked-tmp test |
| F21 | Medium | 17 Python unit tests require `apps/okf-explorer/build/` output | Use fixture manifests or explicit skip reasons; declare the dependency in the plane graph |
| F7 | Medium | Stale `results/latest` evaluation outputs show 0 scored | Regenerate or rename to dated, historical folders |
| F8 | Medium | British English checker scope covers 27 of 260+ docs; 183 findings elsewhere | Widen scope with an explicit historical-exemption list |
| F9 | Medium | Generated corpora (~13.6k files) and `.docx` experiments in the Explorer repository | Continue the publication-unit split (UK Government APIs, legislation data, Heritage fixtures) |
| F10 | Medium | Permissive viewer types (`[key: string]: unknown`, `| string`) | Separate input types from normalised types |
| F11 | Medium | CI not triggered on push to `main` | Merge queue or push trigger with impact plan |
| F12 | Low | Default bundle shows only `dcterms:references`/`normalized`/`unverified` | Add a few authored typed assertions so the sample shows the profile |
| F13 | Low | Contract gaps: new root file unmapped; `link-observation.yml` not listed; commands are shell strings | Update the contract; consider `argv` arrays |
| F14 | Low | Local package `mcp/` shadows the PyPI `mcp` SDK | Rename it |
| F15 | Low | Node 24 versus 26 across workflows | Align or document |
| F16 | Low | `edges[]` duplicates `relationships[]` in the bundle | Plan deprecation behind a schema version |
| F17 | Low | Custom TS Markdown renderer differs from markdown-it-py | Golden rendering fixtures shared by both, or document accepted differences |
| F18 | Low | README carries dated status sections; `synchronized`/`synchronised` mix; duplicate "Unreleased" headings | Move status to `feature-status.md`; normalise wording |
| F19 | Info | Loopback restricted-context authorisation is a server header | State the operator-trust assumption in the REM-05 handling notes |

### Overall verdict

The project's architecture of contracts, planes, provenance, determinism and
exact-candidate promotion is well above typical static-site or knowledge-tool
practice. Its documentation of limits is exemplary. The main risks are in
the implementation: a few very large modules, duplicated integrity
primitives, no static checking for Python, and a repository whose generated
data and evidence copies dwarf the code. None of these weakens today's
guarantees, but each raises the cost and risk of the next change. Product
risk is separate: human acceptance (plan items B–D) has not started, and
the only end-to-end answerability measurement so far found **0** sufficient
full-corpus contexts.
