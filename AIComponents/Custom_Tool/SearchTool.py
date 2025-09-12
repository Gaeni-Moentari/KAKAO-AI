from langchain_community.tools.tavily_search import TavilySearchResults
from dotenv import load_dotenv
from crewai.tools import BaseTool
import os

load_dotenv()

os.environ["TAVILY_API_KEY"]=os.getenv("TAVILY_API_KEY")

class search(BaseTool):
    name: str = "TavilySearch"
    description: str = "Search related information using this tools"
    
    def _run(self,query:str):
        search = TavilySearchResults(k=5)
        return search.invoke({'query':f'{query}'})