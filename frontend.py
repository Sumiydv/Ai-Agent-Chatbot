import os
import subprocess
import sys
import time

import requests
import streamlit as st

st.set_page_config(page_title="Nova Agent Studio", page_icon="🧠", layout="wide")

API_URL = "http://127.0.0.1:9999/chat"
BACKEND_HEALTH_URL = "http://127.0.0.1:9999/docs"
MODEL_NAMES_GROQ = ["llama-3.3-70b-versatile"]


def is_backend_running() -> bool:
    try:
        response = requests.get(BACKEND_HEALTH_URL, timeout=2)
        return response.status_code == 200
    except requests.RequestException:
        return False


def start_backend_if_needed() -> bool:
    if is_backend_running():
        return True

    if not st.session_state.get("backend_started_by_ui"):
        subprocess.Popen(
            [sys.executable, "backend.py"],
            cwd=os.path.dirname(os.path.abspath(__file__)),
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL,
            creationflags=getattr(subprocess, "CREATE_NEW_PROCESS_GROUP", 0),
        )
        st.session_state["backend_started_by_ui"] = True

    for _ in range(12):
        if is_backend_running():
            return True
        time.sleep(0.5)
    return False


st.markdown(
    """
    <style>
      @import url('https://fonts.googleapis.com/css2?family=Sora:wght@400;600;700&family=Space+Grotesk:wght@400;500;700&display=swap');

      :root {
        --bg-1: #f3f6ef;
        --bg-2: #e8efe4;
        --card: rgba(255, 255, 255, 0.72);
        --ink: #183127;
        --accent: #0f7b6c;
        --accent-2: #1c9f8f;
        --danger: #b91c1c;
      }

      .stApp {
        background:
          radial-gradient(1100px 500px at -10% -20%, #d8ead6 0%, transparent 65%),
          radial-gradient(1000px 520px at 110% 10%, #d7e5f2 0%, transparent 60%),
          linear-gradient(145deg, var(--bg-1), var(--bg-2));
      }

      [data-testid="stHeader"] {
        background: rgba(0,0,0,0);
      }

      html, body, [class*="css"] {
        font-family: "Space Grotesk", sans-serif;
        color: var(--ink);
      }

      .hero {
        animation: floatIn .55s ease-out both;
        border: 1px solid rgba(24,49,39,.13);
        border-radius: 18px;
        background: linear-gradient(130deg, rgba(255,255,255,.75), rgba(246,255,251,.66));
        padding: 1.15rem 1.25rem;
        box-shadow: 0 16px 42px rgba(22, 47, 38, 0.14);
        margin-bottom: .8rem;
      }

      .hero-title {
        font-family: "Sora", sans-serif;
        font-weight: 700;
        letter-spacing: .2px;
        font-size: clamp(1.45rem, 3vw, 2rem);
        margin: 0 0 .35rem 0;
      }

      .hero-sub {
        opacity: .86;
        margin: 0;
        font-size: .98rem;
      }

      .tile {
        animation: floatIn .65s ease-out both;
        border: 1px solid rgba(24,49,39,.11);
        border-radius: 16px;
        background: var(--card);
        backdrop-filter: blur(4px);
        padding: .8rem .95rem;
        margin-top: .25rem;
      }

      .tile h4 {
        margin: 0 0 .3rem 0;
        font-family: "Sora", sans-serif;
        font-size: 1.02rem;
      }

      .pill {
        display: inline-block;
        border-radius: 999px;
        padding: .23rem .56rem;
        font-size: .77rem;
        border: 1px solid rgba(24,49,39,.18);
        background: rgba(255,255,255,.66);
        margin-right: .34rem;
      }

      .status-ok {
        color: #0f5f50;
        border-color: rgba(15,95,80,.34);
        animation: pulse 1.6s ease-in-out infinite;
      }

      .status-off {
        color: var(--danger);
        border-color: rgba(185,28,28,.28);
      }

      .stButton > button {
        width: 100%;
        border: 0;
        border-radius: 12px;
        padding: .58rem 1rem;
        font-weight: 700;
        background: linear-gradient(135deg, var(--accent), var(--accent-2));
        color: #ffffff;
        transition: transform .12s ease, filter .12s ease;
      }

      .stButton > button:hover {
        transform: translateY(-1px);
        filter: brightness(1.05);
      }

      @keyframes floatIn {
        from { opacity: 0; transform: translateY(8px); }
        to { opacity: 1; transform: translateY(0); }
      }

      @keyframes pulse {
        0%, 100% { box-shadow: 0 0 0 0 rgba(15,95,80,.18); }
        50% { box-shadow: 0 0 0 6px rgba(15,95,80,0); }
      }
    </style>
    """,
    unsafe_allow_html=True,
)

st.markdown(
    """
    <div class="hero">
      <h1 class="hero-title">Nova Agent Studio</h1>
      <p class="hero-sub">A focused Groq-powered assistant with optional web search and automatic backend boot.</p>
    </div>
    """,
    unsafe_allow_html=True,
)

left, right = st.columns([1.22, 0.78], gap="large")

with left:
    system_prompt = st.text_area(
        "Define your AI agent",
        height=95,
        placeholder="You are a practical AI assistant for software projects...",
    )
    selected_model = st.selectbox("Groq model", MODEL_NAMES_GROQ)
    allow_web_search = st.toggle("Allow web search", value=False)
    user_query = st.text_area(
        "Your question",
        height=170,
        placeholder="Ask anything. Example: Explain how this backend route works and suggest improvements.",
    )

with right:
    backend_ok = is_backend_running()
    status_class = "status-ok" if backend_ok else "status-off"
    status_text = "Online" if backend_ok else "Offline"
    search_text = "Enabled" if allow_web_search else "Disabled"
    st.markdown(
        f"""
        <div class="tile">
          <h4>Session Status</h4>
          <span class="pill {status_class}">Backend: {status_text}</span>
          <span class="pill">Provider: Groq</span>
          <span class="pill">Model: {selected_model}</span>
        </div>
        <div class="tile">
          <h4>Capabilities</h4>
          <span class="pill">Web Search: {search_text}</span>
          <span class="pill">Auto Start: On</span>
          <span class="pill">Endpoint: /chat</span>
        </div>
        """,
        unsafe_allow_html=True,
    )

ask = st.button("Ask Agent", type="primary")
if ask:
    if not user_query.strip():
        st.warning("Please enter a query before clicking Ask Agent.")
    else:
        if not start_backend_if_needed():
            st.error("Backend could not be started automatically. Run `python backend.py` in this project folder and try again.")
            st.stop()

        payload = {
            "model_name": selected_model,
            "model_provider": "Groq",
            "system_prompt": system_prompt,
            "messages": [user_query],
            "allow_search": allow_web_search,
        }

        with st.spinner("Thinking..."):
            try:
                response = requests.post(API_URL, json=payload, timeout=60)
                if response.status_code == 200:
                    response_data = response.json()
                    if "error" in response_data:
                        st.error(response_data["error"])
                    else:
                        st.markdown("### Agent Response")
                        st.markdown(
                            f"""
                            <div class="tile">
                              {response_data}
                            </div>
                            """,
                            unsafe_allow_html=True,
                        )
                else:
                    error_text = response.text.strip() if response.text else "Unknown backend error"
                    st.error(f"Backend returned {response.status_code}: {error_text}")
            except requests.RequestException as e:
                st.error(f"Could not connect to backend at {API_URL}. Details: {e}")
