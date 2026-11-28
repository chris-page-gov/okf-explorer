# Feature review archive, part 7

[feature-status index](../../../feature-status.md) · [Previous part](part-06.md) · [Next part](part-08.md)

---

## Build, release and plan accountability

| Feature | Status | Evidence and remaining work |
| --- | --- | --- |
| Locked Python/Node dependency contracts and SBOM | Implemented | Lockfiles, dependency policy and 141-component SBOM; advisories and exact deployed exposure remain separate. |
| Deterministic app and component site build | Implemented | [Build method](../../../okf-build-and-publication-methodology.md); current site retains a finite hosting-size budget. |
| Impact-routed checks and fail-closed aggregate gate | Implemented | `.github/workflows/okf-explorer-ci.yml`; explicitly report skipped external integrations and failed planes. |
| Chrome/Firefox/WebKit terminal browser suite | Implemented | Full-suite outcome applies to its exact candidate; an intermittent help-layout failure remains a known regression risk until evidenced closed. |
| Foundry adversarial fixtures | Implemented | Negative controls complement source, semantic and runtime checks; fixtures are not independent producer acceptance. |
| Candidate manifests, promotion envelopes and deployment verification | Implemented mechanism | [Publication methodology](../../../okf-build-and-publication-methodology.md); merge, deployment and acceptance are separate gates. |
| PWA/static site publication | Implemented and checked for stated revision | The main/Pages checks for the stated revision above passed both real-Chrome journeys. Other revisions and broader human/domain acceptance need their own evidence. |
| Whole-implementation P0 source review | Completed historical baseline | [23 October review](../../../p0-implementation-review-2026-10-23.md); later changes need impact review, not inherited blanket approval. |
| Independent specialist/security review | Scoped/acceptance outstanding | No broad certification is established by the source review or green CI. |
| External dependency PRs | #203 merged; #195 blocked | Hono 4.13.18 passed required PR/full-main gates. Playwright retains the upstream Firefox blocker, focused probe and full three-engine merge condition; see REM-04/REM-10. |

The maintained architecture plan remains the delivery coordinator: A has a completed historical source-review baseline; B–F retain the individual acceptance criteria recorded above. This inventory does not mark them complete merely because related modules now exist. The YAML-LD migration plan, facet experiments, learner-hub specification, search/filtering design, geospatial persona/design notes, GOV CKAN journey design, postmortems and dated code reviews are retained design/history inputs. Their implemented portions are represented above; any remaining suggestion without current acceptance evidence is proposed or unverified, not an undisclosed completed feature. Domain postmortem registers retain their own case-by-case decisions.


---

[Return to the index](../../../feature-status.md)
