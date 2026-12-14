"""Minimal LangChain / LangGraph example using langchain-mcp-adapters + Pasal.id MCP.

Requirements:
    pip install langchain-mcp-adapters langgraph langchain-openai
    export OPENAI_API_KEY="sk-..."
    export PASAL_MCP_TOKEN="<token from https://pasal.id/akun>"
"""

import asyncio
import os
from langchain_mcp_adapters.client import MultiServerMCPClient
from langgraph.prebuilt import create_react_agent


async def main() -> None:
    token = os.environ["PASAL_MCP_TOKEN"]
    client = MultiServerMCPClient(
        {
            "pasal-id": {
                "transport": "streamable_http",
                "url": "https://mcp.pasal.id/mcp",
                "headers": {"Authorization": f"Bearer {token}"},
            }
        }
    )
    tools = await client.get_tools()
    agent = create_react_agent("openai:gpt-5", tools)
    result = await agent.ainvoke(
        {
            "messages": [
                {
                    "role": "user",
                    "content": "Cari putusan MK yang menguji UU 13 Tahun 2003 tentang Ketenagakerjaan.",
                }
            ]
        }
    )
    print(result["messages"][-1].content)


if __name__ == "__main__":
    asyncio.run(main())
