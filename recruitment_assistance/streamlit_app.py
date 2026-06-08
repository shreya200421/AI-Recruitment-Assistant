from recommendation_engine import (
    get_recommendation
)
from summary_engine import generate_summary
from mcp_servers.calendar_mcp import (
    schedule_interview
)
from mcp_servers.ats_mcp import (
    update_status,
    get_status,
    get_pipeline
)
from mcp_servers.resume_parser import parse_resume
from retriever import collection
from matching_engine import calculate_match_score
from ranking_engine import rank_candidates
import streamlit as st
import pandas as pd
st.set_page_config(
    page_title="AI Recruitment Assistant",
    page_icon="🤖",
    layout="wide"
)

# ----------------------------
# CUSTOM CSS
# ----------------------------

st.markdown("""
<style>

.main {
    padding-top: 1rem;
}

h1 {
    color: #4CAF50;
}

div[data-testid="metric-container"] {
    background-color: #1E1E1E;
    border: 1px solid #333;
    padding: 15px;
    border-radius: 12px;
}

</style>
""", unsafe_allow_html=True)

# ----------------------------
# SIDEBAR
# ----------------------------

st.sidebar.title("🤖 Recruitment Menu")

st.sidebar.success(
    "AI Recruitment Assistant"
)

st.sidebar.write(
    """
    Powered by:
    - ADK Agents
    - MCP Servers
    - ChromaDB RAG
    """
)

# ----------------------------
# TITLE
# ----------------------------

st.title("🤖 AI Recruitment Assistant")

st.write(
    "End-to-End Recruitment Automation using ADK Agents, MCP Servers and RAG"
)

# ----------------------------
# KPI CARDS
# ----------------------------

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric(
        "Candidates",
        "25"
    )

with col2:
    st.metric(
        "Screened",
        "20"
    )

with col3:
    st.metric(
        "Matches",
        "15"
    )

with col4:
    st.metric(
        "Interviews",
        "8"
    )

# ----------------------------
# TABS
# ----------------------------

tab1, tab2, tab3, tab4 = st.tabs([
    "📋 Recruiter Dashboard",
    "📄 Candidate Screening Portal",
    "📅 Interview Scheduler",
    "🏆 Candidate Ranking Dashboard"
])

# ==================================================
# TAB 1
# ==================================================

with tab1:

    st.header("Recruiter Dashboard")

    query = st.text_input(
        "Enter Job Requirements"
    )

if st.button("Find Candidates"):

    results = collection.query(
        query_texts=[query],
        n_results=3
    )

    skills_db = [
        "python",
        "sql",
        "machine learning",
        "tensorflow",
        "docker",
        "aws",
        "kubernetes",
        "react",
        "javascript"
    ]

    required_skills = []

    query_lower = query.lower()

    for skill in skills_db:
        if skill in query_lower:
            required_skills.append(skill)

    candidates = []

    for doc in results["documents"][0]:

        score, matched, missing = (
            calculate_match_score(
                doc,
                required_skills
            )
        )

        candidates.append(
            {
                "resume": doc,
                "score": score,
                "matched": matched,
                "missing": missing
            }
        )

    ranked_candidates = (
        rank_candidates(candidates)
    )
    for rank, candidate in enumerate(
            ranked_candidates,
            start=1):

        st.subheader(
            f"Rank {rank}"
        )

        st.text(
            candidate["resume"]
        )

        st.write(
            f"Score: {candidate['score']}"
        )

        st.subheader(
            "Skill Gap Analysis"
        )

        st.write(
            f"✅ Matched Skills: {candidate['matched']}"
        )

        st.write(
            f"❌ Missing Skills: {candidate['missing']}"
        )
        recommendation = get_recommendation(
                candidate["score"],
                candidate["missing"]
    )


        st.subheader(
            "🤖 Hiring Recommendation"
)

        st.success(
             recommendation["status"]
)

        st.write(
             recommendation["reason"]
)
        summary_data = generate_summary(
        candidate["resume"]
        )

        st.subheader(
          "🤖 AI Candidate Summary"
        )

        st.write(
           summary_data["summary"]
        )

        st.write(
          "Recommended Roles:"
         )

        for role in summary_data["roles"]:
           st.write(
              f"• {role}"
          )

        if candidate["missing"]:

            recommendations = []

            for skill in candidate["missing"]:

                if skill == "aws":
                    recommendations.append(
                        "AWS Cloud Practitioner"
                    )

                elif skill == "docker":
                    recommendations.append(
                        "Docker Fundamentals"
                    )

                elif skill == "kubernetes":
                    recommendations.append(
                        "Kubernetes Basics"
                    )

                elif skill == "tensorflow":
                    recommendations.append(
                        "TensorFlow Developer Course"
                    )
                
                elif skill == "python":
                    recommendations.append(
                        "Python for Everybody"
                    )

                elif skill == "sql":
                    recommendations.append(
                         "SQL Fundamentals"  
                    )

                elif skill == "machine learning":
                     recommendations.append(
                          "Machine Learning Specialization"
                     )










            if recommendations:

                st.write(
                    "📚 Recommended Learning:"
                )

                for course in recommendations:

                    st.write(
                        f"- {course}"
                    )

        st.divider()
  # ==================================================
