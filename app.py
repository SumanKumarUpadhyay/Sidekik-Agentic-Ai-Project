"""
app.py - Sidekick · Gold & Black UI (Improved Visibility)
"""

import warnings, os
os.environ["TRANSFORMERS_VERBOSITY"] = "error"
warnings.filterwarnings("ignore")

import streamlit as st
from agent import SidekickAgent

st.set_page_config(
    page_title="Sidekick AI",
    page_icon="⚡",
    layout="wide",
)

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&family=JetBrains+Mono:wght@400;500&display=swap');

*, *::before, *::after { box-sizing: border-box; }
html, body, [class*="css"] {
    font-family: 'Inter', sans-serif;
    background-color: #080808;
    color: #e8e0d0;
}

#MainMenu, footer, header { visibility: hidden; }
.block-container {
    max-width: 820px !important;
    margin: 0 auto !important;
    padding: 2rem 2rem 5rem !important;
}

/* ══ SIDEBAR ══ */
section[data-testid="stSidebar"] {
    background: #0a0a0a !important;
    border-right: 1px solid #221d0f !important;
}
section[data-testid="stSidebar"] > div {
    padding: 1.75rem 1.25rem !important;
}

.sb-logo { display:flex; align-items:center; gap:0.6rem; margin-bottom:0.3rem; }
.sb-logo-icon {
    width:34px; height:34px; border-radius:9px;
    background: linear-gradient(135deg,#b8922a,#f0cc60);
    display:flex; align-items:center; justify-content:center;
    font-size:17px; flex-shrink:0;
}
.sb-logo-name {
    font-size:1.1rem; font-weight:700; color:#e8c056 !important; letter-spacing:-0.01em;
}
/* ← THIS WAS INVISIBLE — now bright */
.sb-tagline {
    font-size:0.76rem; color:#8a7848 !important;
    margin-bottom:1.5rem; letter-spacing:0.02em; line-height:1.5;
}
.sb-section {
    font-size:0.67rem; font-weight:700; letter-spacing:0.14em;
    text-transform:uppercase; color:#6a5c38 !important;
    margin:1.3rem 0 0.55rem; display:block;
}
.sb-model {
    font-family:'JetBrains Mono',monospace;
    font-size:0.72rem; color:#9a8650 !important;
    background:#0e0c07; border:1px solid #221d0f;
    padding:0.4rem 0.65rem; border-radius:5px;
    margin-bottom:0.35rem; display:block;
}
.sb-tool {
    display:flex; align-items:center; gap:0.5rem;
    padding:0.45rem 0.7rem; border-radius:6px;
    background:#0e0c07; border:1px solid #221d0f;
    margin-bottom:0.35rem; font-size:0.8rem; color:#b09858 !important;
}
.sb-tool-dot { width:6px; height:6px; border-radius:50%; background:#c9a84c; flex-shrink:0; }
.sb-status-on {
    display:inline-flex; align-items:center; gap:0.45rem;
    font-size:0.77rem; font-weight:500; color:#4ade80 !important;
    background:rgba(74,222,128,0.07); border:1px solid rgba(74,222,128,0.18);
    padding:0.3rem 0.8rem; border-radius:20px;
}
.sb-status-off {
    display:inline-flex; align-items:center; gap:0.45rem;
    font-size:0.77rem; font-weight:500; color:#6a5c38 !important;
    background:#0e0c07; border:1px solid #221d0f;
    padding:0.3rem 0.8rem; border-radius:20px;
}
.pulse { animation:pulse 2s infinite; }
@keyframes pulse { 0%,100%{opacity:1} 50%{opacity:0.3} }

section[data-testid="stSidebar"] .stButton button {
    border-radius:8px !important; font-size:13px !important;
    font-weight:600 !important; letter-spacing:0.01em !important;
}

/* ══ HEADER ══ */
.sk-header {
    text-align:center; padding:1.75rem 0 2rem;
    border-bottom:1px solid #1c1608; margin-bottom:2rem;
}
.sk-badge {
    display:inline-flex; align-items:center; gap:0.4rem;
    font-size:0.7rem; font-weight:700; letter-spacing:0.14em;
    text-transform:uppercase; color:#d4a840;
    background:rgba(212,168,64,0.1); border:1px solid rgba(212,168,64,0.25);
    padding:0.32rem 0.85rem; border-radius:20px; margin-bottom:1rem;
}
.sk-header h1 {
    font-size:2.1rem; font-weight:700; letter-spacing:-0.03em;
    color:#f0e0a0; margin:0 0 0.6rem; line-height:1.1;
}
.sk-header h1 span { color:#c9a84c; }

/* ← THIS WAS TOO DIM — now clearly visible */
.sk-header p {
    font-size:0.92rem; color:#8a7848; margin:0; font-weight:400;
    letter-spacing:0.01em;
}

/* ══ INPUT CARD ══ */
.sk-card {
    background:#0c0b07;
    border:1px solid #2a2010;
    border-radius:14px;
    padding:1.5rem 1.5rem 1.25rem;
    margin-bottom:1.75rem;
}

/* ← LABEL WAS INVISIBLE — bright gold now */
.sk-label {
    font-size:0.72rem; font-weight:700; letter-spacing:0.12em;
    text-transform:uppercase; color:#c9a84c;
    margin-bottom:0.55rem; display:flex; align-items:center; gap:0.4rem;
}
.sk-label-opt {
    font-size:0.68rem; font-weight:400; text-transform:none;
    letter-spacing:0; color:#4a4028; margin-left:0.3rem;
}
.sk-inner-divider { height:1px; background:#1c1608; margin:1.1rem 0; }

/* ← INPUT BOX TEXT VISIBILITY FIXES */
[data-testid="stChatInput"] {
    background:#111009 !important;
    border:1px solid #2e2412 !important;
    border-radius:10px !important;
}
[data-testid="stChatInput"] textarea {
    color:#f0e8d0 !important;        /* bright text */
    font-size:14.5px !important;
    font-family:'Inter',sans-serif !important;
    background:#111009 !important;
}
[data-testid="stChatInput"] textarea::placeholder {
    color:#5a4f35 !important;        /* visible placeholder */
    font-size:14px !important;
}
[data-testid="stChatInput"] button {
    background:linear-gradient(135deg,#c9a84c,#e8c860) !important;
    border-radius:8px !important;
}

/* ← CRITERIA INPUT VISIBILITY */
.stTextInput input {
    background:#111009 !important;
    border:1px solid #2e2412 !important;
    border-radius:8px !important;
    color:#f0e8d0 !important;         /* bright text */
    font-size:14px !important;
    font-family:'Inter',sans-serif !important;
}
.stTextInput input::placeholder {
    color:#5a4f35 !important;         /* visible placeholder */
}
.stTextInput input:focus {
    border-color:#c9a84c !important;
    box-shadow:0 0 0 2px rgba(201,168,76,0.12) !important;
    outline:none !important;
}
.stTextInput label { display:none !important; }

/* ══ CHAT MESSAGES ══ */
[data-testid="stChatMessage"] {
    background:#0d0c08 !important;
    border:1px solid #201c0e !important;
    border-radius:11px !important;
    padding:1.1rem 1.3rem !important;
    margin-bottom:0.75rem !important;
}
[data-testid="stChatMessage"] p {
    color:#e0d8c0 !important;
    font-size:14.5px !important;
    line-height:1.75 !important;
}
[data-testid="stChatMessage"] h2 {
    color:#e0c060 !important; font-size:1.08rem !important;
    border-bottom:1px solid #221d0f; padding-bottom:0.3rem; margin:0.5rem 0 0.7rem;
}
[data-testid="stChatMessage"] h3 {
    color:#c9a84c !important; font-size:0.95rem !important; margin:0.7rem 0 0.35rem;
}
[data-testid="stChatMessage"] strong { color:#f0cc60 !important; }
[data-testid="stChatMessage"] a     { color:#d4a840 !important; }
[data-testid="stChatMessage"] li    { color:#d8d0b8 !important; line-height:1.8 !important; }
[data-testid="stChatMessage"] code {
    background:#111009 !important; color:#c9a84c !important;
    border:1px solid #2a2010 !important;
    font-family:'JetBrains Mono',monospace !important;
    font-size:0.82rem !important; padding:0.1rem 0.4rem !important;
    border-radius:4px !important;
}

/* User bubble left accent */
[data-testid="stChatMessage"]:has([data-testid="chatAvatarIcon-user"]) {
    border-left:3px solid #c9a84c !important;
}

/* ══ EVALUATOR BAR ══ */
.eval-bar {
    font-size:0.76rem; color:#7a6840;
    border-left:2px solid #3a2e10;
    background:rgba(201,168,76,0.03);
    padding:0.38rem 0.85rem; border-radius:4px;
    margin:0 0 1rem;
    font-family:'JetBrains Mono',monospace;
    letter-spacing:0.02em;
}

/* ══ EMPTY STATE — removed, just blank ══ */

/* Scrollbar */
::-webkit-scrollbar { width:4px; }
::-webkit-scrollbar-track { background:#080808; }
::-webkit-scrollbar-thumb { background:#2a2010; border-radius:2px; }
</style>
""", unsafe_allow_html=True)

# ── Session state ─────────────────────────────────────────────────────────────
for key, val in [("agent", None), ("history", []), ("ready", False)]:
    if key not in st.session_state:
        st.session_state[key] = val

# ══════════════════════════════════════════════════════════════════════════════
# SIDEBAR
# ══════════════════════════════════════════════════════════════════════════════
with st.sidebar:
    st.markdown("""
    <div class="sb-logo">
      <div class="sb-logo-icon">⚡</div>
      <span class="sb-logo-name">Sidekick</span>
    </div>
    <div class="sb-tagline">AI Research Co-Worker · Groq + LLaMA</div>
    """, unsafe_allow_html=True)

    if st.session_state.ready:
        st.markdown('<span class="sb-status-on"><span class="pulse">●</span> Online</span>', unsafe_allow_html=True)
    else:
        st.markdown('<span class="sb-status-off">○ Offline</span>', unsafe_allow_html=True)

    st.markdown('<span class="sb-section">Model</span>', unsafe_allow_html=True)
    st.markdown('<span class="sb-model">llama3-groq-70b · tool-use</span>', unsafe_allow_html=True)
    st.markdown('<span class="sb-model">llama-3.1-8b · evaluator</span>', unsafe_allow_html=True)

    st.markdown('<span class="sb-section">Tools</span>', unsafe_allow_html=True)
    for t in ["🔍  Web Search", "📖  Wikipedia", "📁  File Manager"]:
        st.markdown(f'<div class="sb-tool"><div class="sb-tool-dot"></div>{t}</div>', unsafe_allow_html=True)

    st.markdown('<span class="sb-section">Actions</span>', unsafe_allow_html=True)
    if not st.session_state.ready:
        if st.button("⚡  Start Sidekick", type="primary", use_container_width=True):
            with st.spinner("Initialising..."):
                st.session_state.agent = SidekickAgent()
                st.session_state.ready = True
            st.rerun()
    else:
        if st.button("↺  New Conversation", use_container_width=True):
            st.session_state.agent.reset()
            st.session_state.history = []
            st.rerun()

    st.markdown('<span class="sb-section">Storage</span>', unsafe_allow_html=True)
    st.markdown('<span class="sb-model">Files → sandbox/ folder</span>', unsafe_allow_html=True)

# ══════════════════════════════════════════════════════════════════════════════
# MAIN
# ══════════════════════════════════════════════════════════════════════════════

# ── Header ────────────────────────────────────────────────────────────────────
st.markdown("""
<div class="sk-header">
  <div class="sk-badge">⚡ AI Research Assistant</div>
  <h1>Your Personal <span>Sidekick</span></h1>
  <p>Search-powered &nbsp;·&nbsp; Professional answers &nbsp;·&nbsp; Fast & accurate</p>
</div>
""", unsafe_allow_html=True)

prompt = st.chat_input("Research a topic, ask a question, request analysis...")

# ── Divider
st.markdown('<div class="sk-inner-divider"></div>', unsafe_allow_html=True)

# ── Success Criteria label + text input
st.markdown('<div class="sk-label">🎯 Success Criteria <span class="sk-label-opt">(optional)</span></div>', unsafe_allow_html=True)
criteria = st.text_input(
    "criteria",
    placeholder="e.g.  5 key points with sources  ·  Summarise in 3 sentences  ·  Pros and cons",
    label_visibility="collapsed",
    key="criteria_input",
)

st.markdown('</div>', unsafe_allow_html=True)

# ── Chat History ──────────────────────────────────────────────────────────────
for msg in st.session_state.history:
    content = msg["content"]
    if msg["role"] == "user":
        with st.chat_message("user", avatar="🧑‍💻"):
            st.markdown(content)
    elif content.startswith("📋"):
        text = content.replace("📋", "").strip()
        st.markdown(f'<div class="eval-bar">✦ &nbsp;{text}</div>', unsafe_allow_html=True)
    else:
        with st.chat_message("assistant", avatar="⚡"):
            st.markdown(content)

# ── Run Agent ─────────────────────────────────────────────────────────────────
if prompt:
    if not st.session_state.ready:
        st.warning("⚡ Click **Start Sidekick** in the sidebar first.")
    else:
        with st.spinner("Searching & composing answer..."):
            try:
                st.session_state.history = st.session_state.agent.run(
                    message=prompt,
                    success_criteria=criteria,
                    history=st.session_state.history,
                )
            except Exception as e:
                st.error(f"Something went wrong: {e}")
        st.rerun()