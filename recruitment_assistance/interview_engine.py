def generate_interview_questions(candidate_text):

    questions = []

    candidate_text = candidate_text.lower()

    if "python" in candidate_text:
        questions.append(
            "Explain the difference between a list and a tuple in Python."
        )

    if "sql" in candidate_text:
        questions.append(
            "What is the difference between WHERE and HAVING clauses?"
        )

    if "machine learning" in candidate_text:
        questions.append(
            "What is overfitting and how can it be prevented?"
        )

    if "tensorflow" in candidate_text:
        questions.append(
            "Why is TensorFlow used in machine learning projects?"
        )

    if "docker" in candidate_text:
        questions.append(
            "Explain Docker architecture."
        )

    if "aws" in candidate_text:
        questions.append(
            "Which AWS services have you used and why?"
        )

    questions.append(
        "Describe a challenging project you worked on."
    )

    questions.append(
        "Tell me about a technical problem you solved."
    )

    return questions
