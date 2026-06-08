from resume_parser import parse_resume
from ats_mcp import update_status, get_status
resume_text = """
Shreya Singh

Skills:
Python
SQL
Machine Learning
TensorFlow

Experience:
1 Internship
"""

candidate = parse_resume(
    resume_text
)

print(candidate)

update_status(
    candidate["name"],
    "Screened"
)

print(
    get_status(
        candidate["name"]
    )
)
