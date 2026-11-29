# Completion and common controls — archived record

[Return to the index](../../../okf-estate-standardisation-tracker.md) · [Next part](part-02.md)

---

<a name="entry-01"></a>

# OKF estate build and publication standardisation tracker

Status: implementation complete; public completion is enforced by the
post-merge exact-main Chrome deployment gate. Started 18 August 2026.

This is the canonical progress record for standardising OKF repository builds,
documentation lockstep and publication. Update it in the same change as each
material decision, repository adoption, validation result or newly discovered
backlog item.

<a name="entry-02"></a>

## Completion definition

The programme is complete when every registered OKF repository has been
reviewed and either adopts the applicable controls or records a justified
non-applicable decision; changed repositories have passed their declared checks;
affected public deployments have been verified at their exact commit; and all
additional optimisations found during adoption are recorded in the backlog.

<a name="entry-03"></a>

## Shared controls

| Control | State | Evidence or next action |
| --- | --- | --- |
| Canonical bundle registry | Implemented in Explorer | Semantic bundle discovery remains separate from the 17-entry operational estate registry and generated human view. |
| Publication-impact plan | Implemented in Explorer | `okf.publication.json` declares source, generated, documentation, changelog, test, CI, deployment and browser planes. |
| Documentation and changelog lockstep | Implemented across applicable producers | The checker reads each publication contract, no longer blanket-exempts dependency automation and keeps methodology changes with documentation and `CHANGELOG.md`. |
| Dependency-routed validation | Implemented in Explorer | The fail-closed planner returns direct and transitive affected planes without executing untrusted command declarations. |
| Browser installation policy | Implemented in Explorer templates | Ordinary checks use installed Chrome; Firefox/WebKit installation is bounded to affected assurance. |
| Exact-deployment verification | Correction implemented; deployment gate required | Run [32175666804](https://github.com/chris-page-gov/okf-explorer/actions/runs/32175666804) proved exact commit `f981130c`, identity and route bytes, then correctly failed on the generated registry's missing project-relative favicon. Audited correction `6060d4a2` and its focused tests pass; the final main candidate must pass the same clean-console Chrome gate. |
| New source-family intake | Implemented in profile | Workbook-folder controls cover formulae, macros, hidden sheets, external links, locale, rights and sensitivity without treating cells as semantic authority automatically. |


---

[Return to the index](../../../okf-estate-standardisation-tracker.md)
