# Maintaining Explorer dependencies

Identify the affected package, the bytes it can change and the matching acceptance checks. For a routine update, start with the candidate procedure. For the deferred Playwright upgrade, start with the Firefox probe and [REM-04’s closure criteria](history/features/2026/part-02.md#rem-04). The dated package reviews record the versions and evidence available at the time.

## Framework and dependency repairs

- [Original baseline and scope](history/dependency-maintenance/2026/part-01.md#entry-01)
- <a name="framework-maintenance--23-november-2026"></a>[Framework maintenance — 23 November 2026](history/dependency-maintenance/2026/part-01.md#entry-02)
- <a name="hono-dependency-repair--15-november-2026"></a>[Hono dependency repair — 15 November 2026](history/dependency-maintenance/2026/part-01.md#entry-03)
- <a name="deepmerge-removal--11-november-2026"></a>[Deepmerge removal — 11 November 2026](history/dependency-maintenance/2026/part-01.md#entry-04)

## Browser, Node and service follow-up

PR #271 updates the Node.js type definitions to 26.6.11. Validate application
type checking against the candidate lockfile and regenerated inventory.

If the hosted browser job stops during package installation, check the Ubuntu mirror response in the job log. CI tries Ubuntu’s Azure mirror first and keeps the public archives as fallbacks.

- <a name="playwright-update-deferred--11-november-2026"></a>[Playwright update deferred — 11 November 2026](history/dependency-maintenance/2026/part-02.md#entry-05)
- <a name="node-type-definitions--11-november-2026"></a>[Node type definitions — 11 November 2026](history/dependency-maintenance/2026/part-02.md#entry-06)
- <a name="ask-okf-http-adapter-reconciliation--11-november-2026"></a>[Ask OKF HTTP adapter reconciliation — 11 November 2026](history/dependency-maintenance/2026/part-02.md#entry-07)

## Integration and security controls

- <a name="reviewed-integration-on-23-october-2026"></a>[Reviewed integration on 23 October 2026](history/dependency-maintenance/2026/part-03.md#entry-08)
- <a name="preserve-the-security-controls"></a>[Preserve the security controls](history/dependency-maintenance/2026/part-03.md#entry-09)

## Candidate validation and deployment

- <a name="framework-and-bundler-baseline"></a>[Framework and bundler baseline](history/dependency-maintenance/2026/part-04.md#entry-10)
- <a name="review-and-validate-a-candidate"></a>[Review and validate a candidate](history/dependency-maintenance/2026/part-04.md#entry-11)
- <a name="build-and-deployment-actions"></a>[Build and deployment actions](history/dependency-maintenance/2026/part-04.md#entry-12)

## November framework and PDF maintenance

- <a name="framework-maintenance--11-november-2026"></a>[Framework maintenance — 11 November 2026](history/dependency-maintenance/2026/part-05.md#entry-13)
- <a name="pdf-renderer-maintenance--11-november-2026"></a>[PDF renderer maintenance — 11 November 2026](history/dependency-maintenance/2026/part-05.md#entry-14)
