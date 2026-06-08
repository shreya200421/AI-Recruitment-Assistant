
from retriever import collection
from matching_engine import calculate_match_score
from ranking_engine import rank_candidates
from interview_engine import generate_interview_questions

# Recruiter Query
query = input("Enter recruiter query: ")

# Retrieve resumes from ChromaDB
results = collection.query(
    query_texts=[query],
    n_results=3
)

# Extract skills from recruiter query
required_skills = []

skills_db = [
    "python",
    "sql",
    "machine learning",
    "tensorflow",
    "docker",
    "aws",
    "kubernetes",
    "react",
    "javascript",
    "mongodb",
    "linux"
]

query_lower = query.lower()

for skill in skills_db:
    if skill in query_lower:
        required_skills.append(skill)

print("\nDetected Skills:", required_skills)

# Calculate candidate scores
candidates = []

for doc in results["documents"][0]:

    score, matched, missing = calculate_match_score(
        doc,
        required_skills
    )

    candidates.append(
        {
            "resume": doc,
            "score": score,
            "matched": matched,
            "missing": missing
        }
    )

# Rank candidates
ranked_candidates = rank_candidates(candidates)

# Display ranked candidates
print("\n==========================")
print("RANKED CANDIDATES")
print("==========================")

for rank, candidate in enumerate(
        ranked_candidates,
        start=1):

    print(f"\nRANK {rank}")

    print(candidate["resume"])

    print("\nMatch Score:",
          candidate["score"])

    print("Matched Skills:",
          candidate["matched"])

    print("Missing Skills:",
          candidate["missing"])

    print("-" * 50)

# Generate interview questions for top candidate
top_candidate = ranked_candidates[0]

questions = generate_interview_questions(
    top_candidate["resume"]
)

print("\n==========================")
print("INTERVIEW QUESTIONS")
print("==========================")

for q in questions:
    print("-", q)
