# Connect an MCP client

Use `https://mcp.pasal.id/mcp` (no trailing slash) with **Streamable HTTP** (`2025-11-25` stateful and `2026-07-28` stateless `server/discover`) and a free Pasal.id account. Interactive clients should complete browser OAuth (RFC 9728 Protected Resource Metadata + RFC 7591 Dynamic Client Registration + PKCE S256). Personal access tokens from [Akun → Akses API & MCP](https://pasal.id/akun) are an alternative for automation, CI, and headless shells.

The [website connection guide](https://pasal.id/hubungkan) ([English](https://pasal.id/en/hubungkan) · [Markdown](https://pasal.id/en/hubungkan.md)) is the central Pasal.id walkthrough. Client interfaces and workspace policies can change.

## Claude Code

```bash
claude mcp add --transport http pasal-id https://mcp.pasal.id/mcp
```

Or install the [Claude Code plugin](../plugins/claude-code/README.md) (bundles the MCP server plus four Indonesian legal-research skills):

```text
/plugin marketplace add Aturio/pasal-id-mcp
/plugin install pasal-id@pasal-id-plugins
```

Complete OAuth when prompted; use `/mcp` in Claude Code to inspect the connection or authenticate. For automation, set `PASAL_MCP_TOKEN` in your shell or secret manager and use:

```bash
claude mcp add --transport http pasal-id https://mcp.pasal.id/mcp \
  --header "Authorization: Bearer ${PASAL_MCP_TOKEN}"
```

## Claude Desktop and Claude on the web

Open **Customize → Connectors → Add custom connector** (not `claude_desktop_config.json`), enter `https://mcp.pasal.id/mcp`, click **Connect**, and enable Pasal.id from the `+` button in a new chat.

- On **Claude Desktop**, fully quit (`Cmd+Q` on macOS or **Quit** from the system tray on Windows) and reopen if tools do not appear after connecting.
- If Claude returns `host not in allowlist: mcp.pasal.id ... network egress setting`, that comes from Claude's code-execution sandbox trying to fetch a URL pasted in chat — do not allowlist `mcp.pasal.id` in network egress settings; add it as a custom connector instead.

## Codex CLI and app

```bash
codex mcp add pasal-id --url https://mcp.pasal.id/mcp
codex mcp login pasal-id
```

If Codex CLI sign-in fails with dynamic registration, pass `--oauth-client-registration dcr`:

```bash
codex mcp login pasal-id --oauth-client-registration dcr
```

Equivalent `config.toml` entry (OAuth):

```toml
[mcp_servers.pasal-id]
url = "https://mcp.pasal.id/mcp"
```

For CI or browserless shells, configure an environment-variable reference instead of writing a token into a file:

```bash
codex mcp add pasal-id --url https://mcp.pasal.id/mcp \
  --bearer-token-env-var PASAL_MCP_TOKEN
```

```toml
[mcp_servers.pasal-id]
url = "https://mcp.pasal.id/mcp"
bearer_token_env_var = "PASAL_MCP_TOKEN"
```

Run `codex mcp list` (or `/mcp` inside Codex) to inspect configured servers. See [OpenAI's MCP documentation](https://learn.chatgpt.com/docs/extend/mcp?surface=cli).

## Cursor

[One-click install in Cursor](https://cursor.com/en/install-mcp?name=pasal-id&config=eyJ1cmwiOiJodHRwczovL21jcC5wYXNhbC5pZC9tY3AifQ%3D%3D), or put this in `.cursor/mcp.json` for a project or `~/.cursor/mcp.json` for your user, then complete browser OAuth:

```json
{
  "mcpServers": {
    "pasal-id": {
      "url": "https://mcp.pasal.id/mcp"
    }
  }
}
```

For headless CLI (`cursor-agent`) or CI, use a personal access token:

```json
{
  "mcpServers": {
    "pasal-id": {
      "url": "https://mcp.pasal.id/mcp",
      "headers": {
        "Authorization": "Bearer ${env:PASAL_MCP_TOKEN}"
      }
    }
  }
}
```

If IDE OAuth loops after a Cursor callback shift (between `cursor://anysphere.cursor-mcp/oauth/callback` and `http://localhost:8787/callback`) or a stale DCR `client_id`, disconnect / sign out of Pasal.id in **Customize → MCPs**, restart Cursor, and reconnect. See the [Cursor MCP guide](https://cursor.com/docs/context/mcp).

## VS Code

[One-click install in VS Code](https://vscode.dev/redirect/mcp/install?name=pasal-id&config=%7B%22name%22%3A%22pasal-id%22%2C%22type%22%3A%22http%22%2C%22url%22%3A%22https%3A%2F%2Fmcp.pasal.id%2Fmcp%22%7D), run **MCP: Add Server** and choose an HTTP server, or add `.vscode/mcp.json` (OAuth):

```json
{
  "servers": {
    "pasal-id": {
      "type": "http",
      "url": "https://mcp.pasal.id/mcp"
    }
  }
}
```

Personal access token alternative (`promptString` keeps the token out of checked-in files):

```json
{
  "inputs": [
    {
      "type": "promptString",
      "id": "pasal-mcp-token",
      "description": "Pasal.id MCP token",
      "password": true
    }
  ],
  "servers": {
    "pasal-id": {
      "type": "http",
      "url": "https://mcp.pasal.id/mcp",
      "headers": {
        "Authorization": "Bearer ${input:pasal-mcp-token}"
      }
    }
  }
}
```

VS Code uses the top-level `servers` key. Start the server and finish OAuth. See [VS Code's MCP documentation](https://code.visualstudio.com/docs/agent-customization/mcp-servers).

## Gemini CLI

Install the full [Gemini CLI extension](../gemini-extension.json) (includes `httpUrl` MCP config and Indonesian legal-research context):

```bash
gemini extensions install https://github.com/Aturio/pasal-id-mcp
```

Or register only the MCP server:

```bash
gemini mcp add --scope user --transport http pasal-id https://mcp.pasal.id/mcp
```

Then launch `gemini` and run `/mcp auth pasal-id`. Or add `httpUrl` to `~/.gemini/settings.json` — **use `"httpUrl"`, not `"url"`** (Gemini CLI treats `"url"` as legacy SSE):

```json
{
  "mcpServers": {
    "pasal-id": {
      "httpUrl": "https://mcp.pasal.id/mcp"
    }
  }
}
```

Headless token config:

```json
{
  "mcpServers": {
    "pasal-id": {
      "httpUrl": "https://mcp.pasal.id/mcp",
      "headers": {
        "Authorization": "Bearer $PASAL_MCP_TOKEN"
      }
    }
  }
}
```

## Devin Local and legacy Windsurf

Devin Local (`~/.config/devin/mcp_config.json` or `.devin/mcp_config.json`, OAuth-capable):

```json
{
  "mcpServers": {
    "pasal-id": {
      "url": "https://mcp.pasal.id/mcp",
      "transport": "http"
    }
  }
}
```

Legacy Windsurf (`~/.codeium/windsurf/mcp_config.json`, personal access token):

```json
{
  "mcpServers": {
    "pasal-id": {
      "serverUrl": "https://mcp.pasal.id/mcp",
      "headers": {
        "Authorization": "Bearer ${env:PASAL_MCP_TOKEN}"
      }
    }
  }
}
```

Do not assume shell-style `${...}` substitution works in every Windsurf build; follow the [Windsurf MCP guide](https://docs.windsurf.com/windsurf/cascade/mcp) for the current secret-injection format.

## Cline and generic Streamable HTTP (`.mcp.json`)

```json
{
  "mcpServers": {
    "pasal-id": {
      "type": "http",
      "url": "https://mcp.pasal.id/mcp",
      "headers": {
        "Authorization": "Bearer ${PASAL_MCP_TOKEN}"
      }
    }
  }
}
```

## ChatGPT

Use ChatGPT's current custom MCP/app connection flow with `https://mcp.pasal.id/mcp` and OAuth. Availability depends on the account and workspace policy. Follow [OpenAI's connection guide](https://developers.openai.com/plugins/deploy/connect-chatgpt) for the current interface; desktop JSON configuration from another client does not apply.

## Verify and troubleshoot

After connecting, refresh tool discovery and check for `search_legal`, `resolve_law`, `get_law_context`, `read_law`, `search_court_decisions`, and `report_issue`. Try `resolve_law` with `{"reference":"UU 27 tahun 2022"}`.

| Symptom | Action |
|---|---|
| OAuth session expired or refresh token invalid | Reauthorize the affected saved connection. Stop retrying the same invalid refresh token. |
| Claude says `host not in allowlist: mcp.pasal.id` | Add the URL under **Customize → Connectors → Add custom connector** instead of pasting it into chat or editing network egress settings. |
| Claude Desktop does not show tools after connecting | Fully quit Claude Desktop (`Cmd+Q` / Quit from system tray) and reopen. |
| Codex CLI OAuth registration fails | Run `codex mcp login pasal-id --oauth-client-registration dcr`. |
| Cursor OAuth loops on callback or stale `client_id` | Disconnect Pasal.id in **Customize → MCPs**, restart Cursor, and reconnect (or use a PAT for `cursor-agent`). |
| Gemini CLI fails with SSE/405 errors | Ensure `~/.gemini/settings.json` uses `"httpUrl"` rather than `"url"`. |
| Personal token rejected | Check its expiry/revocation and the `Bearer ` prefix; replace that connection's token if necessary. |
| Old legacy tool list (`search_laws`, `get_pasal`, …) | Reconnect and refresh the client's tool cache (see the [refresh guide](https://pasal.id/hubungkan#mcp-tool-refresh)). The nine legacy tools are retired (`tool_retired`); the current discovery surface has six tools. |
| Redirect | Use the exact endpoint `https://mcp.pasal.id/mcp` with no trailing slash. |
| Empty search | Read `diagnostics`, try Indonesian terms or fewer filters, or resolve a known citation. |
| Glama says unhealthy but a personal connection works | The directory test profile is separate. See [directory maintenance](directories.md). |

Never include tokens or account session data in public issues. Report reproducible integration problems through [GitHub Issues](https://github.com/Aturio/pasal-id-mcp/issues).
