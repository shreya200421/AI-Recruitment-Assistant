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
    education_keywords = [

        "B.Tech",

        "Bachelor",

        "M.Tech",

        "Master",

        "BCA",

        "MCA",

        "B.Sc",

        "M.Sc"

    ]

    for line in lines:

        for keyword in education_keywords:

            if keyword.lower() in line.lower():

                resume_data["education"] = line



    experience_keywords = [

        "Internship",

        "Intern",

        "Experience",

        "Year"

    ]

    for line in lines:

        for keyword in experience_keywords:

            if keyword.lower() in line.lower():

                resume_data["experience"] = line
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
