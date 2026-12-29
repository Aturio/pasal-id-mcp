# Pasal.id — Indonesian Law MCP

Search Indonesian regulations, resolve legal citations, and read the articles you need with links to the original sources. Pasal.id gives AI assistants structured legal text, amendment relationships, and available legal-status context, alongside Constitutional Court (Mahkamah Konstitusi) decision search.

This repository contains the public manifest, schema snapshot, and connection guides for the **hosted** Pasal.id MCP service. No local server installation or Docker build is needed.

[![Install in Claude Directory](https://img.shields.io/badge/Claude-Official_Connector-D97757?style=flat-square)](https://claude.ai/directory/pasal-id)
[![Install in ChatGPT](https://img.shields.io/badge/ChatGPT-Official_Plugin-10A37F?style=flat-square)](https://chatgpt.com/plugins/plugin_asdk_app_6ac09ba945e481918c4245256ea4022a)
[![Install in VS Code](https://img.shields.io/badge/VS_Code-Install_Pasal.id_MCP-007ACC?style=flat-square&logo=visualstudiocode&logoColor=white)](https://vscode.dev/redirect/mcp/install?name=pasal-id&config=%7B%22name%22%3A%22pasal-id%22%2C%22type%22%3A%22http%22%2C%22url%22%3A%22https%3A%2F%2Fmcp.pasal.id%2Fmcp%22%7D)
[![Install in Cursor](https://img.shields.io/badge/Cursor-Install_Pasal.id_MCP-111111?style=flat-square)](https://cursor.com/en/install-mcp?name=pasal-id&config=eyJ1cmwiOiJodHRwczovL21jcC5wYXNhbC5pZC9tY3AifQ%3D%3D)
[![Add to Kiro](https://img.shields.io/badge/Kiro-Add_Pasal.id_MCP-7C3AED?style=flat-square)](https://kiro.dev/launch/mcp/add?name=pasal-id&config=%7B%22url%22%3A%22https%3A%2F%2Fmcp.pasal.id%2Fmcp%22%2C%22disabled%22%3Afalse%2C%22autoApprove%22%3A%5B%5D%7D)

| | |
|---|---|
| Endpoint | `https://mcp.pasal.id/mcp` |
| Transport | Streamable HTTP (MCP `2025-11-25` stateful & `2026-07-28` stateless) |
| Authentication | Free Pasal.id account with browser OAuth 2.1 (DCR + PKCE `S256`); personal access token for automation |
| Website and setup | [pasal.id](https://pasal.id) · [Hubungkan AI](https://pasal.id/hubungkan) · [Cline / Agent `llms-install.md`](llms-install.md) |
| Live schema | [Public server card](https://mcp.pasal.id/.well-known/mcp/server-card.json) |
| Directories | [Claude Directory](https://claude.ai/directory/pasal-id) · [ChatGPT Plugins](https://chatgpt.com/plugins/plugin_asdk_app_6ac09ba945e481918c4245256ea4022a) · [Glama](https://glama.ai/mcp/connectors/io.github.Aturio/pasal-id-mcp) · [MCP.so](https://mcp.so/servers/pasal-id-mcp) |
| Privacy & support | [Privacy Policy](https://pasal.id/privasi) · [Feedback](https://pasal.id/masukan) · [halo@pasal.id](mailto:halo@pasal.id) |

## Connect

### Claude Code (MCP or full plugin with 4 legal skills)

```bash
claude mcp add --transport http pasal-id https://mcp.pasal.id/mcp
```

Or install the Claude Code plugin (bundles `https://mcp.pasal.id/mcp` + four Indonesian legal-research skills):

```text
/plugin marketplace add Aturio/pasal-id-mcp
/plugin install pasal-id@pasal-id-plugins
```

Complete the browser login when prompted. In Claude Desktop or Claude on the web, add the same URL through **Customize → Connectors → Add custom connector** (not `claude_desktop_config.json`), then connect your Pasal.id account. On Claude Desktop, fully quit (`Cmd+Q` on macOS / Quit from tray on Windows) and reopen if tools do not appear.

### Gemini CLI (extension or direct MCP)

```bash
gemini extensions install https://github.com/Aturio/pasal-id-mcp
```

Then launch `gemini` and run `/mcp auth pasal-id`. (Or add only the MCP endpoint via `gemini mcp add --scope user --transport http pasal-id https://mcp.pasal.id/mcp`.)

### Codex CLI and app

```bash
codex mcp add pasal-id --url https://mcp.pasal.id/mcp
codex mcp login pasal-id
```

If Codex CLI sign-in fails with dynamic registration, run `codex mcp login pasal-id --oauth-client-registration dcr`.

### Cursor

Add this to `.cursor/mcp.json` or `~/.cursor/mcp.json`, then complete OAuth:

```json
{
  "mcpServers": {
    "pasal-id": {
      "url": "https://mcp.pasal.id/mcp"
    }
  }
}
```

### Hermes Agent (`NousResearch/hermes-agent`)

```bash
hermes mcp add pasal-id --url https://mcp.pasal.id/mcp --auth oauth
```

Or add the YAML snippet in [`examples/hermes-agent/config.yaml`](examples/hermes-agent/config.yaml) to `~/.hermes/config.yaml` and run `/reload-mcp`.

### OpenCode

```bash
opencode mcp add pasal-id --url https://mcp.pasal.id/mcp --global
```

Or copy [`examples/opencode/opencode.json`](examples/opencode/opencode.json) into `~/.config/opencode/opencode.json`.

### Google Antigravity

Install the bundled plugin (`plugins/antigravity/` — includes `mcp_config.json`, `rules/AGENTS.md`, and all 4 Indonesian legal research skills) via **Customizations → Plugins → Install from local directory**, or add `"pasal-id": { "url": "https://mcp.pasal.id/mcp" }` to `~/.gemini/config/mcp_config.json`.

### Workflows & Agent SDKs (n8n, OpenAI Agents SDK, Anthropic SDK, LangChain, Dify, Mistral, Perplexity)

See [`examples/`](examples/README.md) for importable **n8n** MCP Client Tool JSON templates (`indonesian-law-assistant.json`, `uu-pdp-contract-checker.json`), Python SDK starters, and custom connector setup guides for **Perplexity**, **Mistral Le Chat**, and **Dify**.

For VS Code, Gemini CLI, Devin Local, Windsurf, Cline, ChatGPT, and personal-token examples, use the [client-specific guide](docs/clients.md) or [llms-install.md](llms-install.md). Their configuration formats differ.

## ChatGPT and Codex plugin

The **Pasal.id - Hukum Indonesia** plugin adds four focused workflows: verify a law citation, research legislation, check recorded status and amendments, and discover MK decisions. Its distinct MCP connection name, `pasal-id-plugin`, connects through browser OAuth to `https://mcp.pasal.id/mcp/openai` and exposes the six research and feedback tools. This lets existing users keep their standalone `pasal-id` connection while the plugin uses its intended endpoint. Verify the installed plugin's actual connection binding; restricted logging applies to `/mcp/openai`, while standalone `/mcp` traffic follows its separate diagnostic policy.

- **ChatGPT (recommended first path — official directory v0.1.5):** Install **Pasal.id - Hukum Indonesia** from the live [ChatGPT Plugin Directory](https://chatgpt.com/plugins/plugin_asdk_app_6ac09ba945e481918c4245256ea4022a) and complete browser OAuth sign-in with your Pasal.id account. Availability depends on your ChatGPT account plan and workspace policy. Entering only an MCP endpoint in Developer mode does not install the four workflows.
- **Optional GitHub / Codex marketplace & beta ZIP (v0.1.7, separate from directory v0.1.5):** For Codex CLI/App or workspaces testing the newer `v0.1.7` beta package, register this repository marketplace or download the [v0.1.7 plugin ZIP](https://github.com/Aturio/pasal-id-mcp/releases/tag/pasal-id-plugin-v0.1.7) from [GitHub Releases](https://github.com/Aturio/pasal-id-mcp/releases).

For Codex CLI, register this marketplace and install the `v0.1.7` plugin:

```bash
codex plugin marketplace add Aturio/pasal-id-mcp --ref main
codex plugin add pasal-id@pasal-id-plugins
```

These commands require the marketplace files to be published on `main`. Follow the [installation guide](docs/plugin-install.md) for the official ChatGPT directory flow, browser OAuth, Codex desktop setup, optional `v0.1.7` ZIP archive import, updates, and connection checks. See the [package guide](plugins/pasal-id/README.md) for building and evaluation.

## Available tools

The live v2 interface provides **eight research and feedback tools** (`ping` is hidden from discovery; health probes use `GET /healthz`). Directories should discover eight tools after authenticating.

| Tool | Use it to |
|---|---|
| `search_legal` | Find regulations by Indonesian topic, keyword, or citation, with type, year, status, issuer, region, and within-law filters. |
| `resolve_law` | Resolve one or more titles, citations, or abbreviations to canonical `law_id`s, or receive candidates when ambiguous. |
| `get_law_context` | Check a law's summary, structure, legal status, and amendment or court-review relationships before reading. |
| `read_law` | Read selected articles, multiple ranges, chapters, preambles, elucidation, or appendices using character budgets and compact continuation cursors. |
| `search_court_decisions` | Search **Mahkamah Konstitusi** (MK, default) and opt-in **Mahkamah Agung** (`lane="ma"`) decisions by topic, reviewed law, case lane, outcome, year, dissent, judge, affected article (`pasal_terkait`), ordering (`sort`: `newest` or `most_cited`), and Pro-only `doktrin_tag` and `ma_chamber` filters. |
| `verify_legal_citations` | Extract and verify Indonesian statute and MK decision citations against Pasal.id metadata (force status, consolidation editions, and operative MK rulings). |
| `lookup_tax_rate` | Query read-only Indonesian tax data (KMK Kurs Pajak, KMK Suku Bunga Acuan, P3B WHT, province/district PDRD, national schedules, anomalies, or coverage). |
| `report_issue` | Submit a real data correction or failed-search report. This tool writes feedback; it is not a health probe. |

When a law is named, use `resolve_law` → `get_law_context` → `read_law`. When the relevant law is unknown, start with `search_legal`. Reuse returned IDs, inspect diagnostics and recovery guidance, and cite the supplied reader and official-source links. Court search defaults to MK and supports opt-in Supreme Court (Mahkamah Agung) doctrinal card search with `lane="ma"`.

[Parameter reference and examples](docs/tools.md) · [Checked-in public schema](server-card.json)

## Try asking

- “Cari peraturan tentang pelindungan data pribadi, lalu baca pasal yang relevan.”
- “Apa status UU ITE dan peraturan mana yang mengubahnya?”
- “Tampilkan kerangka UU 27 Tahun 2022, lalu baca Pasal 65–67.”
- “Cari pergub DKI Jakarta tentang pengelolaan air limbah.”
- “Cari putusan MK yang menguji UU Ketenagakerjaan.”

## Sources and verification

Pasal.id processes official government documents into searchable chapters, articles, paragraphs, and related sections. Reader pages expose source links, available status information, and a correction route. Coverage and processing quality vary; a missing search result does not establish that a regulation does not exist.

The website distinguishes human review, certified golden references, automated source checks, unreviewed processing, and limited evidence. A golden certification measures reproducibility against a reference; it is not a claim of human review. Text-verification evidence also does not determine whether a law remains in force. See the [methodology](https://pasal.id/metodologi) for the current definitions and limitations.

Use the official source to check the text and current legal status before relying on a citation. Pasal.id provides research material, not legal advice. Corpus totals change; the [website](https://pasal.id) shows current counts.

## Feedback and maintenance

Report integration problems in [GitHub Issues](https://github.com/Aturio/pasal-id-mcp/issues). Submit data corrections through [Pasal.id feedback](https://pasal.id/masukan), the reader, or `report_issue`. Corrections are reviewed before application.

Maintainers: see [directory maintenance](docs/directories.md) for schema sync, registry publication, and Glama test-profile recovery.

The files in this repository are licensed under [AGPL-3.0](LICENSE). This public documentation repository does not contain the production service implementation or grant a blanket license over third-party source documents.

Built by [Aturio](https://github.com/Aturio) · Maintained by [Ilham Firdausi Putra](https://github.com/ilhamfp) · [REST API](https://pasal.id/api)
