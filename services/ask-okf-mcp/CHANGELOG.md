# Ask OKF service changelog

For service maintenance, identify the endpoint, service version and approved source and engine pair. The checked publication record below gives the deployment and SDK evidence from 14 November 2026. Use the release entries for the earlier behaviour of each endpoint and the conditions for replay.

<!-- ask-okf-publication:start -->
## Recorded public deployment: 0.8.0

For the **latest recorded deployment and verification**, use the shared
[DWP service publication status](https://github.com/chris-page-gov/okf-dwp/blob/main/docs/service-publication.md). This dated observation is not a live health check.

On 14 November 2026, the [hosting record](https://github.com/chris-page-gov/okf-dwp/blob/15268c562c3f00d47577f71b62702daca5a89a98/validation/compact-delivery/v0.8.0/deployment.json)
records service **0.8.0** as deployed. The separate
[public SDK observation](https://github.com/chris-page-gov/okf-dwp/blob/15268c562c3f00d47577f71b62702daca5a89a98/validation/compact-delivery/v0.8.0/sdk/attempt-01/observation.json)
passed **12 evidence cases**, including **10 approved source/engine pairs**,
with **135 requests**,
reconstructing complete packages from bounded reads. It recorded
11,975,076 received bytes, no automatic retries and no model calls.

| Identity | Recorded value |
| --- | --- |
| DWP source | `7eeded763042ddd0070f4fed834c6074149e8e2f` |
| Context engine | `d6930bbcddaab616deec002d9e6efff6e3aae953` |
| Deployed runtime | `e6af80e6759c1d7b59dbfc9b9cf31a9c48ad62f1` |
| SDK verifier | `e6af80e6759c1d7b59dbfc9b9cf31a9c48ad62f1` |
| Local Worker SHA-256 | `c5cf076b16e254657396047636709720931fcfc5220c46f8ffdbfa25982ddaa1` |

The hosting record and public health report have different scopes: health does not
independently attest hosted Worker bytes. Delivery checks do not establish complete
legal evidence, specialist acceptance, answer quality or compatibility with a
particular ChatGPT, Data agent or Voice client. This observation includes no new
public browser journey. Earlier failures and observations retain their own scope.
<!-- ask-okf-publication:end -->

## November candidate and legacy endpoint

- [Original baseline and scope](history/service-releases/2026/part-01.md#entry-01)
- <a name="080-candidate--14-november-2026"></a>[0.8.0 candidate — 14 November 2026](history/service-releases/2026/part-01.md#entry-02)
- <a name="080-public-legacy-observation--14-november-2026"></a>[0.8.0 public legacy observation — 14 November 2026](history/service-releases/2026/part-01.md#entry-03)

## Dependency changes and connection releases

- <a name="development-dependency-follow-up--23-october-2026"></a>[Development dependency follow-up — 23 October 2026](history/service-releases/2026/part-02.md#entry-04)
- <a name="dependency-correction--23-october-2026"></a>[Dependency correction — 23 October 2026](history/service-releases/2026/part-02.md#entry-05)
- <a name="070-public-observation--25-september-2026"></a>[0.7.0 public observation — 25 September 2026](history/service-releases/2026/part-02.md#entry-06)
- <a name="070--evidence-connect-source-admission"></a>[0.7.0 — Evidence Connect source admission](history/service-releases/2026/part-02.md#entry-07)
- <a name="061--complete-questions-in-connected-clients"></a>[0.6.1 — complete questions in connected clients](history/service-releases/2026/part-02.md#entry-08)

## Recorded deployment and replay preparation

- [Recorded public deployment: 0.8.0](history/service-releases/2026/part-03.md#entry-09)
- <a name="060--partner-and-qualification-preparation"></a>[0.6.0 — partner and qualification preparation](history/service-releases/2026/part-03.md#entry-10)
- <a name="earlier-engine-pinned-replay-preparation"></a>[Earlier engine-pinned replay preparation](history/service-releases/2026/part-03.md#entry-11)

## Earlier staff and household candidates

- <a name="050--household-and-statutory-evidence-candidate"></a>[0.5.0 — household and statutory evidence candidate](history/service-releases/2026/part-04.md#entry-12)
- <a name="040--combined-staff-evidence-candidate"></a>[0.4.0 — combined staff evidence candidate](history/service-releases/2026/part-04.md#entry-13)
- <a name="031--replay-link-correction"></a>[0.3.1 — replay-link correction](history/service-releases/2026/part-04.md#entry-14)
- <a name="030--compact-evidence-delivery"></a>[0.3.0 — compact evidence delivery](history/service-releases/2026/part-04.md#entry-15)
