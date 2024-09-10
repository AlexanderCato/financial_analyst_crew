from crewai import Agent, Crew, Process, Task
from crewai.project import CrewBase, agent, crew, task
from langchain_groq import ChatGroq

# Uncomment to use open source llm model (Mixtral using 'Run Mistral MoE' studio template) running on local GPUs for inference
#from langchain.llms import Ollama
#ollama_mixtral = Ollama(model="mixtral", base_url="https://11434-01j75emw1hkm1vk17ge7vhha8k.cloudspaces.litng.ai")

# from financial_analyst_crew.tools.calculator_tool import CalculatorTool
# from financial_analyst_crew.tools.sec_tools import SEC10KTool, SEC10QTool


@CrewBase
class FinancialAnalystCrew():
    """FinancialAnalystCrew crew"""
    agents_config = 'config/agents.yaml'
    tasks_config = 'config/tasks.yaml'

    def __init__(self) -> None:
        # Uncomment the line below to choose Groq Cloud as the llm inference source (Runs on GroqCloud api service)
        self.groq_llm = ChatGroq(temperature=0, model_name="mixtral-8x7b-32768")

        # Uncomment the line below to choose any open source model (eg ollama_mixtral) as llm inference source (Runs on local LightningAI GPUs)
        #self.groq_llm = ollama_mixtral

    @agent
    def company_researcher(self) -> Agent:
        return Agent(
            config = self.agents_config['company_researcher'],
            tools=[
                # CalculatorTool(),
                # SEC10QTool("GTY"),
                # SEC10KTool("GTY"),
            ],
            llm = self.groq_llm
        )

    @agent
    def company_analyst(self) -> Agent:
        return Agent(
            config = self.agents_config['company_analyst'],
            tools=[
                # CalculatorTool(),
                # SEC10QTool("GTY"),
                # SEC10KTool("GTY"),
            ],
            llm = self.groq_llm
        )
    
    @task
    def research_company_task(self) -> Task:
        return Task(
            config = self.tasks_config['research_company_task'],
            agent = self.company_researcher()
        )
    
    @task
    def analyze_company_task(self) -> Task:
        return Task(
            config = self.tasks_config['analyze_company_task'],
            agent = self.company_analyst()
        )
    
    # @task
    # def analyze_company_filings_task(self) -> Task:
    #     return Task(
    #         config=self.tasks_config['analyze_company_filings_task'],
    #         agent=self.company_analyst(),
    #     )
    
    @crew
    def crew(self) -> Crew:
        """Creates the FinancialAnalystCrew crew"""
        return Crew(
            agents = self.agents,
            tasks = self.tasks,
            process = Process.sequential,
            verbose = 2
        )
