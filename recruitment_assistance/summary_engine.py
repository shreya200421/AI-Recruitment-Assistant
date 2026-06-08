def generate_summary(resume):

    summary = []

    roles = []

    if (
        "AWS" in resume
        or "Docker" in resume
        or "Kubernetes" in resume
    ):
        summary.append(
            "Strong Cloud Engineering profile."
        )

        roles.extend([
            "Cloud Engineer",
            "DevOps Engineer"
        ])

    if (
        "Machine Learning" in resume
        or "TensorFlow" in resume
        or "PyTorch" in resume
    ):
        summary.append(
            "Strong AI/ML background."
        )

        roles.extend([
            "AI Engineer",
            "ML Engineer"
        ])

    if (
        "SQL" in resume
        or "Power BI" in resume
        or "Tableau" in resume
    ):
        summary.append(
            "Strong data analytics skills."
        )

        roles.extend([
            "Data Analyst",
            "Business Analyst"
        ])

    return {
        "summary": " ".join(summary),
        "roles": roles
    }
