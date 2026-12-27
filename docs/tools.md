# Tool reference (live v2 interface)

The live interface exposes **six research and feedback tools** (`ping` is hidden from discovery; health probes use `GET /healthz`). The public [server card](https://mcp.pasal.id/.well-known/mcp/server-card.json) and [checked-in snapshot](../server-card.json) document their input schemas. Authenticated MCP `tools/list` is authoritative for the executable contract. Snapshot refreshed on December 27, 2026; the runtime reports version `2.1.0` (dual-era `2025-11-25` stateful + `2026-07-28` stateless).

All tools return single-serialized JSON in `content[0].text` (`structuredContent` omitted, ≤ 26 KiB UTF-8 JSON wire cap) and set MCP `isError=true` on typed data errors (`error_code`, `message`, `recovery.suggestion`, `valid_values`). Workflow: `resolve_law` -> `get_law_context` -> `read_law`; use `search_legal` when the relevant law is unknown.

## `search_legal`

Search Indonesian legislation full text with validated filters and return ranked law/Pasal snippets, `law_id`s, reader URLs, and diagnostics. Use when the relevant law is unknown (prefer `resolve_law` → `get_law_context` → `read_law` when a law is named). Use normal Indonesian keywords; avoid boolean operator syntax.

| Parameter | Type | Notes |
|---|---|---|
| `query` | string | **required** — Indonesian legal keywords, topic, or citation fragment. |
| `law_id` | integer | Optional canonical `law_id` for within-law search (cannot be combined with other filters). |
| `law` | integer \| string | Optional `law_id` or citation for within-law search, e.g. `'UU 40/2007'`. |
| `regulation_types` | array of strings | Optional regulation type filters, e.g. `["UU", "PP"]`. |
| `year` | integer | Exact enactment year filter (overrides `year_from`/`year_to`). |
| `year_from` | integer | Inclusive start year. |
| `year_to` | integer | Inclusive end year. |
| `status` | array of enum | Optional force-status filters: `berlaku`, `diubah`, `dicabut`, `tidak_berlaku`; for example `["berlaku", "diubah"]`. |
| `issuing_body` | string | Optional issuing body or abbreviation, e.g. `DPR`, `Presiden`, or `OJK`. |
| `region` | string | Issuing jurisdiction for local regulations, e.g. `DKI Jakarta` or `Kota Bekasi`. |
| `topic` | string | Optional Pasal.id Pro legal topic facet filter (e.g. `pajak_daerah`, `ketenagakerjaan`). |
| `limit` | integer | Maximum results. Default `10`; server clamp `1`–`20`. |
| `offset` | integer | Pagination offset (`0`–`200`). When `has_more=true`, pass returned `next_offset` (`offset + len(results)` post-26 KiB budget trim) so no rows are skipped. |
| `response_format` | enum | `'concise'` (default) or `'detailed'`. |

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
| `reference` | string | Citation, title, shorthand, or `pasal.id` URL, e.g. `'UU 27 tahun 2022'` or `'UU PDP'`. |
| `references` | array of strings | Optional batch list of up to 10 references to resolve in one call. |
| `region` | string | Optional region hint, e.g. `'DKI Jakarta'`. |
| `response_format` | enum | `'concise'` (default) or `'detailed'`. |

Region-qualified citation resolves to the exact Jakarta regulation.

```json
{"reference": "Pergub DKI Jakarta 220 tahun 2010"}
```

Ambiguous shorthand returns candidates (UU 1/2023 vs UU 1/1946) instead of guessing.

```json
{"reference": "kuhp"}
```

## `get_law_context`

Get compact context for a known Indonesian law and return force status, structure outline, recorded amendment/MK relationships, high-confidence `topics` (for statutes), `doctrinal_summary` (for MK PUU / MA decisions), and `law.consolidation` availability. Call before `read_law` to verify current legal status and pick compact selectors.

| Parameter | Type | Notes |
|---|---|---|
| `law` | integer \| string | **required** — Canonical `law_id` or a citation string accepted by `resolve_law`. |
| `detail` | enum | `summary` (default), `outline`, or `relationships`; `outline` helps choose `read_law` selectors. |
| `include_dismissed` | boolean | Include dismissed/rejected MK reviews in `detail='relationships'` (default `false`). |
| `cursor` | string | Continuation cursor for `detail='outline'` (`ol:<line_idx>`) or `detail='relationships'` (`rel:a<N>,c<N>,r<N>[,pc<N>,pb<N>]`, bounded `0`–`200`). |
| `response_format` | enum | `'concise'` (default) or `'detailed'`. |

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
| `law` | integer \| string | **required** — Canonical `law_id`, citation string, or MK perkara number (e.g. `'82/PUU-XI/2013'`). |
| `selector` | string | **required** — Selector string: `all`, `pasal 27`, `pasal 27-30`, comma-separated ranges, `bab III`, `bab V-VII`, `pasal 2 > pasal 8`, `menimbang`, `mengingat`, `penjelasan umum`, `penjelasan pasal 5`, `lampiran`, `lampiran I`, `amar`, `pertimbangan`, `dissent`, `duduk perkara`, `find <term>` (paginated across up to 100 matching nodes via `fh:` cursors); comma lists take at most 6 items (omitted items return `remaining_selectors`). Source-PDF selectors (`source find Pasal N`, `source search <term>`, `source pages X-Y`) read the official PDF when parsed text has a gap and cannot be mixed with the others. |
| `max_chars` | integer | Maximum aggregate characters. Default `30000`; server clamp `1000`–`100000` (serialized JSON capped at 26 KiB). |
| `cursor` | string | Compact stateless cursor from a prior truncated response (aligned to the exact post-trim cut point in both JSON and `markdown` modes). |
| `versi` | enum | `asli` (default) = indexed original text; `terkini` = published consolidation (gracefully falls back to `asli` with `versi_fallback_note` if unavailable). |
| `include_penjelasan` | boolean | Also return matching `penjelasan_pasal` sections for requested Pasals (default `false`; emits `penjelasan_truncated` + `penjelasan_hint` if capped). |
| `include_cross_refs` | boolean | Include resolved Pasal cross-references (default `false`). |
| `include_law_metadata` | boolean | Include full law header block (default `true`; set `false` on repeat reads of the same law). |
| `response_format` | enum | `'concise'` (default), `'detailed'`, or `'markdown'` (compact prose). |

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

Search Indonesian Constitutional Court (Mahkamah Konstitusi / MK, default) and opt-in Supreme Court (Mahkamah Agung / MA, `lane="ma"`) decisions and return case metadata, verdict labels (`amar`), reviewed laws, quote-grounded `doctrinal_summary` cards when available, and official/reader links. Filter by `reviewed_law` (any citation/`law_id` accepted by `resolve_law`), case lane, outcome, year, dissent, or justice.

| Parameter | Type | Notes |
|---|---|---|
| `query` | string | Optional topic keyword or perkara number, e.g. `'pemilu'` or `'168/PUU-XXI/2023'`. |
| `reviewed_law` | integer \| string | Law being reviewed: a `law_id` or citation, e.g. `16`, `'UU 13 tahun 2003'`, or `'UU PDP'`. |
| `lane` | enum | Case lane: `puu`, `skln`, `phpu`, `phpkada` (MK, default when omitted), or opt-in `ma` (Mahkamah Agung doctrinal cards). |
| `amar` | enum | Verdict filter: `dikabulkan_seluruh`, `dikabulkan_sebagian`, `ditolak`, `tidak_diterima`, `konstitusional_bersyarat`, `inkonstitusional_bersyarat`, or `__ketetapan__`. |
| `year` | integer | Registration or decision year (matches either). |
| `jenis_pengujian` | enum | Review type: `materiil` or `formil`. |
| `has_dissent` | boolean | True for decisions with dissenting opinion; false for decisions without dissent. |
| `judge` | string | Constitutional justice name matched through curated aliases. |
| `limit` | integer | Maximum results. Default `20`; server clamp `1`–`50` (serialized JSON capped at 26 KiB). |
| `offset` | integer | Pagination offset (`0`–`200`). When `has_more=true`, pass returned `next_offset` (`offset + len(results)` post-26 KiB budget trim) so no decisions are skipped. |
| `response_format` | enum | `'concise'` (default) or `'detailed'`. |

Judicial-review decisions touching the Manpower Law.

```json
{"reviewed_law": "uu 13 2003", "lane": "puu"}
```

## `report_issue`

Submit a structured Pasal.id corpus or parser issue report and return confirmation status with tracking details. Use only when a user finds a real Pasal.id data problem; use `search_failure` only when a query should have found a known expected law.

| Parameter | Type | Notes |
|---|---|---|
| `report_type` | enum | **required** — Issue category: `ocr_correction`, `missing_regulation`, `missing_pasal`, `incorrect_content`, `broken_link`, `outdated_content`, `search_failure`, or `other`. |
| `description` | string | What is wrong or expected, at most 2000 characters. Required for `search_failure` (the failed query); optional in the schema otherwise. |
| `law_id` | integer | Pasal.id `law_id` if known (`1`–`2147483647`). |
| `citation` | string | Law citation (e.g. `'UU No. 27 Tahun 2022'`) or an official source URL (`https://...`). |
| `pasal` | string | Article/Pasal number if relevant (e.g. `'Pasal 25 ayat (2)'`). |
| `suggested_fix` | string | Proposed corrected text (required for `ocr_correction`). |

Failed-search reports feed the search regression suite.

```json
{"report_type": "search_failure", "description": "cari 'baku mutu udara jakarta'", "citation": "Kepgub DKI 551/2001"}
```

## Resources

In addition to the six tools, the server exposes read-only MCP resources (`0 B` tool-surface overhead):

- `pasal://guides/research-workflow` — Recommended multi-step Indonesian legal research workflow.
- `pasal://tax/rates/{region}` — Verified quote-grounded regional tax & levy schedules (`regional_tax_facts`, `gate_failed=false`; full rates for Pro, counts preview for Free). Returns `available_filters` and `next_uri` when truncated.
- `pasal://tax/rates/{region}/{filter}` — Filtered and paginated regional tax/levy drill-down supporting `tax`, `levy`, `jasa_umum`, `jasa_usaha`, `perizinan_tertentu`, normalized `tax_type` tokens (e.g. `PBJT`, `PBB_P2`, `BPHTB`), bounded `page-1`–`page-5` (50 rows/page), and `<filter>:page-<1..5>` (e.g. `levy:page-2`).
- `pasal://tax-intelligence/*` — Curated read-only Indonesian tax intelligence references (`overview`, `provinces`, `districts`, `national`, `perbup-njkp`, `kmk-rates`, `p3b`, `anomalies`).

## Legacy tools (retired)

`search_laws`, `get_pasal`, `get_law_status`, `get_law_overview`,
`get_law_structure`, `get_law_part`, `read_law_section`,
`search_within_law`, and `list_laws` are retired from the MCP tool surface.
Direct calls return `isError=true` with `error_code="tool_retired"`,
`replacement`, and `migration_url`. Migrate: reading -> `read_law`,
orientation/status -> `get_law_context`, all search -> `search_legal`.
