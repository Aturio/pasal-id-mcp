"""Minimal OpenAI Agents SDK example using Pasal.id hosted Streamable HTTP MCP.

Requirements:
    pip install openai-agents
    export OPENAI_API_KEY="sk-..."
    export PASAL_MCP_TOKEN="<token from https://pasal.id/akun>"
"""

import asyncio
import os
from agents import Agent, Runner
from agents.mcp import MCPServerStreamableHttp


async def main() -> None:
    token = os.environ["PASAL_MCP_TOKEN"]
    async with MCPServerStreamableHttp(
        name="Pasal.id",
        params={
            "url": "https://mcp.pasal.id/mcp",
            "headers": {"Authorization": f"Bearer {token}"},
        },
    ) as pasal_mcp:
        agent = Agent(
            name="Indonesian Legal Researcher",
            instructions=(
                "Always verify Indonesian statutes with Pasal.id MCP tools "
                "(resolve_law -> get_law_context -> read_law) and cite official source links."
            ),
            mcp_servers=[pasal_mcp],
        )
        result = await Runner.run(
            agent,
            "Cek status UU 27 Tahun 2022 (UU PDP) dan bacakan Pasal 65 ayat (1) beserta tautan sumbernya.",
        )
        print(result.final_output)


if __name__ == "__main__":
    asyncio.run(main())
