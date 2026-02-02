import asyncio
from mcp.client.stdio import stdio_client
from mcp.client.session import ClientSession
from mcp.client.stdio import StdioServerParameters


async def main():
    # Correct server parameters
    server_params = StdioServerParameters(
        command="python",
        args=["mcp_alerts.py"],
    )

    # Start MCP client
    async with stdio_client(server_params) as (read, write):
        async with ClientSession(read, write) as session:

            # Initialize session
            await session.initialize()

            # Call tool
            result = await session.call_tool(
                "get_alert",
                {"alert_id": "A-102"}
            )

            print("\n✅ MCP Tool Response:\n", result)


if __name__ == "__main__":
    asyncio.run(main())
