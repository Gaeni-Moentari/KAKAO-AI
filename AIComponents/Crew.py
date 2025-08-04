from AIComponents.agents import *
from AIComponents.tasks import *
from crewai import Crew, Process
class KokoaCrew:
    def __init__(self,Input, Context, lang) :
        self.Input = Input
        self.Context = Context
        self.lang = lang
        
    def BaseCrew(self):
        input = Tasks(self.Input,self.Context,self.lang)
        crew = Crew(
            agents=[Agents().Contextualize(), Agents().DataSearch()], 
            tasks=[input.ContextUserQuer(), input.SearchDataTask()], 
            process=Process.sequential, 
            manager_llm=openaigpt4
        )
        return crew.kickoff()
    
    def desease_crew(self):
        input = Tasks(self.Input,self.Context,self.lang)
        crew = Crew(
            agents=[Agents().desease_handler(), Agents().DataSearch(), Agents().AdviserKakaoDesease()], 
            tasks=[input.ContextUserQuer(), input.SearchDataTask(), input.AnalyseAugContextDesease()], 
            process=Process.sequential, 
            manager_llm=openaigpt4
        )
        return crew.kickoff()
 
    def RAGCrew(self):
        input = Tasks(self.Input,self.Context,self.lang)
        crew = Crew(
            agents=[Agents().DataSearch(), Agents().AdviserKakaoRAG()], 
            tasks=[input.SearchDataTaskRAG(), input.AnalyseAugContextRAG()], 
            process=Process.sequential, 
            manager_llm=openaigpt4
        )
        return crew.kickoff()
    
    def RACrew(self) :
        input = Tasks(self.Input,self.Context,self.lang)
        crew = Crew(
            agents=[Agents().DataSearch,Agents().AdviserKakaoRAG()],
            tasks=[input.SearchDataTaskRAG(),input.AnalyseAugContextRAG()],
            process=Process.sequential, 
            manager_llm=openaigpt4
        )
        return crew.kickoff()