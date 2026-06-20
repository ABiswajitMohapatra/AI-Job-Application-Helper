import requests
import streamlit as st


def get_key(name):
    try:
        return st.secrets[name]
    except Exception:
        import os
        return os.getenv(name)


GROQ_URL = "https://api.groq.com/openai/v1/chat/completions"
MODEL = "llama-3.3-70b-versatile"
SERPER_URL = "https://google.serper.dev/search"


# ── Low-level calls ──────────────────────────────────────────────

def call_groq(system: str, user: str) -> str:
    headers = {"Authorization": f"Bearer {get_key('GROQ_API_KEY')}", "Content-Type": "application/json"}
    payload = {"model": MODEL, "temperature": 0.3,
                "messages": [{"role": "system", "content": system},
                              {"role": "user",   "content": user}]}
    r = requests.post(GROQ_URL, headers=headers, json=payload)
    if not r.ok:
        raise Exception(f"Groq error {r.status_code}: {r.text}")
    return r.json()["choices"][0]["message"]["content"]


def web_search(query: str, n=5) -> str:
    headers = {"X-API-KEY": get_key("SERPER_API_KEY"), "Content-Type": "application/json"}
    r = requests.post(SERPER_URL, headers=headers, json={"q": query, "num": n})
    if not r.ok:
        raise Exception(f"Serper error {r.status_code}: {r.text}")
    results = r.json().get("organic", [])
    return "\n\n".join([f"**{x['title']}**\n{x.get('snippet','')}" for x in results])


# ── Agent 1: Researcher ──────────────────────────────────────────

def researcher_agent(job_title: str, company: str) -> str:
    search1 = web_search(f"{company} company culture mission values 2024")
    search2 = web_search(f"{job_title} {company} job requirements skills responsibilities")

    system = "You are a professional job market researcher. Summarize findings clearly and concisely."
    user = f"""
Based on these web search results, summarize:
1. Company culture, mission, and values of {company}
2. Key requirements and skills for the {job_title} role
3. What this company looks for in candidates

Search Results - Company:
{search1}

Search Results - Job:
{search2}

Be specific and actionable. Max 400 words.
"""
    return call_groq(system, user)


# ── Agent 2: Resume Tailor ───────────────────────────────────────

def resume_tailor_agent(job_title: str, company: str, research: str, background: str) -> str:
    system = "You are an expert resume writer and ATS optimization specialist."
    user = f"""
Job: {job_title} at {company}

Company & Role Research:
{research}

Candidate Background:
{background}

Tasks:
1. Write 5 tailored resume bullet points for this specific role using strong action verbs and metrics where possible.
2. List the top 8 keywords/skills to include in the resume for ATS optimization.
3. Give 2 short tips to strengthen this resume for this role.

Format with clear sections.
"""
    return call_groq(system, user)


# ── Agent 3: Cover Letter Writer ─────────────────────────────────

def cover_letter_agent(job_title: str, company: str, research: str, background: str) -> str:
    system = "You are a professional cover letter writer who writes compelling, personalized letters."
    user = f"""
Write a professional cover letter for:
- Role: {job_title}
- Company: {company}

Company & Role Research:
{research}

Candidate Background:
{background}

Requirements:
- 3 paragraphs: hook opening, value proposition, strong close
- Mention specific things about the company from the research
- Highlight 2-3 most relevant experiences from the background
- Professional but warm tone
- Do NOT use generic filler phrases like "I am writing to express my interest"
"""
    return call_groq(system, user)
