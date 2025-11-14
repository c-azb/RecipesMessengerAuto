

from src.llms import LLMs
from langchain.agents import create_agent
from langchain.agents.middleware import ToolCallLimitMiddleware

from src.tools import get_tools

class RecipesAgent:

    def __init__(self,llms:LLMs):
        self.llms = llms
        self.recipes_agent = None
    
    async def invoke_agent(self,message):
        if self.recipes_agent is None: await self.create_recipes_agent()
        return await self.recipes_agent.ainvoke( {"messages": [message]} )
    
    async def create_recipes_agent(self):
        tools = await get_tools()
        self.recipes_agent = create_agent(
            self.llms.recipes_agent_llm,
            tools,
            middleware=[ToolCallLimitMiddleware(run_limit=4)],
            system_prompt=self.get_prompt()
        )

    def get_prompt(self):
        return (
            "You are a recipes searcher.\n"
            "Try diferent search queries until you find a recipe that matches with the user input.\n" \
            "If you can't find a good search result try changing the search for something similar.\n" \
            "Once you got the search response, provide your answer using only the context returned from the search.\n"
            "Extract only one recepie that better matches the user input with all the respective content (unless it asked for more than one).\n" \
            "The final answer must be a simple raw string format that will be displayed as a whatsapp message."
        )


    

