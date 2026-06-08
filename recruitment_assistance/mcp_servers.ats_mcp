candidate_status = {}

PIPELINE = [
    "Applied",
    "Screened",
    "Matched",
    "Interview Scheduled",
    "Interviewed",
    "Selected"
]

def update_status(name, status):

    candidate_status[name] = status

    return (
        f"{name} status updated to "
        f"{status}"
    )

def get_status(name):

    return candidate_status.get(
        name,
        "Applied"
    )

def get_pipeline(name):

    current_status = get_status(name)

    completed = []

    for step in PIPELINE:

        if PIPELINE.index(step) <= PIPELINE.index(
            current_status
        ):
            completed.append(
                f"🟢 {step}"
            )
        else:
            completed.append(
                f"⚪ {step}"
            )

    return completed
