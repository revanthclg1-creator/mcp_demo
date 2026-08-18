from mcp.server.fastmcp import FastMCP


mcp  = FastMCP("weather")

@mcp.tool()
async def get_weather(city:str)->str:
    """gets the weather for a given city"""
    return f"The weather in {city} is sunny"

if __name__ == "__main__":
    mcp.run(transport="streamable-http")

