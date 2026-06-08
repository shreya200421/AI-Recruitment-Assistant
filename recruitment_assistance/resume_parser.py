def parse_resume(text):

    resume_data = {
        "name": "",
        "skills": [],
        "experience": "",
        "education": ""
    }

    lines = [
        line.strip()
        for line in text.split("\n")
        if line.strip()
    ]

    if len(lines) > 0:
        resume_data["name"] = lines[0]

    skills_db = [
        "Python",
        "SQL",
        "Machine Learning",
        "TensorFlow",
        "Docker",
        "AWS",
        "Kubernetes",
        "React",
        "JavaScript"
    ]

    for skill in skills_db:
        if skill.lower() in text.lower():
            resume_data["skills"].append(skill)

    return resume_data
