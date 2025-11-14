
# from langchain_ollama import ChatOllama
from langchain_google_genai import ChatGoogleGenerativeAI

class LLMs:
    def __init__(self):
        
        self.recipes_agent_llm = ChatGoogleGenerativeAI(
            model="gemini-2.5-flash-lite",
            temperature=0.7,
            max_tokens=None,
            timeout=None,
            # max_retries=2,
        )
        
        
        #self.recipes_agent_llm = ChatOllama(model='qwen3:8b',reasoning=False,base_url='localhost:11434')