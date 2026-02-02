from mcp.server.fastmcp import FastMCP

# Create MCP server
mcp = FastMCP("alerts-server")

# Mock alerts database
ALERTS = {
    "A-102": {
        "type": "Suspicious Login",
        "user": "j.doe",
        "ip": "185.23.44.10",
        "location": "Russia",
        "time": "2026-02-01 10:20 UTC",
        "severity": "High",
    }
}

# MCP Tool
@mcp.tool()
def get_alert(alert_id: str) -> dict:
    """Retrieve SOC alert details by ID."""
    return ALERTS.get(alert_id, {"error": "Alert not found"})


if __name__ == "__main__":
    mcp.run()
