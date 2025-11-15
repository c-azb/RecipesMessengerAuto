

Messenger automation for recipes recommendations
--

[FastAPI](https://github.com/c-azb/RecipesMessengerAuto/blob/main/main.py) Application with webhooks that connect with Meta Messenger to automate messages to recommend recipes to users inputs.

[Agent](https://github.com/c-azb/RecipesMessengerAuto/blob/main/src/recipes_agent.py) is a langgraph graph that connects with [tools](https://github.com/c-azb/RecipesMessengerAuto/blob/main/src/tools.py) in a loop until it provide an answer. Tools available are a [vectordb search on pinecone](https://github.com/c-azb/RecipesMessengerAuto/tree/main/vectordb_pinecone/vdb_mcp_search) for recipes and a [creative tool](https://github.com/c-azb/RecipesMessengerAuto/tree/main/src/creative_search_mcp) that calls an llm to generate custom recipe ingredient ideas. Tools uses MCP so they are centralized and reusable for different applications.

Once the user send a message on Meta Messenger, the agent will automatically be called and provide an answer about recipes recommendations.