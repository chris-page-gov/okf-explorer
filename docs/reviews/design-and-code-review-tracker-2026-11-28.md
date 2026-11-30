> Historical local assessment, retained on 30 November 2026. This describes the stale checkout at `e57e2c2e` and its uncommitted files, not current main. Counts, results, severity labels and proposed fixes below are the original reviewer’s observations, not independently accepted findings. See the [current reconciliation](preserved-work-reconciliation-2026-11-30.md) before acting on them. Original wording, including exact identifiers and historical spelling, is retained.

# OKF Explorer design and code review — tracker

Read-only review of `okf-explorer` at `main` (`e57e2c2e`) plus the uncommitted
working tree noted in git status. Started 28 November 2026.

## Inventory (git-tracked, 15,623 files)

| Area | Files | Nature | Review depth |
| --- | ---: | --- | --- |
| `uk-government-apis/` | 5,819 | Generated OKF corpus (API records, data) | Sample + generator |
| `evaluation/` | 4,022 | Heritage evaluation fixtures (4,003) + small evals | Sample + generator + results |
| `legislation/` | 3,788 | UK legislation OKF corpus + ontology | Sample + generator |
| `experiments/` | 433 | SharePoint Copilot, controlled language | Skim |
| `apps/okf-explorer/` | 272 | SvelteKit PWA (~77k LOC incl. tests) | Deep |
| `docs/` | 262 | 150+ guides, ADRs, reviews, postmortems | Index + key docs |
| `services/ask-okf-mcp/` | 203 | Remote MCP service + vendored engines (~14k LOC) | Medium |
| `validation/` | 167 | Validation receipts | Results sample |
| `research/` | 93 | Research notes | Skim |
| `profiles/` | 77 | Domain/analytical data profiles | Medium |
| `tests/` | 71 | Python tests (~21k LOC) | Medium |
| `scripts/` | 71 | Python (~41k LOC) + Node (~4k LOC) tooling | Deep on core |
| `tools/context-archive/` | 40 | Retained evidence export/reader | Light |
| `evaluation-foundry/` | 28 | Foundry schemas + fixtures | Medium |
| Root OKF corpus dirs | ~150 | `glossary/ standards/ organisations/ frameworks/ stack/ …` | Sample |
| Root contracts | ~20 | `okf.publication.json`, `okf.semantic.json`, bundles, registries | Deep |
| `.github/workflows/` | 4 | CI, Pages, link observation, foundry shadow | Deep |

File types: 8,969 JSON · 3,930 MD · 1,365 gz · 335 docx · 284 TS · 135 PY ·
79 MJS · 32 Svelte.

## Review tracker

| # | Topic | Sources | Status | Output section |
| --- | --- | --- | --- | --- |
| 1 | Aims and objectives | README, PUBLICATION, feature-status, architecture plan | ☑ | §1 |
| 2 | Publication lifecycle contract | `okf.publication.json`, planner, docs | ☑ | §3 |
| 3 | Semantic contract | `okf.semantic.json`, guidance, `okf_semantic.py` | ☑ | §3 |
| 4 | OKF data structures | bundle JSON, markdown frontmatter, registries | ☑ | §4 |
| 5 | Python build tooling | `build_okf_bundle`, `build_site`, checks | ☑ | §5 |
| 6 | Explorer app architecture | routes, lib modules, worker, types | ☑ | §6 |
| 7 | Ask OKF context engine + MCP | `lib/context`, `services/ask-okf-mcp` | ☑ | §6/§7 |
| 8 | Contract-based programming | runtime contracts, receipts, `--check` modes | ☑ | §8 |
| 9 | Other patterns | content addressing, planners, receipts, determinism | ☑ | §8 |
| 10 | Modularisation and organisation | boundaries, file sizes, coupling | ☑ | §9 |
| 11 | Texts and documentation | docs map, style guide, British English checker | ☑ | §10 |
| 12 | Tests | pytest, vitest, Playwright, node tests | ☑ | §11 |
| 13 | Evaluation harness and results | evaluation/, foundry, A–H method, receipts | ☑ | §12 |
| 14 | CI/CD and supply chain | workflows, SBOM, dependency policy | ☑ | §13 |
| 15 | Uncommitted working-tree changes | git diff | ☑ | §14 |
| 16 | Findings and recommendations | all | ☑ | §15 |

All 16 topics reviewed on 28 November 2026. Output: [the design and code review](design-and-code-review-2026-11-28.md)
(§1–§15, 21 findings). No repository file was changed.
