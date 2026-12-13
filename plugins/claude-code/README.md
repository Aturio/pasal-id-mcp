# Pasal.id Plugin for Claude Code

Bundles the hosted Pasal.id MCP server (`https://mcp.pasal.id/mcp`) with four Indonesian legal-research skills:

- **`verify-indonesian-law-citation`** — resolve citations and verify quotations verbatim against retrieved Pasal text.
- **`research-indonesian-law`** — topic discovery across national and regional regulations with filtered `search_legal` and targeted `read_law`.
- **`check-law-status-and-amendments`** — inspect force status, amendment/repeal relationships, MK reviews, and consolidated `terkini` availability.
- **`find-mk-decisions`** — search Constitutional Court (Mahkamah Konstitusi) decisions by reviewed law, lane, outcome, year, dissent, or justice.

## Install

Inside Claude Code:

```text
/plugin marketplace add Aturio/pasal-id-mcp
/plugin install pasal-id@pasal-id-plugins
```

Then run `/mcp` and complete browser OAuth sign-in with a free Pasal.id account. See [pasal.id/hubungkan](https://pasal.id/hubungkan) for full setup and troubleshooting.
