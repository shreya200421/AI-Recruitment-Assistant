from matching_engine import calculate_match_score
from ranking_engine import rank_candidates
from interview_engine import generate_interview_questions

print("========== SCREENING AGENT ==========")

candidate = {
    "name": "Shreya Singh",
    "resume": """
    Name: Shreya Singh

    Skills:
    Python
    SQL
    Machine Learning
    TensorFlow

    Experience:
    1 Internship
    """
}

print(
    "Candidate Screened:",
    candidate["name"]
)

print("\n========== MATCHING AGENT ==========")

required_skills = [
    "python",
    "sql",
    "machine learning"
]

score, matched, missing = (
    calculate_match_score(
        candidate["resume"],
        required_skills
    )
)

candidate["score"] = score

print("Score:", score)
print("Matched:", matched)

print("\n========== RANKING AGENT ==========")

ranked = rank_candidates(
    [candidate]
)

candidate["rank"] = 1

print(
    "Candidate Rank:",
    candidate["rank"]
)

print("\n========== INTERVIEW AGENT ==========")

questions = (
    generate_interview_questions(
        candidate["resume"]
    )
)

for q in questions:
    print("-", q)

print(
    f"\nInterview Ready for {candidate['name']}"
)
