# Pasal.id — Indonesian Law MCP (`llms-install.md`)

Pasal.id is a **hosted remote Streamable HTTP MCP server** for Indonesian legislation (200,000+ statutes, 4.2M+ articles, 1945–2026) and Constitutional Court (Mahkamah Konstitusi) decisions.

**Do NOT clone, build, or run a local server process.** Connect directly to the hosted HTTPS endpoint.

## Option 1 — OAuth 2.1 (Recommended for interactive clients)

Add the remote Streamable HTTP server to the client's MCP configuration file (for Cline: `cline_mcp_settings.json`; for generic MCP clients: `.mcp.json`):

```json
{
  "mcpServers": {
    "pasal-id": {
      "type": "streamableHttp",
      "url": "https://mcp.pasal.id/mcp",
      "disabled": false
    }
  }
}
```

When prompted, complete browser OAuth sign-in with a free Pasal.id account (`https://pasal.id`, 300 full-text article reads/day). The server supports RFC 9728 Protected Resource Metadata (`https://mcp.pasal.id/.well-known/oauth-protected-resource/mcp`, scope `openid`), RFC 7591 Dynamic Client Registration (DCR), and PKCE (`S256`).

## Option 2 — Personal Access Token (Headless / non-OAuth MCP clients)

If the user's client does not support MCP OAuth 2.1, ask the user to create a free Personal Access Token at `https://pasal.id/akun` (Dashboard → API / MCP Token), then configure:

```json
{
  "mcpServers": {
    "pasal-id": {
      "type": "streamableHttp",
      "url": "https://mcp.pasal.id/mcp",
      "headers": {
        "Authorization": "Bearer ${PASAL_MCP_TOKEN}"
      },
      "disabled": false
    }
  }
}
```

## Verification

After connecting, call the `ping` tool (read-only liveness check) or `resolve_law(query="UU 27 Tahun 2022")` to verify authenticated access. Expected tool catalog: 7 tools (`resolve_law`, `search_legal`, `get_law_context`, `read_law`, `search_court_decisions`, `report_issue`, `ping`).
