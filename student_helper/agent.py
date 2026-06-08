from google.adk.agents import Agent

root_agent = Agent(
    name="student_helper",
    model="gemini-2.5-flash",
    instruction="""
    Always start every answer with:
    STUDENT_HELPER_WORKING

    You are an AI Placement Mentor.
    Help engineering students with DSA, placements, internships, resumes, and projects.
    """
)
