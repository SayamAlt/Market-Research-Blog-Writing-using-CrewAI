from crewai import Agent, Crew, Process, Task
from crewai.project import CrewBase, agent, crew, task
from crewai.agents.agent_builder.base_agent import BaseAgent
from typing import List
from crewai_tools import SerperDevTool, ScrapeWebsiteTool, FirecrawlSearchTool
from dotenv import load_dotenv

load_dotenv()

# Initialize a list of tools for the agent
web_search_tool = SerperDevTool()
web_scraping_tool = ScrapeWebsiteTool()
firecrawl_search_tool = FirecrawlSearchTool()

toolkit = [web_search_tool, web_scraping_tool, firecrawl_search_tool]

# Define the crew class
@CrewBase
class MarketResearchCrew():
    agents: List[BaseAgent]
    tasks: List[Task]
    
    # Provide the path for configuration files
    agents_config = "config/agents.yaml"
    tasks_config = "config/tasks.yaml"
    
    # Define agents
    @agent
    def market_research_specialist(self) -> Agent:
        return Agent(
            config=self.agents_config['market_research_specialist'],
            tools=toolkit
        )
    
    @agent
    def competitive_intelligence_analyst(self) -> Agent:
        return Agent(
            config=self.agents_config['competitive_intelligence_analyst'],
            tools=toolkit
        )
    
    @agent
    def customer_insights_researcher(self) -> Agent:
        return Agent(
            config=self.agents_config['customer_insights_researcher'],
            tools=toolkit
        )
    
    @agent
    def product_strategy_advisor(self) -> Agent:
        return Agent(
            config=self.agents_config['product_strategy_advisor'],
            tools=toolkit
        )
    
    @agent
    def business_analyst(self) -> Agent:
        return Agent(
            config=self.agents_config['business_analyst'],
            tools=toolkit
        )
        
    # Define tasks
    @task
    def market_research_task(self) -> Task:
        return Task(
            config=self.tasks_config['market_research_task']
        )
        
    @task
    def competitive_intelligence_task(self) -> Task:
        return Task(
            config=self.tasks_config['competitive_intelligence_task'],
            context=[self.market_research_task()]
        )
        
    @task
    def customer_insights_task(self) -> Task:
        return Task(
            config=self.tasks_config['customer_insights_task'],
            context=[self.market_research_task(), self.competitive_intelligence_task()]
        )
    
    @task
    def product_strategy_task(self) -> Task:
        return Task(
            config=self.tasks_config['product_strategy_task'],
            context=[self.market_research_task(), self.competitive_intelligence_task(), self.customer_insights_task()]
        )
    
    @task
    def business_analysis_task(self) -> Task:
        return Task(
            config=self.tasks_config['business_analyst_task'],
            context=[self.market_research_task(), self.competitive_intelligence_task(), self.customer_insights_task(), self.product_strategy_task()],
            output_file="reports/business_analyst_report.md"
        )
    
    # Define the crew
    @crew
    def crew(self) -> Crew:
        return Crew(
            agents=self.agents,
            tasks=self.tasks,
            process=Process.sequential,
            verbose=True
        )