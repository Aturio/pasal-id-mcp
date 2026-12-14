# Connecting Pasal.id MCP to Perplexity, Mistral Le Chat & Dify

## Perplexity (Custom MCP Connector)
1. Open **Perplexity → Connectors → Add Custom Connector**.
2. Set **Server URL** to `https://mcp.pasal.id/mcp` and transport to **Streamable HTTP**.
3. Choose **OAuth** (free Pasal.id account via browser login) or **Bearer Token** (`PASAL_MCP_TOKEN` from [https://pasal.id/akun](https://pasal.id/akun)).

## Mistral Le Chat / Mistral Studio
1. Open **Connectors → + Add Connector → Custom MCP Connector**.
2. Set **Name** to `Pasal.id` and **URL** to `https://mcp.pasal.id/mcp`.
3. Mistral auto-detects OAuth 2.1 Dynamic Client Registration (or supply a `Bearer` token from [https://pasal.id/akun](https://pasal.id/akun)).

## Dify (Agent / Workflow MCP Tool)
1. Go to **Tools → MCP → Add MCP Server (HTTP)**.
2. Set **Server URL** to `https://mcp.pasal.id/mcp`.
3. Add header `Authorization: Bearer <PASAL_MCP_TOKEN>` (generate a free token at [https://pasal.id/akun](https://pasal.id/akun)) and click **Save & Sync Tools**.
