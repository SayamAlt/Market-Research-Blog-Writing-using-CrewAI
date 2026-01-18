from research_and_blog_crew.crew import ResearchAndBlogCrew
import warnings
warnings.filterwarnings("ignore")

def run():
    """   
        Run the crew.
    """
    
    inputs = {
        'topic': 'Clinical Pharmacology'
    }
    
    try:
        ResearchAndBlogCrew().crew().kickoff(inputs=inputs)
    except Exception as e:
        raise Exception(f"An error occurred while running the crew: {str(e)}")