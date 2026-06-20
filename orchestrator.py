from agents import researcher_agent, resume_tailor_agent, cover_letter_agent


def run_pipeline(job_title: str, company: str, background: str):
    research   = researcher_agent(job_title, company)
    resume     = resume_tailor_agent(job_title, company, research, background)
    cover_letter = cover_letter_agent(job_title, company, research, background)
    return research, resume, cover_letter
