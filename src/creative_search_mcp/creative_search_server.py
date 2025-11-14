

from mcp.server.fastmcp import FastMCP
from langchain_ollama import ChatOllama
from langchain_core.messages import SystemMessage,HumanMessage

mcp = FastMCP(name='Creativesearch')

@mcp.tool(
    description="Search for creative ingredient advices and recipe customizations of a predefined recipe."
)
async def creative_search(query:str) -> str:

    llm = ChatOllama(model='llama3.2:3b',base_url='localhost:11434')

    msgs = [
        SystemMessage( "You are a recipes advicer. Give creative ideas that can be used at delicious recepies." ),
        HumanMessage(query)
    ]

    res = await llm.ainvoke(msgs)
    return res.content

if __name__=="__main__":
    mcp.run(transport="stdio")