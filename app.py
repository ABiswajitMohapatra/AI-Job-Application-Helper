import streamlit as st
from orchestrator import run_pipeline

st.set_page_config(page_title="AI Job Application Helper", layout="wide")

st.title("💼 AI Job Application Helper")
st.markdown("*Powered by 3 specialized AI agents — Researcher, Resume Tailor, Cover Letter Writer*")
st.divider()

# ── Inputs ───────────────────────────────────────────────────────
col1, col2 = st.columns(2)
with col1:
    job_title = st.text_input("🎯 Job Title", placeholder="e.g. Senior Data Scientist")
    company   = st.text_input("🏢 Company Name", placeholder="e.g. Google")

with col2:
    background = st.text_area(
        "📝 Your Background",
        placeholder="Paste your experience, skills, education...\ne.g. 3 years Python, built ML models at startup, BSc Computer Science...",
        height=120
    )

run = st.button("🚀 Run AI Agents", use_container_width=True, type="primary")

# ── Pipeline ─────────────────────────────────────────────────────
if run:
    if not job_title or not company or not background:
        st.warning("Please fill in all three fields.")
    else:
        try:
            # Agent 1
            with st.status("🔍 Agent 1: Researching company and role...", expanded=True) as status:
                from agents import researcher_agent
                research = researcher_agent(job_title, company)
                status.update(label="✅ Research complete", state="complete")

            # Agent 2
            with st.status("📄 Agent 2: Tailoring your resume...", expanded=True) as status:
                from agents import resume_tailor_agent
                resume = resume_tailor_agent(job_title, company, research, background)
                status.update(label="✅ Resume tailored", state="complete")

            # Agent 3
            with st.status("✉️ Agent 3: Writing cover letter...", expanded=True) as status:
                from agents import cover_letter_agent
                cover_letter = cover_letter_agent(job_title, company, research, background)
                status.update(label="✅ Cover letter ready", state="complete")

            st.success("All agents done!")
            st.divider()

            # ── Outputs ──────────────────────────────────────────
            tab1, tab2, tab3 = st.tabs(["🔍 Company Research", "📄 Resume Bullets & Tips", "✉️ Cover Letter"])

            with tab1:
                st.subheader(f"Research: {job_title} at {company}")
                st.write(research)

            with tab2:
                st.subheader("Tailored Resume Content")
                st.write(resume)
                st.download_button("⬇️ Download Resume Tips", resume, file_name="resume_tips.txt")

            with tab3:
                st.subheader("Cover Letter")
                st.write(cover_letter)
                st.download_button("⬇️ Download Cover Letter", cover_letter, file_name="cover_letter.txt")

        except Exception as e:
            st.error(f"❌ Error: {str(e)}")
