from google.adk.agents import Agent

screening_agent = Agent(
    name="screening_agent",
    model="gemini-2.5-flash",
    instruction="""
    You are a Resume Screening Agent.

    Your job is to:
    - Extract candidate skills
    - Extract education
    - Extract experience
    - Extract projects

    Return information in a structured way.
    """
)
