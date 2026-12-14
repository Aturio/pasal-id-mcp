"""Minimal Anthropic Python SDK example calling Pasal.id remote MCP natively.

Requirements:
    pip install anthropic
    export ANTHROPIC_API_KEY="sk-ant-..."
    export PASAL_MCP_TOKEN="<token from https://pasal.id/akun>"
"""

import os
import anthropic


def main() -> None:
    client = anthropic.Anthropic()
    response = client.beta.messages.create(
        model="claude-sonnet-4-5",
        max_tokens=1500,
        betas=["mcp-client-2025-11-20"],
        mcp_servers=[
            {
                "type": "url",
                "url": "https://mcp.pasal.id/mcp",
                "name": "pasal-id",
                "authorization_token": os.environ["PASAL_MCP_TOKEN"],
            }
        ],
        messages=[
            {
                "role": "user",
                "content": (
                    "Gunakan Pasal.id MCP untuk mengecek status UU 27 Tahun 2022 (UU PDP) "
                    "dan mengutip Pasal 65 ayat (1) beserta tautan sumbernya."
                ),
            }
        ],
    )
    for block in response.content:
        if getattr(block, "type", None) == "text":
            print(block.text)


if __name__ == "__main__":
    main()
