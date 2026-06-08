interviews = []

def schedule_interview(
    candidate_name,
    date,
    time
):

    interview = {
        "candidate": candidate_name,
        "date": date,
        "time": time
    }

    interviews.append(interview)

    return interview


def get_interviews():

    return interviews
