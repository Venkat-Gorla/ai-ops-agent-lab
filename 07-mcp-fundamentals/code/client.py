"""
uv run code/client.py
"""

import asyncio
from mcp import Client, StdioServerParameters


def print_available_tools(tools):
    print("Available tools:")
    for tool in tools.tools:
        print(f"\nName: {tool.name}")
        print(f"Description: {tool.description}")
        print(f"Input schema: {tool.input_schema}")


async def main() -> None:
    server = StdioServerParameters(
        command="uv",
        args=["run", "python", "code/server.py"],
    )

    async with Client(server) as client:
        # Discover available tools
        tools = await client.list_tools()
        print_available_tools(tools)

        result = await client.call_tool(
            "get_service_status",
            {"service_name": "payment-api"},
        )

        print("\nTool response:")
        print(f"Is error: {result.is_error}")

        for item in result.content:
            print(item.text)


if __name__ == "__main__":
    asyncio.run(main())
