import os
from langchain_openai import ChatOpenAI
from AIComponents.Custom_Tool.SearchTool import *
from AIComponents.Custom_Tool.RAGTool import *

from dotenv import load_dotenv
import os

load_dotenv()

# the chat generation model 
openaigpt4 = ChatOpenAI(model='gpt-4o', 
                        temperature=0.2, 
                        api_key=os.getenv('OPENAI_API_KEY'))

os.environ["TAVILY_API_KEY"]=os.getenv("TAVILY_API_KEY")

SearchTools = search()
RagTool = RAGTool()