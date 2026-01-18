from crewai import Agent, Crew, Task, Process
from crewai.project import CrewBase, agent, crew, task
from crewai.agents.agent_builder.base_agent import BaseAgent
from typing import List

# Define the class for the crew - Completely based on OOPs concepts
@CrewBase
class ResearchAndBlogCrew():
    
    agents: List[BaseAgent]
    tasks: List[Task]
    
    # Define the paths of config files
    agents_config = "config/agents.yaml"
    tasks_config = "config/tasks.yaml"
    
    # Define agents - Order of agent definition doesn't matter
    @agent
    def report_generator(self) -> Agent:
        return Agent(
            config=self.agents_config['report_generator']
        )
        
    @agent
    def blog_writer(self) -> Agent:
        return Agent(
            config=self.agents_config['blog_writer']
        )
    
    # Define tasks - Order of task definition matters
    @task
    def report_drafting_task(self) -> Task:
        return Task(
            config=self.tasks_config['report_drafting_task']
        )
        
    @task
    def blog_writing_task(self) -> Task:
        return Task(
            config=self.tasks_config['blog_writing_task'],
            output_file="blogs/blog.md"
        )
    
    # Define crew
    @crew
    def crew(self) -> Crew:
        return Crew(
            agents=self.agents,
            tasks=self.tasks,
            process=Process.sequential,
            verbose=True
        )
        
    