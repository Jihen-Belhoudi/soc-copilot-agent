from mcp.server.fastmcp import FastMCP

# Create MCP server
mcp = FastMCP("logs-server")

# Mock authentication logs database
AUTH_LOGS = [
    {
        "user": "j.doe",
        "event": "login_success",
        "ip": "185.23.44.10",
        "location": "Russia",
        "time": "2026-02-01 10:20 UTC",
    },
    {
        "user": "j.doe",
        "event": "password_change",
        "ip": "185.23.44.10",
        "location": "Russia",
        "time": "2026-02-01 10:25 UTC",
    },
    {
        "user": "admin",
        "event": "login_failed",
        "ip": "41.22.18.5",
        "location": "Tunisia",
        "time": "2026-02-01 09:10 UTC",
    },
]


@mcp.tool()
def get_logs(username: str) -> dict:
    """Retrieve authentication logs for a given user."""
    results = [log for log in AUTH_LOGS if log["user"] == username]
    return {"logs": results}


if __name__ == "__main__":
    mcp.run()
