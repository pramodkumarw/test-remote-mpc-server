from langchain_mcp_adapters.client import MultiServerMCPClient
from langchain_openai import AzureChatOpenAI
from dotenv import load_dotenv
import os
import asyncio
from langchain.agents import create_agent

load_dotenv()

async def main():
    # client=MultiServerMCPClient({            
    #         "weather": {
    #             "url": "http://localhost:8000/mcp",  # Ensure server is running here
    #             "transport": "streamable_http",
    #         }
    #     })

    endpoint = os.getenv("AZURE_OPENAI_ENDPOINT")
    subscription_key = os.getenv("AZURE_OPENAI_API_KEY")
    api_version="2025-01-01-preview"

    # tools=await client.get_tools()

    llm = AzureChatOpenAI(azure_endpoint=endpoint,api_key=subscription_key,api_version=api_version)
    # .bind_tools(tools)
    # agent = create_agent(llm, tools, system_prompt="you are helful assistant")
    # weather_response = await agent.ainvoke(
    #     {"messages": [{"role": "user", "content": "what is the weather in delhi?"}]}
    # )
    # print("Weather response:", weather_response['messages'][-1].content)
    res=llm.invoke("weather in noida in india")
    print("Weather response:", res)



asyncio.run(main())