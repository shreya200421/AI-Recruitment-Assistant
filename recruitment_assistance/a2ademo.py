candidate_profile = {
    "name": "shreya singh",
    "skills": ["SQL", "Docker", "Machine Learning", "AI", "Web-Tech"],
    "experience": "1 internship"
}

print("SCREENING AGENT OUTPUT")
print(candidate_profile)

job_description = [
    "Python",
    "SQL",
    "Machine Learning"
]

matching_skills = []

for skill in candidate_profile["skills"]:
    if skill in job_description:
        matching_skills.append(skill)

score = (len(matching_skills) / len(job_description)) * 100

print("\nMATCHING AGENT OUTPUT")
print("Score:", score)

print("\nRANKING AGENT OUTPUT")
print("Candidate Rank: 1")

print("\nINTERVIEW AGENT OUTPUT")
print("Question:")
print("Explain Random Forest.")
