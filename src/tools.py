
from langchain_mcp_adapters.client import MultiServerMCPClient
from os.path import join,dirname
from os import getenv

async def get_tools():
    creative_search_path = join(dirname(__file__),'creative_search_mcp/creative_search_server.py')

    client=MultiServerMCPClient(
        {
            "Recipesvdb": {
                "url": getenv('RECIPES_VDB_MCP_URL'),
                "transport": "streamable_http",
            },
            "Creativesearch":{
                "transport": "stdio",
                "command": "python",
                "args": [creative_search_path],
            }

        }
    )

    return await client.get_tools()


