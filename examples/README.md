# Pasal.id MCP — Client, Agent & Workflow Examples

Copy-paste configurations and runnable starters for connecting **Pasal.id MCP** (`https://mcp.pasal.id/mcp` — 200,000+ Indonesian statutes & Putusan MK) to coding agents, workflow builders, and agent SDKs.

| Folder | Integration | Auth |
|---|---|---|
| [`hermes-agent/`](hermes-agent/config.yaml) | NousResearch **Hermes Agent** (`~/.hermes/config.yaml` + CLI) | OAuth 2.1 (DCR) |
| [`opencode/`](opencode/opencode.json) | **OpenCode** (`opencode.json` + CLI) | OAuth 2.1 or PAT |
| [`n8n/`](n8n/) | **n8n** importable MCP Client Tool workflows (Law Assistant & UU PDP Contract Checker) | PAT (`PASAL_MCP_TOKEN`) |
| [`openai-agents-sdk/`](openai-agents-sdk/research_law.py) | **OpenAI Agents SDK** (`MCPServerStreamableHttp`) | PAT (`PASAL_MCP_TOKEN`) |
| [`claude-agent-sdk/`](claude-agent-sdk/research_law.py) | **Anthropic Messages API** native remote MCP connector | PAT (`PASAL_MCP_TOKEN`) |
| [`langchain/`](langchain/research_law.py) | **LangChain / LangGraph** (`langchain-mcp-adapters`) | PAT (`PASAL_MCP_TOKEN`) |
| [`dify-and-mistral/`](dify-and-mistral/README.md) | **Dify**, **Mistral Le Chat**, and **Perplexity** custom connectors | OAuth 2.1 or PAT |

For interactive clients (Claude, ChatGPT, Codex, Cursor, VS Code, Gemini CLI, Antigravity), see the root [README](../README.md) or [https://pasal.id/hubungkan](https://pasal.id/hubungkan).
