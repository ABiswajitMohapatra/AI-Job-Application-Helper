# 💼 AI Job Application Helper

An intermediate agentic AI system with 3 specialized agents built on Groq + Serper.

## Agents
1. **Researcher** — searches web for company culture, job requirements
2. **Resume Tailor** — generates ATS-optimized bullet points and keywords
3. **Cover Letter Writer** — writes a personalized cover letter

## Setup

### API Keys needed
- **Groq**: https://console.groq.com/keys (free)
- **Serper**: https://serper.dev (free tier: 2500 searches)

### Run locally
```bash
pip install -r requirements.txt
# Add keys to .env file
streamlit run app.py
```

### Streamlit Cloud Secrets
```toml
GROQ_API_KEY = "gsk_xxxx"
SERPER_API_KEY = "xxxx"
```

## File Structure
```
├── app.py           # Streamlit UI
├── agents.py        # 3 AI agents + web search
├── orchestrator.py  # Pipeline runner
├── requirements.txt
```
