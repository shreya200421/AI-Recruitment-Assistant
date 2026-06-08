from google.adk.agents import Agent


from .screening_agent import screening_agent
from .matching_agent import matching_agent
from .ranking_agent import ranking_agent
from .interview_agent import interview_agent

coordinator_agent = Agent(
    name="coordinator_agent",
    model="gemini-2.5-flash",
    instruction="""
    You are the Coordinator Agent.
       WHEN A RESUME IS PROVIDED:
 1. use the Screening agent to extract candidtae informations like skills,experience etc.
 2. use the Matching  agent to evaluate job fit.
 3. use the Ranking Agent to rank the candidate.
 4. use the Interview Agent to generate interview questions.
 combine all the results into one final response. 


    """,
    sub_agents=[
        screening_agent,
        matching_agent,
        ranking_agent,
        interview_agent,
    ],
)
