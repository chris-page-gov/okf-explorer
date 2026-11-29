# Dependency changes and connection releases — archived record

[Return to the index](../../../CHANGELOG.md) · [Previous part](part-01.md) · [Next part](part-03.md)

---

<a name="entry-04"></a>

## Development dependency follow-up — 23 October 2026

- Update only fast-uri 3.1.8 to 3.1.9 in the lockfile to address four newly
  reported URI parsing advisories. It remains a development dependency of the
  legacy SDK through Ajv; production source and immutable engine pairs remain
  unchanged. Recheck both clients and the Worker build.

<a name="entry-05"></a>

## Dependency correction — 23 October 2026

- Pin Zod 4.6.7 for the newly reported constrained-collection resource advisory.
  Recheck both SDK clients and the Worker build, preserving source/engine
  identities and the separately recorded public deployment.

<a name="entry-06"></a>

## 0.7.0 public observation — 25 September 2026

- Bind the service guide to the retained hosting and public SDK receipts:
  12 source-bound cases and 135 bounded HTTP requests. Keep the older 0.6.0
  receipt and separate public transport from client and legal acceptance.

<a name="entry-07"></a>

## 0.7.0 — Evidence Connect source admission

- Pin the immutable Evidence Connect corpus and descriptor from DWP commit
  `7eeded763042ddd0070f4fed834c6074149e8e2f`, and a compatible v3 engine
  from Explorer commit `d6930bbcddaab616deec002d9e6efff6e3aae953`.
- Make Evidence Connect the default source while retaining all earlier source
  versions, frozen engine pairs and engine-specific replay identities.
- Make new questions on the review page use the assembler approved for the
  selected source version, including historical sources.
- Bind discovery and relationship assets to the manifest allow-list and shared
  per-request resource limits. Verify actual local source text and cursor
  rejection without making model calls.
- Update the landing page, tool version description and public verifier for
  six sources, three engines and ten permitted pairs. Deployment and connected
  client acceptance require separate observations.

<a name="entry-08"></a>

## 0.6.1 — complete questions in connected clients

- Anchor the shared question pattern so both substring and whole-string regex
  matching accept the same non-blank text. The original `\S` matched a single
  non-whitespace character; a client applying a whole-string match rejected
  ordinary questions before contacting the service. A one-character control
  succeeded. The fix keeps types, lengths, budgets and evidence selection intact.
- Cover all three tools, Unicode, multiline questions, blank and overlong
  inputs, and equivalence with the original accepted set. Preserve all 0.6.0
  receipt bytes and validate their own historical build and runner.
- An installed connection must refresh its tool metadata after publication.
  A new session needs the plugin selected. See the
  [connection guide](../../../../../docs/remote-mcp.md#connect-in-chatgpt) and the shared
  publication record below; code and local tests do not establish client access.


---

[Return to the index](../../../CHANGELOG.md)
