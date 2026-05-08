import streamlit as st
import pdfplumber
import json
import os

from resume_parser import extract_skills
from job_fetcher import fetch_jobs
from matcher import match_jobs

st.set_page_config(page_title="Resume Job Matcher", layout="wide")

# ---------- TITLE ----------
st.title(" Smart Resume Job Matcher")
st.caption("Get ranked job matches based on your resume")
st.markdown("---")

# ---------- SESSION STATE ----------
if "jobs" not in st.session_state:
    st.session_state.jobs = []

# ---------- HISTORY FILE ----------
HISTORY_FILE = os.path.join(os.getcwd(), "history.json")

def load_history():
    if not os.path.exists(HISTORY_FILE):
        return []
    try:
        with open(HISTORY_FILE, "r") as f:
            return json.load(f)
    except:
        return []

def save_history(job):
    history = load_history()

    # avoid duplicates
    if job["link"] not in [j["link"] for j in history]:
        history.append(job)

    with open(HISTORY_FILE, "w") as f:
        json.dump(history, f, indent=4)

# ----------- Extract Text -----------
def extract_text(file):
    text = ""
    with pdfplumber.open(file) as pdf:
        for page in pdf.pages:
            page_text = page.extract_text()
            if page_text:
                text += page_text
    return text


# ----------- Upload -----------
uploaded_file = st.file_uploader("Upload your Resume", type=["pdf"])

if uploaded_file:
    text = extract_text(uploaded_file)

    # ----------- Skills -----------
    skills = extract_skills(text)

    st.subheader(" Your Skills")

    if skills:
        cols = st.columns(len(skills))
        for i, skill in enumerate(skills):
            cols[i].button(skill.title())
    else:
        st.warning("No skills detected")

    st.markdown("---")

    # ----------- Fetch + Match -----------
    if st.button("🔍 Find Best Jobs"):
        with st.spinner("Fetching and analyzing jobs..."):
            jobs = fetch_jobs(skills)
            st.session_state.jobs = match_jobs(text, jobs)

# ----------- SHOW JOBS FROM SESSION -----------
if st.session_state.jobs:
    st.subheader(" Top Matched Jobs")

    for job in st.session_state.jobs:
        st.markdown(f"### {job['title']}")
        st.write(f" Company: {job['company']}")
        st.write(f" Match Score: **{job['score']}%**")

        with st.expander(" Job Description"):
            desc = job.get("desc", "No description available")
            st.write(desc[:500] + "...")

        col1, col2 = st.columns(2)

        with col1:
            st.markdown(f"[🔗 Apply Here]({job['link']})")

        with col2:
            if st.button("✅ Mark as Applied", key=job['link']):
                save_history(job)
                st.success("Saved to history!")

                # 🔥 FORCE UI REFRESH
                st.rerun()

        st.write("---")

# ----------- HISTORY SECTION -----------
st.markdown("##  Applied Jobs History")

history = load_history()

if not history:
    st.info("No jobs applied yet.")
else:
    for job in history:
        st.markdown(f"### {job['title']}")
        st.write(f"🏢 {job['company']}")
        st.markdown(f"[View Job]({job['link']})")
        st.write("---")