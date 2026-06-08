def get_recommendation(
        score,
        missing_skills):

    if score >= 80:

        return {
            "status": "🟢 Strong Hire",
            "reason": (
                "Excellent skill match "
                "and strong profile."
            )
        }

    elif score >= 50:

        return {
            "status": "🟡 Consider",
            "reason": (
                "Good candidate but "
                "missing some skills."
            )
        }

    else:

        return {
            "status": "🔴 Reject",
            "reason": (
                "Low match score "
                "for current role."
            )
        }