# TAB 2
# ==================================================
           
with tab2:

    st.header("Candidate Screening Portal")

    uploaded_file = st.file_uploader(
        "Upload Resume",
        type=["txt"]
    )

    if uploaded_file:

        resume_text = uploaded_file.read().decode(
            "utf-8"
        )

        candidate = parse_resume(
            resume_text
        )

        st.success(
            "Resume Parsed Successfully"
        )

        st.subheader(
            "Candidate Information"
        )

        st.write(
            f"Name: {candidate['name']}"
        )

        st.write(
            f"Skills: {candidate['skills']}"
        )

        st.write(
            f"Experience: {candidate['experience']}"
        )

        st.write(
            f"Education: {candidate['education']}"
        )

# ==================================================
# TAB 3

with tab3:

    st.header("Interview Scheduler")

    candidate_name = st.selectbox(
        "Select Candidate",
        [
            "Arjun Mehta",
            "Shreya Singh",
            "Priya Verma",
            "Neha Gupta"
        ]
    )

    interview_date = st.date_input(
        "Interview Date"
    )

    interview_time = st.time_input(
        "Interview Time"
    )

    if st.button(
        "Schedule Interview"
    ):

        interview = schedule_interview(
            candidate_name,
            str(interview_date),
            str(interview_time)
        )

        update_status(
            candidate_name,
            "Interview Scheduled"
        )

        status = get_status(
            candidate_name
        )

        st.success(
            "Interview Scheduled Successfully"
        )

        st.subheader(
            "Interview Details"
        )

        st.write(interview)

        st.subheader(
            "ATS Status"
        )

        st.write(status)
        pipeline = [
            "🟢 Applied",
            "🟢 Screened",
            "🟢 Matched",
            "🟢 Interview Scheduled",
            "⚪ Interviewed",
            "⚪ Selected"
        ]

        st.subheader(
            "Candidate Journey"
        )

        for step in pipeline:

            st.write(step)
# ==================================================

# ==================================================
# TAB 4
# ==================================================

with tab4:

    st.header("Candidate Ranking Dashboard")

    ranking_query = st.text_input(
        "Enter Skills for Ranking",
        key="ranking_query"
    )

    if st.button(
        "Generate Ranking"
    ):

        results = collection.query(
            query_texts=[ranking_query],
            n_results=5
        )

        skills_db = [
            "python",
            "sql",
            "machine learning",
            "tensorflow",
            "docker",
            "aws",
            "kubernetes",
            "react",
            "javascript"
        ]

        required_skills = []

        query_lower = ranking_query.lower()

        for skill in skills_db:
            if skill in query_lower:
                required_skills.append(skill)

        candidates = []

        for doc in results["documents"][0]:

            score, matched, missing = (
                calculate_match_score(
                    doc,
                    required_skills
                )
            )

            candidates.append(
                {
                    "resume": doc,
                    "score": score,
                    "matched": matched,
                    "missing": missing
                }
            )

        ranked_candidates = (
            rank_candidates(candidates)
        )

        ranking_table = []

        for rank, candidate in enumerate(
                ranked_candidates,
                start=1):

            name = (
                candidate["resume"]
                .split("\n")[0]
                .replace("Name: ", "")
            )

            ranking_table.append(
                {
                    "Rank": rank,
                    "Candidate": name,
                    "Score": candidate["score"]
                }
            )

        ranking_df = pd.DataFrame(
            ranking_table
        )

        st.dataframe(
            ranking_df,
            use_container_width=True
        )
        st.subheader(
            "📊 Recruitment Analytics"
        )

        total_candidates = len(
         ranked_candidates
)

        average_score = round(
            sum(
               c["score"]
               for c in ranked_candidates
            ) / total_candidates,
            2
         )

        top_candidate = (
          ranked_candidates[0]
         )

        st.metric(
          "Total Candidates",
           total_candidates
         )

        st.metric(
          "Average Score",
           f"{average_score}%"
        )

        st.metric(
          "Top Candidate",
          top_candidate["resume"].split("\n")[0]
        )

        st.bar_chart(
            ranking_df.set_index(
                "Candidate"
            )["Score"]
        )
