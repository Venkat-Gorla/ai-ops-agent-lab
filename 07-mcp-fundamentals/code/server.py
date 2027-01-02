"""
uv run code/server.py
"""

from mcp.server import MCPServer

mcp = MCPServer("Operational Tools")


@mcp.tool()
def get_service_status(service_name: str) -> dict:
    """Retrieve the operational status of a service."""

    if service_name == "payment-api":
        return {
            "service": service_name,
            "status": "HEALTHY",
            "availability": "99.95%",
        }

    return {
        "service": service_name,
        "status": "UNKNOWN",
        "availability": "N/A",
    }


if __name__ == "__main__":
    mcp.run()
