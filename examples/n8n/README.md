# n8n Workflow Templates for Pasal.id MCP

Import either JSON file directly in n8n (**Workflows → Import from File**):

1. [`indonesian-law-assistant.json`](indonesian-law-assistant.json) — Chat-triggered Indonesian legal research agent wired to Pasal.id's 5 read-only research tools.
2. [`uu-pdp-contract-checker.json`](uu-pdp-contract-checker.json) — Form-triggered compliance reviewer checking clauses against UU PDP (UU 27/2022), UU Ketenagakerjaan, or UU ITE with exact Pasal citations.

## Setup (60 seconds)
1. Create a free Personal Access Token (`PASAL_MCP_TOKEN`) at [https://pasal.id/akun](https://pasal.id/akun).
2. In n8n, open the **Pasal.id MCP Client** node and attach a **Bearer Auth** credential containing your token.
3. Attach your preferred LLM Chat Model node (OpenAI, Anthropic, Gemini, etc.) to the AI Agent node and test!
