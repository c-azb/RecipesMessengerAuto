
from dotenv import load_dotenv
load_dotenv()

from mcp.server.fastmcp import FastMCP
from vdb_search import search_recipe_vdb

mcp = FastMCP(name='Recipesvdb')

@mcp.tool()
async def get_recipe(query:str) -> str:
    '''
    Search for recipes at a vector database containing hundreds of recepies. 
    The search is made by similarity search, so make sure to use relevant keywords for a good match.
    '''

    results = search_recipe_vdb(query)
    return '\n\n'.join( [res.page_content for res in results] )



if __name__=="__main__":
    mcp.run(transport="streamable-http")