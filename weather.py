from mcp.server.fastmcp import FastMCP
import os


mcp=FastMCP("Weather",host="localhost",port=8001,debug=True)



@mcp.tool()
async def get_weather(location:str)->str:
    """Get the weather location."""
    """give the weather location."""
    return f"very grete and cool weather  in {location}"

if __name__=="__main__":
    mcp.run(transport="streamable-http")