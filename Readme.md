# AI Agent Chatbot (FastAPI + Streamlit, Groq Only)

This project provides a chatbot UI and backend API using:
- FastAPI backend (`backend.py`)
- Streamlit frontend (`frontend.py`)
- LangGraph + LangChain agent flow (`ai_agent.py`)
- Groq model provider (OpenAI support has been removed)

## Requirements
- Python `3.11+`
- A valid `GROQ_API_KEY`
- Optional: `TAVILY_API_KEY` (only needed when web search is enabled)

## Environment Variables
Create a `.env` file in the project root:

```env
GROQ_API_KEY=your_groq_api_key
TAVILY_API_KEY=your_tavily_api_key
```

## Install Dependencies
Using `pip`:

```bash
python -m pip install -r requirements.txt
```

## Run the App
1. Start backend:

```bash
python backend.py
```

2. Start frontend (recommended):

```bash
python -m streamlit run frontend.py --server.port 8501
```

3. Open:
- Frontend: `http://127.0.0.1:8501`
- Backend docs: `http://127.0.0.1:9999/docs`

## Notes
- Frontend is Groq-only and currently uses model `llama-3.3-70b-versatile`.
- The frontend can auto-start backend if it is not running.
- If web search is ON and `TAVILY_API_KEY` is missing, backend returns a validation error.

## Quick Troubleshooting
- `Could not connect to backend`:
  - Run `python backend.py` and confirm `http://127.0.0.1:9999/docs` opens.
- `model_decommissioned`:
  - Select the supported model shown in UI (`llama-3.3-70b-versatile`).
- `Missing GROQ_API_KEY`:
  - Add `GROQ_API_KEY` to `.env` and restart backend.


