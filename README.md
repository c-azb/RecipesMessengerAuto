



Messenger automation for recipe recommendations
--

[FastAPI](https://github.com/c-azb/RecipesMessengerAuto/blob/main/main.py) application with webhooks that connect with Meta Messenger to automate messages to recommend recipes based on user inputs.

[Agent](https://github.com/c-azb/RecipesMessengerAuto/blob/main/src/recipes_agent.py) is a LangGraph graph that connects with [tools](https://github.com/c-azb/RecipesMessengerAuto/blob/main/src/tools.py) in a loop until it provides an answer. Tools available are a [vectordb search on Pinecone](https://github.com/c-azb/RecipesMessengerAuto/tree/main/vectordb_pinecone/vdb_mcp_search) for recipes (using Gemini API) and a [creative tool](https://github.com/c-azb/RecipesMessengerAuto/tree/main/src/creative_search_mcp) that calls an LLM to generate custom recipe ingredient ideas. Tools use MCP, so they are centralized and reusable for different applications.

Once the user sends a message on Meta Messenger, the agent will automatically be called and provide an answer about recipe recommendations.

Usage example:

![](print_demo.jpg)