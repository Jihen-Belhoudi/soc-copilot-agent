from mcp.client.stdio import stdio_client, StdioServerParameters
from mcp.client.session import ClientSession
import json


async def mcp_get_alert(alert_id: str):
    """
    Call MCP tool: get_alert(alert_id)
    """

    server_params = StdioServerParameters(
        command="python",
        args=["mcp_alerts.py"],
    )

    async with stdio_client(server_params) as (read, write):
        async with ClientSession(read, write) as session:

            # Initialize MCP session
            await session.initialize()

            # Call MCP tool
           
            result = await session.call_tool("get_alert", {"alert_id": alert_id})

            # Return text output
            return json.loads(result.content[0].text)

async def mcp_get_logs(username: str):
    server_params = StdioServerParameters(
        command="python",
        args=["mcp_logs.py"],
    )

    async with stdio_client(server_params) as (read, write):
        async with ClientSession(read, write) as session:
            await session.initialize()

            result = await session.call_tool(
                "get_logs",
                {"username": username},
            )

            import json
            return json.loads(result.content[0].text)

async def mcp_create_case(title: str, severity: str, description: str):
    try:
        server_params = StdioServerParameters(
            command="python",
            args=["mcp_cases.py"],
        )

        async with stdio_client(server_params) as (read, write):
            async with ClientSession(read, write) as session:
                await session.initialize()

                result = await session.call_tool(
                    "create_case",
                    {
                        "title": title,
                        "severity": severity,
                        "description": description,
                    },
                )

                import json
                return json.loads(result.content[0].text)

    except Exception as e:
        print("❌ MCP CASE TOOL ERROR:", e)
        raise
