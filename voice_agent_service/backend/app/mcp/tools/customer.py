from mcp.server.fastmcp import FastMCP

mcp = FastMCP("Voice Agent MCP")


@mcp.tool()
def get_customer(
    phone: str,
):

    return {"name": "Nikhil", "phone": phone}
