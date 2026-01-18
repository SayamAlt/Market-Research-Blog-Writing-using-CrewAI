from market_research_crew.crew import MarketResearchCrew
import warnings
warnings.filterwarnings("ignore", category=SyntaxWarning, module="pysbd")

def run():
    """  
    Run the Market Research Crew
    """
    inputs = {
        'product_idea': 'An AI-powered Compliance & Risk Intelligence Platform that continuously monitors regulatory changes (e.g., GDPR, HIPAA, SOC 2, ISO 27001, PCI-DSS), maps them to an organization’s data systems and workflows, and provides real-time risk scoring, automated compliance gap analysis, and remediation recommendations for mid-market SaaS and fintech companies.'
    }
        
    try:
        MarketResearchCrew().crew().kickoff(inputs=inputs)
    except Exception as e:
        raise Exception(f"An error occurred while running the crew: {str(e)}")