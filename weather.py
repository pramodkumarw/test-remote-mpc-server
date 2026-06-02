from mcp.server.fastmcp import FastMCP

mcp=FastMCP("Weather")

@mcp.tool()
async def get_weather(location:str)->str:
    """Get the weather location."""
    print(f"Received request for weather in location: {location}")
    return f"very grete and cool weather  in {location}"

if __name__=="__main__":
    mcp.run(transport="streamable-http")
    # mcp.run(transport="stdio")















    