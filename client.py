from langchain_mcp_adapters.client import MultiServerMCPClient
from langgraph.prebuilt import create_react_agent
from langchain_groq import ChatGroq

from dotenv import load_dotenv
import asyncio

load_dotenv()


async def main():

    client = MultiServerMCPClient(
        {
            "math": {
                "command": "python",
                "args": ["mathServer.py"],
                "transport": "stdio"
            },

            "weather": {
                "url": "http://localhost:8000/mcp",
                "transport": "streamable_http",
            }
        }
    )

    tools = await client.get_tools()

    model = ChatGroq(
        model="openai/gpt-oss-20b"
    )

    agent = create_react_agent(model, tools)

    math_result = await agent.ainvoke({
        "messages": "What is 10 + 20 and 12 * 32?"
    })

    print(math_result["messages"][-1].content)

    weather_result = await agent.ainvoke({"messages": "What is the weather in city of hyderabad?"})
    print(weather_result["messages"][-1].content)

if __name__ == "__main__":
    asyncio.run(main())