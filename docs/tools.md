# Tool reference (live v2 interface)

The live interface exposes six research/feedback tools plus `ping` (seven tools total).
The public [server card](https://mcp.pasal.id/.well-known/mcp/server-card.json) and
[checked-in snapshot](../server-card.json) document their input schemas. Authenticated
MCP `tools/list` is authoritative for the executable contract. Snapshot refreshed
on December 13, 2026; the runtime reports version `2.1.0` (FastMCP `4.2.9`, dual-era
`2025-11-25` stateful + `2026-07-28` stateless).

Research tools return structured results and diagnostics; `ping` is a small
liveness response. Data errors are typed (`error_code`, `message`, `recovery.suggestion`,
`valid_values`); text-bearing tools declare budgets (`limit`, `max_chars`,
cursors, truncation flags). Workflow: `resolve_law` -> `get_law_context` ->
`read_law`; use `search_legal` when the relevant law is unknown.

## `search_legal`

Search Indonesian legislation full text with validated filters and return ranked law/Pasal snippets, `law_id`s, reader URLs, and diagnostics. Use when the relevant law is unknown (prefer `resolve_law` → `get_law_context` → `read_law` when a law is named). Use normal Indonesian keywords; avoid boolean operator syntax.

| Parameter | Type | Notes |
|---|---|---|
| `query` | string | **required** — Indonesian legal keywords, topic, or citation fragment. |
| `law_id` | integer | Optional canonical `law_id` for within-law search. |
| `regulation_types` | array of strings | Optional regulation type filters, e.g. `["UU", "PP"]`. |
| `year` | integer | Exact enactment year filter. |
| `year_from` | integer | Inclusive start year. |
| `year_to` | integer | Inclusive end year. |
| `status` | array of enum | Optional force-status filters: `berlaku`, `diubah`, `dicabut`, `tidak_berlaku`; for example `["berlaku", "diubah"]`. |
| `issuing_body` | string | Optional issuing body or abbreviation, e.g. `DPR`, `Presiden`, or `OJK`. |
| `region` | string | Issuing jurisdiction for local regulations, e.g. `DKI Jakarta` or `Kota Bekasi`. |
| `limit` | integer | Maximum results. Default `10`; server clamp `1`–`20`. |

Granular search: governor regulations about wastewater in DKI Jakarta.

```json
{"query": "pengelolaan air limbah", "regulation_types": ["PERGUB"], "region": "dki jakarta"}
```

Topic search with a year floor; diagnostics explain any relaxation applied.

```json
{"query": "perlindungan konsumen fintech", "year_from": 2016}
```

## `resolve_law`

Resolve an Indonesian law citation, title, or shorthand to one canonical `law_id` and return law metadata, status, official source links, and candidates on ambiguity. Use before `get_law_context` or `read_law`.

| Parameter | Type | Notes |
|---|---|---|
| `reference` | string | **required** — Citation or title-like reference, e.g. 'UU 27 tahun 2022' or 'UU PDP'. |
| `region` | string | Optional region hint, e.g. 'DKI Jakarta'. |

Region-qualified citation resolves to the exact Jakarta regulation.

```json
{"reference": "Pergub DKI Jakarta 220 tahun 2010"}
```

Ambiguous shorthand returns candidates (UU 1/2023 vs UU 1/1946) instead of guessing.

```json
{"reference": "kuhp"}
```

## `get_law_context`

Get compact context for a known Indonesian law and return force status, structure outline, recorded amendment/MK relationships, and `law.consolidation` availability. Call before `read_law` to verify current legal status and pick compact selectors.

| Parameter | Type | Notes |
|---|---|---|
| `law` | integer \| string | **required** — Canonical `law_id` or a citation string accepted by `resolve_law`. |
| `detail` | enum | `summary` (default), `outline`, or `relationships`; `outline` helps choose `read_law` selectors. |

~2KB orientation: status, structure counts, top-level outline.

```json
{"law": "UU 27 tahun 2022", "detail": "summary"}
```

Typed relationship groups: amendments, court reviews, related works.

```json
{"law": 776, "detail": "relationships"}
```

## `read_law`

Read full text of a known Indonesian law by selector, returning matching Pasal/BAB/Penjelasan sections, reader URLs, source metadata, and cursor pagination. Invalid selectors return typed `invalid_selector` errors with recovery guidance.

| Parameter | Type | Notes |
|---|---|---|
| `law` | integer \| string | **required** — Canonical `law_id` or a citation string accepted by `resolve_law`. |
| `selector` | string | **required** — Selector string: `all`, `pasal 27`, `pasal 27-30`, comma-separated ranges, `bab III`, `menimbang`, `mengingat`, `penjelasan umum`, `penjelasan pasal 5`, `lampiran`. |
| `max_chars` | integer | Maximum aggregate characters. Default `30000`; server clamp `1000`–`100000`. |
| `cursor` | string | Opaque cursor from a prior truncated response. |
| `versi` | enum | `asli` (default) = the indexed original text; `terkini` = unofficial consolidation, only when `law.consolidation.available`. Any other value returns `invalid_versi`; `terkini` without a published version returns `consolidation_unavailable`. |

Outputs: `law.consolidation` `{available, version_no, as_of_date, through, unmodeled[], pending_total, url, note}` (also on `get_law_context`); `law.amendment_notice` on `asli` reads of an amended law (quote it); per-section `provenance` on `terkini` reads.

Read the current (consolidated) text when one is published.

```json
{"law": "UUD 1945", "selector": "pasal 3", "versi": "terkini"}
```

Read a pasal range.

```json
{"law": "UU 27 tahun 2022", "selector": "pasal 65-67"}
```

Read separate article ranges without retrieving the entire law.

```json
{"law": "UU 27 tahun 2022", "selector": "pasal 13-16, pasal 65-67", "max_chars": 12000}
```

Read an article’s elucidation with `penjelasan pasal 5`. Continue truncated
responses using the returned cursor and the same law/selector.

## `search_court_decisions`

Search Indonesian Constitutional Court (Mahkamah Konstitusi) decisions and return case metadata, verdict labels (`amar`), reviewed laws, and official `mkri.id` links. Filter by `reviewed_law` (any citation/`law_id` accepted by `resolve_law`), case lane, outcome, year, dissent, or justice.

| Parameter | Type | Notes |
|---|---|---|
| `query` | string | Optional topic/classification keyword, e.g. `'pemilu'` or `'kebebasan berserikat'`. |
| `reviewed_law` | string | Law being reviewed, e.g. `'UU 13 tahun 2003'`, `'UU PDP'`, or a `law_id`. |
| `lane` | enum | Case lane: `puu`, `skln`, `phpu`, or `phpkada`. |
| `amar` | string | Decision outcome filter, e.g. dikabulkan_sebagian, ditolak, inkonstitusional_bersyarat. |
| `year` | integer | Decision year. |
| `jenis_pengujian` | string | Review type, e.g. materiil or formil. |
| `has_dissent` | boolean | True for decisions with dissenting opinion; false for decisions without dissent. |
| `judge` | string | Constitutional justice name matched through curated aliases. |
| `limit` | integer | Maximum results. Default 20; server clamp 1-50. |

Judicial-review decisions touching the Manpower Law.

```json
{"reviewed_law": "uu 13 2003", "lane": "puu"}
```

## `report_issue`

Submit a structured Pasal.id corpus or parser issue report and return confirmation status with tracking details. Use only when a user finds a real Pasal.id data problem; use `search_failure` only when a query should have found a known expected law.

| Parameter | Type | Notes |
|---|---|---|
| `report_type` | enum | **required** — Issue category: `ocr_correction`, `missing_regulation`, `missing_pasal`, `incorrect_content`, `broken_link`, `outdated_content`, `search_failure`, or `other`. |
| `title` | string | Optional short Indonesian title; auto-derived when omitted. |
| `description` | string | Context; for search_failure this is the failed query. |
| `expected_citation` | string | Expected law citation for search_failure, e.g. 'UU No. 27 Tahun 2022'. |
| `law_id` | integer | Pasal.id law_id if known. |
| `law_type` | string | Legacy law type, e.g. UU or PP. |
| `law_number` | string | Legacy law number. |
| `year` | integer | Legacy law year. |
| `pasal_number` | string | Article number if relevant. |
| `node_id` | integer | node_id for OCR correction. |
| `current_content` | string | Current text for OCR correction. |
| `suggested_content` | string | Suggested corrected text for OCR correction. |
| `reference_url` | string | Supporting official URL, if available. |
| `contact_email` | string | Optional contact email. |

Failed-search reports feed the search regression suite.

```json
{"report_type": "search_failure", "description": "cari 'baku mutu udara jakarta'", "expected_citation": "Kepgub DKI 551/2001"}
```

## `ping`

An authenticated health probe with no parameters:

```json
{}
```

Use this for liveness checks. `report_issue` submits feedback and must not be used
to generate synthetic health-check reports.

## Legacy tools

`search_laws`, `get_pasal`, `get_law_status`, `get_law_overview`,
`get_law_structure`, `get_law_part`, `read_law_section`,
`search_within_law`, and `list_laws` remain callable for existing
integrations but are deprecated and hidden from current discovery. Do not
build new integrations on them. Migrate: reading -> `read_law`,
orientation/status -> `get_law_context`, all search -> `search_legal`.
