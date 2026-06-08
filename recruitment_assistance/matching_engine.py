def calculate_match_score(candidate_text, required_skills):

    candidate_text = candidate_text.lower()

    matched_skills = []

    for skill in required_skills:
        if skill.lower() in candidate_text:
            matched_skills.append(skill)

    score = (len(matched_skills) / len(required_skills)) * 100

    missing_skills = [
        skill
        for skill in required_skills
        if skill not in matched_skills
    ]

    return score, matched_skills, missing_skills
